# What happens when an ordinary function calls an async one? Run: python3 colors.py
import asyncio
import warnings

warnings.simplefilter("ignore")


async def price(book):
    await asyncio.sleep(0)                      # asks another server
    return 40


def total(books):                               # an ordinary function
    return sum(price(b) for b in books)


async def total_async(books):                   # the same, repainted
    return sum([await price(b) for b in books])


print("price('atlas') gives a", type(price("atlas")).__name__)
try:
    print(total(["atlas", "letters"]))
except TypeError as error:
    print("total():", error)
print("total_async():", asyncio.run(total_async(["atlas", "letters"])))
