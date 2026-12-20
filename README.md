# FastAPI Learning — Personal Expense Tracker

A personal backend learning project built with **FastAPI**, **SQLAlchemy**, and **SQLite** to practice real-world API architecture, authentication, and database operations.

This repository tracks my progress as I learn FastAPI fundamentals using a modular, copy-tweak-break approach.

## Tech Stack

- **Framework:** FastAPI
- **Database & ORM:** SQLite + SQLAlchemy
- **Authentication:** JWT (`python-jose`) with `OAuth2PasswordBearer`
- **Password Hashing:** `bcrypt`
- **API Testing:** Swagger UI (`/docs`)

## What's Implemented So Far 

- **Modular Project Structure:** Separated routes into `routers/auth.py` and `routers/expenses.py`, connected through `main.py`.
- **User Authentication:**
  - `POST /auth/` — Register a new user with salted `bcrypt` password hashing
  - `POST /auth/token` — Login and receive a signed JWT access token
- **Protected Expense CRUD:**
  - Create, read, update, and delete expenses
  - All expense routes are protected by JWT authentication (`get_current_user` dependency)
  - Data isolation enforced using `owner_id` so users can only access and modify their own expenses

## Project Structure

```text
├── main.py              # FastAPI entry point & router registration
├── database.py          # SQLAlchemy database setup & session management
├── models.py            # SQLAlchemy models (Users, Expenses)
├── routers/
│   ├── auth.py          # Signup, login, bcrypt hashing, JWT logic
│   └── expenses.py      # Protected CRUD routes for expenses
└── .gitignore
