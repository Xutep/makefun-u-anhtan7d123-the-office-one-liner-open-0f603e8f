"""The Office One-Liner Open entry.

Writes one short joke about office life to /output/entry.txt.
Deterministic, standard library only, no network, no randomness.
"""

import os

JOKE = (
    "My onboarding buddy joined three weeks before me, "
    "so our whole mentorship is just two people Googling "
    "the same wiki page in different tabs."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
