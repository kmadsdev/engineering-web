# When does each copy of cart 42 have the milk, and what does a reader get meanwhile? Run: python3 window.py
ARRIVES = {"A": 0, "B": 5, "C": 30, "D": 80}                       # ms after copy A has said yes (set)
EVENTS = [(0, "A writes the milk and says yes to the phone"), (5, "B has it"), (20, "the laptop asks B"),
          (25, "the laptop asks D"), (30, "C has it"), (80, "D has it"), (90, "the laptop asks D again")]

def has(copy, t):
    return t >= ARRIVES[copy]

if __name__ == "__main__":
    print("  ms  A  B  C  D  old copies  event")
    for t, event in EVENTS:
        marks = "  ".join("+" if has(c, t) else "-" for c in ARRIVES)
        old = sum(not has(c, t) for c in ARRIVES)
        answer = f" -> {'milk' if has(event.split()[3], t) else 'no milk'}" if "asks" in event else ""
        print(f"{t:4}  {marks}  {old} of 4      {event}{answer}")
    times = sorted(ARRIVES.values())
    old_share = sum((b - a) * (3 - i) / 4 for i, (a, b) in enumerate(zip(times, times[1:]))) / 80
    assert abs(old_share - (5 * 3/4 + 25 * 2/4 + 50 * 1/4) / 80) < 1e-12
    print(f"window: 80 ms. A reader who asks any copy at any moment in it gets the old cart in {old_share:.1%} of the cases")
