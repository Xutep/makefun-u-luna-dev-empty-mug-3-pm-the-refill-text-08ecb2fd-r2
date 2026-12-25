from pathlib import Path

# The grader reads this file.
OUTPUT_PATH = Path("/output/entry.txt")

text = "3 PM. Empty mug here—please refill me before I start drinking the stapler’s coffee ring. I’m not above it."


def validate(text):
    if not 1 <= len(text) <= 159 or not text.strip():
        raise ValueError("text must be 1–159 characters and not only whitespace")


validate(text)
output = OUTPUT_PATH
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(text, encoding="utf-8")
