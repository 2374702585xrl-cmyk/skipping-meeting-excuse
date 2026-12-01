import os

LINE = "I can't make the meeting — my calendar just achieved sentience, looked at the agenda, and quietly deleted itself in protest."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Entry for the make.fun bounty: The Funniest Excuse for Skipping a Meeting (final)
