# Project Management API

This is a simple Django REST Framework project that provides APIs for user registration, authentication, projects, and tasks management.

## Features

- User registration and JWT authentication
- Admin and normal user roles
- Create, update, delete (soft delete for tasks & projects) with custom permissions
- Only the task creator can update their own tasks
- Only admins can delete their own tasks
- Add users to projects
- PostgreSQL as database

## Requirements

- Python 3.12+
- PostgreSQL 14+
- pip (Python package manager)

## Installation & Setup

Create a postgres database with name `assessment_project`

### 1. Clone the Repository

```bash
git clone https://github.com/FarhanSE/assessment-project.git
```

### 2. Create Virtual Environment

```bash
python3.12 -m venv venv && source venv/bin/activate
```

### 3. Create .env file and add following credentials

```env
DATABASE_URL=postgres://postgres:admin@localhost:5432/assessment_project
SECRET_KEY="django-insecure-5fgh*&8@8d%1tmd@vvfvu$9ota(!dp3+34s%-u2r!cy@4jvbvj"
```

### 4. Install Dependencies

```bash
make install_dependencies
```

### 5. Make Migrations

```bash
make makemigrations
```

### 6. Migrate to DB

```bash
make migrate
```

### 7. Run the Project

```bash
make run
```

### 8. Get Postman Collection

Postman collection JSON file is attached in this repository.