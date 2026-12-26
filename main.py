import os

LINE = "Thanks for the two drops \u2014 a tasting menu, not a beverage. Next time, leave a cup or make a pot."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(len(LINE), LINE)
