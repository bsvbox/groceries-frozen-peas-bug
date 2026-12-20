LINE = "BUG: My groceries keep arriving by the frozen peas because I set my home pin inside the supermarket."
assert 1 <= len(LINE) <= 200
from pathlib import Path
output = Path("/output/entry.txt")
try:
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
except OSError:
    pass
print(LINE)
