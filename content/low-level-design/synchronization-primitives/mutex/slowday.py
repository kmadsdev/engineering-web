"""A lock that's held during a call to another service, on a good and on a bad day. Run: python3 slowday.py"""
EVERY, THREADS = 20, 200                       # ms between two requests (50 a second), threads of the server

def day(call_ms, seconds, one_at_a_time):
    """Each request needs one thread until its call is back. Returns threads in use at each second, and the refused ones."""
    ends, free_at, refused, used = [], 0, 0, []
    for now in range(0, seconds * 1000, EVERY):
        ends = [end for end in ends if end > now]
        if len(ends) == THREADS: refused += 1
        else:
            free_at = (max(now, free_at) if one_at_a_time else now) + call_ms
            ends.append(free_at)
        if now % 1000 == 0: used.append(len(ends))
    return used, refused

if __name__ == "__main__":
    print("threads in use after            1 s   2 s   3 s   4 s   5 s  60 s   refused in 10 minutes")
    for call in (5, 500):
        for inside in (True, False):
            used, refused = day(call, 600, inside)
            print(f"call {call:3} ms, {'inside ' if inside else 'outside'} the lock:", "".join(f"{used[s]:6}" for s in (1, 2, 3, 4, 5, 60)),
                  f"{refused:8,} of {600_000 // EVERY:,} = {refused / (600_000 // EVERY):.0%}")
    used, refused = day(500, 600, True)
    grows = 1000 / EVERY - 1000 / 500          # 50 come, 2 go
    assert grows == 48 and 4 < THREADS / grows < 4.2 and used[4] < THREADS == used[5]
    assert abs(refused / 30_000 - grows / 50) < 0.01
    assert day(500, 60, False)[0][30] == 25 == 50 * 500 / 1000        # rate times time
    print(f"by hand: 50 - 2 = {grows:.0f} more every second, {THREADS} / {grows:.0f} = {THREADS / grows:.1f} s until no thread is left, then {grows / 50:.0%} are refused")
