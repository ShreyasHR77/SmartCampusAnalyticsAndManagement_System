# Smart Campus Analytics and Management System

A role-based campus management application built with **Streamlit** and **MySQL**.

## Portals

- **Admin:** manage students, faculty, departments, courses, course assignments/enrolments, fees and placement drives.
- **Faculty:** view assigned courses and enrolled students, record attendance and marks, and review class performance.
- **Student:** view profile, enrolled courses, attendance, marks/results, fees, placement eligibility and placement opportunities.

All three portals share one relational MySQL database. Access is controlled by role; passwords are stored as PBKDF2 hashes.

## 1. Requirements

- Python 3.10 or newer
- MySQL Server 8.0 or newer
- Git (optional, for local GitHub workflow)

## 2. Create the database

Open MySQL Workbench or the MySQL command line and execute the complete contents of `schema.sql`.

This creates the `smart_campus_db` database and its tables. It does not create a default administrator password; create the first admin using the bootstrap instructions below.

## 3. Configure database credentials

Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and enter your local MySQL credentials. Never commit `secrets.toml`.

## 4. Install and run

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

## 5. Create the first administrator

In a second terminal (with the virtual environment active), run:

```powershell
python scripts/create_admin.py
```

Follow the prompts. The password is hashed before it is saved.

## Notes

- Registration creates a student account. Admins create faculty accounts and assign courses.
- A student can only see their own academic and placement information.
- Faculty can only manage courses assigned to their faculty profile.
- Configure a strong database password and keep `.streamlit/secrets.toml` private.
- This is a starter implementation. Before public deployment, use HTTPS, managed secrets, backups, and a production database account with restricted permissions.
