# Shunting-yard and postfix evaluation slot by slot, and the states a bracket checker needs. Run: python3 stacks.py
from itertools import product
PREC = {"+": 1, "-": 1, "*": 2}

def to_postfix(tokens):
    out, ops = [], []
    for t in tokens:
        if t == "(": ops.append(t)
        elif t == ")":
            while ops[-1] != "(": out.append(ops.pop())
            ops.pop()
        elif t in PREC:
            while ops and ops[-1] != "(" and PREC[ops[-1]] >= PREC[t]: out.append(ops.pop())
            ops.append(t)
        else: out.append(t)
        print(f"{t:6}{' '.join(ops):12}{' '.join(out)}")
    while ops: out.append(ops.pop())
    print(f"{'end':6}{'':12}{' '.join(out)}\n")
    return out

def evaluate(postfix):
    s = []
    for t in postfix:
        if t in PREC:
            b, a = s.pop(), s.pop()                      # the right operand is on top
            s.append(a + b if t == "+" else a - b if t == "-" else a * b)
        else: s.append(int(t))
        print(f"{t:6}{s}")

def valid(text):
    s = []
    for c in text:
        if c in "([": s.append(c)
        elif not s or s.pop() + c not in ("()", "[]"): return False
    return not s

infix = "3 + 4 * ( 2 - 1 )".split()
post = to_postfix(infix)
evaluate(post)
print(f"\ntokens: {len(infix)} infix, {len(post)} postfix\n")
print("up to n open brackets   states, one kind   states, two kinds   (found by trying every ending)")
for n in range(1, 6):
    found = []
    for opens, closes in (("(", ")"), ("([", ")]")):
        begin = [p for k in range(n + 1) for p in product(opens, repeat=k)]
        end = [e for k in range(n + 1) for e in product(closes, repeat=k)]
        # two beginnings need two states if some ending is right for one and wrong for the other
        found.append(len({tuple(valid(p + e) for e in end) for p in begin}))
    print(f"{n:21}{found[0]:19}{found[1]:20}")
