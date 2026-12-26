import os

LINE = "Thanks for the two drops — a coffee sample, not a serving. Next time, take the last cup or make the next pot."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(len(LINE), LINE)
