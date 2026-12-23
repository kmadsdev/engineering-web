# 14:03:07, second by second: Jonah presses "cancel", 15 ms later station 4 scans his parcel. Run: python3 clock.py
# Set: phone to server 60 ms, station to server 20 ms, one statement 2 ms, reading the state 1 ms, the printer 2,000 ms.
PHONE, STATION, STATEMENT, READ, PRINTER = 60, 20, 2, 1, 2000
press, scan = 0, 15
at_row_station, at_row_phone = scan + STATION, press + PHONE
packed = at_row_station + STATEMENT
refused = at_row_phone + STATEMENT
rows = [(press, "Jonah presses 'cancel'"), (scan, "station 4 scans the parcel and asks for a label"),
        (at_row_station, "the station's question reaches the row, state 'picking'"), (packed, "1 row changed: 'packed', R3"),
        (packed + STATION, "the station hears yes, the printer starts"), (at_row_phone, "Jonah's press reaches the row, state 'packed'"),
        (refused, "0 rows changed: too late, R7"), (refused + READ, "the answer 409 leaves"),
        (refused + READ + PHONE, "Jonah reads why, and what he can do"), (packed + STATION + PRINTER, "the label is out")]
assert [t for t, _ in rows] == sorted(t for t, _ in rows) and refused + READ + PHONE == 123
if __name__ == "__main__":
    for t, what in rows:
        print(f"{t:6,} ms  {what}")
