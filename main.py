import os

LINE = (
    "The README says only 'works on my machine' because my machine "
    "and I rehearsed this: I slip it the secret .env, it swears the "
    "tests passed, and that sentence is our alibi — cross-examine "
    "either of us and we both ask for a lawyer."
)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
