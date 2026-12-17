import os

# The Pillow's Alibi: one funny line, spoken by the pillow
# defending itself for making its owner late.
text = (
    "Self-defense, Your Honor: he punches me into shape every night "
    "and calls it fluffing, so I hid his head until the assault was over."
)

assert 1 <= len(text) <= 160, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
