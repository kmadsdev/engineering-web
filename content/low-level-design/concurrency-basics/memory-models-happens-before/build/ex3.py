# Exercise 3: Ginny tells Fernanda, Fernanda tells Thorolf. Does Thorolf see Ginny's slip? Run: python3 ex3.py
from step2 import possible
from step3 import any_order

CHAIN = "jars = 42; flag = 1 release | r1 = flag acquire; bell = 1 release | r2 = bell acquire; r3 = jars"
for name, text in (("both links have their words", CHAIN),
                   ("Fernanda looks without a word", CHAIN.replace("flag acquire", "flag")),
                   ("Fernanda rings without a word", CHAIN.replace("bell = 1 release", "bell = 1")),
                   ("Fernanda uses neither word", CHAIN.replace("flag acquire", "flag").replace("bell = 1 release", "bell = 1"))):
    bad = possible(text, {"r1": 1, "r2": 1, "r3": 0}, any_order)
    print(f"{name:31} he hears the bell and finds no slip: {'possible' if bad else 'impossible'}")
