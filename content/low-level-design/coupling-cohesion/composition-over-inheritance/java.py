# Starts the Java programs of this page.
#   python3 java.py counting   Counting.java: a set that counts, three designs
#   python3 java.py stack      OpenStack.java: what java.util.Stack inherits
#   python3 java.py forward    Forward.java: bytecode of a forwarding call, and what the compiler makes of it
#   python3 java.py door       a method that the parent gets in a later version (needs Java 21 or newer)
#   python3 java.py relink     an old client meets a Stack that has a Vector instead of being one
#   python3 java.py replace    a child becomes a class with a set inside, step by step
import os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

def run(*command, cwd=HERE):
    done = subprocess.run(command, cwd=cwd, capture_output=True, text=True, timeout=60)
    return done.returncode, (done.stdout + done.stderr).strip()

def must(*command, cwd=HERE):
    code, text = run(*command, cwd=cwd)
    if code: sys.exit(text)
    return text

def write(folder, name, text):
    with open(os.path.join(folder, name), "w") as f: f.write(text)

CHILD = """import java.util.*;
public class CountingSet extends LinkedHashSet<String> {
    private int count;
    @Override public boolean add(String e) { count++; return super.add(e); }
    public int count() { return count; }
}"""
CALLER = """import java.util.*;
public class Caller { public static void main(String[] a) {
    CountingSet set = new CountingSet();
    set.add("body"); set.addAll(List.of("legs", "tail")); set.addFirst("head");
    System.out.println(set + " size " + set.size() + ", counted " + set.count());
}}"""

HELD = """import java.util.*;
public class HeldList extends AbstractList<String> {
    private final List<String> inside = new ArrayList<>();
    @Override public String get(int i) { return inside.get(i); }
    @Override public int size() { return inside.size(); }
    @Override public void add(int i, String e) { inside.add(i, e); }
    public static void main(String[] a) {
        HeldList list = new HeldList();
        list.add("body"); list.addFirst("head"); System.out.println(list);
    }
}"""

def door(d):
    write(d, "CountingSet.java", CHILD); write(d, "Caller.java", CALLER)
    must("javac", "--release", "17", "CountingSet.java", cwd=d)
    print("the child, compiled for Java 17: fine")
    _, text = run("javac", "--release", "17", "-cp", ".", "Caller.java", cwd=d)
    print("a caller of addFirst, for Java 17:", re.search(r"error: (.*)", text).group(1))
    must("javac", "-cp", ".", "Caller.java", cwd=d)
    print("a caller of addFirst, for today's Java: fine")
    print(must("java", "Caller", cwd=d))
    write(d, "HeldList.java", HELD); must("javac", "HeldList.java", cwd=d)
    print("a list inside, but as a child of AbstractList, addFirst never written:", must("java", "HeldList", cwd=d))

IS = """import java.util.*;
public class Stack2 extends Vector<String> { public void push(String s) { addElement(s); } }"""
HAS = """import java.util.*;
public class Stack2 { private final Vector<String> v = new Vector<>();
    public void push(String s) { v.addElement(s); } public int size() { return v.size(); } }"""
CLIENT = """public class Client { public static void main(String[] a) {
    Stack2 s = new Stack2(); s.push("bottom"); s.push("top"); System.out.println("push works, size " + s.size());
    s.add(0, "slipped under"); System.out.println("add(0, ...) works, size " + s.size());
}}"""

def relink(d):
    write(d, "Stack2.java", IS); write(d, "Client.java", CLIENT)
    must("javac", "Stack2.java", "Client.java", cwd=d)
    print("Stack2 is a Vector:"); print(must("java", "Client", cwd=d))
    write(d, "Stack2.java", HAS)
    must("javac", "Stack2.java", cwd=d)                     # only the library, not the client
    print("Stack2 has a Vector, the client is the old file:")
    print("\n".join(run("java", "Client", cwd=d)[1].splitlines()[:2]))

