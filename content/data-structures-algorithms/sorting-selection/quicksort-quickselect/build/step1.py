# Eight children in order of height, with a second field. python3 step1.py
heights = [146, 143, 148, 141, 149, 142, 147, 144]


def line_up(children):
    if len(children) < 2:                 # nobody or one child: already in order
        return children
    first, others = children[0], children[1:]
    shorter = [c for c in others if c < first]
    not_shorter = [c for c in others if not c < first]
    print(shorter, first, not_shorter)
    return line_up(shorter) + [first] + line_up(not_shorter)


if __name__ == "__main__":
    print(line_up(heights))
