# Runtime Validation Report

**Generated**: 2026-12-27T20:09:45+05:30  
**Target**: `C:\Users\jyoth\Documents\Campus_Connect`

## Summary

| Step | Status | Exit Code | Details |
|------|--------|-----------|---------|
| Startup | PASS | 0 | `python manage.py runserver 127.0.0.1:8000 --noreload`; `/login/` and `/register/` returned HTTP 200 |
| Integration tests | PASS | 0 | 7 Django auth/registration tests passed using the isolated in-memory test database |
| Browser UI | PASS | 0 | Login and registration pages rendered; role-dependent fields and password input behavior checked |
| E2E form submission | PARTIAL | n/a | Registration/login POST flows were exercised through Django's test client, not submitted through a real browser |

**Overall**: PASS — the tested registration and authentication journeys succeeded. Browser-based form submission remains unverified.

## Validation Details

- Student registration persists the account and supports case-insensitive roll-number login with the chosen password.
- Student login submits the roll number through a dedicated `roll_number` field with browser autofill disabled; staff/canteen continue using email.
- Staff registration/login works with email and password, including whitespace/case variation in the email input.
- Wrong student phone, duplicate email/roll number, missing student fields, and weak passwords are rejected.
- Browser validation confirmed the student roll-number field remains blank rather than autofilling an email; role switching restores the staff email field.
- Student-only registration fields become optional/hidden for staff; profile photos are optional.
- No migrations were required.

## Environment and Gaps

- Docker: unavailable (Docker CLI not installed). The project uses SQLite; no external database container is required.
- Node.js: `v22.17.1`. Browser checks used the integrated Playwright browser; no local browser installation was needed.
- `manage.py check` reports the pre-existing warning `staticfiles.W004`: configured `static` directory does not exist. It does not block startup or auth flows.
