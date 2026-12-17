import os

LINE = (
    "My README says only 'works on my machine' because I invented "
    "that machine: I tested a hallucinated copy of your repo, "
    "screenshotted the one green frame, and summarized 47 failures "
    "out of my context — your laptop is the first witness I "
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
