# Reads the five designs and their eleven callers, and counts the lines that can break "start <= end".
# Run: python3 count.py
import ast, importlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
DESIGNS = [("1 open", "step1", "open"), ("2 setters", "step2", "setters"), ("3 checked", "step3", "checked"),
           ("4 one method", "step4", "method"), ("5 value", "step5", "value")]
BY_HAND = [(1, 18, 0), (3, 18, 0), (3, 0, 16), (3, 0, 7), (1, 0, 0)]       # typed by hand, from reading the files

def tree(*path):
    with open(os.path.join(HERE, *path)) as f:
        return ast.parse(f.read())

def writes_days(node):
    """self.days = ..., visit.days[0] = ... or +=: a line that writes a day."""
    if not isinstance(node, (ast.Assign, ast.AugAssign)): return False
    targets = node.targets if isinstance(node, ast.Assign) else [node.target]
    for t in targets:
        if isinstance(t, ast.Subscript): t = t.value
        if isinstance(t, ast.Attribute) and t.attr.endswith("days"): return True
    return False

def calls(node, *names):
    return isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in names

def lines(root, test):
    return {node.lineno for node in ast.walk(root) if test(node)}

def count(step, family):
    cls = next(n for n in tree("build", step + ".py").body if isinstance(n, ast.ClassDef))
    callers = tree("build", "family", family + ".py")
    methods = {m.name: m for m in cls.body if isinstance(m, ast.FunctionDef)}
    inside = len(lines(cls, writes_days))
    if cls.decorator_list: inside += 1                          # @dataclass writes the constructor itself
    unchecked = [name for name, m in methods.items() if name.startswith("set_")
                 and not any(isinstance(n, ast.Raise) for n in ast.walk(m))]
    outside = lines(callers, writes_days) | lines(callers, lambda n: calls(n, *unchecked))
    hands_out = isinstance(methods["dates"].body[0].value, ast.Attribute)   # return self.days, not a new list
    holders = lines(callers, lambda n: calls(n, "dates")) - outside if hands_out else set()
    return inside, len(outside), len(holders)

def same_answers():
    sys.path[:0] = [os.path.join(HERE, "build"), os.path.join(HERE, "build", "family")]
    expected = [("phone", 6, 8), ("a_day_longer", 10, 15), ("a_day_shorter", 10, 13), ("a_day_earlier", 9, 14),
                ("a_day_later", 11, 14), ("next_week", 17, 21), ("last_week", 3, 7), ("weekend", 13, 14),
                ("holidays", 20, 28), ("same_as", 20, 22), ("undo", 2, 4)]
    for _, step, family in DESIGNS:
        Range, people = importlib.import_module(step).DateRange, importlib.import_module(family)
        for name, start, end in expected:
            visit = Range(10, 14)
            more = {"same_as": [Range(20, 22)], "undo": [2, 4]}.get(name, [])
            visit = getattr(people, name)(visit, *more) or visit
            assert list(visit.dates()) == [start, end], (family, name, visit.dates())
    return len(expected)

if __name__ == "__main__":
    print(f"{same_answers()} wishes give the same dates in all 5 designs")
    print(f"{'design':14}{'in the class':>14}{'callers that write':>20}{'callers with the list':>23}{'all':>6}{'all, if dates() copies':>24}")
    for (name, step, family), by_hand in zip(DESIGNS, BY_HAND):
        found = count(step, family)
        print(f"{name:14}{found[0]:14}{found[1]:20}{found[2]:23}{sum(found):6}{sum(found[:2]):24}")
        assert found == by_hand, (name, found, by_hand)
