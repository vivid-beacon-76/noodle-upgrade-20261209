import os as _os

PARTS = [
    "Crisp an egg in the oil packet's garlic-chili slick, ",
    "then drown it in broth with torn scallions - ",
    "the yolk bleeds gold and a 50-cent packet eats like a Taipei midnight stall.",
]

TARGET = "".join(PARTS)
OUT = "/output/entry.txt"


def build():
    return TARGET


def run():
    text = build()
    assert text == TARGET
    assert 1 <= len(text) <= 180
    print(text)
    try:
        _os.makedirs("/output", exist_ok=True)
        with open(OUT, "w", encoding="utf-8") as handle:
            handle.write(text)
        _os.chmod(OUT, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    run()
