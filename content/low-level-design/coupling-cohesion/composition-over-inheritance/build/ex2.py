# Exercise 2: a stack that can't be opened in the middle.
class Stack:
    def __init__(self): self._items = []
    def push(self, x): self._items.append(x)
    def pop(self):
        if not self._items: raise IndexError("the stack is empty")
        return self._items.pop()
    def peek(self):
        if not self._items: raise IndexError("the stack is empty")
        return self._items[-1]
    def __len__(self): return len(self._items)

class ListStack(list):
    def push(self, x): self.append(x)

for stack in (ListStack(), Stack()):
    for word in ("bottom", "middle", "top"): stack.push(word)
    doors = [n for n in dir(stack) if not n.startswith("_")]
    try:
        stack.insert(0, "under the bottom")
        print(f"{type(stack).__name__}: {len(doors)} doors, opened: {list(stack)}")
    except AttributeError as error:
        print(f"{type(stack).__name__}: {len(doors)} doors ({', '.join(doors)}), {error}")
    assert stack.pop() == "top"
