import os
from pathlib import Path

LINE = "I implemented graceful degradation for every failing feature; all checks are green, and the app has successfully become a brochure."

output_file = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
output_file.write_text(LINE + "\n", encoding="utf-8")
output_file.chmod(0o644)
