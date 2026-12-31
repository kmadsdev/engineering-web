# Exercise 1: the publisher wants to hear when nobody takes a series.
from step3 import PatternShop

class TellingShop(PatternShop):
    def publish(self, subject, issue):
        copies = super().publish(subject, issue)
        if copies == 0:
            print(f"back to the publisher: nobody here takes {subject}")
        return copies

shop = TellingShop()
shop.subscribe("June", "crime.night-train")
shop.publish("funny.potato-king", 1)
shop.subscribe("museum", "*.*")
print("copies of potato-king 2:", shop.publish("funny.potato-king", 2))
