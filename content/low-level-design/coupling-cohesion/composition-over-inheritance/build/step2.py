# Step 2: every ability is a part, and a figure is a name with a few parts.
class Walk:
    ability = "walk"
    def run(self): return "walks"

class Fly:
    ability = "fly"
    def __init__(self, how="with wings"): self.how = how
    def run(self): return f"flies {self.how}"

class Swim:
    ability = "swim"
    def run(self): return "swims"

class Shoot:
    ability = "shoot"
    def __init__(self, shots): self.shots = shots
    def run(self):
        if self.shots <= 0: return "clicks, empty"
        self.shots -= 1
        return f"shoots, {self.shots} left"

class Figure:
    def __init__(self, name, *parts):
        self.name, self.parts = name, {}
        for part in parts: self.add(part)

    def add(self, part):
        if part.ability in self.parts:
            raise ValueError(f"{self.name} already has a part for {part.ability}")
        self.parts[part.ability] = part

    def can(self, ability): return ability in self.parts

    def do(self, ability):
        if not self.can(ability): return f"{self.name} can't {ability}"
        return f"{self.name} {self.parts[ability].run()}"

def pond():
    return [Figure("duck", Walk(), Fly(), Swim()),
            Figure("rubber duck", Swim()),
            Figure("winged crocodile", Walk(), Fly(), Swim()),
            Figure("drone", Fly("with propellers"), Shoot(2))]

if __name__ == "__main__":
    for figure in pond():
        print("; ".join(figure.do(a) for a in ("walk", "fly", "swim", "shoot")))
