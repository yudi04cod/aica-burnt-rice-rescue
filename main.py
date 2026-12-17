"""Save the burnt rice in exactly three steps."""
import os

STEPS = (
    "1. Off the heat: spoon the pale top rice into a clean bowl, "
    "leaving the scorched crust behind. Never stir.\n"
    "2. Lay white bread on top and cover 5 minutes; it absorbs the "
    "smoky smell without steaming it mushy.\n"
    "3. Fluff, discard the bread, finish with lemon or butter."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(STEPS)


if __name__ == "__main__":
    main()
