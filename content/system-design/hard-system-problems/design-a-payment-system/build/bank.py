# The bank on the other side of the river. It says yes or no, and now and then nothing at all.
import random

class Silence(Exception): pass              # the boat didn't come back

class Bank:
    def __init__(self, silent=0.01, seed=88):
        self.dice, self.silent = random.Random(seed), silent
        self.answers = {}                   # slip number -> yes, no or canceled
        self.file = []                      # what the bank really moved: (number, cents)
        self.water = []                     # slips that are still on their way

    def pay(self, number, cents):
        fate = self.dice.random()
        if fate < self.silent * 0.3: raise Silence              # 3 of 10: the slip sank
        if fate < self.silent * 0.5:                            # 2 of 10: it will arrive later
            self.water.append((number, cents)); raise Silence
        answer = self.receive(number, cents)
        if fate < self.silent: raise Silence                    # 5 of 10: the answer sank
        return answer

    def receive(self, number, cents):
        if number not in self.answers:                          # the same number is never paid twice
            self.answers[number] = "yes" if self.dice.random() < 0.9 else "no"
            if self.answers[number] == "yes": self.file.append((number, cents))
        return self.answers[number]

    def land(self):                                             # the late boats arrive
        while self.water: self.receive(*self.water.pop())

    def ask(self, number): return self.answers.get(number, "never seen")

    def cancel(self, number, cents):                            # "if it still comes, don't pay it"
        if self.ask(number) == "yes": self.file.append((number, -cents))
        self.answers[number] = "canceled"
        return "canceled"
