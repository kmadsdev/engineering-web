# Exercise 3: a mail that should go out in 96 hours lies in a queue that waits 1 hour for "done".
def mails(wait, patience):
    """A worker takes the task and holds it until its time has come. It says "done" only when it starts to send."""
    holders, hour = 1, patience
    while hour < wait:                               # no "done" yet, so the queue hands out one more copy
        holders, hour = holders + 1, hour + patience
    return holders                                   # each holder sends a mail at hour 96

if __name__ == "__main__":
    for patience in (1, 12, 48, 97):
        print(f"deadline {patience:2} h: {mails(96, patience):2} mails, and the work of a dead worker lies for up to {patience} h")
