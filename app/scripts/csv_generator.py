import csv
import random
import os

os.makedirs("app/data", exist_ok=True)

with open("app/data/data.csv", "w", newline='', encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["project", "task", "duration", "user"])

    for i in range(1000):
        writer.writerow([
            f"Project {random.randint(1, 20)}",
            f"Task {i}",
            random.randint(1, 30),
            f"User {random.randint(1, 10)}"
        ])