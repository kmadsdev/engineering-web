"""Step 2: a scheduler that carries the work away from dead servers."""
import random
from step1 import crashes, HOURS

RACKS, PER_RACK, CORES = 250, 40, 32        # one cell: 10,000 servers


class Cell:
    def __init__(self, seed=1):
        self.rng = random.Random(seed)
        self.free = [CORES] * (RACKS * PER_RACK)     # free cores of each server
        self.up = [True] * len(self.free)
        self.tasks = {}                              # (job, number) -> (server, cores)
        self.on = [set() for _ in self.free]         # server -> its tasks

    def place(self, task, cores, avoid=()):
        """Look at 20 servers that fit, take the fullest. Racks in `avoid` are out."""
        fits = []
        for _ in range(100_000):
            s = self.rng.randrange(len(self.free))
            if (self.up[s] and self.free[s] >= cores and s // PER_RACK not in avoid
                    and all(job != task[0] for job, _ in self.on[s])):    # never two of one job
                fits.append(s)
                if len(fits) == 20:
                    break
        if not fits:
            return None
        s = min(fits, key=lambda x: self.free[x])
        self.free[s] -= cores
        self.tasks[task] = (s, cores)
        self.on[s].add(task)
        return s

    def crash(self, s):
        """The server is gone. Return the tasks that lost their place."""
        self.up[s] = False
        lost = [(t, self.tasks.pop(t)[1]) for t in sorted(self.on[s])]
        self.on[s].clear()
        self.free[s] = CORES
        return lost


if __name__ == "__main__":
    cell = Cell()
    for n in range(40_000):
        cell.place((n // 40, n % 40), 4)             # 1,000 jobs, 160,000 of 320,000 cores
    moved, broken, most = 0, [], 0
    for hour in crashes(random.Random(3), servers=RACKS * PER_RACK):
        while broken and broken[0][0] <= hour:       # repaired after two days
            cell.up[broken.pop(0)[1]] = True
        s = cell.rng.choice([i for i, up in enumerate(cell.up) if up])
        for task, cores in cell.crash(s):
            cell.place(task, cores)
            moved += 1
        broken.append((hour + 48, s))
        most = max(most, len(broken))
    print(f"tasks at the start: 40,000, tasks after one year: {len(cell.tasks):,}")
    print(f"tasks that were moved: {moved:,}")
    print(f"most servers in repair at once: {most} of {len(cell.up):,}")
    assert len(cell.tasks) == 40_000 and all(cell.up[s] for s, _ in cell.tasks.values())
