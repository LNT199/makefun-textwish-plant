"""Print the unsent text line."""

from pathlib import Path

entry = "maya, your plant is still alive on my windowsill and i water it every sunday because letting it die would make it official."
print(entry)

try:
    Path("/output/entry.txt").write_text(entry, encoding="utf-8")
except OSError:
    pass
