# 📚 Library Management System

A web-based Library Management System built with Django that helps manage books, students, and book issue/return operations. The project also provides REST APIs built with Django REST Framework for frontend or third-party integration.

## 🔗 Live Demo

**Live Website:** https://library-management-system-bm1a.onrender.com

## 📂 GitHub Repository

**Repository:** https://github.com/kumarsonukumar77640/Library-Management-system



## Features

- User Registration
- User Authentication (Login & Logout)
- Dashboard with Library Statistics
- Book Management (CRUD)
- Student Management (CRUD)
- Issue and Return Books
- Search and Pagination
- Responsive Bootstrap UI
- Chart.js Dashboard
- REST APIs using Django REST Framework
- JSON-based API Responses
- Book Availability Validation
- Duplicate Book Issue Prevention

## Dashboard

The dashboard provides an overview of the library.

- Total Books
- Available Books
- Issued Books
- Returned Books
- Total Students
- Today's Issues
- Today's Returns
- Recent Issue Activity
- Charts for Library Statistics

## REST API

The project includes REST APIs developed using **Django REST Framework**.

### Books API

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/books/` | Get all books |
| POST | `/api/books/` | Add a new book |
| GET | `/api/books/<id>/` | Get book details |
| PUT/PATCH | `/api/books/<id>/` | Update a book |
| DELETE | `/api/books/<id>/` | Delete a book |

### Students API

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/students/` | Get all students |
| POST | `/api/students/` | Add a new student |
| GET | `/api/students/<id>/` | Get student details |
| PUT/PATCH | `/api/students/<id>/` | Update a student |
| DELETE | `/api/students/<id>/` | Delete a student |

### Issue Book API

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/issues/` | Get all issued books |
| POST | `/api/issues/` | Issue a book |
| PATCH | `/api/issues/<id>/return/` | Return an issued book |

## Tech Stack

- Python
- Django
- Django REST Framework
- PostgreSQL
- SQLite (Development)
- HTML
- CSS
- Bootstrap 5
- Chart.js
- Render
- Git & GitHub


## Installation

```bash
git clone https://github.com/kumarsonukumar77640/Library-Management-system.git

cd Library-Management-system

python -m venv venv

# Windows
venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate

python manage.py runserver
```

## 📸 Screenshots

### Registration Page

![Registration](screenshots/register.png)

### Login Page

![Login](screenshots/login.png)

### Dashboard

![Dashboard](screenshots/dashboard.png)

### Student List

![Students](screenshots/students.png)

### Book List

![Books](screenshots/books.png)

### Issue Book

![Issue Book](screenshots/issue_book.png)

### Issue Book List

![Issue Book List](screenshots/issue_list.png)