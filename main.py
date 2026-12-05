# One spoiled goal, delivered crisply after the damage is done.
import os

LINE = "My Wi-Fi buffers the goal, lets the score notification spoil it, then replays it in perfect HD—sadist."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
