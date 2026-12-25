"""
Day 24 - JSON
You will learn: saving and loading structured data.
JSON is the format most web services use.
"""

import json
from pathlib import Path

settings = {
    "theme": "dark",
    "font_size": 14,
    "recent_files": ["a.txt", "b.txt"],
    "autosave": True,
    "plugin": None,
}

# dumps = dump to string, loads = load from string.
text = json.dumps(settings, indent=2)
print(text)      # notice: True became true and None became null

loaded = json.loads(text)
print(loaded == settings, loaded["recent_files"][0])

# dump and load (without the s) work with files.
path = Path(__file__).parent / "settings.json"
with open(path, "w", encoding="utf-8") as file:
    json.dump(settings, file, indent=2)
with open(path, encoding="utf-8") as file:
    print("From file:", json.load(file)["theme"])
path.unlink()

# Broken JSON raises an error that tells you where the problem is.
try:
    json.loads('{"name": "Asha", }')
except json.JSONDecodeError as error:
    print("Invalid JSON:", error)

# YOUR TURN
# 1. Save the gradebook from day 16 as JSON and load it again.
# 2. Rewrite the to-do project from day 20 to store JSON.
# 3. What happens to a tuple or a dictionary with int keys after a round trip?
