# What a paused Python function leaves behind. Run: python3 paused.py
import dis
import sys


def adaeze(page):
    notes = ["see p. 90"]
    book = yield "book 1, please"
    notes.append(book)
    book = yield "book 2, please"
    notes.append(book)
    return page + len(notes)


def where(task):
    """The line of code that a paused task stands on, and the step of its compiled form."""
    step = task.gi_frame.f_lasti
    name = next(i.opname for i in dis.get_instructions(adaeze) if i.offset == step)
    return "line %d, step %d (%s)" % (task.gi_frame.f_lineno - adaeze.__code__.co_firstlineno + 1, step, name)


task = adaeze(118)
print("asks:  ", next(task))
print("where: ", where(task))
print("desk:  ", task.gi_frame.f_locals)
print("asks:  ", task.send("the atlas of 1794"))
print("where: ", where(task))
print("desk:  ", task.gi_frame.f_locals)
try:
    task.send("the letters")
except StopIteration as end:
    print("result:", end.value)
print("desk:  ", task.gi_frame)
print("box:    %d bytes for this function, Python %d.%d" % (sys.getsizeof(adaeze(118)), *sys.version_info[:2]))
