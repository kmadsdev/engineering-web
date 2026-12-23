"""The queue behind a post with 20 million followers. Run: python3 backlog.py
Ten workers. Each sends 100 copies at once and has the answer after 10 ms. 116 ordinary posts a second need 200 copies each."""
import heapq
SPEED, ORDINARY = 100_000, 10e6 * 200 / 86_400
PEAK = ORDINARY * 2.94

def simulate(mode, load, seconds, lua=20_000_000):
    """Hands out batches. Returns [(posted at, last copy made at)] of the ordinary posts, and the end of Lua's copies."""
    step = 200 / load; free = [0.0] * 10        # when each worker is free again
    batches = lua // 100 if mode != "poster" else 1; lua_end = 0
    def work(ready):
        end = max(heapq.heappop(free), ready) + 0.010; heapq.heappush(free, end); return end
    if mode != "two lanes":                     # everything of Lua's lies in front, or it's one batch for 54 servers
        for _ in range(batches): lua_end = work(0)
        batches = 0
    out = []
    for i in range(1, int(seconds / step) + 1):
        t = i * step
        while batches and free[0] < t: lua_end = work(0); batches -= 1      # her lane only fills the gaps
        out.append((t, max(work(t), work(t))))
    while batches: lua_end = work(0); batches -= 1
    return out, lua_end

if __name__ == "__main__":
    print("ordinary posts go first, a large one gets what they leave")
    print("until the last follower has it   nothing else to do   average day   at the peak")
    for f in (10_000, 100_000, 1_000_000, 20_000_000):
        print(f"{f:14,} followers {f / SPEED:20,.3f} s {f / (SPEED - ORDINARY):12,.3f} s {f / (SPEED - PEAK):11,.3f} s")
    print("\nLua posts at 0 s, Ana one second later, on an average day")
    for mode in ("one line", "two lanes", "poster"):
        out, lua = simulate(mode, ORDINARY, 300)
        ana = min(out, key=lambda x: abs(x[0] - 1)); late = [t for t, end in out if end - t > 1]
        print(f"{mode:10} Ana's last copy {ana[1]:8.3f} s   Lua's last copy {lua:9.4f} s   posts that wait over 1 s: {len(late):,}")
        if mode == "one line":
            assert abs(ana[1] - (1 + (20e6 + ORDINARY * 1 - SPEED * 1) / SPEED)) < 0.05      # by hand: 200.2 s
            assert abs(max(late) - 20e6 / (SPEED - ORDINARY)) < 2                               # by hand: the line is gone after 260 s
    print(f"\nthe line of posts is gone after {20e6 / (SPEED - ORDINARY):.0f} s on an average day, {20e6 / (SPEED - PEAK):.0f} s at the peak")
