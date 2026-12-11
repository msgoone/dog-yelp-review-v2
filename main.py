import os

LINE = (
    "★★★★☆ Twice daily he hides my pill in cheese as if I can't count. "
    "I can count. The cheese-to-betrayal ratio remains "
    "acceptable, so management may continue."
)

assert 1 <= len(LINE) <= 199
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
