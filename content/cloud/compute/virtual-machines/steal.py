"""Steal time as the host writes it and as the guest reports it.
Run: python3 steal.py           The bytes are packed with the layout of struct kvm_steal_time."""
import struct
LAYOUT = "<QIIB3x44x"                               # steal, version, flags, preempted, padding

def page(steal_ns, version, preempted):
    return struct.pack(LAYOUT, steal_ns, version, 0, preempted)

def read(raw):                                      # what the guest's kernel does
    steal, version, flags, preempted = struct.unpack(LAYOUT, raw)
    return None if version & 1 else steal           # odd: the host is writing, try again

def stolen(before, after):                          # two "cpu" lines of /proc/stat
    a, b = ([int(x) for x in line.split()[1:9]] for line in (before, after))
    d = [y - x for x, y in zip(a, b)]
    return d[7] / sum(d), d

def main():
    raw = page(5_000_000_000, 42, 0)
    assert len(raw) == struct.calcsize(LAYOUT) == 64
    for i in range(0, 32, 16):
        print(f"{i:04x}  {raw[i:i + 16].hex(' ')}")
    print("version 42:", read(raw), "ns   version 43:", read(page(5_000_000_000, 43, 0)))
    before = "cpu 81000 0 9000 200000 400 0 600 500"
    after = "cpu 81550 0 9040 200250 400 0 610 650"
    share, d = stolen(before, after)
    assert read(raw) == 500 * 10_000_000            # 500 ticks of 10 ms
    print(before, after, sep="\n")
    print("user, nice, system, idle, iowait, irq, softirq, steal:", d)
    print(f"steal {d[7]} of {sum(d)} ticks = {share:.0%}")
    assert share == 0.15 and sum(d) == 1000

if __name__ == "__main__":
    main()
