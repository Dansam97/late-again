import os

ENTRY = (
    "My smart lock installed a firmware update at 8:58 and wouldn't let "
    "me out of my own apartment until I had accepted the new terms and "
    "conditions."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
