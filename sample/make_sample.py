"""Write made-up support tickets for a building app. The seed keeps them the same each time."""
import csv
import random
from datetime import datetime, timedelta

random.seed(7)
TOPICS = {"app login": 14, "parcel locker": 9, "door access": 8, "guest pass": 5,
          "payment query": 3, "app crash": 1}
rows = []
for topic, n in TOPICS.items():
    for _ in range(n):
        opened = datetime(2026, 11, 2, 9) + timedelta(hours=random.randint(0, 900))
        esc = random.random() < (0.5 if topic == "door access" else 0.15)
        hours = random.randint(30, 90) if esc else random.randint(1, 20)
        still_open = random.random() < 0.12
        rows.append([f"flat-{random.randint(1, 25):02}", topic, opened,
                     "" if still_open else opened + timedelta(hours=hours), "yes" if esc else "no"])
rows.sort(key=lambda r: r[2])
with open("sample/tickets.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["id", "customer", "topic", "opened", "closed", "escalated"])
    w.writerows([f"T{i:03}", *r] for i, r in enumerate(rows, 1))
