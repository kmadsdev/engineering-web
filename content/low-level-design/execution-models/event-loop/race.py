# The last seat of a tournament, two players, one thread. Run: python3 race.py
import asyncio


async def allowed(name):
    await asyncio.sleep(0.001)                # a real wait, so the others get a turn
    return name != "Eve"                      # Eve isn't allowed to play


async def careless(name, seats, players):
    if seats["free"] > 0:                     # looks
        if await allowed(name):               # asks the database, and the others get a turn
            seats["free"] -= 1                # writes, on the strength of what it saw earlier
            players.append(name)


async def careful(name, seats, players):
    if seats["free"] > 0:
        seats["free"] -= 1                    # looks and takes in one go, nobody can come between
        yes = False
        try:
            yes = await allowed(name)
        finally:
            if not yes:
                seats["free"] += 1            # refused, or the database failed: give the seat back
        if yes:
            players.append(name)


async def evening(join, *names):
    seats, players = {"free": 1}, []
    await asyncio.gather(*(join(name, seats, players) for name in names))
    print(f"{join.__name__:9} {' and '.join(names):12} seats left: {seats['free']:2}, players: {players}")

asyncio.run(evening(careless, "Ana", "Ben"))
asyncio.run(evening(careful, "Ana", "Ben"))
asyncio.run(evening(careful, "Eve"))
