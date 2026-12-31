# Exercise 2: which words keep the two boxes from both being empty? Run: python3 ex2.py
from step2 import LADDER, possible
from step3 import MODELS

VERSIONS = (("no words", LADDER),
            ("release, acquire", LADDER.replace("= 1", "= 1 release").replace("= b", "= b acquire").replace("= a", "= a acquire")),
            ("seq_cst", LADDER.replace("= 1", "= 1 seq_cst").replace("= b", "= b seq_cst").replace("= a", "= a seq_cst")),
            ("seq_cst write only", LADDER.replace("= 1", "= 1 seq_cst").replace("= b", "= b acquire").replace("= a", "= a acquire")),
            ("a fence each", LADDER.replace("= 1;", "= 1; fence;")),
            ("one fence only", LADDER.replace("= 1;", "= 1; fence;", 1)))
print("both boxes empty? ", *(f"{m.__name__:>11}" for m in MODELS))
for name, text in VERSIONS:
    print(f"{name:18}", *(f"{'possible' if possible(text, {'r1': 0, 'r2': 0}, m) else '-':>11}" for m in MODELS))
