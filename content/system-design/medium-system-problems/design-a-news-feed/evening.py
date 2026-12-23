# The evening of the match: notes arrive, workers put them into trays. Run: python3 evening.py | cures | steady
import sys
CAP, AWAKE = 100_000, 200                       # notes/s that the workers manage, notes per post
KICKOFF, GOALS, BURST = 3600, (3600 + 1380, 3600 + 4200), 300      # seconds after 20:00

def rate(s):                                    # posts per second
    if any(g <= s < g + BURST for g in GOALS): return 1_200
    return 450 if KICKOFF <= s < KICKOFF + 6300 else 341

def run(cap=CAP, awake=AWAKE, until=4 * 3600):
    waiting, late = 0, []
    for s in range(until):
        waiting = max(0, waiting + rate(s) * awake - cap)
        late.append(waiting / cap)              # seconds that a new note will wait
    return late

def clock(s): return f"{20 + s // 3600}:{s // 60 % 60:02d}"

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "evening"
    late = run()
    if what == "evening":
        for s in (3599, 4979, 5279, 7799, 8099, 9899, 11000):
            print(f"{clock(s + 1)}  {rate(s):5,} posts/s  {rate(s) * AWAKE:7,} notes/s  a note waits {late[s] / 60:5.1f} min")
        end = next(s for s in range(8100, len(late)) if late[s] == 0)
        print(f"{clock(end)}  the corridor is empty")
        by_hand = (1200 * 200 - CAP) * 300 / CAP
        assert by_hand == 420 and abs(late[5279] - by_hand) < 1e-6
    if what == "steady":
        print("posts/s   waiting after 90 minutes")
        for p in (300, 400, 500, 550, 600, 800, 1000, 1200):
            print(f"{p:6,}   {max(0, p * AWAKE - CAP) * 5400 / CAP / 60:6.0f} min")
    if what == "cures":
        for name, worst in (("nothing", max(late)),
                            ("open apps first, 30 of 200: for them", max(run(awake=30))),
                            ("twice the workers", max(run(cap=2 * CAP))),
                            ("30 % fewer notes: a lower line for walls", max(run(awake=140)))):
            print(f"{worst / 60:5.1f} min  {name}")
        assert 1200 * 30 < CAP
