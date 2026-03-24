# 📝 Notes API (FastAPI)

A backend service for managing notes, built with **FastAPI** using a clean layered architecture.

---

## 🚀 Features

- CRUD operations for notes
- RESTful API design
- SQLite database with SQLAlchemy ORM
- Structured project architecture (Router + Service layers)

---

## 🛠️ Tech Stack

- **Python**
- **FastAPI**
- **SQLAlchemy**
- **SQLite**

---

## 📁 Project Structure

    notes-api/
    ├── main.py
    ├── database.py
    ├── models.py
    ├── schemas.py
    ├── routers/
    │   └── notes.py
    ├── services/
    │   └── notes_service.py

---

## ▶️ Run Locally

1. Clone the repository:
    git clone <your-repo-link>
    cd notes-api

2. Install dependencies:
    pip install fastapi uvicorn sqlalchemy

3. Run the server:
    uvicorn main:app --reload

4. Open in browser:
- API Docs: http://127.0.0.1:8000/docs

---

## 📡 API Endpoints

| Method | Endpoint        | Description        |
|--------|----------------|--------------------|
| POST   | `/notes`       | Create a note      |
| GET    | `/notes`       | Get all notes      |
| GET    | `/notes/{id}`  | Get note by ID     |
| PUT    | `/notes/{id}`  | Update a note      |
| DELETE | `/notes/{id}`  | Delete a note      |

---

## 🧱 Architecture

This project follows a **layered architecture**:

- **Router Layer** → Handles HTTP requests and routes  
- **Service Layer** → Contains business logic  
- **Data Layer** → Manages database models and queries  

---

## 📌 Status

✅ Core backend functionality implemented  

🚧 Future Improvements:
- Authentication (JWT / OAuth)
- Caching (Redis)
- Deployment (Docker + Cloud)
- Pagination & filtering

---

## 💡 Notes

- Designed for scalability and maintainability
- Easy to extend with additional features
- Clean separation of concerns

---

