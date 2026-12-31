# A store that was compiled in 2021 meets newer versions of its interface. Real javac, real java.
# python3 evolve.py            (JAVA26 = folder of the JDK's programs)
import os, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
JAVA = os.environ.get("JAVA26", "/opt/homebrew/opt/openjdk@26/bin") + "/"
V1 = "void put(String k, byte[] b); byte[] get(String k); void delete(String k); "
STORE = """class OldStore implements BlobStore%s {
  public void put(String k, byte[] b) { System.out.print("put works, "); }
  public byte[] get(String k) { return new byte[0]; }
  public void delete(String k) { } }"""
CALLER = "class OldCaller { static void run(BlobStore s) { s.delete(\"avatar/42\"); System.out.print(\"delete works\"); } }"
MAIN = """class Main { public static void main(String[] a) { BlobStore s = new OldStore(); s.put("avatar/42", new byte[18_000]);
  try { %s } catch (LinkageError e) { System.out.print(e.getClass().getSimpleName()); } } }"""
COPY = "default void copy(String a, String b) { System.out.print(\"copy works\"); }"
CASES = [                                       # what changed, the new BlobStore, the new Backup, what is called
    ("nothing", V1, "", "OldCaller.run(s);"),
    ("new method, no body", V1 + "void copy(String a, String b);", "", 's.copy("a", "b");'),
    ("new method with default", V1 + COPY, "", 's.copy("a", "b");'),
    ("the same default in two", V1 + COPY, COPY, 's.copy("a", "b");'),
    ("delete removed", V1.replace("void delete(String k); ", ""), "", "OldCaller.run(s);"),
    ("delete returns boolean", V1.replace("void delete", "boolean delete"), "", 's.delete("a");'),
    ("caller newer than the rest", V1 + COPY, "", 's.copy("a", "b");'),
]
def compile(folder, classpath, **files):
    os.makedirs(folder)
    for name, text in files.items():
        with open(f"{folder}/{name}.java", "w") as f: f.write(text)
    return subprocess.run([JAVA + "javac", "-cp", classpath, "-d", folder] + [f"{folder}/{n}.java" for n in files],
                          capture_output=True, text=True)
def play(case):
    name, blob, backup, call = case
    with tempfile.TemporaryDirectory() as t:
        old = STORE % ", Backup"
        assert compile(t + "/2021", t, BlobStore=f"interface BlobStore {{ {V1} }}", Backup="interface Backup { }",
                       OldStore=old, OldCaller=CALLER).returncode == 0
        new = compile(t + "/now", t + "/2021", BlobStore=f"interface BlobStore {{ {blob} }}",
                      Backup=f"interface Backup {{ {backup} }}", Main=MAIN % call)
        assert new.returncode == 0, new.stderr
        first, second = ("2021", "now") if "newer" in name else ("now", "2021")     # whose BlobStore is found first
        ran = subprocess.run([JAVA + "java", "-cp", f"{t}/{first}:{t}/{second}", "Main"], capture_output=True, text=True)
        again = compile(t + "/again", t + "/now", OldStore=old)
        return name, ran.stdout + ran.stderr, "ok" if again.returncode == 0 else "error"
print(f"{'What changed':28}{'Old store, not compiled again':44}Compile it again")
with ThreadPoolExecutor(3) as pool:
    for name, ran, again in pool.map(play, CASES): print(f"{name:28}{ran:44}{again}")
