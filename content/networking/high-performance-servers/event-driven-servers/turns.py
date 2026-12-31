# Four turns of one loop with three rooms: the real calls, what they return, and what's written on the doors.
# The clock is set, not measured: a call costs 1 us, a whole request 50 us. Run: python3 turns.py, or python3 turns.py bytes
import ctypes, os, select, socket, struct, sys
ROOMS, CALL, REQUEST = (7, 12, 23), 1, 50                # the descriptor has the number of the room

def rooms():
    beds = {}
    for n in ROOMS:
        nurse, bed = socket.socketpair(); high = os.dup(bed.fileno()) if bed.fileno() in ROOMS else bed.detach()
        while high in ROOMS or high < 30: high = os.dup(high)
        if nurse.fileno() != n: os.dup2(nurse.fileno(), n); nurse.close()
        else: nurse.detach()
        beds[n] = high
    return beds

def trace():
    beds, kq, doors, t, worked = rooms(), select.kqueue(), {n: b"" for n in ROOMS}, 0, 0
    kq.control([select.kevent(n, select.KQ_FILTER_READ, select.KQ_EV_ADD) for n in ROOMS], 0)
    world = [(0, [(7, b"blan"), (23, b"water\n")]), (20_000, [(7, b"ket\n")])]
    print("     t, us  call                    returns")
    while True:
        lamps = kq.control(None, 8, 0)
        if not lamps:
            print(f"{t:10,}  kevent(room for 8)      nothing yet, so it sleeps")
            if not world: break
            at, news = world.pop(0); t = max(t, at)
            for n, text in news: os.write(beds[n], text)
            lamps = kq.control(None, 8, 5)
        t += CALL; worked += CALL
        print(f"{t:10,}  ... it wakes up         " + ", ".join(f"[{e.ident}: {e.data} bytes]" for e in sorted(lamps, key=lambda e: e.ident)))
        for e in sorted(lamps, key=lambda e: e.ident):
            piece = os.read(e.ident, 4096); t += CALL; worked += CALL; doors[e.ident] += piece
            print(f"{t:10,}  read({e.ident}, 4096)".ljust(36), f"{piece}   door {e.ident}: {doors[e.ident].decode()!r}")
            if b"\n" in doors[e.ident]:
                line, doors[e.ident] = doors[e.ident].split(b"\n", 1); reply = b"noted: " + line + b"\n"
                t += REQUEST - CALL; worked += REQUEST - CALL
                print(f"{t:10,}  write({e.ident}, {reply})".ljust(36), os.write(e.ident, reply), f"  door {e.ident}: ''")
    print(f"worked {worked} us of {t:,} = {worked / t * 100:.1f} %")

def raw():
    libc = ctypes.CDLL(None, use_errno=True); beds = rooms(); kq = libc.kqueue(); K = struct.Struct("<QhHIqQ")
    show = lambda b: " ".join(b[i:i + 8].hex() for i in range(0, len(b), 8))
    change = b"".join(K.pack(n, -1, 1, 0, 0, 0xA000 + n) for n in ROOMS)       # EVFILT_READ, EV_ADD
    assert libc.kevent(kq, change, 3, None, 0, None) == 0
    os.write(beds[7], b"blan"); os.write(beds[23], b"water\n")
    out = ctypes.create_string_buffer(8 * K.size); n = libc.kevent(kq, None, 0, out, 8, None)
    print("in:  ", show(change[:32])); events = sorted(out.raw[i * 32:i * 32 + 32] for i in range(n))
    for e in events: print("out: ", show(e))
    print("read:", *("ident {} filter {} flags {:#x} fflags {} data {} udata {:#x}".format(*K.unpack(e)) for e in events), sep="\n      ")
    print("epoll_event of door 7 on x86-64, packed by hand:", show(struct.pack("<IQ", 1, 0xA007)))

if __name__ == "__main__":
    if sys.argv[1:] == ["bytes"]: raw()
    elif sys.argv[1:]: sys.exit("say nothing, or bytes")
    else: trace()
