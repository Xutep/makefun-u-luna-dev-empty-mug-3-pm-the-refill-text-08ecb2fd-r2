from pathlib import Path

text = "3 PM. Empty mug here—please refill me before I start drinking the stapler’s coffee ring. I’m not above it."

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(text, encoding="utf-8")
