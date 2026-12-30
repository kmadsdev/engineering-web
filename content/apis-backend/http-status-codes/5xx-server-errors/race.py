# The keep-alive race, on real sockets with a slow wire between them. Run: python3 race.py, or: python3 race.py odds
# "python3 race.py" plays one race. "python3 race.py odds" sends 2,000 requests per line and counts the lost ones.
import asyncio, math, random, sys, time
ANSWER = b"HTTP/1.1 201 Created\r\nContent-Length: 0\r\n\r\n"

class Net:                                                 # a service with an idle limit, behind a wire with a delay (seconds)
    def __init__(self, idle, delay, log=lambda *a: None): self.idle, self.delay, self.log = idle, delay, log
    async def service(self, reader, writer):
        try:
            while True:
                await asyncio.wait_for(reader.readuntil(b"\r\n\r\n"), self.idle)
                writer.write(ANSWER); self.log("service", "sends its answer and starts to count")
        except asyncio.TimeoutError: self.log("service", "nothing came, it closes the connection")
        except (OSError, asyncio.IncompleteReadError): pass
        writer.close()
    async def wire(self, near_r, near_w):                  # everything arrives `delay` later, also the end of a connection
        far_r, far_w = await asyncio.open_connection("127.0.0.1", self.port)
        loop = asyncio.get_running_loop()
        def deliver(w, data, to):
            if data: w.write(data)
            else: w.close()
            if to == "service" and data: self.log(to, "the request arrives" + (" at a closed connection" if far_r.at_eof() else ""))
        async def carry(r, w, to):
            while True:
                try: data = await r.read(65536)
                except OSError: data = b""
                loop.call_later(self.delay, deliver, w, data, to)
                if not data: return
        await asyncio.gather(carry(near_r, far_w, "service"), carry(far_r, near_w, "gateway"))
    async def __aenter__(self):
        self.a = await asyncio.start_server(self.service, "127.0.0.1", 0); self.port = self.a.sockets[0].getsockname()[1]
        self.b = await asyncio.start_server(self.wire, "127.0.0.1", 0); self.gate = self.b.sockets[0].getsockname()[1]
        return self
    async def __aexit__(self, *a): self.a.close(); self.b.close()

async def send(line):                                      # one request on an open connection: did an answer come?
    reader, writer = line
    try:
        writer.write(b"POST /v1/orders HTTP/1.1\r\nContent-Length: 0\r\n\r\n")
        return bool(await reader.readuntil(b"\r\n\r\n"))
    except (OSError, asyncio.IncompleteReadError): return False

async def one_race():
    zero, rows = [], []
    def log(who, what):
        if not zero:
            if who != "service" or "answer" not in what: return    # the clock starts with the first answer
            zero.append(time.monotonic())
        rows.append((1000 * (time.monotonic() - zero[0]), who, what))
    async with Net(5.0, 0.020, log) as net:
        line = await asyncio.open_connection("127.0.0.1", net.gate)
        await send(line); log("gateway", "has the answer, keeps the connection open")
        await asyncio.sleep(4.970); log("gateway", "sends the next request, sees nothing wrong")
        ok = await send(line); log("gateway", "has an answer" if ok else "learns that the connection is closed: 502")
        await asyncio.sleep(0.05); line[1].close()
    for t, who, what in rows: print(f"{t:7.0f} ms  {who}  {what}")
    assert not ok and len(rows) == 6

async def odds(pause, idle=0.100, delay=0.005, total=2000, own_limit=9e9):
    lost = fresh = inside = 0; todo = [total]; rng = random.Random(round(pause * 1000))
    async def connection(net):
        nonlocal lost, fresh, inside
        line = await asyncio.open_connection("127.0.0.1", net.gate); await send(line)
        while todo[0] > 0:
            todo[0] -= 1; gap = rng.expovariate(1 / pause); inside += idle - 2 * delay < gap < idle
            heard = time.monotonic(); await asyncio.sleep(gap)
            if line[0].at_eof() or time.monotonic() - heard > own_limit:   # known to be closed, or older than the gateway's own limit
                line[1].close(); fresh += 1; line = await asyncio.open_connection("127.0.0.1", net.gate); await send(line)
            elif not await send(line):
                line[1].close(); lost += 1; line = await asyncio.open_connection("127.0.0.1", net.gate); await send(line)
        line[1].close()
    async with Net(idle, delay) as net:
        await asyncio.gather(*(connection(net) for _ in range(50))); await asyncio.sleep(0.3)
    return lost, fresh, inside, total * (math.exp(-(idle - 2 * delay) / pause) - math.exp(-idle / pause))

async def all_odds():
    print("service closes after 100 ms, one round trip is 10 ms, 50 connections, 2,000 requests per line")
    print("mean pause   lost (502)   pauses of 90 to 100 ms   computed   found closed in time")
    for ms in (25, 50, 100, 200, 400):
        lost, fresh, inside, expected = await odds(ms / 1000)
        print(f"{ms:7} ms   {lost:7}      {inside:12}   {expected:18.0f}   {fresh:7}")
    lost, fresh, inside, _ = await odds(0.1, own_limit=0.060)
    print(f"{100:7} ms   {lost:7}      {inside:12}   the gateway closes first, after 60 ms")
    assert lost == 0

def share(pause, idle=5.0, trip=0.0005): return math.exp(-(idle - trip) / pause) - math.exp(-idle / pause)
if __name__ == "__main__":
    if sys.argv[1:] == ["odds"]:
        asyncio.run(all_odds())
        worst = max(share(p / 100) for p in range(10, 6000))
        print(f"in a data center (closes after 5 s, round trip 0.5 ms): at worst {worst * 1e6:.0f} in a million")
        print(f"pause 1 s: {share(1) * 1e6:.1f}, 5 s: {share(5) * 1e6:.0f}, 60 s: {share(60) * 1e6:.1f} in a million")
        assert abs(worst - 0.0005 / (5 * math.e)) < 1e-7
    else: asyncio.run(one_race())
