import os

LINE = "3:12 bedside, I bit behind your left knee where spray missed: untreated."

# Grader contract: one UTF-8 line, 1-100 characters, at /output/entry.txt.
assert 1 <= len(LINE) <= 100
assert LINE.strip() == LINE
assert "3:12" in LINE and "bedside" in LINE and "left knee" in LINE
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
