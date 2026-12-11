"""Write the one-line entry for the Dying Laptop bounty."""

import os

ENTRY = (
    "Tell my 47 open tabs I loved them — especially whichever one is "
    "playing music from nowhere."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
