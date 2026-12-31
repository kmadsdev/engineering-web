# Step 1: every animal is a class with a parent.
class Figure:
    def __init__(self, name):
        self.name = name

class Bird(Figure):
    def walk(self): return "walks"
    def fly(self): return "flies"

class Duck(Bird):
    def swim(self): return "swims"

class RubberDuck(Duck):
    def walk(self): return None         # not really
    def fly(self): return None          # not really

if __name__ == "__main__":
    for figure in (Duck("duck"), RubberDuck("rubber duck")):
        for ability in ("walk", "fly", "swim"):
            has = hasattr(figure, ability)
            print(f"{figure.name:12} {ability:5} has the method: {has}   does: {getattr(figure, ability)()}")
