"""Exercise 3: the library under your stack already tries three times. What does the server get?"""
from step2 import SILENCE
from step3 import LAYERS, ORDER, retry, run

HIDDEN = dict(LAYERS, library=retry)

if __name__ == "__main__":
    visit = [("gaspar", "/photos", [SILENCE] * 9)]
    for order in (ORDER, ORDER[:4] + ("library", "limit")):
        rows, _ = run(order, HIDDEN, visit)
        _, _, result, ms, _, calls = rows[0]
        print(f"{' > '.join(order)}: {calls} calls, {ms} ms, {result}")
    assert (calls, ms) == (3 * 3, 20 + 9 * 1000 + 3 * 2 * 200 + 2 * 200)
