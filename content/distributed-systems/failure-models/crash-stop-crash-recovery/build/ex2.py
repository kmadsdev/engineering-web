# Exercise 2: after a torn line S3 goes on writing right behind it. Every line has its check mark.
from step4 import marked, read_marked, restart, says_yes

TORN = marked(b"term=8 vote=S2") + b"\n" + marked(b"term=9 vote=S1")[:11]

def go_on(book, cut_tail):
    if cut_tail:                               # drop what has no check mark
        lines = book.split(b"\n")
        while lines and not read_marked(lines[-1]):
            lines.pop()                        # only from the end: damage in the middle is another matter
        book = b"".join(line + b"\n" for line in lines)
    return book + marked(b"term=9 vote=S2") + b"\n"      # flushed, and then said

for name, cut_tail in (("writes on", False), ("cuts the tail first", True)):
    state = restart(go_on(TORN, cut_tail), read_marked)
    again = says_yes(state, 9, b"S5")
    print(f"{name}: after the next restart S3 knows term {state[0]}, and would {'also vote for S5' if again else 'refuse S5'} in term 9")
    assert again is not cut_tail
