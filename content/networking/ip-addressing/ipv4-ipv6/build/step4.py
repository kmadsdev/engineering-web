# Step 4: Happy Eyeballs. IPv6 first, and IPv4 too if there's no answer after 250 ms.
# Run: python3 step4.py, or python3 step4.py broken (healthy, slow, slower, refused, broken, dead)
# The connections are real, on this computer. Only the length of the way is played with a pause.
import asyncio, sys

HEAD_START, GIVE_UP = 0.25, 2.0
WAYS = {                       # seconds there and back, None: nobody ever answers
    "healthy": (0.2, 0.2), "slow": (0.3, 0.2), "slower": (0.6, 0.2),
    "refused": (0.2, 0.2), "broken": (None, 0.2), "dead": (None, None)}

async def attempt(address, port, way):
    if way is None:
        await asyncio.sleep(3600)
    await asyncio.sleep(way)
    return await asyncio.open_connection(address, port)

async def race(addresses, note, head_start=HEAD_START):
    waiting, running, winner = list(addresses), {}, None
    while winner is None and (waiting or running):
        if waiting:
            name, address, port, way = waiting.pop(0)
            note("ask over " + name)
            running[asyncio.ensure_future(attempt(address, port, way))] = name
        done, _ = await asyncio.wait(running, timeout=head_start if waiting else None,
                                     return_when=asyncio.FIRST_COMPLETED)
        for task in sorted(done, key=lambda t: running[t], reverse=True):   # IPv6 wins a tie
            name = running.pop(task)
            if task.exception():
                note(name + " refuses")          # no reason to wait any longer
            elif winner is None:
                winner = name
                note("connected over " + name)
                task.result()[1].close()
            else:
                task.result()[1].close()
    for task in running:
        note("stop asking over " + running[task])
        task.cancel()
    return winner

async def play(mode, verbose):
    async def greet(reader, writer):
        writer.close()
    clock, start, log = asyncio.get_running_loop().time, 0, []
    v4 = await asyncio.start_server(greet, "127.0.0.1", 0)
    v6 = await asyncio.start_server(greet, "::1", 0)
    port4, port6 = v4.sockets[0].getsockname()[1], v6.sockets[0].getsockname()[1]
    if mode == "refused":                       # the address is there, the program isn't
        v6.close()
        await v6.wait_closed()
    way6, way4 = WAYS[mode]
    def note(text):
        ms = int((clock() - start) * 1000 + 5) // 50 * 50       # full steps of 50 ms
        log.append((ms, text))
        if verbose:
            print("%5d ms  %s" % (ms, text))
    start = clock()
    try:
        winner = await asyncio.wait_for(
            race([("IPv6", "::1", port6, way6), ("IPv4", "127.0.0.1", port4, way4)], note), GIVE_UP)
    except asyncio.TimeoutError:
        winner = None
        note("give up")
    v4.close()
    v6.close()
    return winner, [ms for ms, text in log if text.startswith(("connected", "give"))][0], \
        "yes" if any(text == "ask over IPv4" for _, text in log) else "no"

if __name__ == "__main__":
    modes = sys.argv[1:] or list(WAYS)
    if any(m not in WAYS for m in modes):
        sys.exit("choose from: " + ", ".join(WAYS))
    if sys.argv[1:]:
        for mode in modes:
            asyncio.run(play(mode, True))
    else:
        print("IPv6 is   answered over  after    IPv4 was asked")
        for mode in modes:
            winner, ms, asked = asyncio.run(play(mode, False))
            print("%-9s %-14s %4d ms  %s" % (mode, winner or "nobody", ms, asked))
