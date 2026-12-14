import sys 
from pathlib import Path

folder = Path(sys.argv[1])
out = Path(sys.argv[2])

def asserts(text):
    found = []
    i = 0
    while True:
        start = text.find("(assert", i)
        if start == -1:
            break
        depth = 0
        j = start
        while j < len(text):
            if text[j] == ";":
                while j < len(text) and text[j] != "\n":
                    j = j + 1
                continue
            if text[j] == "(":
                depth = depth + 1
            elif text[j] == ")":
                depth = depth - 1
                if depth == 0:
                    break

            j = j + 1
        found.append(" ".join(text[start:j + 1].split()))
        i = j + 1

    return found

files = sorted(folder.rglob("*.smt2"))

with open(out, "w") as o:
    for f in files:
        text = f.read_text(errors="replace")
        o.write(f"- {f.name}:\n")
        for line in asserts(text):
            o.write(line + "\n")
        

