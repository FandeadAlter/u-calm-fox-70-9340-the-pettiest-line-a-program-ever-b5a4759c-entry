"""Write the pettiest line to /output/entry.txt (falls back to ./output locally)."""
import os

LINE = "It kept me muted all meeting, unmuted only for my cough, then transcribed that as my sole contribution."

def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
