import os

LINE = "Skipped the gym today \u2014 my smartwatch applauded me for 10,000 steps, and 9,000 of them were pacing while the kettle boiled."

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE and "\r" not in LINE

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
