import os

LINE = (
    "I deploy Fridays from Sydney, so when it breaks in California "
    "it's still Thursday and legally their problem."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
