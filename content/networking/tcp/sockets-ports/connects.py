# Time of connect on this computer while 0 to 4,000 of its ports are held toward one address.
# Run: python3 connects.py       (stops at 4,000: the 16,384 ports belong to all programs)
import resource, socket, statistics, struct, time
hard = resource.getrlimit(resource.RLIMIT_NOFILE)[1]
resource.setrlimit(resource.RLIMIT_NOFILE, (min(9000, hard), hard))
desk = socket.socket(); desk.bind(("127.0.0.1", 0)); desk.listen(128)
held, times = [], []
try:
    for n in range(4000):
        c = socket.socket()
        t = time.perf_counter_ns(); c.connect(desk.getsockname()); times.append(time.perf_counter_ns() - t)
        held += [c, desk.accept()[0]]
    for a in range(0, 4000, 1000):
        part = sorted(times[a:a + 1000])
        print(f"{a:>5,} to {a + 1000:>5,} held  median {statistics.median(part) / 1000:5.1f} us  p90 {part[900] / 1000:5.1f} us")
finally:
    for s in held:                                 # end with a reset, so that nothing rests afterwards
        try: s.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))
        except OSError: pass                       # the other end has reset it already
        s.close()
