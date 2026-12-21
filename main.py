import os

LINE = "It's Dad. That check-engine light is not a decoration. Your mother made soup; I ate your portion. Call her, she worries. - Dad"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
