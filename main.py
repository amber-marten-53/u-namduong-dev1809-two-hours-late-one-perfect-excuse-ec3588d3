"""Write a short late-to-work excuse to /output/entry.txt."""

import os

# One text message to the boss: 24 words, 123 bytes.
TEXT = (
    "Boss, sorry I overslept by 2 hours. My Roomba went sentient, took my keys "
    "hostage, and made me play Mario Kart until I won."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
