# Ten parcels go through a hatch with room for one. A clock ticks every 100 ms, and whoever is waiting then breaks off.
# Run: python3 lost.py          (on a clock that's only a number)
import asyncio

import numberclock


async def put(hatch, free, parcel):
    await free.acquire()                             # may take a while
    hatch.append(parcel)


async def careless(parcels, hatch, free):
    lost = 0
    while parcels:
        parcel = parcels.pop(0)                      # taken off the pile first ...
        try:
            await asyncio.wait_for(put(hatch, free, parcel), 0.1)
        except asyncio.TimeoutError:                 # ... and in nobody's hands now
            lost += 1
    return lost


async def careful(parcels, hatch, free):
    while parcels:
        try:
            await asyncio.wait_for(free.acquire(), 0.1)
        except asyncio.TimeoutError:                 # nothing has been touched yet, so breaking off is harmless
            continue
        hatch.append(parcels.pop(0))                 # from here on there's no await, so nobody can break in
    return 0


async def main(send):
    hatch, arrived, free = [], [], asyncio.Semaphore(1)

    async def receiver():                            # needs 250 ms for each parcel
        while True:
            if hatch:
                arrived.append(hatch.pop(0))
                await asyncio.sleep(0.250)
                free.release()
            else:
                await asyncio.sleep(0.001)

    other = asyncio.create_task(receiver())
    lost = await send(list(range(1, 11)), hatch, free)
    await asyncio.sleep(1)
    other.cancel()
    print(f"{send.__name__:9} arrived: {arrived}")
    assert len(arrived) + lost == 10
    return lost

assert numberclock.run(main(careless)) == 6
assert numberclock.run(main(careful)) == 0
