import os

# Tightened after ranking: semicolon beat, fridge named once, payoff last.
LINE = (
    "At 12:04 I wasn't hungry; I was just checking if anything "
    "in the fridge had become cake since 12:00."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
