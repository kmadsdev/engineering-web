# Step 1: a socket table. Boards with four-part labels, desks that wait for new players.
# Run: python3 step1.py
class Table:
    def __init__(self):
        self.boards = {}                  # label -> list of what arrived on this connection
        self.desks = {}                   # (place, desk) -> new boards that nobody has fetched yet
        self.tickets = {}                 # number -> label, or the desk itself: the descriptors

    def label(self, src, sport, dst, dport):
        return (src, sport, dst, dport)

    def ticket(self, thing):
        n = 3                             # 0, 1 and 2 are taken: input, output, errors
        while n in self.tickets: n += 1   # the lowest free number, as in Unix
        self.tickets[n] = thing
        return n

    def listen(self, place, desk):
        if (place, desk) in self.desks: raise OSError("EADDRINUSE")
        self.desks[place, desk] = []
        return self.ticket((place, desk))

    def arrive(self, src, sport, dst, dport, words, new=False):
        label = self.label(src, sport, dst, dport)
        if label in self.boards:                          # 1. a board with this label
            self.boards[label].append(words)
            return "on a board"
        if new and (dst, dport) in self.desks:            # 2. a desk, only for a new game
            self.boards[label] = [words]
            self.desks[dst, dport].append(label)
            return "new board"
        return "no such game (RST)"                       # 3. nobody

    def accept(self, ticket):
        desk = self.tickets.get(ticket)
        if desk not in self.desks: raise OSError("EINVAL")      # not the ticket of a desk
        if not self.desks[desk]: raise OSError("EAGAIN")        # nobody waits
        return self.ticket(self.desks[desk].pop(0))

    def close(self, ticket):
        thing = self.tickets.pop(ticket)
        for label in [thing] + self.desks.pop(thing, []):       # a desk takes its unfetched boards along
            self.boards.pop(label, None)

def opened(table):                        # one desk, three games of Miriam, one of Turin
    desk = table.listen("Ansgar", 443)
    for place, game in ("Cork", 4), ("Cork", 5), ("Cork", 6), ("Turin", 12):
        table.arrive(place, game, "Ansgar", 443, "shall we play?", new=True)
    while table.desks["Ansgar", 443]: table.accept(desk)
    return table

if __name__ == "__main__":
    t = opened(Table())
    print("card from Turin, game 12:", t.arrive("Turin", 12, "Ansgar", 443, "22 to 18"))
    print("Bergen asks for a game:  ", t.arrive("Bergen", 1, "Ansgar", 443, "shall we play?", new=True))
    print("ticket for that board:   ", t.accept(3))
    print("card from Turin, game 99:", t.arrive("Turin", 99, "Ansgar", 443, "9 to 14"))
    print("a new game at desk 80:   ", t.arrive("Bergen", 2, "Ansgar", 80, "shall we play?", new=True))
    for n, thing in sorted(t.tickets.items()):
        print(f"  ticket {n}  {thing}  {t.boards.get(thing, 'the desk itself')}")
