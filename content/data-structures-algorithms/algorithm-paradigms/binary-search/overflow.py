# The middle of two large numbers, in real Java with 1,100,000,000 bytes, as in the bug report. Needs Java and 1.1 GB of memory.
import os, re, shutil, subprocess, sys, tempfile
JAVA = """class Big {
  static int search(byte[] a, int key, boolean repaired) {
    int low = 0, high = a.length - 1, look = 0;
    while (low <= high) {
      int mid = repaired ? (low + high) >>> 1 : (low + high) / 2;
      look++; if (look <= 7 && (!repaired || look > 5)) System.out.printf("look %d  low %d  high %d  mid %d%n", look, low, high, mid);
      int v = a[mid];
      if (v < key) low = mid + 1; else if (v > key) high = mid - 1; else return mid;
    }
    return -(low + 1);
  }
  public static void main(String[] s) {
    byte[] a = new byte[1_100_000_000]; a[a.length - 1] = 1;
    System.out.println("(low + high) / 2");
    try { search(a, 1, false); } catch (ArrayIndexOutOfBoundsException e) { System.out.println(e); }
    System.out.println("(low + high) >>> 1, the same up to look 5");
    System.out.println("found at " + search(a, 1, true));
  }
}"""
java = next((p for p in ["/opt/homebrew/opt/openjdk@26/bin/java"] if os.path.exists(p)), shutil.which("java")) or sys.exit("Java isn't installed")
with tempfile.TemporaryDirectory() as box:
    open(box + "/Big.java", "w").write(JAVA)
    out = subprocess.run([java, "-Xmx1300m", "-XX:+UseSerialGC", "-Xmn50m", box + "/Big.java"], capture_output=True, text=True)
print(out.stdout + out.stderr, end="")
low, high = map(int, re.search(r"low (\d+)  high (\d+)  mid -", out.stdout).groups())
total = low + high
signed = total - 2**32
bits = lambda n: " ".join(f"{n % 2**32:032b}"[i:i + 8] for i in range(0, 32, 8))
print(f"\nlow          {bits(low)}  {low:>14,}\nhigh         {bits(high)}  {high:>14,}")
print(f"sum          {bits(total)}  {total:>14,} without a sign, {signed:,} as an int")
print(f"sum / 2      {bits(-(-signed // 2))}  {-(-signed // 2):>14,}\nsum >>> 1    {bits(total >> 1)}  {total >> 1:>14,}")
