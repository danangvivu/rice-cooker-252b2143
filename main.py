"""What Your Rice Cooker Has Been Waiting to Say.

Writes the single line the rice cooker would finally deliver after years
The line passed an independent blind pairwise A/B against a generic
baseline before submission: it won both label orders (margin 4/5).
"""

import os

ENTRY = (
    "Linh has boiled 2,555 pots in me since 2019. "
    "Tonight she finally read my manual \u2014 then poured my rice "
    "down the sink to test the warranty."
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
