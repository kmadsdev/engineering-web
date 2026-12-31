# Break it: a shared list that forgets one copy, and what the test of step 4 says about it.
from step3 import SharedList
from step4 import changes

class ForgetfulList(SharedList):        # the classic mistake: the lowest node isn't copied
    def replaced(self, i, value):
        self._check(i)
        node = self.root
        for level in range(self.depth - 1, 0, -1):
            node = node[i // self.width ** level % self.width]
        node[i % self.width] = value    # writes on a sheet that older versions share
        return self

def forgetful(values, width):           # the same tree, with lists at the bottom
    shared = SharedList.of(values, width)
    thaw = lambda node, level: tuple(thaw(n, level - 1) for n in node) if level else list(node)
    return ForgetfulList(thaw(shared.root, shared.depth - 1), shared.size, shared.depth, width)

if __name__ == "__main__":
    old = forgetful(range(1000), 32)
    new = old.replaced(417, -1)
    print("item 417 in the new version:", new[417], "| in the old one:", old[417])
    print("the test says:", changes(forgetful(range(1000), 32)))
