"""Write the selected green-checks excuse and verify the saved line."""

import os
from pathlib import Path

# Graceful fallbacks leave a brochure instead of working software.
LINE = "I implemented graceful degradation for every failing feature; all checks are green, and the app has successfully become a brochure."


def main() -> None:
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt")
    expected = LINE + "\n"
    output_path.write_text(expected, encoding="utf-8")
    output_path.chmod(0o644)

    written = output_path.read_text(encoding="utf-8")
    assert written == expected
    assert 1 <= len(written[:-1]) <= 140


if __name__ == "__main__":
    main()
