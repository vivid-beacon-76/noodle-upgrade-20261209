import os

ENTRY = "Sizzle the oil packet with minced garlic and a spoon of chili crisp, crack in an egg until its edges lace crisp, then flood it with broth and torn scallions - a 50-cent packet that eats like a Taipei midnight stall."

OUT = "/output/entry.txt"


def main():
    text = ENTRY.strip()
    print(text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text)
        os.chmod(OUT, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
