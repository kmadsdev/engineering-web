# Step 1: one line. Six pictures travel in turn, packet 40 comes late, and nothing may pass it.
# Run: python3 step1.py
TOTAL, PICTURES, PACE, ONE_WAY = 420, 6, 0.5, 100     # packets, pictures, ms from one packet to the next, ms of travel


def picture(n):
    return (n - 1) % PICTURES + 1                     # packets 1 2 3 4 5 6 7 hold pictures 1 2 3 4 5 6 1


def hand_out(arrived, line):
    """When does the program get each packet? Never before those ahead of it in the same line."""
    handed, latest = {}, {}
    for n in sorted(arrived):
        place = line(n)
        latest[place] = handed[n] = max(latest.get(place, 0), arrived[n])
    return handed


if __name__ == "__main__":
    arrived = {n: n * PACE + ONE_WAY for n in range(1, TOTAL + 1)}
    arrived[40] = 321.5                               # lost, and sent once more
    handed = hand_out(arrived, lambda n: "the only line")
    for n in (39, 40, 41, 42, 420):
        print(f"packet {n:3}, picture {picture(n)}: arrives at {arrived[n]:5.1f} ms, is handed out at {handed[n]:5.1f} ms,"
              f" waits {handed[n] - arrived[n]:5.1f}")
    print("complete, and waiting for packet 40:", sum(handed[n] > arrived[n] for n in arrived), "packets")
