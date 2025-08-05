# Task Manager API

A Django REST Framework-based API for managing tasks and tracking time.

## Features
- Create, update, delete, and retrieve tasks
- Filter tasks by status (`Pending`, `Done`)
- Track estimated and actual hours
- Tested with Postman
- Uses MySQL (or SQLite by default)

## Tech Stack
- Python
- Django
- Django REST Framework
- MySQL / SQLite
- Postman

## How to Run
```bash
git clone https://github.com/mohinipatil23/task-manager-api.git
cd task-manager-api
python -m venv venv
venv\Scripts\activate  # for Windows
pip install -r requirements.txt
python manage.py runserver
