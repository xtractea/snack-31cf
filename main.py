"""A 2 a.m. three-ingredient snack."""

INGREDIENTS = ["warm tortilla", "peanut butter", "banana slices"]


def recipe() -> str:
    items = ", ".join(INGREDIENTS)
    return f"2 a.m. snack: roll {items} into a wrap — sweet, salty, back to bed in ten."


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(recipe() + "\n")
