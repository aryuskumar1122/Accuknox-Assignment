# Python Data Assignments

Three scripts covering API retrieval, data visualisation and CSV import with SQLite.

## Setup

Requires Python 3 and [uv](https://docs.astral.sh/uv/). Run these in the project folder:

```bash
uv venv
uv pip install -r requirements.txt
```

## 1. API data retrieval and storage (`books.py`)

Fetches books from a REST API, stores them in `books.db` and displays title, author and publication year.

```bash
uv run python books.py
uv run python books.py --url <your-api-url>
```

- The default source is the Open Library search API (up to 20 results), which needs an internet connection.
- A custom API can return a list such as `[{"title": "Emma", "author": "Jane Austen", "year": 1815}]`.
- Books with the same title and author are stored once.

## 2. Data processing and visualisation (`scores.py`)

Loads student scores, prints the average and saves a bar chart to `scores.png`.

```bash
uv run python scores.py --file sample_scores.json
uv run python scores.py --url <your-api-url>
```

Expected input: `[{"name": "Asha", "score": 88}]`

The sample file gives an average of **80.60**. The assignment asks for data from an API, so use `--url` to demonstrate that. `--file` is for offline testing.

## 3. CSV import to a database (`import_users.py`)

Reads users from a CSV file and inserts them into `users.db`.

```bash
uv run python import_users.py sample_users.csv
```

The CSV needs `name` and `email` headers. Rows with a missing name, an email without `@`, or a duplicate email are skipped and reported.

## Files

| File | Purpose |
|---|---|
| `books.py` | Assignment 1 |
| `scores.py` | Assignment 2 |
| `import_users.py` | Assignment 3 |
| `sample_scores.json` | Test data for `scores.py` |
| `sample_users.csv` | Test data for `import_users.py` |
| `requirements.txt` | Dependencies |
