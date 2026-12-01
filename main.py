import os

LINE = "The stars say today's standup will reveal the ticket you marked done was only done in your head \u2014 and the demo is in ten minutes."

def main():
    # Enforce the competition gate before writing: 1-159 chars, not blank.
    if not 1 <= len(LINE) <= 159 or not LINE.strip():
        raise ValueError(f"entry must be 1-159 non-blank chars, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
