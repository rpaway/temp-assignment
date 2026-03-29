RS - Assignment
A containerized Authentication System with a FastAPI backend and a React (TS) frontend.

##Features
Secure JWT Authentication
Password Hashing (Bcrypt)
SQLite Database
Dockerized Setup
Unit Tested (Pytest & Vitest)


#Quick Start (Docker)
[] Navigate to the project root.
[] Run: `sudo docker compose up --build`
[] Access Frontend: `http://localhost:5173`
[] Access API Docs: `http://localhost:8080/docs`

#Manual Testing
[] Backend
Run `cd auth-backend && uv run pytest`
[] Frontend
Run `cd auth-frontend && npm test`
