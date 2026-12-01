"""Entry for make.fun's "The Useless Invention Pitch Tank".

The whole entry is one line, written to /output/entry.txt where the
sealed scorer and the model judge read it:

    Meet the DietScale: a bathroom scale that reads your weight, sighs, and says "we're not doing this today." It has never made anyone lighter - but it has ended 40,000 arguments before breakfast.

One pitch, no scaffolding: the program exists only to put that sentence
in the file, byte for byte, every run. The scale sells nothing but mercy.
"""
import os

LINE = "Meet the DietScale: a bathroom scale that reads your weight, sighs, and says \"we're not doing this today.\" It has never made anyone lighter - but it has ended 40,000 arguments before breakfast."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
