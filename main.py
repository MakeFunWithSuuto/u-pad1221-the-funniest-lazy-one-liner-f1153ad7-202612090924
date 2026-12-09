import os

LINE = "I've been on this couch so long the dog started charging me rent, and I'd happily pay it, but my wallet's in the other room."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
