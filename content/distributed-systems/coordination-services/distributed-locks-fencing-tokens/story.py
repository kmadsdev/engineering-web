# The ten seconds of worker A, moment by moment, with a store that takes everything and one that compares numbers.
# Set values, nothing is measured. Run: python3 story.py
LEASE = 10.0
MOMENTS = [(0.0, "A", "lock"), (0.5, "A", "read"), (1.0, "A", "sleep"), (5.0, "shop", "order 119"), (10.0, "B", "lock"),
           (10.2, "B", "read"), (10.5, "B", "write"), (11.0, "A", "write"), (11.5, "B", "report")]


def run(compares):
    orders, number, end, held, seen, file42, highest, rows = 118, 32, 0.0, {}, {}, 118, 32, []
    for t, who, what in MOMENTS:
        if what == "lock":
            assert t >= end, "the board gives the lock to one at a time"
            number, end = number + 1, t + LEASE
            held[who], did = number, f"gets number {number}, valid until {end:.1f} s"
        elif what == "read":
            seen[who], did = orders, f"reads {orders} orders"
        elif what == "sleep":
            did = "is stopped in the middle of the job"
        elif what == "order 119":
            orders, did = 119, "order 119 comes in"
        elif what == "write":
            taken = not compares or held[who] >= highest
            if taken:
                file42, highest = seen[who], max(highest, held[who])
            did = f"writes {seen[who]} invoices with {held[who]}: {'stored' if taken else 'refused'}"
        else:
            did = "reports: file 42 is ready"
        rows.append((t, who, did, file42))
    return rows


if __name__ == "__main__":
    plain, fenced = run(False), run(True)
    assert plain[-1][3] == 118 and fenced[-1][3] == 119
    print("   time  who   what                                        file 42: without / with the comparison")
    for (t, who, did, a), (_, _, did2, b) in zip(plain, fenced):
        print(f"{t:5.1f} s  {who:<5} {did if did == did2 else did + ' / ' + did2.split(': ')[1]:<52} {a} / {b}")
