# Exercise 1: once(). The listener hears one piece of news and leaves.
# Run: python3 ex1.py
from step3 import OneRound

def once(ice, call):
    def first(news):
        leave()                              # first leave, then work: if call fails, it's gone all the same
        call(news)
    leave = ice.subscribe(first)
    return leave                             # who wants to leave before the first news can do so

ice, heard = OneRound(), []
once(ice, lambda news: heard.append(("Nadja", news)))
ice.subscribe(lambda news: heard.append(("Imre", news)))
early = once(ice, lambda news: heard.append(("Agda", news)))
early(); early()
ice.set("carries"); ice.set("closed")
print(heard)
assert heard == [("Nadja", "carries"), ("Imre", "carries"), ("Imre", "closed")]
