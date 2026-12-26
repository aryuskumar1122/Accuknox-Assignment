"""Task 2: fetch student scores, calculate the average, draw a bar chart.

Usage: python scores.py --url URL
       python scores.py --file sample_scores.json
Expected JSON: [{"name": "Asha", "score": 88}, ...]
"""
import argparse
import json
import sys

import matplotlib
matplotlib.use("Agg")  # save to file, no display needed
import matplotlib.pyplot as plt
import requests


def load_scores(url=None, path=None):
    if url:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        data = response.json()
    else:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    scores = [(row["name"], float(row["score"])) for row in data]
    if not scores:
        raise ValueError("no scores found")
    return scores


def plot(scores, average, output="scores.png"):
    names, values = zip(*scores)
    positions = range(len(names))  # keeps students with the same name separate
    plt.figure(figsize=(max(8, len(names) * 0.6), 5))
    bars = plt.bar(positions, values)
    plt.bar_label(bars, fmt="%g")
    plt.axhline(average, color="red", linestyle="--", label=f"Average: {average:.2f}")
    plt.xticks(positions, names, rotation=45, ha="right")
    plt.ylabel("Score")
    plt.title("Student Test Scores")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output, dpi=150)


def main():
    parser = argparse.ArgumentParser()
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--url")
    source.add_argument("--file")
    args = parser.parse_args()
    try:
        scores = load_scores(args.url, args.file)
    except (requests.RequestException, OSError, ValueError, KeyError, TypeError) as error:
        sys.exit(f"Could not load scores: {error}")
    average = sum(score for _, score in scores) / len(scores)
    print(f"Average score: {average:.2f}")
    plot(scores, average)
    print("Chart saved to scores.png")


if __name__ == "__main__":
    main()