OLD = """import java.util.*;
public class StripCounter extends HashSet<String> {
    private int count;
    @Override public boolean add(String e) { count++; return super.add(e); }
    @Override public boolean addAll(Collection<? extends String> c) { count += c.size(); return super.addAll(c); }
    public int count() { return count; }
}"""
NEW = """import java.util.*;
public class StripCounter {
    private final Set<String> set = new HashSet<>();
    private int count;
    public boolean add(String e) { count++; return set.add(e); }
    public boolean addAll(Collection<? extends String> c) { count += c.size(); return set.addAll(c); }
    public int count() { return count; }
    public int size() { return set.size(); }
    public Set<String> view() { return Collections.unmodifiableSet(set); }
}"""
SET = """import java.util.*;
public class StripCounter extends AbstractSet<String> {
    private final Set<String> set = new HashSet<>();
    private int count;
    @Override public boolean add(String e) { count++; return set.add(e); }
    @Override public Iterator<String> iterator() { return set.iterator(); }
    @Override public int size() { return set.size(); }
    @Override public boolean contains(Object o) { return set.contains(o); }
    @Override public boolean remove(Object o) { return set.remove(o); }
    public int count() { return count; }
}"""
REPORT = """import java.util.*;
public class Report {
    static String all(Collection<String> c) { return String.join(" ", new TreeSet<>(c)); }
    public static void main(String[] a) {
        StripCounter s = new StripCounter();
        s.addAll(List.of("head", "body", "legs"));
        System.out.println("  counted " + s.count() + ", size " + s.size());
        System.out.println("  strips: " + all(s));
        System.out.println("  equal to a set of the same strips: " + Set.of("head", "body", "legs").equals(s));
    }
}"""

def replace(d):
    write(d, "StripCounter.java", OLD); write(d, "Report.java", REPORT)
    must("javac", "StripCounter.java", "Report.java", cwd=d)
    print("before, the child:"); print("  " + must("java", "Report", cwd=d))
    write(d, "StripCounter.java", OLD.replace("extends HashSet<String> ", "").replace("@Override ", ""))
    _, text = run("javac", "Report.java", cwd=d)
    print("without its parent, the compiler lists what the callers need:")
    for line, error, symbol in re.findall(r"Report.java:(\d+): error: (.*)\n.*\n.*\n(?:  symbol: +(.*))?", text):
        print(f"  line {line}: {error} {symbol}".rstrip())
    write(d, "StripCounter.java", NEW)
    _, text = run("javac", "Report.java", cwd=d)
    print("with size() handed on, still open:", ", ".join(f"line {n}" for n in re.findall(r"Report.java:(\d+): error", text)))
    write(d, "Report.java", REPORT.replace("all(s)", "all(s.view())"))
    must("javac", "StripCounter.java", "Report.java", cwd=d)
    print("after, with a set inside:"); print("  " + must("java", "Report", cwd=d))
    write(d, "StripCounter.java", SET); write(d, "Report.java", REPORT)
    must("javac", "StripCounter.java", "Report.java", cwd=d)
    print("with a set inside and AbstractSet as its parent, callers unchanged:"); print("  " + must("java", "Report", cwd=d))

def forward(d):
    must("javac", "-d", d, "Forward.java")
    text = must("javap", "-c", "-p", "-cp", d, "Forward$Holder")
    print("\n".join(line.strip() for line in re.search(r"int size\(\);.*?ireturn", text, re.S).group(0).splitlines()))
    text = must("java", "-Xbatch", "-XX:-TieredCompilation", "-XX:+UnlockDiagnosticVMOptions", "-XX:+PrintInlining", "-cp", d, "Forward")
    lines = [re.sub(r"\s+", " ", x).strip() for x in text.splitlines() if "::size" in x]
    for line in dict.fromkeys(lines): print(line)

TASKS = {"counting": lambda d: print(must("java", "Counting.java")), "stack": lambda d: print(must("java", "OpenStack.java")),
         "forward": forward, "door": door, "relink": relink, "replace": replace}
if len(sys.argv) != 2 or sys.argv[1] not in TASKS: sys.exit("say which: " + ", ".join(TASKS))
version = re.search(r'version "(\d+)', run("java", "-version")[1])
if not version or int(version[1]) < 21: sys.exit("needs Java 21 or newer, and the first `java` in your path is older")
with tempfile.TemporaryDirectory() as folder: TASKS[sys.argv[1]](folder)
