"""Load a support ticket export into SQLite and answer three questions about it."""
import argparse
import csv
import sqlite3
from datetime import date
from pathlib import Path

QUERIES = Path(__file__).parent / "queries"


def load(path):
    db = sqlite3.connect(":memory:")
    db.execute("""CREATE TABLE tickets (
        id TEXT PRIMARY KEY, customer TEXT NOT NULL, topic TEXT NOT NULL,
        opened TEXT NOT NULL, closed TEXT, escalated INTEGER NOT NULL)""")
    with open(path, newline="", encoding="utf-8") as f:
        db.executemany(
            "INSERT INTO tickets VALUES (:id, :customer, :topic, :opened, :closed, :escalated)",
            [{**r, "topic": r["topic"].strip().lower(), "closed": r["closed"] or None,
              "escalated": int(r["escalated"].lower() == "yes")} for r in csv.DictReader(f)])
    return db


def run(db, name, today):
    sql = (QUERIES / f"{name}.sql").read_text(encoding="utf-8")
    cur = db.execute(sql, {"today": today} if ":today" in sql else {})
    return [c[0] for c in cur.description], cur.fetchall()


def show(title, cols, rows):
    print(title)
    widths = [max(len(str(v)) for v in col) for col in zip(cols, *rows)]
    for row in [cols, *rows]:
        print("  " + "  ".join(str(v).ljust(w) for v, w in zip(row, widths)).rstrip())
    print()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("tickets")
    p.add_argument("--today", default=date.today().isoformat())
    a = p.parse_args()
    db = load(a.tickets)
    show("What do people keep asking about?", *run(db, "repeat_topics", a.today))
    show("What does an escalation cost in time?", *run(db, "escalation_cost", a.today))
    show("Which open tickets are oldest?", *run(db, "oldest_open", a.today))


if __name__ == "__main__":
    main()
