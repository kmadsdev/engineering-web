# Exercise 2: a cut without an exception, and the case in which the silence harms.
def cut_strict(text, start, end):
    if not 0 <= start <= end <= len(text):
        raise IndexError(f"{start} to {end} in {len(text)} letters")
    return text[start:end]


def cut(text, start, end):
    """The letters of the text whose places lie from start up to, but not including, end."""
    return "".join(letter for place, letter in enumerate(text) if start <= place < end)


wish = "birthday cake"
for start, end in (0, 8), (9, 99), (-3, 2), (20, 30), (5, 2):
    try:
        strict = repr(cut_strict(wish, start, end))
    except IndexError:
        strict = "IndexError"
    print(f"{start:>3} to {end:<3} strict {strict:<12} without an exception {cut(wish, start, end)!r}")
print("an amount of 1250 cut to 3 places:", cut("1250", 0, 3))
