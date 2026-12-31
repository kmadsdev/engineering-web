# Exercise 3: two cures for step 1. Which one saves the user more?
from step1 import WishDesk, WishFile, WishRepository, WishService, open_desk
from step2 import SHALLOW, SHALLOW_TOLD, count, show

show("step 1", count(SHALLOW, SHALLOW_TOLD))

without = [thing for thing in SHALLOW if thing not in (WishService, WishDesk, WishDesk.put, WishDesk.get)]
show("no layers", count(without + [WishRepository.save, WishRepository.find], SHALLOW_TOLD))

told = [rule for rule in SHALLOW_TOLD if "load" not in rule and "encoding" not in rule]
show("one door", count([open_desk, WishDesk.put, WishDesk.get, WishFile.flush, WishFile.close], told))
