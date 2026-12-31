# The parent calls its own method: whose version runs, for a child and for a wrapper?
#   python3 own_calls.py        all three
class Duck:
    def sound(self): return "quack"
    def greet(self): return f"{self.sound()}, I'm here"     # calls itself

class LoudChild(Duck):
    def sound(self): return "QUACK"

class LoudWrapper:
    def __init__(self, duck): self.duck = duck
    def sound(self): return "QUACK"
    def greet(self): return self.duck.greet()               # the duck inside knows no wrapper

class AskingDuck:
    def __init__(self, voice): self.voice = voice           # the voice is a part, and it's named
    def greet(self): return f"{self.voice()}, I'm here"

if __name__ == "__main__":
    for name, duck in (("child", LoudChild()), ("wrapper", LoudWrapper(Duck())),
                       ("voice as a part", AskingDuck(lambda: "QUACK"))):
        print(f"{name:16} {duck.greet()}")
