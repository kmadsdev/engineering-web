# The way of one frame through a switch, every part with its time. Run: python3 journey.py
BIT = 0.001                                       # microseconds per bit at 1 Gbit/s
CABLE, DECIDE, ANSWER = 0.1, 2.0, 10.0            # 20 m of cable, the switch's decision, the program on the printer (set)

def parts(size):
    """Start and end of each part of a frame on the wire, in microseconds."""
    now, out = 0.0, []
    for name, count in (("preamble", 7), ("start mark", 1), ("destination", 6), ("source", 6), ("type", 2),
                        ("data", size - 18), ("check value", 4), ("gap", 12)):
        out.append((name, count, now, now + count * 8 * BIT))
        now = out[-1][3]
    return out

def journey(size, start):
    """Sent by one machine, stored and sent on by the switch: first bit, last bit in, first bit out, last bit there."""
    length = (8 + size) * 8 * BIT
    stored = start + length + CABLE
    out = stored + DECIDE
    return start, stored, out, out + length + CABLE

def story():
    a = journey(1518, 0.0)                        # the laptop's first frame
    b = journey(64, a[3] + ANSWER)                # the printer's reply
    c = journey(1518, b[3])                       # the laptop's second frame
    return a, b, c

if __name__ == "__main__":
    print("part          bytes   from us     to us")
    for name, count, start, end in parts(1518):
        print(f"{name:12} {count:6} {start:9.3f} {end:9.3f}")
    assert abs(parts(1518)[-1][3] - 1538 * 8 * BIT) < 1e-9 and 1538 * 8 == 12304
    print()
    for who, j in zip(("frame 1, laptop to printer", "reply, printer to laptop  ", "frame 2, laptop to printer"), story()):
        print(f"{who}: starts {j[0]:6.2f}, stored {j[1]:6.2f}, goes out {j[2]:6.2f}, complete at {j[3]:6.2f} us")
    one = story()[0]
    print(f"One frame: {one[3]:.2f} us through the switch, {(8 + 1518) * 8 * BIT + 2 * CABLE:.2f} us on a direct cable of 40 m")
    print(f"A switch that starts after the first 14 bytes: {(8 + 14) * 8 * BIT + DECIDE + CABLE:.2f} us from first bit in to first bit out")
