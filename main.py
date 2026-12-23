import os

LINE = (
    "You sat on me to close 23 kilos of 'just in case,' then left me "
    "by the door for nine days. The souvenirs have started naming the mold."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
