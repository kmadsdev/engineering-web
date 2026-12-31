# Exercise 1: 2,000 commits a second, each waits 91.8 ms for Frankfurt, and the pool has 100 connections. Is that enough?
def answer(commits, wait_ms, pool): return commits * wait_ms / 1000, pool * 1000 / wait_ms

if __name__ == "__main__":
    needed, possible = answer(2_000, 91.8, 100)
    print(f"open at once: {needed:.0f}, so 100 connections aren't enough. They do {possible:,.0f} commits a second")
    assert (round(needed), round(possible)) == (184, 1089)
