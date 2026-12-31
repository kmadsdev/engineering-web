# One producer, one connection, two open requests: the first is refused, the second isn't. Run: python3 retry.py
WAY, COPY, WAIT = 0.3, 0.6, 100.0                      # ms: one way, copy to a follower and back, wait before a retry
BACK = 0.7                                             # until then only one copy is in sync, and the topic wants two

def play(numbered):
    log, seen, lines = [(4310, "created")], 0, []      # seen: the highest sequence number of this producer
    say = lambda t, text: lines.append((t, text))

    def broker(t, seq, name):                          # returns 0 or the error, and when the answer is back
        nonlocal seen
        if t < BACK:
            say(t, f"broker: {name} refused, error 19, only 1 copy in sync")
            return 19, t + WAY
        if numbered and seq != seen + 1:
            say(t, f"broker: {name} refused, error 45, number {seq} came, {seen + 1} is next")
            return 45, t + WAY
        seen = seq
        log.append((log[-1][0] + 1, name))
        say(t, f"broker: {name} stored at offset {log[-1][0]}")
        return 0, t + COPY + WAY

    say(0.0, "producer: sends paid" + ", number 1" * numbered)
    say(1.0, "producer: sends canceled" + ", number 2" * numbered)
    _, paid_back = broker(0.0 + WAY, 1, "paid")
    error, canceled_back = broker(1.0 + WAY, 2, "canceled")
    again = paid_back + WAIT
    say(again, "producer: sends paid again" + ", alone" * numbered)
    _, paid_done = broker(again + WAY, 1, "paid")
    say(paid_done, "producer: paid is confirmed")
    if error:
        again = max(canceled_back + WAIT, paid_done)   # numbered batches are sent again one by one
        say(again, "producer: sends canceled again")
        _, canceled_back = broker(again + WAY, 2, "canceled")
    say(canceled_back, "producer: canceled is confirmed")
    return sorted(lines, key=lambda line: line[0]), log

if __name__ == "__main__":
    for numbered, title in ((False, "enable.idempotence=false"), (True, "enable.idempotence=true")):
        lines, log = play(numbered)
        print(title)
        for t, text in lines:
            print(f"{t:>7.1f} ms  {text}")
        print("  the log:   " + ", ".join(f"{offset} {name}" for offset, name in log) + "\n" * (not numbered))
        assert [name for _, name in log][1:] == (["paid", "canceled"] if numbered else ["canceled", "paid"])
