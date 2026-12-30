# A cloud disk of 100 GiB (gp2) gets a job that needs 3,000 operations a second for an hour. Run: python3 disk.py
def run(size_gib, demand=3000, work=3000 * 3600, credits=5_400_000):
    """Second by second. Returns the length of the job, the moment of the cliff, and the speed per second."""
    base, start, cliff, speed = max(100, 3 * size_gib), credits, None, []
    while work > 0:
        done = min(demand, credits + base, work)
        if done < min(demand, work) and cliff is None: cliff = len(speed)
        credits = min(start, credits + base - done)        # 3 credits per GiB come in every second
        work -= done
        speed.append(done)
    return len(speed), cliff, speed

if __name__ == "__main__":
    print("size GiB   always   3,000/s lasts   the hour of work takes   empty bucket is full after")
    for size in 100, 250, 500, 1000:
        seconds, cliff, _ = run(size)
        base = max(100, 3 * size)
        lasts = f"{5_400_000 / (3000 - base):,.0f} s" if base < 3000 else "for ever"
        print(f"{size:8}{base:7}/s{lasts:>16}{seconds / 3600:19.2f} h{5_400_000 / base / 3600:23.1f} h")
    seconds, cliff, _ = run(100)
    assert cliff == 5_400_000 / 2700 and seconds == 18_000
    print(f"100 GiB: the cliff comes at {cliff} s, then {3000 * 3600 - 3000 * cliff:,} operations are left at 300/s = {(3000 * 3600 - 3000 * cliff) // 300:,} s")
