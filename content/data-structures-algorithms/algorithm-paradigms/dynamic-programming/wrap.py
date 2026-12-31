# A paragraph line by line, and as a whole. python3 wrap.py, or python3 wrap.py 30 for another width
import sys
from itertools import combinations

TEXT = ("In olden times when wishing still helped one, there lived a king whose daughters were all beautiful; "
        "and the youngest was so beautiful that the sun itself, which has seen so much, was astonished "
        "whenever it shone in her face.")

def waste(words, width):                    # empty places at the end of a line, squared. None: too long
    empty = width - len(" ".join(words))
    return None if empty < 0 else empty ** 2

def line_by_line(words, width):             # as many words as fit, never look ahead
    lines = [[]]
    for word in words:
        if lines[-1] and waste(lines[-1] + [word], width) is None:
            lines.append([])
        lines[-1].append(word)
    return lines

def whole(words, width):                    # state: how many words are set. The last line costs nothing
    n = len(words)
    best, start = [0] + [None] * n, [None] * (n + 1)
    for end in range(1, n + 1):
        for first in range(end - 1, -1, -1):
            cost = waste(words[first:end], width)
            if cost is None:
                break                       # longer lines won't fit either
            if best[first] is not None:
                cost = best[first] + (0 if end == n else cost)
                if best[end] is None or cost < best[end]:
                    best[end], start[end] = cost, first
    if best[n] is None:
        return None
    lines, end = [], n
    while end:
        lines.append(words[start[end]:end])
        end = start[end]
    return lines[::-1]

def total(lines, width):
    return sum(waste(line, width) for line in lines[:-1])

def check():                                # against every way to break the first 1 to 12 words
    for n in range(1, 13):
        words = TEXT.split()[:n]
        for width in range(8, 25):
            every = []
            for k in range(n):
                for cuts in combinations(range(1, n), k):
                    lines = [words[a:b] for a, b in zip((0, *cuts), (*cuts, n))]
                    if all(waste(line, width) is not None for line in lines):
                        every.append(total(lines, width))
            assert total(whole(words, width), width) == min(every)

if __name__ == "__main__":
    if len(sys.argv) > 2 or not all(a.isascii() and a.isdigit() and len(a) < 4 for a in sys.argv[1:]):
        sys.exit("python3 wrap.py, or with a width such as 30")
    width, words = int(sys.argv[1]) if sys.argv[1:] else 40, TEXT.split()
    if whole(words, width) is None:
        sys.exit("a word is longer than the line")
    check()
    for name, lines in (("line by line", line_by_line(words, width)), ("as a whole", whole(words, width))):
        print(f"{name}: {total(lines, width)}")
        for line in lines:
            text = " ".join(line)
            print(f"  |{text:{width}}| {width - len(text)} empty")
