import os

TEXT = """My magnetron called in sick at 6 a.m., but the union says I still have to show up and spin, so here we are."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
