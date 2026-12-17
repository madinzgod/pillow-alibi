import os

# The Pillow's Alibi: one funny line, spoken by the pillow
# defending itself for making its owner late.
text = (
    "Self-defense, Your Honor: he beats me into shape nightly, calls it "
    "fluffing, drools on the evidence — so I hid his head till my attacker overslept."
)

assert 1 <= len(text) <= 160, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
