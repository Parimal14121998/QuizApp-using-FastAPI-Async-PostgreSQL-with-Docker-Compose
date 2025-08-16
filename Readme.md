# 🚀 FastAPI + PostgreSQL with Docker Compose (Async Edition) 🐳

A fully containerized FastAPI project with PostgreSQL as the database — built to demonstrate **async SQLAlchemy** integration, clean dependency injection, and smooth Docker Compose orchestration.

---

## 🔧 Tech Stack

- [FastAPI](https://fastapi.tiangolo.com/) — modern, fast Python web framework
- [SQLAlchemy ORM (async)](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html) — async database ORM
- [PostgreSQL](https://www.postgresql.org/) — relational database
- [Docker & Docker Compose](https://docs.docker.com/compose/) — container orchestration
- [asyncpg](https://github.com/MagicStack/asyncpg) — high-performance PostgreSQL driver

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone <repo_url>
cd <repo_name>
```

### 2. Start services
```bash
docker compose up --build
```

This will spin up:

- `my-fastapi-app` → FastAPI backend (on port **8000**)  
- `fastapi-postgres` → PostgreSQL database (on port **5432**)

### 3. Access the API Docs
Once the containers are running, open your browser and visit:

- Swagger UI → [http://localhost:8000/docs](http://localhost:8000/docs)  
- ReDoc → [http://localhost:8000/redoc](http://localhost:8000/redoc)

From there, you can interact with the APIs directly in your browser.

---

## 📌 Example Endpoints

### ➕ Create a Question
**POST** `/createquestion`  
Creates a new question with multiple choices.

**Example payload:**
```json
{
  "question_text": "What is your favorite programming language?",
  "choices": [
    { "choice_text": "Python", "is_correct": true },
    { "choice_text": "JavaScript", "is_correct": false },
    { "choice_text": "Go", "is_correct": false }
  ]
}
```

### 📖 Get Question by ID
**GET** `/getquestiondetailsbyid/{questionid}`  
Retrieve a question along with its choices.

---

## 💡 Why this project?

- Learn **Docker + Docker Compose** with FastAPI
- Hands-on with **async SQLAlchemy ORM**
- No manual setup → clone & run with a single command
- Perfect base for production-ready APIs

---

## 🗂 Project Structure

```
.
├── docker-compose.yml      # Services: FastAPI + PostgreSQL
├── Dockerfile              # FastAPI app container
├── database.py             # Async DB session & engine
├── main.py                 # FastAPI app + endpoints
├── models.py               # SQLAlchemy models
├── schemas.py              # Pydantic schemas
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

## 📬 Takeaway

Containerizing your backend and database not only makes **local development painless**, but also prepares you for **smooth deployment** in production environments.  

🔥 Build. Learn. Deploy. All with one command.

### Useful docker commands
- docker ps
- docker logs -f my-fastapi-app
- docker logs -f fastapi-postgres
- docker exec -it fastapi-postgres psql -U postgres -d fastapidb
- docker compose up --build 
- docker compose down -v
