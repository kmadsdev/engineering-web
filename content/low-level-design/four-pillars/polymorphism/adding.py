# Who has to change old text? Two designs in Java, a new kind and a new word for each, and what the compiler complains about.
import os, re, subprocess, tempfile
from sites import BIN
KINDS, WORDS = ["Circle", "Rect", "Triangle"], ["area", "fence"]
def objects(kinds, words):                                    # each kind brings its answers. Written for 3 kinds and 2 words
    text = "abstract class Pen { %s }\n" % " ".join(f"abstract double {w}();" for w in words)
    for k in kinds:
        known = WORDS if k in KINDS else words                # a new kind is written by somebody who knows all the words
        text += "class %s extends Pen { %s }\n" % (k, " ".join(f"double {w}() {{ return 1; }}" for w in known))
    return text
def switches(kinds, words):                                   # each word is one function with a switch
    text = "sealed interface Pen permits %s {}\n" % ", ".join(kinds) + "".join(f"record {k}() implements Pen {{}}\n" for k in kinds)
    for w in words:
        known = KINDS if w in WORDS else kinds
        text += "class Do_%s { static double %s(Pen p) { return switch (p) { %s }; } }\n" % (w, w, " ".join(f"case {k} x -> 1;" for k in known))
    return text
def complaints(text):
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "Pens.java"); open(path, "w").write(text)
        r = subprocess.run([BIN + "javac", "-XDshould-stop.ifError=FLOW", "-d", folder, path], capture_output=True, text=True, timeout=60)
        return re.findall(r"error: (.+)", r.stderr)
if __name__ == "__main__":
    examples = []
    print("                       new kind Ring   new word posts")
    for name, design in (("methods in the kinds", objects), ("a switch per word", switches)):
        assert complaints(design(KINDS, WORDS)) == []
        kind, word = complaints(design(KINDS + ["Ring"], WORDS)), complaints(design(KINDS, WORDS + ["posts"]))
        examples += (kind + word)[:1]
        print(f"{name:22} {len(kind):2} to change      {len(word):2} to change")
    print("\n".join(examples))
