# step3.py: the cards. One class per state, and only the card on top is asked.
import sys
from abc import ABC, abstractmethod
from inspect import isabstract
from step1 import EVENTS, play, wait_text

class Card(ABC):                       # six questions that every card has to answer
    @abstractmethod
    def open(self): ...
    @abstractmethod
    def ready(self): ...
    @abstractmethod
    def close(self): ...
    @abstractmethod
    def lost(self): ...
    @abstractmethod
    def bye(self): ...
    @abstractmethod
    def timer(self): ...

def stay(self):                        # "I heard it, and nothing changes": written down, not forgotten
    return self, ""

class Off(Card):
    ready = close = lost = bye = timer = stay
    def open(self):  return Opening(0), "dial"

class Opening(Card):
    def __init__(self, failed): self.failed = failed
    open = stay
    def ready(self): return Open(), "show"
    def close(self): return Closing(), "say bye"
    def lost(self):  return Waiting(self.failed + 1), wait_text(self.failed + 1)
    def bye(self):   return Off(), "show busy"
    timer = lost

class Open(Card):
    open = ready = timer = stay
    def close(self): return Closing(), "hide, say bye"
    def lost(self):  return Waiting(1), "hide, " + wait_text(1)
    def bye(self):   return Off(), "hide"

class Closing(Card):
    open = ready = close = stay
    def lost(self):  return Off(), ""
    bye = timer = lost

class Waiting(Card):
    def __init__(self, failed): self.failed = failed
    ready = lost = bye = stay
    def open(self):  return Opening(self.failed), "dial"
    def close(self): return Off(), "stop"
    timer = open

for card in Card.__subclasses__():     # at the start of the program, not at night
    if isabstract(card):
        raise TypeError(f"{card.__name__} has no answer to: {', '.join(sorted(card.__abstractmethods__))}")

class Cards:
    def __init__(self):
        self.top = Off()

    @property
    def state(self):
        return type(self.top).__name__.upper()

    def handle(self, event):
        self.top, action = getattr(self.top, event)()
        return action

if __name__ == "__main__":
    play(Cards(), sys.argv[1:] or ["open", "close", "ready", "bye"])
