# What one node costs in four languages: build 1,048,575 nodes and look at the memory. python3 sizes.py
import ctypes, os, subprocess, tempfile, tracemalloc
JAVA, NODE = "/opt/homebrew/opt/openjdk@26/bin/java", "/opt/homebrew/bin/node"
N = 1_048_575

def out(*command):
    return subprocess.run(command, capture_output=True, text=True, check=True, timeout=60).stdout.split()

class Plain:
    def __init__(self, key, left, right): self.key, self.left, self.right = key, left, right
class Slots:
    __slots__ = ("key", "left", "right")
    def __init__(self, key, left, right): self.key, self.left, self.right = key, left, right
def build(kind, low, high):
    if low > high: return None
    middle = (low + high) // 2
    return kind(keys[middle], build(kind, low, middle - 1), build(kind, middle + 1, high))
keys = list(range(N + 1))                        # the numbers exist already, only the nodes are counted
def python(kind):
    tracemalloc.start()
    tree = build(kind, 1, N)
    size = tracemalloc.get_traced_memory()[0] / N
    tracemalloc.stop()
    return size

JAVA_CODE = """class Tree { long key; Tree left, right;
  static Tree build(long low, long high) { if (low > high) return null; Tree t = new Tree(); t.key = (low + high) / 2;
    t.left = build(low, t.key - 1); t.right = build(t.key + 1, high); return t; }
  public static void main(String[] a) { var bean = (com.sun.management.ThreadMXBean) java.lang.management.ManagementFactory.getThreadMXBean();
    build(1, 1023); long before = bean.getCurrentThreadAllocatedBytes(); Tree t = build(1, %d);
    System.out.println((double) (bean.getCurrentThreadAllocatedBytes() - before) / %d + " " + t.key); } }""" % (N, N)
NODE_CODE = """class Tree { constructor(k, l, r) { this.key = k; this.left = l; this.right = r; } }
const build = (low, high) => { if (low > high) return null; const m = (low + high) >> 1; return new Tree(m, build(low, m - 1), build(m + 1, high)); };
build(1, 100000); gc(); const before = process.memoryUsage().heapUsed; const t = build(1, %d); gc();
console.log((process.memoryUsage().heapUsed - before) / %d, t.key);""" % (N, N)

libc = ctypes.CDLL(None)
libc.malloc.restype, libc.malloc_size.argtypes, libc.malloc_size.restype = ctypes.c_void_p, [ctypes.c_void_p], ctypes.c_size_t
rows = [("C, nodes side by side in a block", 24.0), ("C, one malloc per node", float(libc.malloc_size(libc.malloc(24))))]
with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "Tree.java")
    open(path, "w").write(JAVA_CODE)
    rows.append(("Java 26, compact headers", float(out(JAVA, "-XX:+UseCompactObjectHeaders", path)[0])))
    rows.append(("Java 26, default", float(out(JAVA, path)[0])))
    rows.append(("Node.js 26", float(out(NODE, "--expose-gc", "-e", NODE_CODE)[0])))
rows += [("Python 3.15, __slots__", python(Slots)), ("Python 3.15, plain class", python(Plain))]
print("bytes per node, key and two links      bytes   1,048,575 nodes")
for name, size in sorted(rows, key=lambda row: row[1]):
    print(f"{name:<36} {size:>7.0f}   {size * N / 2**20:>8.0f} MiB")
