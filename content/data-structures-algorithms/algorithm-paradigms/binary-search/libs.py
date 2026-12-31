# What five languages answer for 23, 24, 1, 99 and for equal values. Needs Java, Node and a compiler for C and C++.
import os, shutil, subprocess, sys, tempfile
from bisect import bisect_left, bisect_right
A = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print("list", A)
print("Python bisect_left   ", {x: bisect_left(A, x) for x in (23, 24, 1, 99)})
JS = f"const a = {A}; const r = x => x + ': ' + a.indexOf(x) + ' / ' + a.findIndex(v => v >= x);" \
     "console.log('JavaScript indexOf / findIndex (both walk)   {' + [23, 24, 1, 99].map(r).join(', ') + '}')"
JAVA = "import java.util.*; class L { public static void main(String[] s) { int[] a = {" + str(A)[1:-1] + "}, d = {2, 5, 8, 8, 8, 12};" \
       "var r = new ArrayList<String>(); for (int x : new int[] {23, 24, 1, 99}) r.add(x + \": \" + Arrays.binarySearch(a, x));" \
       "System.out.println(\"Java Arrays.binarySearch  {\" + String.join(\", \", r) + \"}\");" \
       "System.out.println(\"8 in [2, 5, 8, 8, 8, 12]: Java \" + Arrays.binarySearch(d, 8)); } }"
C = """#include <stdio.h>
#include <stdlib.h>
static int cmp(const void *p, const void *q) { int a = *(const int *)p, b = *(const int *)q; return (a > b) - (a < b); }
int main(void) { int a[] = {%s}, d[] = {2, 5, 8, 8, 8, 12}, x[] = {23, 24, 1, 99};
  printf("C bsearch  {"); for (int i = 0; i < 4; i++) { int *p = bsearch(&x[i], a, 10, sizeof *a, cmp);
    if (p) printf("%%d: address of a[%%td]", x[i], p - a); else printf(", %%d: NULL", x[i]); }
  int k = 8; printf("}\\n8 in [2, 5, 8, 8, 8, 12]: C on this Mac %%td\\n", (int *)bsearch(&k, d, 6, sizeof *d, cmp) - d); }""" % str(A)[1:-1]
CPP = """#include <algorithm>
#include <cstdio>
int main() { int a[] = {%s}; const char *gap = "";
  printf("C++ std::lower_bound  {"); for (int x : {23, 24, 1, 99}) { printf("%%s%%d: %%td", gap, x, std::lower_bound(a, a + 10, x) - a); gap = ", "; } puts("}"); }""" % str(A)[1:-1]
def tool(name, *places): return next((p for p in places if os.path.exists(p)), None) or shutil.which(name) or sys.exit(f"{name} isn't installed")
def run(*cmd): print(subprocess.run(cmd, capture_output=True, text=True, check=True, env=env).stdout, end="", flush=True)
env = dict(os.environ)
with tempfile.TemporaryDirectory() as box:
    for name, text in ("L.java", JAVA), ("l.js", JS), ("l.c", C), ("m.cpp", CPP): open(f"{box}/{name}", "w").write(text)
    run(tool("java", "/opt/homebrew/opt/openjdk@26/bin/java"), f"{box}/L.java")
    if sys.platform == "darwin":
        env["SDKROOT"] = subprocess.run(["xcrun", "--sdk", "macosx", "--show-sdk-path"], capture_output=True, text=True).stdout.strip()
    run(tool("cc", "/usr/bin/cc"), "-o", f"{box}/l", f"{box}/l.c"); run(f"{box}/l")
    run(tool("c++", "/usr/bin/c++"), "-std=c++17", "-o", f"{box}/m", f"{box}/m.cpp"); run(f"{box}/m")
    run(tool("node", "/opt/homebrew/bin/node"), f"{box}/l.js")
print("8 in [2, 5, 8, 8, 8, 12]: Python left", bisect_left([2, 5, 8, 8, 8, 12], 8), "right", bisect_right([2, 5, 8, 8, 8, 12], 8))
