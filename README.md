# Habit Tracker — CS305 Web Programming Project

A full-stack web application built with **Django 5.1** and **SQLite** for tracking daily habits, monitoring consecutive completion streaks, and visualizing weekly progress. Deployed on **PythonAnywhere**.

## Live Deployment & Links
- **Live Website:** [https://hoorashraf.pythonanywhere.com](https://hoorashraf.pythonanywhere.com)
- **Admin Portal:** [https://hoorashraf.pythonanywhere.com/admin](https://hoorashraf.pythonanywhere.com/admin)
- **GitHub Repository:** [https://github.com/hoorashraf55/habit-tracker-cs305](https://github.com/hoorashraf55/habit-tracker-cs305)

## Team Members
| # | Student Name | Student ID |
|---|---|---|
| 1 | Hoor Ashraf Khaled | 202301368 |
| 2 | Nour Osama Hassan | 202301336 |
| 3 | Rehab Mohamed Ragab | 202600493 |
| 4 | Mai Essameldin Elsherif | 202401780 |

## Features
- **User Authentication:** Secure registration, login, and logout using Django's authentication system.
- **Habit Management:** Create, view, and delete personal daily habits isolated per user account.
- **Daily Check-Ins & Streaks:** Toggle daily habit completions and automatically calculate consecutive day streaks.
- **7-Day Progress Chart:** Interactive bar chart displaying habit completions over the last 7 days.
- **Admin Dashboard:** Full database management for users, habits, and check-in records via `/admin`.

## Tech Stack
- **Backend:** Python 3.10, Django 5.1
- **Frontend:** HTML5, CSS3, JavaScript (Chart.js)
- **Database:** SQLite3
- **Hosting (PaaS):** PythonAnywhere

## Project Structure
```text
habit-tracker-cs305/
├── habit_project/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── tracker/
│   ├── migrations/
│   ├── templates/
│   │   └── tracker/
│   │       ├── base.html
│   │       ├── dashboard.html
│   │       ├── login.html
│   │       └── register.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt
```

## Local Setup & Installation
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/hoorashraf55/habit-tracker-cs305.git](https://github.com/hoorashraf55/habit-tracker-cs305.git)
   cd habit-tracker-cs305
   ```
2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Apply database migrations and run the server:**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
5. Open `http://127.0.0.1:8000` in your browser.
