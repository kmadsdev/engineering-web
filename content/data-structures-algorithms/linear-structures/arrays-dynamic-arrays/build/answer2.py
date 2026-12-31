from step3 import Array

def fill(n):
    row = Array()
    for number in range(n):
        row.append(number)
    return row

def one_by_one(row, unwanted):
    moves, seat = 0, 0
    while seat < row.length:
        if unwanted(row.get(seat)):
            row.remove(seat)
            moves += row.length - seat
        else:
            seat += 1
    return moves

def in_one_pass(row, unwanted):
    moves, keep = 0, 0
    for seat in range(row.length):
        value = row.get(seat)
        if not unwanted(value):
            if keep != seat:
                row.set(keep, value)
                moves += 1
            keep += 1
    row.length = keep
    return moves

odd = lambda value: value % 2 == 1
for way in (one_by_one, in_one_pass):
    row = fill(100)
    moves = way(row, odd)
    assert row.values() == list(range(0, 100, 2))
    print(f"{way.__name__:12} {moves:5,} moves")
for nothing in (fill(0), fill(1)):
    assert in_one_pass(nothing, lambda value: True) == 0 and nothing.values() == []
