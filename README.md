# 🚀 FastAPI Observations Service

A simple FastAPI-based API for managing **observations** (e.g. metrics, telemetry data).  
It uses **PostgreSQL** as the database and **Docker Compose** for development and deployment.

---

## ✨ Features

- ⚡ **FastAPI** backend with async architecture  
- 🗄️ **PostgreSQL** database with JSONB field support  
- 🧱 **Repository pattern** for clean data access  
- 🧩 **Lifespan startup/shutdown** for DB setup and migrations  
- 🧪 **Pytest integration** for API testing  
- 🐳 **Fully dockerized** for easy deployment  
- 📜 **Auto-generated API docs** (Swagger / ReDoc)

---

## ⚙️ Setup & Run

### Configure environment

Create a `.env` file based on your PostgreSQL setup:

```
POSTGRES_USER=your_user
POSTGRES_PASSWORD=your_password
POSTGRES_DB=your_db
POSTGRES_HOST=db
POSTGRES_PORT=5432
```

### Start all services

```bash
docker compose up --build
```

This runs:

* **PostgreSQL** (`db`)
* **FastAPI app** (`api`)
* **Nginx reverse proxy** (`nginx`)

Access the app at:
👉 [http://localhost](http://localhost)

---

## 📚 API Endpoints

| Method   | Endpoint                    | Description            |
| -------- | --------------------------- | ---------------------- |
| `POST`   | `/api/v1/observations/`     | Create new observation |
| `GET`    | `/api/v1/observations/`     | List all observations  |
| `GET`    | `/api/v1/observations/{id}` | Get observation by ID  |
| `PUT`    | `/api/v1/observations/{id}` | Update observation     |
| `DELETE` | `/api/v1/observations/{id}` | Delete observation     |

Docs available at:

* Swagger → `/docs`
* ReDoc → `/redoc`

---

## 🧪 Testing

Run all tests inside Docker:

```bash
make tests
```

Tests include:

* ✅ Create Observation
* ✅ Retrieve All Observations
* ✅ Get Single Observation
* ✅ Update Observation
* ✅ Delete Observation

---

## 🧰 Useful Commands

| Command        | Description        |
| -------------- | ------------------ |
| `make up`      | Start all services |
| `make down`    | Stop containers    |
| `make logs`    | View API logs      |
| `make rebuild` | Rebuild containers |
| `make tests`   | Run all tests      |

