"""Santa's backup reindeer Kevin, named in one line, written to entry.txt."""
import os

LINE = "Meet Kevin — he's not magical, he's just the only reindeer who answered Santa's 2 a.m. 'u up?' text."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
