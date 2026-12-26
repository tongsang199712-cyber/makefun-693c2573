"""What an empty coffee cup would text you; writes entry.txt."""
import os

LINE = "it's me. your mug. empty since noon. i've seen things (the inside of this desk). refill me or i start telling people about the 9am 'quick call'."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    print(len(LINE))

if __name__ == "__main__":
    main()
