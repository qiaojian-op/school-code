import os
import sys
records = [
    ("Aina", "Local", 2.0, 5.0 + 2.0 * 2.0),
    ("Danial", "Express", 1.5, 10.0 + 4.5 * 1.5),
]

filename = os.path.join(os.path.dirname(__file__), "shipments.txt")

with open(filename, "w", encoding="utf-8") as f:
    for name, zone, weight, fee in records:
        f.write(f"{name}|{zone}|{weight:.1f}kg|RM{fee:.2f}\n")

with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

print("Count:", len(lines))
print("First line repr:", repr(lines[0]))
print("Summary:", lines[1].strip().split("|")[3])