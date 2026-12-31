# Exercise 4: the mark "only to customers". The neighbors notice the leak that Elder doesn't.
# Run: python3 answer4.py
from step2 import Net, show

class Marked(Net):
    def __init__(self, **more):
        super().__init__(**more)
        self.mark, self.travels = {}, {}                # the mark is the name of the village that set it

    def send(self, me, to, way):                        # downward or sideways: from here on only to customers
        mark = way and self.mark.get((me, way[1:]))
        self.travels[me, to] = mark or (me if self.role[me, to] != "provider" else None)
        super().send(me, to, way)

    def receive(self, me, to, way):
        mark, role = self.travels[me, to], self.role[to, me]
        if way and mark and (role == "customer" or role == "peer" and mark != me):
            print(f"{to} refuses '{', '.join(way)}' from its {role} {me}, the mark says {mark}")
            way = None
        elif way and role != "customer":
            self.mark[to, way] = mark or me
        super().receive(me, to, way)

net = Marked(leaker="Elder").claim("Fenn")
show(net, "The way to Fenn")
assert net.heard == Marked().claim("Fenn").heard                        # as if nobody leaked
assert Marked().claim("Arden").heard == Net().claim("Arden").heard      # honest news isn't touched
