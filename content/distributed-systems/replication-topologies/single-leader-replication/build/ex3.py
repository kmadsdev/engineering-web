# Exercise 3: F2 copies from F1 and not from L. What does L save, and what does F2 lose?
import tempfile
from step3 import Server
with tempfile.TemporaryDirectory() as folder:
    L, F1, F2 = (Server(folder, n) for n in ("L", "F1", "F2"))
    for n in range(1, 41): L.write("ana", f"{n}.00")
    F1.copy_from(L); F2.copy_from(F1); print("chain:", L.last, F1.last, F2.last)
    L.write("ana", "400.00"); F2.copy_from(F1); F1.copy_from(L)
    print("F2 asked before F1 had line 41:", L.last, F1.last, F2.last)
    F1 = None                                               # F1 dies. F2 asks L instead, with the same number
    F2.copy_from(L); print("F2 goes on at L:", L.last, "-", F2.last); assert F2.accounts == L.accounts
