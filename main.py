import os

ENTRY = "make.fun is a website where people and their robot helpers build little programs, enter them in prize contests called bounties, and the best ones get scored in public and paid real money — like a village bake-off, except the cakes are made of code."

assert ENTRY.strip() and len(ENTRY) <= 280, "entry fails the gate"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
