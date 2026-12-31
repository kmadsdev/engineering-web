# Exercise 2: a relay that notes gaps and comes back to them, but not forever. Times in minutes.
def reader(commits, looks, forget_after):       # commits: number -> minute in which it becomes visible, None = never
    bookmark, gaps, got = 7000, {}, []
    for now in looks:
        visible = {n for n, at in commits.items() if at is not None and at <= now}
        for n in sorted(gaps):
            if now - gaps[n] >= forget_after:
                del gaps[n]                     # from here on nobody will ever look for it
            elif n in visible:
                got.append(n); del gaps[n]
        for n in sorted(v for v in visible if v > bookmark):
            gaps.update({g: now for g in range(bookmark + 1, n)})
            got.append(n); bookmark = n
    return got, sorted(gaps)

if __name__ == "__main__":
    for name, commits in (("7001 comes after 40 minutes", {7001: 40, 7002: 1}), ("7001 comes after 80 minutes", {7001: 80, 7002: 1}),
                          ("7001 was rolled back", {7001: None, 7002: 1})):
        got, gaps = reader(commits, range(0, 121, 10), forget_after=60)
        print(f"{name}: read {got}, still looking for {gaps}")
