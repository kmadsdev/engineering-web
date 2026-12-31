# Exercise 3: leave out the second round if both answers show the same version.
from step2 import check
from step3 import afternoon
from step4 import Careful

rounds = {"second round": 0, "none needed": 0}


class Thrifty(Careful):
    def go(self, who, client, answers, then):
        self.same = answers is not None and len(set(answers)) == 1
        super().go(who, client, answers, then)

    def before_answer(self, who, newest):
        rounds["none needed" if self.same else "second round"] += 1
        if not self.same:
            yield ("store", newest)


bad = sum(check(afternoon(Thrifty, seed))[0] is None for seed in range(2000))
assert bad == 0
print(f"2,000 afternoons, {bad} contradictions.", rounds)
