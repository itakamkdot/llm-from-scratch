"""Check that the catalog references only the pinned upstream course."""
import json
import re
from pathlib import Path

course = json.loads(Path("course.json").read_text())
assert [row["id"] for row in course] == list(range(1, 45))
assert [row["id"] for row in course if row["runnable"]] == [2, 39]
for row in course:
    assert "code" not in row
    assert re.fullmatch(r"lessons/lesson_" + f"{row['id']:02}" + r"_\w+\.py", row["source"])
print("44 upstream references; two enabled; no bundled lesson code.")
