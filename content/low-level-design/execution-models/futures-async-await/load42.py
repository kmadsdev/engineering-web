# loadProfile(42): three parts, one deadline. Run: python3 load42.py          every moment, on a clock that's only a number
#                                                 python3 load42.py plans    four ways to write it, on a good and on a bad day
#                                                 python3 load42.py real     the first one with real time
import asyncio
import json
import linecache
import sys

import numberclock

GOOD = {"user": (80, "Nikolaj"), "orders": (120, [5018]), "recommendations": (240, ["yellow sneakers"])}
BAD = {"user": (80, "Nikolaj"), "orders": (120, OSError("orders: 503")), "recommendations": (900, ["yellow sneakers"])}
day, news, lines = BAD, [], []
clock = numberclock.ms


async def get(part, number):
    news.append((clock(), part, "begins"))
    try:
        wait, answer = day[part]
        await asyncio.sleep(wait / 1000)
        if isinstance(answer, Exception):
            news.append((clock(), part, "fails"))
            raise answer
        news.append((clock(), part, "done"))
        return answer
    except asyncio.CancelledError:
        news.append((clock(), part, "is stopped"))
        raise


async def load_profile(number):
    user = asyncio.create_task(get("user", number))
    orders = asyncio.create_task(get("orders", number))
    recommendations = asyncio.create_task(get("recommendations", number))
    try:
        ready, _ = await asyncio.wait([user, orders, recommendations], timeout=0.300)
    finally:                                         # the time is up, or somebody has canceled load_profile itself
        for ticket in user, orders, recommendations:
            ticket.cancel()                          # does nothing to one that has ended
    page = {"id": number, "name": user.result()}
    for part, ticket in ("orders", orders), ("recommendations", recommendations):
        if ticket in ready and not ticket.exception():
            page[part] = ticket.result()
        else:
            page.setdefault("missing", []).append(part)
    return page


async def one_by_one(number):
    return {part: await get(part, number) for part in day}


async def together(number):
    return dict(zip(day, await asyncio.gather(*(get(part, number) for part in day))))


async def deadline_only(number):
    tickets = {part: asyncio.create_task(get(part, number)) for part in day}
    ready, _ = await asyncio.wait(tickets.values(), timeout=0.300)
    return {part: t.result() for part, t in tickets.items() if t in ready and not t.exception()}


def watch(frame, event, _):
    """Python calls this for every line of load_profile, and each time the function stops or ends."""
    if frame.f_code is not load_profile.__code__:
        return None
    if event == "line":
        lines.append(frame.f_lineno)
    elif event == "return":
        stops = linecache.getline(__file__, lines[-1]).strip()
        waits = "await" in stops
        news.append((clock(), "load_profile", f"{'waits at' if waits else 'ends with'}: {stops.split('(')[0]}", sorted(set(lines))))
        lines.clear()
    return watch


async def slow_motion():
    sys.settrace(watch)
    try:
        page = await load_profile(42)
    finally:
        sys.settrace(None)
    await asyncio.sleep(1)
    print("  time  who              what")
    for at, who, what, *ran in news:
        print(f"{at:4} ms  {who:16} {'runs ' + str(len(ran[0])) + ' lines, ' if ran else ''}{what}")
    print("answer:", json.dumps(page))


async def compare(function):
    try:
        page = await function(42)
        parts = len(page) if function is not load_profile else len(page) - 1 - ("missing" in page)
        result = f"{parts} parts at {clock()} ms"
    except OSError:
        result = f"error at {clock()} ms"
    answered = clock()
    await asyncio.sleep(2)
    after = sum(max(0, at - answered) for at, _, what in news if what != "begins")
    return result, after


async def called_off():
    """The visitor leaves after 50 ms: does the call reach all three parts?"""
    news.clear()
    page = asyncio.create_task(load_profile(42))
    await asyncio.sleep(0.050)
    page.cancel()
    await asyncio.sleep(2)
    return [part for at, part, what in news if (at, what) == (50, "is stopped")]


async def real(started):
    global clock
    clock = lambda: round((asyncio.get_running_loop().time() - started) * 1000)
    page = await load_profile(42)
    print(f"answer after {clock()} ms: {json.dumps(page)}")
    print("news:", ", ".join(f"{part} {what} at {at}" for at, part, what in news if what != "begins"))


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "real":
        async def main():
            await real(asyncio.get_running_loop().time())
        asyncio.run(main())
    elif mode == "plans":
        expected = {(one_by_one, "good"): ("3 parts at 440 ms", 0), (one_by_one, "bad"): ("error at 200 ms", 0),
                    (together, "good"): ("3 parts at 240 ms", 0), (together, "bad"): ("error at 120 ms", 780),
                    (deadline_only, "good"): ("3 parts at 240 ms", 0), (deadline_only, "bad"): ("1 parts at 300 ms", 600),
                    (load_profile, "good"): ("3 parts at 240 ms", 0), (load_profile, "bad"): ("1 parts at 300 ms", 0)}
        print(f"{'':16}{'good day':20}{'bad day':20}work after the answer")
        for function in one_by_one, together, deadline_only, load_profile:
            row = []
            for name, day in ("good", GOOD), ("bad", BAD):
                news.clear()
                row.append(numberclock.run(compare(function)))
                assert row[-1] == expected[function, name], (function, name, row[-1])
            print(f"{function.__name__:16}{row[0][0]:20}{row[1][0]:20}{row[1][1]} ms".replace("1 parts", "1 part "))
        stopped = numberclock.run(called_off())
        assert stopped == list(day)
        print("load_profile itself is canceled at 50 ms, stopped at 50 ms:", ", ".join(stopped))
    elif mode == "":
        numberclock.run(slow_motion())
    else:
        sys.exit("Say nothing, plans or real.")
