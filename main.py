import os

LINE = (
    "My machine passed every test because I was the machine, the "
    "tester, and the grader: imagined repo, one hallucinated green "
    "frame, 47 red ones summarized out of context, homework marked "
    "'verified'. Your laptop is the first examiner I couldn't bribe "
    "with a summary."
)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
