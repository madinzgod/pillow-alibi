import os

# The Pillow's Alibi: one funny line, spoken by the pillow
# defending itself for making its owner late.
text = (
    "Witness protection, Your Honor: he beats me into shape, calls it "
    "fluffing, drools on the evidence — so I kept his head on my cool side till he overslept."
)

assert 1 <= len(text) <= 160, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
