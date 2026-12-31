# Exercise 2: does F1 have the same data as L? Compare checksums, but at the same line.
import hashlib, tempfile
from step3 import Server
def checksum(s): return s.last, hashlib.sha256(repr(sorted(s.accounts.items())).encode()).hexdigest()[:8]
with tempfile.TemporaryDirectory() as folder:
    L, F1 = Server(folder, "L"), Server(folder, "F1")
    L.write("ana", "500.00"); L.write("bruno", "200.00"); F1.copy_from(L)
    L.write("ana", "400.00")
    print("now:              L", checksum(L), " F1", checksum(F1), " says nothing, F1 is only late")
    at = checksum(L); F1.copy_from(L)
    print("both at line 3:   L", at, " F1", checksum(F1), " same:", at == checksum(F1))
    F1.accounts["bruno"] = "210.00"                         # somebody wrote on the copy by hand
    L.write("ana", "390.00"); at = checksum(L); F1.copy_from(L)
    print("both at line 4:   L", at, " F1", checksum(F1), " same:", at == checksum(F1))
