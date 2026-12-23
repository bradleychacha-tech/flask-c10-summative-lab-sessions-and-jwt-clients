# Productivity Notes App - Flask Backend

## Project Description

This is a Flask REST API for a notes app. A user can sign up, log in and manage their own notes.

It uses session-based authentication. Passwords are hashed with Flask-Bcrypt, and users can only see and change their own notes.

## Installation Instructions

You need Python 3.11, Pipenv and Git.

1. Clone the repository and enter the folder:

```bash
git clone https://github.com/bradleychacha-tech/flask-c10-summative-lab-sessions-and-jwt-clients.git
cd flask-c10-summative-lab-sessions-and-jwt-clients
```

2. Install the dependencies:

```bash
pipenv install
```

3. Activate the virtual environment:

```bash
pipenv shell
```

4. Create the database tables:

```bash
flask --app app db upgrade
```

5. Seed the database with example data:

```bash
python seed.py
```

## Run Instructions

Start the server from the project folder:

```bash
flask --app app run
```

The API runs at `http://127.0.0.1:5000`

## Test Account

This account is created by `seed.py`.

- Username: `bradley`
- Password: `password123`

## API Endpoints

### Authentication

| Method | Endpoint | Description |
| --- | --- | --- |
| POST | `/signup` | Creates a new user account |
| POST | `/login` | Logs a user in |
| DELETE | `/logout` | Logs the current user out |
| GET | `/check_session` | Returns the logged-in user |

Body for `/signup` and `/login`:

```json
{
    "username": "kevin",
    "password": "kevin123"
}
```

### Notes

You must be logged in to use these endpoints.

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/notes` | Returns your notes, one page at a time |
| POST | `/notes` | Creates a new note |
| GET | `/notes/<id>` | Returns one of your notes |
| PATCH | `/notes/<id>` | Updates one of your notes |
| DELETE | `/notes/<id>` | Deletes one of your notes |

Body for creating a note:

```json
{
    "title": "My Studies",
    "content": "I am learning Python and Flask."
}
```

### Common Status Codes

| Code | Meaning |
| --- | --- |
| 200 | The request worked |
| 201 | A user or note was created |
| 401 | You are not logged in |
| 404 | The note was not found, or it belongs to another user |
