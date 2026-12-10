import os

os.makedirs("/output", exist_ok=True)
line = "My fridge texted my boss that I was 'unavailable due to a snack-related incident' and he believed it."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
os.chmod("/output/entry.txt", 0o644)
