# The answers to the exercises, computed. Run: python3 answers.py 1 (to 5)
import asyncio, sys
from collections import Counter
from step1 import read, show
from step2 import packet4, packet6, checksum
import step4, step5

def one():
    print(show(*read("2001:0db8:0000:0000:00a0:0000:0000:0001")))

def two():                                      # one router further on
    four, six = bytearray(packet4()), bytearray(packet6())
    four[8] -= 1
    four[10:12] = bytes(2)
    four[10:12] = checksum(four[:20]).to_bytes(2, "big")
    six[7] -= 1
    for name, old, new in (("IPv4", packet4(), four), ("IPv6", packet6(), six)):
        print(name, "changed bytes:", ", ".join("%d (%02x to %02x)" % (i, o, n)
              for i, (o, n) in enumerate(zip(old, new)) if o != n))

def three():
    async def run(head_start):
        clock = asyncio.get_running_loop().time
        async def greet(reader, writer):
            writer.close()
        servers = [await asyncio.start_server(greet, host, 0) for host in ("::1", "127.0.0.1")]
        ports = [s.sockets[0].getsockname()[1] for s in servers]
        start = clock()
        winner = await step4.race([("IPv6", "::1", ports[0], 0.5), ("IPv4", "127.0.0.1", ports[1], 0.2)],
                                  lambda text: None, head_start)
        print("head start %d ms: %s after %d ms" % (head_start * 1000, winner, (clock() - start) * 1000 // 50 * 50))
        for s in servers:
            s.close()
    for head_start in (0.25, 0.35):
        asyncio.run(run(head_start))

def four():                                     # a limit per home too: 40 for each /56
    def homes(text):
        limits = step5.careful(text)
        version, n = read(text)
        return limits + ([(("/56", n >> 72), 40)] if len(limits) == 2 else [])
    for name, requests in step5.CROWDS.items():
        print("%-34s %4d of %d" % (name, step5.passed(homes, requests), len(requests)))

def five():                                     # the first try is ended, not kept
    async def cut(ways, limit):
        for i, way in enumerate(ways):
            last = i == len(ways) - 1
            try:
                await asyncio.wait_for(asyncio.sleep(way), None if last else limit)
                return "try %d answers" % (i + 1)
            except asyncio.TimeoutError:
                pass
    async def kept(ways, limit):
        tries = []
        for way in ways:
            tries.append(asyncio.ensure_future(asyncio.sleep(way)))
            done, _ = await asyncio.wait(tries, timeout=limit, return_when=asyncio.FIRST_COMPLETED)
            if done:
                return "try %d answers" % (tries.index(done.pop()) + 1)
        done, _ = await asyncio.wait(tries, return_when=asyncio.FIRST_COMPLETED)
        return "try %d answers" % (tries.index(done.pop()) + 1)
    async def run():
        clock = asyncio.get_running_loop().time
        for name, way in (("cut", cut), ("kept", kept)):
            start = clock()
            result = await way((0.3, 0.6), 0.25)
            print("%-5s %s after %d ms" % (name, result, (clock() - start) * 1000 // 50 * 50))
    asyncio.run(run())

if __name__ == "__main__":
    tasks = [one, two, three, four, five]
    if sys.argv[1:] not in [[str(i + 1)] for i in range(5)]:
        sys.exit("which one, 1 to 5?")
    tasks[int(sys.argv[1]) - 1]()
