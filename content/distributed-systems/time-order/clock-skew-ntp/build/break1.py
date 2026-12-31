# Break it: fewer honest servers, until the lie wins.
from step2 import ask, serve
from step5 import USNO_JUMP, survey

good = lambda: serve(1.0, 0.4, 0.1, 0.4)
liar = lambda: serve(1.0 + USNO_JUMP, 0.4, 0.1, 0.4)
print("one good, one liar");   survey({"North": good(), "Liar ": liar()})
print("one good, two liars");  survey({"North": good(), "Liar1": liar(), "Liar2": liar()})
print("the liar alone");       survey({"Liar ": liar()})
offset, _ = ask(liar())
print(f"  whoever follows it now jumps back by {-offset / 86_400 / 365.25:.1f} years")
