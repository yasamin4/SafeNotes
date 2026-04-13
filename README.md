# SafeNotes

SafeNotes is a secure note-taking web application built with Python, Flask, and SQLite. It allows users to create an account, log in securely, and manage their personal notes through a clean web interface.

## Features

- User registration and login
- Password hashing for secure authentication
- Session-based access control
- Create new notes
- Edit existing notes
- Delete notes
- View notes in a personal dashboard
- SQLite database integration

## Tech Stack

- Python
- Flask
- SQLite
- HTML
- CSS
- Jinja2

## Project Structure

```text
SafeNotes/
│
├── backend/
│   ├── app.py
│   ├── auth/
│   │   └── routes.py
│   ├── notes/
│   │   └── routes.py
│   ├── database/
│   │   ├── db.py
│   │   └── database.db
│   └── templates/
│       ├── index.html
│       ├── register.html
│       ├── dashboard.html
│       └── edit_note.html
│
├── run.py
├── requirements.txt
└── README.md


## Acknowledgment

This project was adapted from an open-source Flask notes application and then modified with structural, UI, and functionality improvements for learning and portfolio purposes.
