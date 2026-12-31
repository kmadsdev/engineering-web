"""Step 1: count the steps of a job, for n guests and for twice as many."""

def every_pair(names):
    steps = 0
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            steps += 1
            if names[i] == names[j]:
                return steps
    return steps

if __name__ == "__main__":
    for n in (10, 100, 1000):
        steps = every_pair([f"guest {k}" for k in range(n)])
        assert steps == n * (n - 1) // 2
        twice = every_pair([f"guest {k}" for k in range(2 * n)])
        print(f"{n:>4} guests {steps:>7,} steps, twice as many {twice:>9,}   x {twice / steps:.3f}")
