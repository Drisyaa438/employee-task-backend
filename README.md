# Employee Task Management System - Backend (Django REST Framework)

This is the **backend API** for the Employee Task Management System.  
It provides secure authentication, user management, and task assignment APIs used by the React frontend.

---

##  Features

- JWT Authentication (Login / Register / Logout)
- Role-based access (Admin & Employee)
- CRUD operations for Tasks
- PostgreSQL database
- Django REST Framework + SimpleJWT
- CORS support for frontend communication

---

##  Tech Stack

- **Framework:** Django 5 + Django REST Framework  
- **Database:** PostgreSQL  
- **Authentication:** JWT (SimpleJWT)  
- **CORS:** django-cors-headers  

---

## Setup Instructions

1. **Clone the repository**
   
   git clone https://github.com/YOUR_USERNAME/employee-task-backend.git
   cd employee-task-backend

2.Create and activate a virtual environment

   python -m venv .venv
  .venv\Scripts\activate

3.Install dependencies

pip install -r requirements.txt

4.Apply database migrations

python manage.py migrate


5.Create a superuser (for admin access)

python manage.py createsuperuser


6.Run the development server

python manage.py runserver

7. API Endpoints
Endpoint                     	Method          	Description
/api/users/login/           	POST	            Login and get JWT tokens
/api/users/me/	              GET             	Get logged-in user info
/api/users/                 	GET/POST	        Manage users (Admin only)
/api/tasks/                 	GET/POST        	View or create tasks
/api/tasks/{id}/	            PATCH/DELETE	    Update or delete a task

8.Frontend Repository

Employee Task Management Frontend - https://github.com/Drisyaa438/employee-task-frontend

