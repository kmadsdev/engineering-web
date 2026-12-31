# What the compiler makes of an async function: the real one beside a class written by hand. Run: python3 machine.py
import dis
import sys
import types


@types.coroutine
def ask(question):                       # the smallest thing that one can await: hands out a question, comes back with the answer
    return (yield question)


async def greeting(number):
    user = await ask(f"user {number}")
    orders = await ask(f"orders of {user}")
    return f"{user}: {len(orders)} orders"


class Greeting:                          # the same function as a state number and the variables that survive
    def __init__(self, number):
        self.state, self.number = 0, number

    def send(self, answer):
        if self.state == 0:
            self.state = 1
            return f"user {self.number}"
        if self.state == 1:
            self.user = answer
            self.state = 2
            return f"orders of {self.user}"
        if self.state == 2:
            orders = answer
            self.state = -1
            raise StopIteration(f"{self.user}: {len(orders)} orders")
        raise RuntimeError("this ticket has already been handed in")


def play(machine, look):
    answers, answer, rows = {"user 42": "Nikolaj", "orders of Nikolaj": [5018]}, None, []
    while True:
        try:
            question = machine.send(answer)
        except StopIteration as end:
            return rows + [("returns", end.value, "")]
        rows.append(("waits for", question, look(machine)))
        answer = answers[question]


real = play(greeting(42), lambda c: f"byte {c.cr_frame.f_lasti:3}, {c.cr_frame.f_locals}")
hand = play(Greeting(42), lambda m: f"state {m.state}, {({k: v for k, v in vars(m).items() if k != 'state'})}")
if __name__ == "__main__":
    if len(sys.argv) > 1:
        print("Python", sys.version.split()[0])
        on = False
        for i in dis.get_instructions(greeting):
            on = on or i.opname == "GET_AWAITABLE"
            if on:
                print(f"byte {i.offset:3}  {greeting.__code__.co_code[i.offset]:02x} {greeting.__code__.co_code[i.offset + 1]:02x}  {i.opname:28} {i.argrepr}")
            if i.opname == "STORE_FAST":
                break
    else:
        for kind, rows in ("async def", real), ("by hand", hand):
            for step, what, state in rows:
                print(f"{kind:10} {step} {what!r:24} {state}")
        assert [row[:2] for row in real] == [row[:2] for row in hand]
