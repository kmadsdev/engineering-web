# Step 5: a cancellation that fails is tried again, and after five tries it lands on a list for a person.
import sys
import tempfile
import step3
import step4

class Card(step4.Company):
    bad = 0                                 # how many refunds in a row will fail
    def undo(self, key):
        if self.bad > 0:
            self.bad -= 1
            return "try later"
        return super().undo(key)

class Saga(step3.Saga):
    open_notes = step3.Saga.open_notes + ("try later", "stuck")
    tries, waits = 5, None                  # waits: the seconds that a real engine would sleep

    def give_back(self, step):
        self.waits = []
        for n in range(self.tries):
            if self.call(step, "undo", self.companies[step].undo) == "undone":
                return
            self.waits.append(min(2 ** n, 100))
        self.write(step, "stuck")           # and the next company gets its turn all the same

    def close(self):
        if any(self.last(step) == "stuck" for step in step3.PLAN):
            self.write("trip", "a person has to look")
            return "a person has to look"
        return super().close()

if __name__ == "__main__":
    for bad in 2, 9:
        with tempfile.TemporaryDirectory() as folder:
            companies = [(Card if name == "card" else step4.Company)(folder, name, name == "flight") for name in step3.PLAN]
            companies[1].bad = bad
            print(f"the next {bad} refunds fail")
            for who in ("engine", "person, next morning"):
                saga = Saga(folder, 311, companies)
                if saga.last("trip") != "undone":
                    print(f"  {who}: trip 311 {saga.run()}, hotel {saga.last('hotel')}, card {saga.last('card')}")
