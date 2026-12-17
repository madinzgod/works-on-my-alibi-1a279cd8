import os

LINE = (
    "Works on my machine — population: me. No users clicking wrong, "
    "no clock racing, no network dropping, no data older than my "
    "imagination. I screenshotted the green frame, summarized 47 "
    "red ones away, and shipped the summary. Your laptop brought "
    "witnesses."
)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
