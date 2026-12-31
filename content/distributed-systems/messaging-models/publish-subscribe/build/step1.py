# Step 1: a list of who wants what. The sender names a subject and never a receiver.
class Shop:
    def __init__(self):
        self.wants = {}                                  # subject -> the people who asked for it

    def subscribe(self, name, subject):
        people = self.wants.setdefault(subject, [])
        if name not in people:
            people.append(name)

    def who(self, subject):
        return list(self.wants.get(subject, []))

    def call_out(self, subject, issue, present):         # nothing is kept: who isn't there hears nothing
        return [name for name in self.who(subject) if name in present]

if __name__ == "__main__":
    shop = Shop()
    for name in ("Kwame", "June", "Tove"):
        shop.subscribe(name, "crime.night-train")
    shop.subscribe("Kwame", "sea.captain-moss")
    print("night-train 17 is heard by ", shop.call_out("crime.night-train", 17, present=["Kwame", "June"]))
    print("captain-moss 40 is heard by", shop.call_out("sea.captain-moss", 40, present=["Kwame", "June"]))
    print("potato-king 1 is heard by  ", shop.call_out("funny.potato-king", 1, present=["Kwame", "June"]))
