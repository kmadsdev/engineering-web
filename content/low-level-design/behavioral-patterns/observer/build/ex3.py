# Exercise 3: a test that finds forgotten listeners.
# Run: python3 ex3.py
from step3 import OneRound

def leaks(ice, open_window, times=100):
    """Opens and closes a window. Whoever forgets to leave makes the sheet longer."""
    open_window(ice)()                       # once before counting: some things are only set up the first time
    before = len(ice.sheet)
    for _ in range(times):
        open_window(ice)()
    return (len(ice.sheet) - before) / times

def careful(ice):
    leaves = [ice.subscribe(lambda news: None), ice.subscribe(lambda news: None)]
    return lambda: [leave() for leave in leaves]

def forgetful(ice):
    leaves = [ice.subscribe(lambda news: None), ice.subscribe(lambda news: None)]
    return leaves[0]                         # the second handle is lost

for window in (careful, forgetful):
    print(f"{window.__name__:10} leaves {leaks(OneRound(), window):.0f} listeners behind each time")
