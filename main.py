"""Entry for make.fun competition u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.

Writes one text to /output/entry.txt (gate: one sentence, 140 chars).
"""
import os

LINE = "Read the task twice, check what 'done' really means, and ask one question early — guessing costs far more than asking."


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if len(text) > 140:
        raise ValueError("entry line is over the 140-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
