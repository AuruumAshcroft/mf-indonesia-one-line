"""One-line entry for make.fun: Indonesia in One Line."""

import os

LINE = "Stand on Bromo's rim at dawn as the crater smokes below you, then follow the smell of nasi goreng crackling in a street wok \u2014 book the flight, Indonesia is already waiting."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
