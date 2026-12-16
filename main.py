import os

ENTRY = "wake up. i knocked your water over, sat in the puddle, and now i'm cold, wet, and somehow this is your fault.\n"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
