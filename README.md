# 💧 AquaCare: Smart Service Management System

![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-563D7C?style=for-the-badge&logo=bootstrap&logoColor=white)

AquaCare is a premium, end-to-end Django web application specifically designed for water purifier service businesses. It streamlines the entire pipeline of customer relations—from booking service requests and AMC (Annual Maintenance Contracts) to tracking technician assignments and managing internal operations.

---

## ✨ Key Features

### 🏢 Admin Dashboard
- **Analytics Overview**: Visualized charts and metrics displaying request volumes and statuses (powered by Chart.js).
- **Workforce Management**: Add, remove, and manage technicians. Assign specific service requests directly to available technicians.
- **Reporting**: Export service requests and customer data into CSV format for offline reporting.

### 🔧 Technician Portal
- **Ticket Management**: View assigned service requests dispatched by the Admin.
- **Status Updates**: Technicians can update the status of active requests (e.g., "Pending", "In Progress", "Completed").

### 🧑‍💼 Customer Portal
- **Service Requests**: Log new service constraints or routine maintenance requests. Ability to attach images of faulty filters or machines.
- **Tracking**: Real-time status visibility of their personal service tickets.
- **Premium UI**: Dynamic, beautiful split-screen layouts, glassmorphism design, and custom CSS animations.

---

## 💻 Technology Stack
- **Backend Framework**: Django 5.x (Python 3.1x)
- **Frontend Architecture**: HTML5, Vanilla CSS3, Bootstrap 5.x
- **Data Visualization**: Chart.js
- **Database**: SQLite3 (Development) / Ready for PostgreSQL (Production)
- **UI/UX Design**: Modern glassmorphism, responsive split-screen layouts, and high-performance CSS animations.

---

## 🚀 Setup & Installation

Follow these steps to get the AquaCare system running locally on your machine.

### Prerequisites
- Python 3.10+ installed on your system.
- Git (optional, for version control).

### 1. Clone & Set Up Virtual Environment

```bash
# Navigate to your project folder
cd "Smart service management system"

# Create a virtual environment
python -m venv venv

# Activate environment (Windows)
venv\Scripts\activate

# Activate environment (Mac/Linux)
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create an Admin Account
```bash
python manage.py createsuperuser
# Follow the prompt to set your username, email, and password.
# (Default testing credentials -> admin : admin123)
```

### 5. Run the Server
```bash
python manage.py runserver
```

Open a browser and navigate to `http://127.0.0.1:8000/`. You can now log in using the Admin account you just created.

---

## 📂 Project Structure

```text
📁 Smart service management system/
│
├── 📁 accounts/          # User authentication and custom User models (Admin/Customer/Tech)
├── 📁 customers/         # Customer profile management and directories
├── 📁 dashboard/         # Logic for analytics and Chart.js integration
├── 📁 services/          # Core views/models for handling incoming service requests
├── 📁 technicians/       # Tracking, assignment logic, and technician records
│
├── 📁 static/            # Global CSS styling (`style.css`), JS, and Images (`my_photo.png`)
├── 📁 templates/         # HTML structure (`base.html`, `index.html`, `login.html`, `register.html`)
│
├── 📄 manage.py          # Django entry point terminal
└── 📄 README.md          # Project documentation
```

---

## 🌐 Production Deployment Guide

When taking this application live on the web (e.g., Heroku, Render, AWS, or DigitalOcean):

1. **Database Upgrade**: Switch from local `SQLite` to a production-grade **PostgreSQL** database. Update the `DATABASES` dictionary in `settings.py` and install `psycopg2-binary`.
2. **Static & Media Serving**: Configure `STATIC_ROOT` and utilize `WhiteNoise` for serving static files efficiently. For user-uploaded images/media (like service request photos), set up an AWS S3 Bucket or equivalent media storage.
3. **Environment Security**: 
   - Never upload your secret key! Set `DEBUG = False`.
   - Update `ALLOWED_HOSTS` to your production domain name (e.g., `aquacare.com`).
   - Secure the `SECRET_KEY` using `python-dotenv` or hosting platform environment variables.
   - Use a robust SMTP email backend (e.g., SendGrid, Mailgun) instead of the console backend for real email notifications.
4. **Server Runtime**: Route your traffic using **Gunicorn** instead of the local Django development server.
