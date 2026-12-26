"""Task 3: import users from a CSV (columns: name,email) into SQLite.

Usage: python import_users.py sample_users.csv
"""
import argparse
import csv
import sqlite3
import sys
from contextlib import closing


def import_users(conn, path):
    added = skipped = 0
    # utf-8-sig handles the BOM that Excel adds
    with open(path, newline="", encoding="utf-8-sig") as handle, conn:
        reader = csv.DictReader(handle)
        if not {"name", "email"} <= set(reader.fieldnames or []):
            raise ValueError("CSV needs 'name' and 'email' headers")
        conn.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY, name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE)""")
        for row in reader:
            name = (row["name"] or "").strip()
            email = (row["email"] or "").strip().lower()
            if not name or "@" not in email:
                print(f"Line {reader.line_num}: invalid row, skipped")
                skipped += 1
                continue
            cursor = conn.execute(
                "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", (name, email))
            if cursor.rowcount:
                added += 1
            else:
                print(f"Line {reader.line_num}: duplicate email, skipped")
                skipped += 1
    return added, skipped


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_file")
    args = parser.parse_args()
    with closing(sqlite3.connect("users.db")) as conn:
        try:
            added, skipped = import_users(conn, args.csv_file)
        except (OSError, ValueError, csv.Error, sqlite3.Error) as error:
            sys.exit(f"Import failed: {error}")
    print(f"Added: {added}, skipped: {skipped}")


if __name__ == "__main__":
    main()
