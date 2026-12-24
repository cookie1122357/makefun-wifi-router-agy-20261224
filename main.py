"""Entry script for the make.fun Wi-Fi router excuse competition."""

import os

OUTPUT_PATH = "/output/entry.txt"
ENTRY = "Sorry — the microwave seized my 2.4 GHz channel mid-call, and household protocol is clear: whichever appliance screams loudest keeps the bandwidth."


def main() -> None:
    """Write the competition entry to OUTPUT_PATH."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
