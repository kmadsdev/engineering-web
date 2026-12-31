# Step 2: every order. Runs real program text with a stop before each line, and tries every thread at every stop.
import ast, functools, pathlib
from collections import deque

HERE = pathlib.Path(__file__).resolve().parent
FOR_EVER = 1000                               # seconds. From here on a limit counts as none
SLOW = {"acquire", "wait", "notify", "notify_all", "put", "take"}     # calls that can stop in the middle

class Lock:                                   # behaves like threading.Lock, but the explorer sees who waits
    clock = 0                                 # seconds. It moves only when somebody's time is up
    def __init__(self):
        self.held = False
    def acquire(self, timeout=FOR_EVER):
        while self.held:
            if timeout >= FOR_EVER:
                yield self                    # "I can't go on until this lock is free"
            else:
                yield "sleeps, with a limit"  # may go on at any time: either it's open, or the time is up
                if self.held:
                    Lock.clock += timeout
                    return False
        self.held = True
        return True
    def release(self):
        assert self.held, "released a lock that nobody holds"
        self.held = False

class Stops(ast.NodeTransformer):             # puts a `yield "the line"` before every line of every method
    def __init__(self, text):
        self.lines = text.splitlines()
    def block(self, body):
        out = []
        for line in body:
            words = self.lines[line.lineno - 1].split("#")[0].strip()
            out.append(ast.Expr(ast.Yield(ast.Constant(words))))
            new = self.visit(line)
            out += new if isinstance(new, list) else [new]
        return out
    def visit_FunctionDef(self, node):
        if node.name != "__init__":
            node.body = self.block(node.body)
        return node
    def visit_If(self, node):
        node.test, node.body = self.visit(node.test), self.block(node.body)
        return node
    visit_While = visit_If
    def visit_With(self, node):               # `with door:` becomes acquire, the lines, release
        door = ast.unparse(node.items[0].context_expr)
        self.leave = f'yield "{door} is free again"\n{door}.release()'
        enter = self.visit(ast.parse(f"{door}.acquire()").body[0])
        return [enter] + self.block(node.body) + ast.parse(self.leave).body
    def visit_Return(self, node):             # a return from inside a `with` opens the door too
        inside = node.col_offset > 8
        return (ast.parse(self.leave).body if inside else []) + [node]
    def visit_Call(self, node):
        self.generic_visit(node)
        slow = isinstance(node.func, ast.Attribute) and node.func.attr in SLOW
        return ast.YieldFrom(node) if slow else node

@functools.lru_cache(None)
def load(files, edits=()):                    # the files as one program, after the planted mistakes
    text = "\n".join((HERE / name).read_text() for name in files)
    text = "\n".join(line.split("  #")[0].rstrip() for line in text.splitlines()) + "\n"     # without comments
    for old, new in edits:
        assert text.count(old) == 1, f"{old!r} stands there {text.count(old)} times"
        text = text.replace(old, new)
    text = "\n".join(line for line in text.splitlines() if not line.startswith(("from ", "import ")))
    names = {"Lock": Lock, "monotonic": lambda: Lock.clock}
    exec(compile(ast.fix_missing_locations(Stops(text).visit(ast.parse(text))), "nest", "exec"), names)
    return names

def picture(thing, seen):                     # what a thing looks like now, so that equal states are met only once
    if isinstance(thing, (int, float, str, type(None))):
        return thing
    if id(thing) in seen:
        return "#%d" % seen[id(thing)]
    seen[id(thing)] = len(seen)
    if isinstance(thing, list):
        return tuple(picture(x, seen) for x in thing)
    return type(thing).__name__, tuple(picture(x, seen) for x in getattr(thing, "__dict__", {}).values())

def where(thread, seen):                      # at which line does it stand, and what does it know?
    out = []
    while thread is not None and getattr(thread, "gi_frame", None):
        frame = thread.gi_frame
        out.append((frame.f_code.co_name, frame.f_lasti, tuple(picture(v, seen) for v in dict(frame.f_locals).values())))
        thread = thread.gi_yieldfrom
    return tuple(out)

def play(build, order):                       # starts anew and lets the threads go in this order
    Lock.clock = 0
    shared, threads = build()
    at = {name: next(t) for name, t in threads.items()}
    story = []
    for name in order:
        story.append((name, at[name] if isinstance(at[name], str) else "wakes up and goes on"))
        try:
            at[name] = next(threads[name])
        except StopIteration:
            del at[name]
        except (IndexError, AssertionError) as error:
            return story, at, None, f"{name}: {type(error).__name__}, {error}"
    seen = {}
    return story, at, (Lock.clock, picture(shared, seen), tuple(where(threads[n], seen) for n in at), tuple(at)), None

def explore(build):                           # shortest orders first. Returns (states, what went wrong, the order)
    seen, todo = set(), deque([()])
    while todo:
        order = todo.popleft()
        story, at, state, crash = play(build, order)
        if crash:
            return len(seen), crash, story
        if state in seen:
            continue
        seen.add(state)
        ready = [n for n, stop in at.items() if isinstance(stop, str) or not stop.held]
        if at and not ready:
            return len(seen), "nobody can go on: " + " and ".join(at), story
        todo.extend(order + (name,) for name in ready)
    return len(seen), None, None
