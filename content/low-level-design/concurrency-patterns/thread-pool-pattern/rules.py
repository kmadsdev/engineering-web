# Asks Java's ThreadPoolExecutor what it does in 144 small settings, and compares it with two models.
# Run: python3 rules.py     (starts Rules.java, needs Java 21 or newer)
import jrun


def model(core, most, limit, tasks, threads_first=False):
    said, tray, threads = "", [], 0
    for task in range(1, tasks + 1):
        if threads < (most if threads_first else core):
            said, threads = said + "T", threads + 1
        elif len(tray) < limit:
            said = said + "q"
            tray.append(task)
        elif threads < most:
            said, threads = said + "T", threads + 1
        else:
            said += "x"
    return (said + " " + "".join(map(str, tray))).strip()


answers = {tuple(map(int, line.split()[:4])): " ".join(line.split()[4:]) for line in jrun.run(["Rules.java"]).stdout.splitlines()}
assert len(answers) == 6 * 4 * 6
java = sum(model(*setting) == said for setting, said in answers.items())
guess = sum(model(*setting, threads_first=True) == said for setting, said in answers.items())
print(f"settings tried                                {len(answers)}")
print(f"'core, then queue, then more threads' is right {java} times")
print(f"'all threads first, then the queue' is right   {guess} times")
print("\n6 tasks, all still running      task 1  2  3  4  5  6   then from the queue")
for core, most, limit in (1, 3, 2), (3, 3, 2), (1, 1, 2), (1, 3, 0), (1, 3, 3):
    said = answers[core, most, limit, 6].split()
    words = "  ".join(said[0])
    print(f"core {core}, maximum {most}, queue {limit}            {words}   {' '.join(said[1]) if len(said) > 1 else 'nobody'}")
print("T = gets a new thread at once, q = waits in the queue, x = refused")
