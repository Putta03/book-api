# book-api

A Python project featuring a Flask REST API for book records and a client script that fetches book data and stores it in a local SQLite database.

## Project Structure

- **`app.py`** — Flask web application serving book records on port `5000`.
- **`fetch_books.py`** — Client script that fetches book data from the configured API endpoint, saves entries into a local `books.db` SQLite database, and prints the stored records.
- **`requirements.txt`** — Python dependencies for the project (including Flask and Gunicorn).
- **`README.md`** — Project documentation.

## API Endpoints (`app.py`)

- `GET /` — Returns a welcome message (`Welcome to  Books API`).
- `GET /api/books` — Returns a JSON list of books (`id`, `title`, `author`, and `year`).

## How to Run

### 1. Run the Flask API Server

```bash
python app.py
```

By default, the server listens on `0.0.0.0:5000`.

### 2. Fetch and Store Books in SQLite

```bash
python fetch_books.py
```

This script creates `books.db` (with a `books` table containing `id`, `title`, `author`, and `publication_year`), retrieves records from `https://book-api-6j5k.onrender.com/api/books`, inserts them into the database, and displays the stored books sorted by title.
