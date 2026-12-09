import os

LINE = "The remote fell behind the couch in March. It's December, and I have strong opinions about competitive curling."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
