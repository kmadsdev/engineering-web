# Exercise 3: a column of web addresses, where the first four letters say nothing. Run: python3 ex3.py
from step3 import Column


class LastFour(Column):
    def pack(self, data):
        record = super().pack(data)
        return record if len(data) <= 12 else record[:4] + data[-4:] + record[8:]


rows = ["https://cards.example/%04d" % i for i in range(1000)]
for kind in (Column, LastFour):
    column = kind()
    for row in rows:
        column.add(row)
    found, visits = column.find("https://cards.example/0711")
    assert found == [711]
    print("%-9s visits to the heap: %4d of %d" % (kind.__name__, visits, len(rows)))
