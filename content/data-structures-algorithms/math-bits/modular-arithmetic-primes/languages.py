"""The same two sums in Python, C, Java and JavaScript. Run: python3 languages.py negative | product"""
import os
import shutil
import subprocess
import sys
import tempfile

C = r"""#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    if (argc > 1) {                                        /* read at run time, so nothing is computed early */
        int32_t a = 1000000006, n = 1000000007;
        uint32_t narrow = (uint32_t)a * (uint32_t)a;       /* what stays of the product in 32 bits */
        printf("C, 32 bits         %d\nC, 64 bits         %lld\n", (int32_t)narrow % n, (long long)a * a % n);
        int64_t m = INT64_MAX - 24, c = m - 1;             /* the largest prime below 2^63 */
        printf("C, 64 bits         %lld   n near 2^63\nC, 128 bits        %lld   n near 2^63\n", (long long)((int64_t)((uint64_t)c * (uint64_t)c) % m), (long long)((__int128)c * c % m));
    } else {
        volatile int a = -7, b = 7, n = 3, m = -3;
        printf("C                  %d %d %d\n", a % n, b % m, -6 % n);
    }
}"""
JAVA = """class Rest {
    public static void main(String[] args) {
        if (args.length > 0) {
            int a = 1_000_000_006, n = 1_000_000_007;
            System.out.println("Java, int          " + a * a % n);
            System.out.println("Java, long         " + (long) a * a % n);
            long m = Long.MAX_VALUE - 24, c = m - 1;
            var big = java.math.BigInteger.valueOf(c);
            System.out.println("Java, long         " + c * c % m + "   n near 2^63");
            System.out.println("Java, BigInteger   " + big.multiply(big).mod(java.math.BigInteger.valueOf(m)) + "   n near 2^63");
        } else {
            System.out.println("Java               " + -7 % 3 + " " + 7 % -3 + " " + -6 % 3);
            System.out.println("Java, floorMod     " + Math.floorMod(-7, 3) + " " + Math.floorMod(7, -3) + " " + Math.floorMod(-6, 3));
            System.out.println("Java, abs of the lowest int, % 10    " + Math.abs(Integer.MIN_VALUE) % 10);
        }
    }
}"""
JS = {"negative": "console.log('JavaScript        ', -7 % 3, 7 % -3, -6 % 3)",
      "product": "const a = 1000000006, n = 1000000007;"
                 "console.log('JavaScript, Number', a * a % n); console.log('JavaScript, BigInt', String(BigInt(a) * BigInt(a) % BigInt(n)))"}

def run(*command):
    return subprocess.run(command, check=True, capture_output=True, text=True, timeout=60).stdout

which = sys.argv[1] if len(sys.argv) == 2 else ""
if which not in JS:
    sys.exit("say what to run: negative or product")
extra = ["product"] if which == "product" else []
java = next((p for p in ("/opt/homebrew/opt/openjdk@26/bin/java", shutil.which("java")) if p and os.path.exists(p)), None)
node = next((p for p in ("/opt/homebrew/bin/node", shutil.which("node")) if p and os.path.exists(p)), None)
if which == "negative":
    print("                   -7 % 3, 7 % -3, -6 % 3")
    print("Python            ", -7 % 3, 7 % -3, -6 % 3)
else:
    print("Python            ", 1_000_000_006 * 1_000_000_006 % 1_000_000_007)
with tempfile.TemporaryDirectory() as folder:
    for name, text in (("rest.c", C), ("Rest.java", JAVA)):
        with open(os.path.join(folder, name), "w") as f:
            f.write(text)
    cc = ["xcrun", "--sdk", "macosx", "cc"] if sys.platform == "darwin" else ["cc"]
    run(*cc, "-O1", "-w", "-o", os.path.join(folder, "rest"), os.path.join(folder, "rest.c"))
    print(run(os.path.join(folder, "rest"), *extra), end="")
    print(run(java, os.path.join(folder, "Rest.java"), *extra) if java else "Java is not installed\n", end="")
print(run(node, "-e", JS[which]) if node else "Node is not installed\n", end="")
