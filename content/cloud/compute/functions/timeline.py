"""Order 7731 finds no warm sandbox, order 7732 does. All steps are set values of the page. Run: python3 timeline.py"""
STEPS = {
    "7731": (0, [("checks the call", 2), ("no idle sandbox, asks for a new one", 1), ("takes a booted microVM from the shelf", 10),
                 ("loads the code", 60), ("starts Python", 90), ("runs your init code", 200), ("hands over the event", 1),
                 ("draws and stores the PDF", 180), ("carries the answer back", 2)]),
    "7732": (900, [("checks the call", 2), ("finds an idle sandbox", 1), ("thaws it, hands over the event", 1),
                   ("draws and stores the PDF", 180), ("carries the answer back", 2)])}
BILLED = {"starts Python", "runs your init code", "draws and stores the PDF"}
total, billed = {}, {}
for order, (t, steps) in STEPS.items():
    total[order], billed[order] = sum(ms for _, ms in steps), sum(ms for what, ms in steps if what in BILLED)
assert total == {"7731": 546, "7732": 186} and billed == {"7731": 470, "7732": 180}
if __name__ == "__main__":
    for order, (t, steps) in STEPS.items():
        for what, ms in steps:
            print(f"{t:5} to {t+ms:4} ms  {order}  {what:40} {'meter runs' if what in BILLED else ''}".rstrip())
            t += ms
        print(f"order {order}: {total[order]} ms for the buyer, {billed[order]} ms on the bill")
