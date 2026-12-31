# Exercise 1: F1 was away. Is it faster to catch up, or to copy everything again?
write, replay, copy, data = 10, 50, 200, 2_000_000           # MB/s, MB/s, MB/s, MB
def catch_up(backlog): return backlog / (replay - write)    # while F1 replays, L goes on writing
anew = data / copy + catch_up(data / copy * write)
print(f"copy again: {anew / 3600:.1f} h")
for hours in (1, 6, 13, 14, 24):
    t = catch_up(hours * 3600 * write)
    print(f"away for {hours:>2} h: {hours * 36:>4} GB of log, caught up after {t / 3600:.1f} h", "-> catch up" if t < anew else "-> copy again")
print(f"the border: {anew * (replay - write) / write / 3600:.1f} h")
