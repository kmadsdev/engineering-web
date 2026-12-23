# Step 2: five readers. Each has its own bookmark, and none knows the others.
import json, os
import step1
from step1 import publish, read

class Reader:
    def __init__(self, name, team, work, wants=("OrderPlaced",)):
        self.name, self.team, self.work, self.wants = name, team, work, wants
        self.file = os.path.join(step1.FOLDER, name + ".bookmark")

    def bookmark(self):
        if not os.path.exists(self.file):
            return 0                       # our choice: a new reader starts at the beginning
        with open(self.file) as f:
            return json.load(f)["next"]

    def move(self, number):
        with open(self.file + ".new", "w") as f:
            json.dump({"next": number, "team": self.team, "wants": self.wants}, f)
        os.replace(self.file + ".new", self.file)      # the old bookmark or the new one, never half of it

    def run(self):
        for number, event in read(self.bookmark()):
            if event["type"] in self.wants:
                self.work(event)           # first the work ...
            self.move(number + 1)          # ... then the bookmark

def says(name, words):
    return lambda event: print(f"   {name:<12}{words} {event['data']['order']}")

readers = [Reader("receipts", "Messages", says("receipts", "mails the receipt of")),
           Reader("warehouse", "Logistics", says("warehouse", "packs")),
           Reader("loyalty", "Customers", says("loyalty", "adds points for")),
           Reader("analytics", "Data", says("analytics", "counts")),
           Reader("bestsellers", "Data", says("bestsellers", "updates the list with"))]

if __name__ == "__main__":
    for order in (8412907, 8412908):
        publish("OrderPlaced", order, customer=88213, cents=7900)
        print(order, "is published. The warehouse is away.")
        for reader in readers:
            if reader.name != "warehouse":
                reader.run()
    print("The warehouse is back, its bookmark says", readers[1].bookmark())
    readers[1].run()
