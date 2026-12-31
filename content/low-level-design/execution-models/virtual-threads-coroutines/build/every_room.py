# Tries the room of step 2 with every set of up to four readers with up to three pauses each.
# Run: python3 every_room.py, or with a broken room: python3 every_room.py last, twice, or lost
import itertools
import sys

from step2 import Room


class LastFirst(Room):
    def next_task(self):
        return self.ready.pop()


class Twice(Room):                              # puts the second box into the line two times
    turns = 0

    def next_task(self):
        self.turns += 1
        task = self.ready.popleft()
        if self.turns == 2:
            self.ready.append(task)
        return task


class Lost(Room):                               # forgets the fourth box
    turns = 0

    def next_task(self):
        self.turns += 1
        if self.turns == 4 and len(self.ready) > 1:
            self.ready.popleft()
        return self.ready.popleft()


def try_one(kind, plan):
    room, log = kind(), []                      # log: (reader, step, minute, "from" which minute they could go on)
    room.clock_of = [0] * len(plan)

    def reader(who, pauses):
        for step in range(len(pauses) + 1):
            log.append((who, step, room.now, room.clock_of[who]))
            room.read(1)
            if step < len(pauses):
                room.clock_of[who] = room.now + pauses[step]
                yield pauses[step]
    for who, pauses in enumerate(plan):
        room.start(reader(who, pauses))
    room.run()
    for who, pauses in enumerate(plan):
        assert [e[1] for e in log if e[0] == who] == list(range(len(pauses) + 1)), "a step is missing or came twice"
    for i, (who, step, minute, since) in enumerate(log):
        assert minute >= since, "somebody went on before the book was there"
        others = [e[0] for e in log[:i] if e[2] >= since and e[0] != who]
        assert len(others) == len(set(others)), "%s: somebody was served twice while reader %d waited" % (plan, who)
    return len(log)


kinds = [p for n in range(4) for p in itertools.product((0, 2), repeat=n)]
room_of = {"last": LastFirst, "twice": Twice, "lost": Lost}[sys.argv[1]] if sys.argv[1:] else Room
sets = steps = 0
for size in range(5):
    for plan in itertools.product(kinds, repeat=size):
        try:
            steps += try_one(room_of, plan)
        except AssertionError as wrong:
            print("set", sets + 1, "fails.", wrong)
            sys.exit()
        sets += 1
print(format(sets, ","), "sets of readers,", format(steps, ","), "steps: all four promises hold")
