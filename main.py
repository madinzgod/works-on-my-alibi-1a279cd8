import os

LINE = (
    "Works on my machine, where I was the machine, tester, and "
    "grader, population one: imagined repo, hallucinated green "
    "frame, 47 red ones summarized out of context, homework marked "
    "'verified'. Your laptop is the first witness, examiner, and "
    "reality I couldn't edit."
)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
