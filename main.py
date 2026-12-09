import os

LINE = "I bought a standing desk to stop sitting all day, and it worked, and now I'm lying under it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
