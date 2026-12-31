# Step 2: a box for each customer. Now the shop keeps the copy for the one who isn't there.
from collections import deque
from step1 import Shop

class BoxShop(Shop):
    def __init__(self):
        super().__init__()
        self.boxes = {}

    def subscribe(self, name, subject):
        super().subscribe(name, subject)
        self.boxes.setdefault(name, deque())             # empty: nothing from before this day

    def publish(self, subject, issue):
        names = self.who(subject)
        for name in names:
            self.boxes[name].append((subject, issue))    # one copy per box
        return len(names)

    def collect(self, name):                             # oldest first, then the box is empty
        box = self.boxes[name]
        return [box.popleft() for _ in range(len(box))]

def show(issues):
    return ", ".join(f"{subject.split('.')[-1]} {issue}" for subject, issue in issues) or "nothing"

if __name__ == "__main__":
    shop = BoxShop()
    for name in ("Kwame", "June", "Halloran"):
        shop.subscribe(name, "crime.night-train")
    print("17 goes into", shop.publish("crime.night-train", 17), "boxes")
    print("June takes  ", show(shop.collect("June")))
    shop.subscribe("Tove", "crime.night-train")
    print("18 goes into", shop.publish("crime.night-train", 18), "boxes")
    for name in ("June", "Tove", "Halloran"):
        print(f"{name:8} takes {show(shop.collect(name))}")
