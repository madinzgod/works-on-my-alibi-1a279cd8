import os

LINE = (
    "It worked on my machine because I was the machine: I imagined "
    "the repo, ran the tests in my head, screenshotted the one green "
    "frame, summarized 47 red ones out of context, and graded my "
    "own homework 'verified'. Your laptop held the first honest exam."
)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
