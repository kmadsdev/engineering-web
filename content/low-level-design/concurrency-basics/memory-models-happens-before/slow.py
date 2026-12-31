# Three mornings in nanoseconds, computed from the set values of the page. Run: python3 slow.py
MINUTE = 50        # one minute of the scene
OWN = 0            # nobody else has a copy of the flag's line: a write lands at once
CLAIM = 100        # Fernanda's core has an old copy of the slip's line: it has to be crossed out first
FETCH = 50         # a line travels from one core to the other

def morning(release, acquire):
    slip = CLAIM                                            # both writes sit in the buffer at 0
    flag = max(slip, OWN) if release else OWN               # release: the flag waits until the slip has landed
    up = flag + FETCH                                       # the first answer that says "up"
    events = [(0, "both writes are in the buffer of Ginny's core"), (slip, "the slip lands, Fernanda's old copy is gone"), (flag, "the flag lands")]
    if release and not acquire:
        look = 0                                            # her core takes the second read first, it's nearer. It asks for the flag at 100
        events += [(look, "Fernanda's core reads the slip from its old copy: 0"), (up, "it gets the flag: up. It uses the 0")]
    elif up < slip: events += [(up, "Fernanda's core gets the flag: up. It reads the slip from its old copy: 0")]
    else: events += [(up, "Fernanda's core gets the flag: up. Only now it asks for the slip"), (up + FETCH, "it gets the slip: 42")]
    return events

if __name__ == "__main__":
    for name, words in (("the flag overtakes, no words", (False, False)), ("the early look, release only", (True, False)), ("release and acquire", (True, True))):
        print(name)
        for t, what in sorted(morning(*words), key=lambda e: e[0]): print(f"  {t:3} ns  {what}")
    assert morning(True, True)[-1] == (200, "it gets the slip: 42") and morning(False, False)[-1][0] == 50
