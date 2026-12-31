"""What readers of the output topic have received while the job crashes at 10:00:17. Run: python3 visible.py
463 gifts/s, a checkpoint every 10 s that's complete after 1.6 s, back after 2 s, then at most 1,852 gifts/s. All set."""
RATE, FAST, EVERY, DONE, CRASH, BACK, STEP = 463, 1852, 10.0, 1.6, 17.0, 19.0, 0.1

def film(until=40.0):
    rows, place, raw, committed, note, pending = [], 0.0, 0.0, 0.0, 0.0, None
    for i in range(round(until / STEP) + 1):
        t = round(i * STEP, 1)
        if t == CRASH:
            pending = None
        if t == BACK:
            place = note                                         # the source is set back, the topic isn't
        if t < CRASH or t >= BACK:
            if t and t % EVERY == 0:
                pending = (round(t + DONE, 1), place)
            if pending and pending[0] == t:
                note = committed = pending[1]
        rows.append((t, RATE * t, raw, committed))
        if t < CRASH or t >= BACK:
            step = min(RATE * (t + STEP) - place, FAST * STEP)
            place, raw = place + step, raw + step
    return rows

if __name__ == "__main__":
    rows = film()
    print("second   thrown in   read_uncommitted   read_committed")
    for t, real, raw, committed in rows:
        if t in (0, 10, 11.5, 11.6, 16.9, 19, 21.5, 21.6, 22, 25, 31.6, 40):
            print(f"{t:6}   {real:9,.0f}   {raw:16,.0f}   {committed:14,.0f}")
    extra = rows[-1][2] - rows[-1][1]
    print(f"too many for good: {extra:,.0f} = 463/s x 7 s")
    assert abs(extra - 463 * 7) < 1 and all(c <= r + 1e-6 for _, r, _, c in rows)
    waits = [t - c / RATE for t, _, _, c in rows if 11.6 <= t < CRASH or t > 31.6]
    print(f"a gift is visible {DONE} to {EVERY + DONE:.1f} s after it was thrown in, {EVERY / 2 + DONE:.1f} s in the mean")
