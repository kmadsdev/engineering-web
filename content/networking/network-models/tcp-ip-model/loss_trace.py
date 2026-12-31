# Who knows what while one of 30 packets gets lost. Run: python3 loss_trace.py
# Model: 100 ms one way, 1 Gbit/s, 14 routers at equal distances, 10 packets first, then 20.
# Every acknowledgment is sent at once. Left out: what the sender sends after 400 ms besides packet 17.
import heapq

SIZE, ONE_WAY, WIRE = 1448, 100.0, 1538 * 8 / 1e6           # bytes, ms, ms per packet at 1 Gbit/s
events, order = [], 0
shelf, program, copies = set(), 0, set()                    # kernel and program of the receiver, kernel of the sender
dropped, log = 0, []


def at(time, what, number):
    global order
    order += 1
    heapq.heappush(events, (time, order, what, number))


def send(time, numbers):
    for i, number in enumerate(numbers):
        copies.add(number)
        lost = number == 17 and time < 300
        at(time + i * WIRE + (ONE_WAY * 7 / 15 if lost else ONE_WAY), "drop" if lost else "arrive", number)


def note(time, words):
    held = sorted(shelf)
    log.append((round(time), words, f"{len(copies)} copies", f"{dropped} dropped", f"{len(held) * SIZE:,} bytes", f"1-{program}" if program else "nothing"))


send(0, range(1, 11))
note(0, "packets 1 to 10 leave")
acks = 0
while events:
    time, _, what, number = heapq.heappop(events)
    if what == "drop":
        dropped += 1
        note(time, "router 7 drops 17")
    elif what == "arrive":
        shelf.add(number)
        first = program + 1
        while program + 1 in shelf:
            program += 1
            shelf.discard(program)
        at(time + ONE_WAY, "ack", (program, number))
        if number in (10, 30):
            note(time, "1 to 10 arrive" if number == 10 else "11 to 16 and 18 to 30 arrive")
        if number == 17:
            note(time, f"17 arrives, {program - first + 1} packets go up at once")
            assert (program - first + 1) * SIZE == 20272
    else:
        up_to, just = number
        copies = {n for n in copies if n > up_to}
        if just == 10:
            send(time, range(11, 31))
            note(time, "10 confirmed, 11 to 30 leave")
        if just == 20 and up_to == 16:                      # the third one behind the gap
            send(time, [17])
            note(time, "three behind the gap: 17 again")
        if up_to == 30:
            note(time, "all 30 confirmed")
print(f"{'ms':>4} {'day':>4}  {'what happens':42}{'sender keeps':14}{'router 7':11}{'receiver holds':16}program has")
for time, words, kept, router, held, has in log:
    print(f"{time:4} {time / 20:4.0f}  {words:42}{kept:14}{router:11}{held:16}{has}")
assert [row[0] for row in log] == [0, 100, 200, 247, 300, 400, 500, 600] and 13 * SIZE == 18824
