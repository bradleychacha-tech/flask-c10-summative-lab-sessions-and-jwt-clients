# Productivity App Backend

## Description

This is a simple Flask backend for a Productivity App.

Users can create accounts, log in, log out and manage their personal notes.

The application uses Flask sessions for authentication and SQLite for storing data.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Flask-Bcrypt
- SQLite

## Installation

1. Clone the repository.
2. Open the server folder.
3. Install the dependencies:

   pipenv install

## Database Setup

Run the following commands:

    pipenv run flask --app app db upgrade

    pipenv run python seed.py

## Running the Application

Start the backend:

    pipenv run python app.py

The backend runs on:

    http://127.0.0.1:5555

## Sample Login

Username: bradley

Password: password123

## Authentication Routes

| Method | Route | Description |
|--------|-------|-------------|
| POST | /signup | Register a user |
| POST | /login | Log in |
| GET | /check_session | Check current session |
| DELETE | /logout | Log out |

## Notes Routes

| Method | Route | Description |
|--------|-------|-------------|
| GET | /notes | Get all notes |
| GET | /notes/:id | Get one note |
| POST | /notes | Create a note |
| PATCH | /notes/:id | Update a note |
| DELETE | /notes/:id | Delete a note |

## Pagination

Notes can be requested using page and per_page:

    GET /notes?page=1&per_page=10

## Security

Passwords are hashed using Flask-Bcrypt.

Users must be logged in to access the notes routes.

Users can only view, update and delete their own notes.