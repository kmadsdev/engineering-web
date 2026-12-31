# A tree as one line of text, and back. Then the same tree out of two of its walks. python3 step5.py
from step1 import Node, corner, walk

def write(root):
    words, rope = [], [root]
    while rope:                                  # before-order, a dot for each missing passage
        node = rope.pop()
        words.append(str(node.key) if node else ".")
        if node:
            rope += [node.right, node.left]
    return " ".join(words)

def read(text):
    top = Node("top")
    open_places = [(top, "left")]                # where the next chamber belongs
    for word in text.split():
        if not open_places:
            raise ValueError(f"text goes on after the end of the tree: {word!r}")
        parent, side = open_places.pop()
        if word != ".":
            node = Node(word)
            setattr(parent, side, node)
            open_places += [(node, "right"), (node, "left")]
    if open_places:
        raise ValueError(f"text ends too early, open places: {len(open_places)}")
    return top.left

def rebuild(before, between):
    place = {key: i for i, key in enumerate(between)}
    if len(place) != len(between) or sorted(before) != sorted(between):
        raise ValueError("needs the same keys in both lists, each one once")
    keys = iter(before)
    def part(low, high):                         # the tree of between[low:high]
        if low == high:
            return None
        key = next(keys)
        if not low <= place[key] < high:
            raise ValueError(f"no tree has these two walks: {key!r} is on the wrong side")
        return Node(key, part(low, place[key]), part(place[key] + 1, high))
    return part(0, len(between))

if __name__ == "__main__":
    text = write(corner())
    print(text)
    print("read back and written again, the same:", write(read(text)) == text)
    print("from two walks, the same:             ", write(rebuild([4, 2, 1, 3, 6, 5, 7], [1, 2, 3, 4, 5, 6, 7])) == text)
    for broken in ("4 2", ". 4", ""):
        try:
            read(broken)
        except ValueError as problem:
            print(f"{broken!r}: {problem}")
