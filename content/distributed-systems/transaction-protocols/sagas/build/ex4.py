# Exercise 4: while trip 311 is under way, a new version of the program replaces the step "card" by "wallet".
import tempfile
import step3
import step4

PLANS = {"begin": ["hotel", "card", "flight", "email"], "begin v2": ["hotel", "wallet", "flight", "email"]}

class Versioned(step3.Saga):
    def run(self, turn=False):              # the first note of a trip says which plan it started with
        step3.PLAN = PLANS[self.log[0][1]]
        return super().run(turn)

for name, engine in ("new plan for all", step3.Saga), ("each its own plan", Versioned):
    with tempfile.TemporaryDirectory() as folder:
        companies = [step4.Company(folder, c, c == "flight") for c in ("hotel", "card", "wallet", "flight", "email")]
        old = step3.Saga(folder, 311, companies)
        old.write("trip", "begin")
        for step in "hotel", "card":        # here the old program is stopped
            old.call(step, "call", old.companies[step].do)
        step3.PLAN = PLANS["begin v2"]      # and the new one starts
        print(f"{name}: trip 311 {engine(folder, 311, companies).run()}")
        print("  " + ", ".join(f"{c.name} {c.state('trip-311/' + c.name)}" for c in companies))
