# 🎓 Campus Connect – College Management Platform

## 📌 Project Overview

**Campus Connect** is a web-based college management platform designed to simplify communication and collaboration between students, faculty, and administrators.

The platform provides a centralized system where users can access academic information, manage activities, and communicate efficiently through role-based access.

It aims to make college-related activities more organized, accessible, and user-friendly.

## ✨ Key Features

- **Role-Based Authentication:** Separate login and access permissions for different user roles.
- **Student Management:** Manage student profiles and related academic information.
- **Faculty Management:** Provides faculty-related functionalities.
- **Admin Dashboard:** Centralized management of platform activities.
- **Secure Login and Registration:** User authentication and account management.
- **Responsive Interface:** User-friendly interface accessible across different screen sizes.
- **Centralized Platform:** Brings different college-related activities into one system.

## 🛠️ Technologies Used

| Category | Technology |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Development Tool | Visual Studio Code |
| Version Control | Git & GitHub |

## 📂 Project Structure

```text
Campus_Connect/
│
├── manage.py
├── db.sqlite3
├── requirements.txt
│
├── campus/
│   ├── migrations/
│   ├── templates/
│   ├── views.py
│   ├── models.py
│   ├── urls.py
│   └── admin.py
│
├── templates/
├── static/
├── media/
└── README.md
```

*Note: The structure above is illustrative. Update it to match your actual project folders.*

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/ThatiJyothi/Campus-Connect.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Campus-Connect
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Apply Database Migrations

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

### Step 7: Run the Development Server

```bash
python manage.py runserver
```

### Step 8: Open the Application

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

The Campus Connect application should now be running locally.

## 🎯 Project Objectives

- To simplify college management activities.
- To provide secure, role-based access to users.
- To improve communication and coordination.
- To create a centralized platform for college-related information.
- To provide an easy-to-use and accessible web application.

## 🔮 Future Enhancements

- Online notifications and announcements.
- Advanced attendance management.
- Academic performance analytics.
- Event and activity management.
- Cloud-based deployment.

## 📄 License

This project is developed for educational and academic purposes.
