# Four limits for one transfer of 100 MB, and the smallest one. Run: python3 limits.py
from loss_limit import MSS, formula

SIZE = 100e6


def limits(line, trip, buffer, loss):
    """Mbit/s of data that each limit allows. Line in Mbit/s, trip in s, buffer in bytes."""
    out = {"line": line * 1448 / 1538, "buffer": buffer * 8 / trip / 1e6}
    out["loss"] = formula("CUBIC", loss, trip) * MSS * 8 / trip / 1e6 if loss else float("inf")
    return out


if __name__ == "__main__":
    print("case                          line    buffer      loss   smallest   100 MB take")
    for name, case in {"as it is": (1000, 0.2, 4 << 20, 0.001), "line of 10 Gbit/s": (10_000, 0.2, 4 << 20, 0.001),
                       "clean cable": (1000, 0.2, 4 << 20, 0), "clean, buffer of 64 MB": (1000, 0.2, 64e6, 0),
                       "a server 10 ms away": (1000, 0.01, 4 << 20, 0.001)}.items():
        found = limits(*case)
        least = min(found, key=found.get)
        cells = " ".join(f"{v:9.1f}" if v < 1e9 else "     none" for v in found.values())
        print(f"{name:23} {cells} {least:>10} {SIZE * 8 / 1e6 / found[least]:11.1f} s")
