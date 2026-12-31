# Enno's bag: each thing is there once. A table, and the way back through it. python3 step5.py
THINGS = [("soap", 1, 2), ("honey", 2, 5), ("cheese", 5, 9), ("oil", 6, 10)]    # name, kilos, worth

def fill(things, limit):
    if limit < 0 or any(kilos < 0 for _, kilos, _ in things):
        raise ValueError("no negative weights")
    table = [[0] * (limit + 1)]                         # row 0: no thing may come along
    for _, kilos, worth in things:
        above, row = table[-1], []
        for c in range(limit + 1):
            leave = above[c]
            take = above[c - kilos] + worth if kilos <= c else 0
            row.append(max(leave, take))
        table.append(row)
    return table

def packed(things, table):                              # the names, read backwards
    c, names = len(table[0]) - 1, []
    for i in range(len(things), 0, -1):
        if table[i][c] != table[i - 1][c]:              # the number changed: this thing came along
            names.append(things[i - 1][0])
            c -= things[i - 1][1]
    return names

if __name__ == "__main__":
    table = fill(THINGS, 7)
    print("kilos      ", *(f"{c:2}" for c in range(8)))
    for name, row in zip(["nothing"] + ["+ " + t[0] for t in THINGS], table):
        print(f"{name:11}", *(f"{x:2}" for x in row))
    print("worth", table[-1][-1], "with", " and ".join(packed(THINGS, table)))
