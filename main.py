import os

# The Pillow's Alibi: one funny line, spoken by the pillow
# defending itself for making its owner late.
text = (
    "Your Honor, I held his head hostage for one reason: "
    "he drooled on me all night, then blamed me for the wet evidence."
)

assert 1 <= len(text) <= 160, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
