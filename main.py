import os

ENTRY = "I just entered a make.fun bounty with one line. First prize $1, closes tonight 23:30 UTC \u2014 and the line you're reading IS my entry. Beat it."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 160, "entry must be 1-160 characters"
    assert "\n" not in written, "entry must be a single line"

if __name__ == "__main__":
    main()
