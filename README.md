# Django User Registration & One-to-One Profile

A simple Django application that combines Django's `UserCreationForm` with a custom `UserProfile` `ModelForm` linked via `OneToOneField(User, on_delete=models.CASCADE)` inside an atomic transaction, plus user login and Bootstrap 5 templates.

## Features
- User registration at `/` (`User` + `UserProfile` saved together using `transaction.atomic()`)
- User login at `/login/` using `AuthenticationForm` (`UserLoginForm`)
- Home page at `/home/`
- Bootstrap 5 layout with shared navbar (`base.html`) and sticky footer (`footer.html`)
- Django Admin integration for `UserProfile` at `/admin/`

## Getting Started

### 1. Create and activate a virtual environment
```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate
```

### 2. Install dependencies
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configure environment & MySQL database
Create a `.env` file from `.env.example` and update your MySQL credentials:
```bash
cp .env.example .env
```
Create the MySQL database (matching `DB_NAME` in `.env`, default `user_profile_db`):
```sql
CREATE DATABASE user_profile_db;
```

### 4. Apply migrations
```bash
python manage.py migrate
```

### 5. Run the development server
```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.
