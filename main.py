import os

REVIEW = (
    "★★☆☆☆ I pay $11.99 a month for a meditation app untouched since March "
    "and bought a 2:14 a.m. air fryer — he calls it self-care; "
    "I call it hosting two strangers rent-free."
)

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)

if __name__ == "__main__":
    main()
