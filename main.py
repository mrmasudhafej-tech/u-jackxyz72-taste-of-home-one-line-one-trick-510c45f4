"""Write one home recipe line to /output/entry.txt."""

import os

LINE = (
    "Grandma's cinnamon rolls: 1/2 cup warm cream over risen spirals "
    "before baking makes pillowy centres, caramel bottoms, brown-butter "
    "icing in every crack \u2014 and a custody battle for the middle roll."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
