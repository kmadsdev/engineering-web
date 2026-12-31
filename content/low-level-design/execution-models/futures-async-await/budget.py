# A page with 300 ms, a service that needs 80 of them for itself, and a search behind that service. Who works for nobody?
# Run: python3 budget.py          (on a clock that's only a number)
import asyncio

import numberclock

now = numberclock.ms
ENDS = 300                                           # the page's own moment, in ms


async def search(log, until):
    """900 ms of work in pieces of 10. It looks at its own limit, because nobody can call it over the network."""
    while now() < until and now() < 80 + 900:
        await asyncio.sleep(0.010)
    log["search stops"] = now()


async def recommendations(log, until, hand_on):
    await asyncio.sleep(0.080)                       # reads what the customer bought before
    job = asyncio.create_task(search(log, until if hand_on else now() + 500))
    log["search was given"] = (until if hand_on else now() + 500) - now()
    await job


async def page(hand_on):
    log = {}
    service = asyncio.create_task(recommendations(log, ENDS, hand_on))
    await asyncio.wait([service], timeout=(ENDS - now()) / 1000)
    log["page answers"] = now()
    await service
    return log

for hand_on in False, True:
    log = numberclock.run(page(hand_on))
    wasted = log["search stops"] - log["page answers"]
    print(f"{'the deadline travels along' if hand_on else 'each service has its own 500 ms':32} search was given {log['search was given']} ms, "
          f"stops at {log['search stops']}, works {wasted} ms for nobody")
    assert wasted == (0 if hand_on else 280)
