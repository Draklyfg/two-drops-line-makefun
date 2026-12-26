import os

# One note for the pot: polite on the surface, pointed underneath.
ENTRY = "Thanks for leaving two drops at 8:04: proof you were here, minus the coffee. Whoever emptied the pot, the next full one is yours, hero."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
