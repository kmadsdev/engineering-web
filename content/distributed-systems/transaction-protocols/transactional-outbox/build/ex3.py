# Exercise 3: the receiver forgets numbers after some days. Which copies does it take for new?
def receiver(arrivals, keep):                   # arrivals: (day, number)
    seen, done = {}, []
    for day, number in arrivals:
        seen = {n: d for n, d in seen.items() if day - d <= keep}
        if number not in seen:
            done.append((day, number))
        seen.setdefault(number, day)
    return done

if __name__ == "__main__":
    copies = [(0, 7001), (0, 7001), (3, 7001), (9, 7001)]     # a restart, a slow weekend, a replay of last week
    for keep in (1, 7, 30):
        done = receiver(copies, keep)
        print(f"numbers kept {keep:2} days: the work is done on day", ", ".join(str(d) for d, _ in done))
