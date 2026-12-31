"""One wrong sign: a list that turns around with every click. Run: python3 clicks.py"""
import step1, step2

day = [(5, "church"), (5, "water"), (5, "cake"), (5, "dance"), (7, "beach")]
for sign, rule in (("<=", step1.may_go_first), ("<", lambda left, right: left[0] < right[0])):
    step1.may_go_first = rule
    photos = day
    print("sign", sign)
    for click in (1, 2, 3):
        photos = step2.sort(photos)
        print("  click", click, " ", ", ".join(name for _, name in photos))
