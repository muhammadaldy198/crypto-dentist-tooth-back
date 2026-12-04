"""Write the headline from crypto's last day to /output/entry.txt."""

import os

# One line only, punch last: the tooth goes back.

HEADLINE = (
    "Crypto's Last Day: Patient Offers Bitcoin, "
    "Dentist Quietly Puts Wisdom Tooth Back"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
