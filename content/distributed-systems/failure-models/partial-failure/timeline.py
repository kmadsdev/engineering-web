# The slow motion of the page: one debit in four worlds. All times in ms, from the reference table. Run: python3 timeline.py
WAY, WORK, LIMIT, LEAVES_QUEUE = 1, 10, 1_000, 1_289
WORLDS = ("request lost", "off before", "off after", "answer late")

def play():                                  # (time, what happens, the four balances)
    left = {"off after": WAY + WORK, "answer late": LEAVES_QUEUE + WORK}
    rows = [(0, "four times the same request leaves"), (WAY, "one is lost on the way, three arrive"),
            (WAY + 1, "the second machine loses power, work undone"), (WAY + WORK, "the third server books the debit"),
            (2 * WAY + WORK, "it has lost power, no answer ever left"), (LIMIT, "the client's limit is over"),
            (left["answer late"], "the fourth server books the debit"), (left["answer late"] + WAY, "its answer finds nobody")]
    return [(t, what, [400 if t >= left.get(w, 1e9) else 500 for w in WORLDS]) for t, what in rows]

if __name__ == "__main__":
    print(f"{'ms':>6}  {'what happens':42}" + "".join(f"{w:>14}" for w in WORLDS))
    for t, what, balances in play():
        print(f"{t:6,}  {what:42}" + "".join(f"{b:14}" for b in balances))
