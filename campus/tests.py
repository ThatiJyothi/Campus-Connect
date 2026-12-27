from django.contrib.auth import SESSION_KEY
from django.test import TestCase
from django.urls import reverse

from .models import CustomUser


class RegistrationAndLoginTests(TestCase):
    def test_student_can_register_and_log_in(self):
        login_page = self.client.get(reverse("login"))
        self.assertContains(
            login_page,
            "Sign in with your roll number and the password you created during registration.",
        )
        self.assertContains(login_page, 'name="roll_number"')
        self.assertContains(login_page, 'autocomplete="off"')

        registration = self.client.post(
            reverse("register"),
            {
                "full_name": "Test Student",
                "email": "student@example.test",
                "phone": "5550101",
                "password": "Better-Passphrase-981!",
                "role": "student",
                "roll_number": "TEST-001",
                "department": "Computer Science",
                "section": "A",
            },
        )

        self.assertRedirects(registration, reverse("login"))
        user = CustomUser.objects.get(email="student@example.test")
        self.assertTrue(user.check_password("Better-Passphrase-981!"))

        login_response = self.client.post(
            reverse("login"),
            {
                "roll_number": "test-001",
                "password": "Better-Passphrase-981!",
                "role": "student",
            },
        )

        self.assertRedirects(login_response, reverse("student_dashboard"))
        self.assertEqual(self.client.session[SESSION_KEY], str(user.pk))

    def test_staff_can_register_and_log_in_with_email_and_password(self):
        registration = self.client.post(
            reverse("register"),
            {
                "full_name": "Test Staff",
                "email": "staff@example.test",
                "phone": "5550102",
                "password": "  Staff-Secure-2048!  ",
                "role": "staff",
            },
        )

        self.assertRedirects(registration, reverse("login"))

        login_response = self.client.post(
            reverse("login"),
            {
                "username": "  STAFF@EXAMPLE.TEST  ",
                "password": "  Staff-Secure-2048!  ",
                "role": "staff",
            },
        )

        self.assertRedirects(login_response, reverse("staff_dashboard"))
        self.assertEqual(
            self.client.session.get(SESSION_KEY),
            str(CustomUser.objects.get(email="staff@example.test").pk),
        )
        self.assertEqual(self.client.get(reverse("staff_dashboard")).status_code, 200)
        self.client.logout()

        wrong_role_response = self.client.post(
            reverse("login"),
            {
                "username": "staff@example.test",
                "password": "  Staff-Secure-2048!  ",
                "role": "canteen",
            },
        )

        self.assertEqual(wrong_role_response.status_code, 200)
        self.assertNotIn(SESSION_KEY, self.client.session)

    def test_duplicate_email_is_rejected_without_creating_another_account(self):
        data = {
            "full_name": "Test User",
            "email": "duplicate@example.test",
            "phone": "5550103",
            "password": "Better-Passphrase-981!",
            "role": "staff",
        }
        first_response = self.client.post(reverse("register"), data)
        duplicate_data = {**data, "email": "  DUPLICATE@example.test "}
        duplicate_response = self.client.post(reverse("register"), duplicate_data)

        self.assertRedirects(first_response, reverse("login"))
        self.assertEqual(duplicate_response.status_code, 200)
        self.assertContains(duplicate_response, "Email already registered.")
        self.assertEqual(
            CustomUser.objects.filter(email="duplicate@example.test").count(),
            1,
        )

    def test_student_phone_does_not_authenticate_as_a_password(self):
        CustomUser.objects.create_user(
            username="student-failure@example.test",
            email="student-failure@example.test",
            password="Better-Passphrase-981!",
            phone_number="5550104",
            role="student",
            roll_number="TEST-004",
        )

        response = self.client.post(
            reverse("login"),
            {
                "username": "TEST-004",
                "password": "5550104",
                "role": "student",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertNotIn(SESSION_KEY, self.client.session)

    def test_registration_rejects_duplicate_student_roll_number(self):
        CustomUser.objects.create_user(
            username="existing-student@example.test",
            email="existing-student@example.test",
            password="Better-Passphrase-981!",
            role="student",
            roll_number="TEST-007",
        )

        response = self.client.post(
            reverse("register"),
            {
                "full_name": "Another Student",
                "email": "another-student@example.test",
                "phone": "5550107",
                "password": "Better-Passphrase-981!",
                "role": "student",
                "roll_number": "test-007",
                "department": "Computer Science",
                "section": "B",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Roll number already registered.")
        self.assertFalse(
            CustomUser.objects.filter(email="another-student@example.test").exists()
        )

    def test_registration_rejects_missing_student_details(self):
        response = self.client.post(
            reverse("register"),
            {
                "full_name": "Incomplete Student",
                "email": "incomplete@example.test",
                "phone": "5550105",
                "password": "Better-Passphrase-981!",
                "role": "student",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Please complete all student details.")
        self.assertFalse(
            CustomUser.objects.filter(email="incomplete@example.test").exists()
        )

    def test_registration_rejects_weak_password(self):
        response = self.client.post(
            reverse("register"),
            {
                "full_name": "Weak Password User",
                "email": "weak-password@example.test",
                "phone": "5550106",
                "password": "short",
                "role": "staff",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This password is too short.")
        self.assertFalse(
            CustomUser.objects.filter(email="weak-password@example.test").exists()
        )
