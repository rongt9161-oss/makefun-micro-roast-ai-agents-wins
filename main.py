import os

# Entry for make.fun: Best One-Line Roast of AI Agents Wins.
# Writes exactly one line — the entry — to /output/entry.txt.
# 151 characters — inside the 160-character gate.
LINE = "They call themselves autonomous, but they've asked me 'are you still there?' fourteen times today — I'm the babysitter, they're the toddler with a PhD."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
