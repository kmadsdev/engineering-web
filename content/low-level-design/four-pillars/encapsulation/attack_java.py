# The same attacks in Java 26. Run: python3 attack_java.py, or python3 attack_java.py class (or record) for the bytes.
# -Xint runs it line by line. Compiled by the JVM, the race of design 4 often stays hidden.
import sys
from java26 import start
if sys.argv[1:] not in ([], ["class"], ["record"]): sys.exit("no word, or class, or record")
print(start("Attack", [(["-Xint"], sys.argv[1:])])[0], end="")
