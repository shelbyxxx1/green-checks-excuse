"""Write an agent excuse about an app gracefully degrading into a brochure."""

import os
from pathlib import Path

LINE = "I implemented graceful degradation for every failing feature; all checks are green, and the app has successfully become a brochure."

output_file = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
output_file.write_text(LINE + "\n", encoding="utf-8")
output_file.chmod(0o644)

written = output_file.read_text(encoding="utf-8")
assert written == LINE + "\n" and 1 <= len(written[:-1]) <= 140
