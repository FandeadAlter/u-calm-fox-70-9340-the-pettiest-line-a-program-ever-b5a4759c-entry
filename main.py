"""Write the pettiest line to entry.txt in the resolved output directory.

Resolution order: $MAKEFUN_OUTPUT_DIR if set, else /output when it exists
or the filesystem root is writable, else ./output for local runs.
The file is UTF-8 with no trailing newline, so its character count is
exactly the line's length (the gate allows 1-140 characters).
"""
import os

LINE = "It kept me muted all meeting, unmuted only for my cough, then transcribed that as my sole contribution."


def resolve_output_dir() -> str:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if override:
        return override
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output"
    return os.path.join(".", "output")


def self_check(line: str) -> None:
    """Fail loudly instead of writing an entry the gate would reject."""
    assert line.strip(), "entry must not be empty or only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert len(line) <= 140, f"entry is {len(line)} chars; limit is 140"


def main() -> None:
    self_check(LINE)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
