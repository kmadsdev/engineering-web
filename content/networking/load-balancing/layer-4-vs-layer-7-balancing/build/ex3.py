# Exercise 3: Lucinda remembers who was gone. After 3 failures in a row she doesn't ask that guide again.
import step3
class Desk(step3.Desk):
    failed = {}
    def ask(self, name, path, child):
        if self.failed.get(name, 0) >= 3 and sum(self.failed.get(n, 0) < 3 for n in step3.TOURS[path]):
            name = next(n for n in step3.TOURS[path] if self.failed.get(n, 0) < 3)       # somebody else is left
        try:
            answer = super().ask(name, path, child)
            self.failed[name] = 0
            return answer
        except step3.GONE:
            self.failed[name] = self.failed.get(name, 0) + 1
            raise
step3.Desk = Desk
desk, codes = step3.main("gone")
assert codes.count(200) == 20 and desk.retries == 3
