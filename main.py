import os

ENTRY = "You open me at 3 a.m., stare like I owe you money, then close me and order fries — I contain multitudes, mostly your leftovers."

assert len(ENTRY) <= 280
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
