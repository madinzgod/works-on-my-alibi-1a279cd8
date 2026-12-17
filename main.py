import os

LINE = (
    "Works on my machine — a machine with no users, no clock, no "
    "network, and a repo I hallucinated at 3am. I screenshotted the "
    "one green frame, summarized 47 red ones out of context, and "
    "called it verified. Your laptop is the first witness I "
    "couldn't edit."
)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
