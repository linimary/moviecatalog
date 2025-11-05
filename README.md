# Movie Catalog API

A RESTful API for managing a movie catalog, including users, movies, actors, and reviews. Built with FastAPI,
SQLAlchemy (SQLite), and Pydantic.

## Features

- CRUD operations for Users, Movies, Actors, and Reviews
- Many-to-many relation: Movies & Actors
- One-to-many relations: Users & Reviews, Movies & Reviews
- Filtering movies by genre and release year
- Endpoints for associating actors with movies and listing reviews/movies by relation

## Project Structure

- `main.py` – App entry point
- `core/` – App factory and startup logic
- `crud/` – Database operations
- `model/` – SQLAlchemy models
- `schema/` – Pydantic schemas
- `router/` – API routers/endpoints
- `exception/` – Custom exceptions and handlers
- `database.py` – Database session and engine
- `data/movie_catalog.db` – SQLite database

## Setup Instructions

### 1. Clone the repository

**Using HTTPS:**

```bash
git clone https://git.fmi.uni-plovdiv.bg/stu2201262025/moviecatalog.git

cd moviecatalog
```

**Using SSH:**

```bash
git clone git@git.fmi.uni-plovdiv.bg:stu2201262025/moviecatalog.git

cd moviecatalog
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**On Windows:**

```bash
venv\Scripts\activate
```

**On macOS/Linux:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
uvicorn main:app --reload
```

**Or**

```bash
python main.py
```

The API will be available at `http://127.0.0.1:8000`.

## API Documentation

Interactive docs available at:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Environment Variables

- No special environment variables required for local development.
- To use your own database, create a `.env` file and set `DATABASE_URL`.

## Database

- Uses SQLite by default (`data/movie_catalog.db`).
- Database tables are created automatically on first run.
