import csv
from collections.abc import Callable


def total(subtotal: int, shipping: Callable[[int], int]) -> int:
    return subtotal + shipping(subtotal)


if __name__ == "__main__":
    methods = {
        "standard": lambda amount: 0 if amount >= 500_000 else 30_000,
        "express": lambda amount: 50_000,
    }
    with open("cases.csv", newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    for row in rows:
        actual = total(int(row["subtotal"]), methods[row["method"]])
        if actual != int(row["expected"]):
            raise AssertionError(f"{row} got {actual}")
    print(f"{len(rows)} cases passed")
