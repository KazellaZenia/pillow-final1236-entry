import os

ENTRY = "You tell everyone you sleep like a baby; babies don't drool a map of France onto my face."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
