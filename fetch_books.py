import sqlite3
import requests

# Open Library API
API_URL = "https://book-api-6j5k.onrender.com/api/books"

# Name of the database file
DB_NAME = "books.db"


def create_database():
    """Create the books table if it does not already exist."""
    connection = sqlite3.connect(DB_NAME)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            publication_year INTEGER
        )
    """)

    connection.commit()
    return connection


def get_books():
    """Get book information from the configured books API."""
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    data = response.json()
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        return data.get("docs", data.get("books", []))
    return []


def save_books(connection, books):
    """Save the books in the SQLite database."""
    for book in books:
        title = book.get("title", "Unknown title")

        authors = book.get("author_name")
        if isinstance(authors, list):
            author = ", ".join(authors) if authors else "Unknown author"
        else:
            author = book.get("author") or "Unknown author"

        year = book.get("first_publish_year", book.get("year"))
        if year is None:
            year = book.get("publication_year")

        connection.execute("""
            INSERT INTO books (title, author, publication_year)
            VALUES (?, ?, ?)
        """, (title, author, year))

    connection.commit()


def show_books(connection):
    """Display the books stored in the database."""
    cursor = connection.execute("""
        SELECT title, author, publication_year
        FROM books
        ORDER BY title
    """)

    print("\nBooks stored in the database:")
    print("-" * 60)

    for title, author, year in cursor.fetchall():
        year_text = year if year is not None else "Not available"
        print("Title:", title)
        print("Author:", author)
        print("Publication year:", year_text)
        print("-" * 60)


def main():
    connection = None

    try:
        connection = create_database()

        print("Getting book information from the API...")
        books = get_books()

        if not books:
            print("No books were found.")
            return

        save_books(connection, books)

        print("Number of books received:", len(books))
        show_books(connection)

    except requests.RequestException as error:
        print("There was a problem connecting to the API:", error)

    except sqlite3.Error as error:
        print("Database error:", error)

    finally:
        if connection is not None:
            connection.close()


if __name__ == "__main__":
    main()
