# Quim's two rules on Ludmila's strip. The cake is gone from picture 287 on.
gone = lambda p: p >= 287

def rule_1():                          # "287 I have seen already, so my finger goes next to it"
    left, right = 0, 480
    while left < right:
        mid = (left + right) // 2
        if gone(mid): right = mid - 1  # throws away a picture that may be the answer
        else: left = mid
        yield left, mid, right

def rule_2():                          # the promise is right, the end isn't
    left, right = 0, 480
    while left < right:                # "until both fingers are on one picture"
        mid = (left + right) // 2
        if gone(mid): right = mid
        else: left = mid
        yield left, mid, right

for name, rule in ("rule 1", rule_1), ("rule 2", rule_2):
    print(name)
    for look, (left, mid, right) in enumerate(rule(), 1):
        print(f"  look {look:2}: picture {mid}  {'gone ' if gone(mid) else 'there'}  fingers on {left} and {right}")
        if look == 12: print("  ... stopped by hand"); break
    else:
        print(f"  answer {right}: the cake is {'gone' if gone(right) else 'still there'}")
