"""The answers to exercises 1, 3, 4 and 5. It stands next to shop.py. Run: python3 answers.py"""
import shop
from shop import Cache, SlipCache, read, write_list, notepad

print("Exercise 1")
cache = Cache(seconds=30)
read(cache, 88121)
write_list(88121, 49)
for shop.now in (1, 59, 60):
    print(f"  second {shop.now:2}: the customer pays {read(cache, 88121)}")

print("Exercise 3")
class EndingSlips(SlipCache):
    ends = {}
    def slip(self, key):
        if shop.now >= self.ends.get(key, 0): self.slips.pop(key, None)   # the old slip has ended
        number = super().slip(key)
        if number: self.ends[key] = shop.now + 3                          # a new one counts for 3 s
        return number
for kind in (SlipCache, EndingSlips):
    shop.now, shop.walks, cache = 100, 0, kind(seconds=60)
    cache.slip(88121)                   # Ana takes slip 7001 and goes home
    for shop.now in (101, 104, 105, 106): read(cache, 88121)
    print(f"  {kind.__name__:11} 4 customers, {shop.walks} walks")

print("Exercise 4")
write_list(88121, 49)                   # Clara: the list
write_list(88121, 45)                   # her partner: the list
notepad[88121] = 45                     # her partner: the notepad
notepad[88121] = 49                     # Clara was held up: the notepad
print("  list", shop.ask(88121), "  notepad", notepad[88121])

print("Exercise 5")
class VersionCache:
    def __init__(self): self.notes = {}
    def set(self, key, value, version):
        if key in self.notes and self.notes[key][1] > version: return "refused"
        self.notes[key] = (value, version)
        return "stored"
second_list = (59, 7)                   # price and version. The first list already has (49, 8)
slips, versions = SlipCache(seconds=60), VersionCache()
slips.delete(88121)                     # Clara crosses out the note
versions.set(88121, None, 8)            # or she leaves a marker: version 8, no price
slip = slips.slip(88121)                # only now Ben starts, so his slip is valid
print("  second list still has 59, slip:   ", slips.set(88121, second_list[0], slip))
print("  second list still has 59, version:", versions.set(88121, *second_list))
second_list = (49, 8)                   # 20 ms later
print("  second list has 49,       version:", versions.set(88121, *second_list))
