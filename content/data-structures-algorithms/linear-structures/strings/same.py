# Are two texts the same, and which one comes first? Asks Python, Java and JavaScript. Run: python3 same.py
import os, shutil, subprocess, sys, tempfile, unicodedata

one, two, full, face = "Zo\u00eb", "Zoe\u0308", "\uff5e", "\U0001F600"
print("Python      one piece == two pieces: %s, after NFC on both: %s" % (one == two, one == unicodedata.normalize("NFC", two)))
print("Python      sorted: " + " ".join("U+%X" % ord(c) for c in sorted([face, full])))
JS = r"""console.log("JavaScript  one piece == two pieces: " + ("Zo\u00eb" == "Zoe\u0308") + ", after NFC on both: " + ("Zo\u00eb" == "Zoe\u0308".normalize("NFC")));
console.log("JavaScript  sorted: " + ["\u{1F600}", "\uff5e"].sort().map(c => "U+" + c.codePointAt(0).toString(16).toUpperCase()).join(" "));"""
JAVA = r"""import java.util.*;
class S { public static void main(String[] a) {
  String one = "Zoe & Finn", typed = new Scanner("Zoe & Finn").nextLine();
  System.out.println("Java        two objects with the same letters:  ==  " + (one == typed) + ",  equals  " + one.equals(typed) + ",  == after intern()  " + (one == typed.intern()));
  String[] s = {"\uD83D\uDE00", "\uff5e"}; Arrays.sort(s);
  System.out.printf("Java        sorted: U+%X U+%X%n", s[0].codePointAt(0), s[1].codePointAt(0)); } }"""
node = next((n for n in (shutil.which("node"), "/opt/homebrew/bin/node") if n and os.path.exists(n)), None)
if node:
    print(subprocess.run([node, "-e", JS], capture_output=True, text=True).stdout, end="")
java = next((j for j in ("/opt/homebrew/opt/openjdk@26/bin/java", shutil.which("java")) if j and os.path.exists(j)), None)
if java:
    with tempfile.TemporaryDirectory() as folder:
        with open(os.path.join(folder, "S.java"), "w") as f:
            f.write(JAVA)
        print(subprocess.run([java, f.name], capture_output=True, text=True).stdout, end="")
