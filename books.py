"""Task 1: fetch books from a REST API, store them in SQLite, display them.
"""
import argparse
import sqlite3
import sys
from contextlib import closing

import requests

DEFAULT_URL = "https://openlibrary.org/search.json?q=python&limit=20"


def fetch_books(url):
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    data = response.json()
    items = data.get("docs", []) if isinstance(data, dict) else data
    books = []
    for item in items:
        title = item.get("title")
        if not title:
            continue
        author = item.get("author") or ", ".join(item.get("author_name", [])) or "Unknown"
        year = item.get("year") or item.get("publication_year") or item.get("first_publish_year")
        books.append((title, author, year))
    return books


def store_books(conn, books):
    with conn:  # one transaction: commit on success, roll back on error
        conn.execute("""CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY, title TEXT NOT NULL, author TEXT NOT NULL,
            year INTEGER, UNIQUE (title, author))""")
        conn.executemany("""INSERT INTO books (title, author, year) VALUES (?, ?, ?)
            ON CONFLICT (title, author) DO UPDATE SET year = excluded.year""", books)


def show_books(conn):
    for title, author, year in conn.execute(
            "SELECT title, author, year FROM books ORDER BY title"):
        print(f"{title} | {author} | {year or 'n/a'}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default=DEFAULT_URL)
    args = parser.parse_args()
    try:
        books = fetch_books(args.url)
    except (requests.RequestException, ValueError) as error:
        sys.exit(f"Could not fetch books: {error}")
    with closing(sqlite3.connect("books.db")) as conn:
        store_books(conn, books)
        show_books(conn)


if __name__ == "__main__":
    main()
