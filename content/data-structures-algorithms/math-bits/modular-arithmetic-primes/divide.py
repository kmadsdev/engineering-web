"""What the compiler makes of x % 10. Run: python3 divide.py"""
import subprocess
import sys
import tempfile

cc = ["xcrun", "--sdk", "macosx", "cc", "-arch", "arm64"] if sys.platform == "darwin" else ["cc"]
with tempfile.TemporaryDirectory() as folder:
    with open(folder + "/rest.c", "w") as f:
        f.write("unsigned rest(unsigned x) { return x % 10; }\n")
    text = subprocess.run([*cc, "-O2", "-S", "-o", "-", folder + "/rest.c"], check=True, capture_output=True, text=True).stdout
print(*(line.split(";")[0].expandtabs(8).rstrip() for line in text.splitlines() if line.startswith("\t") and not line.startswith("\t.")), sep="\n")
magic = 0xCCCCCCCD
assert magic * 10 == 2 ** 35 + 2
for x in [*range(100_000), *range(2 ** 32 - 100_000, 2 ** 32)]:
    assert x - (x * magic >> 35) * 10 == x % 10
print(f"{magic:,} is (2^35 + 2) / 10, and the trick was right for 200,000 numbers at both ends")
