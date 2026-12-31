"""The layers of step 2 and 3 around an async function, first as they are, then written for it."""
import asyncio

calls = 0


async def page(ticket, path):
    """Fails twice, then works."""
    global calls
    calls += 1
    await asyncio.sleep(0)
    if calls % 3:
        raise ConnectionError("error 503")
    return f"page of {path}"


def retry(inner, tries=3):
    def layer(ticket, path):
        for left in range(tries - 1, -1, -1):
            try:
                return inner(ticket, path)            # gives back a coroutine, nothing has run yet
            except ConnectionError:
                if not left:
                    raise
    return layer


def retry_async(inner, tries=3):
    async def layer(ticket, path):
        for left in range(tries - 1, -1, -1):
            try:
                return await inner(ticket, path)      # the failure arrives here
            except ConnectionError:
                if not left:
                    raise
    return layer


def cache(inner):
    kept = {}
    def layer(ticket, path):
        if path not in kept:
            kept[path] = inner(ticket, path)
        return kept[path]
    return layer


async def visit(title, call, times=1):
    global calls
    calls = 0
    for _ in range(times):
        try:
            result = await call("gaspar", "/today")
        except Exception as error:
            result = f"{type(error).__name__}: {error}"
        print(f"{title:15} server asked {calls} times  {result}")


async def main():
    await visit("plain retry", retry(page))
    await visit("async retry", retry_async(page))
    async def healthy(ticket, path):
        global calls
        calls += 1
        return f"page of {path}"
    await visit("plain cache", cache(healthy), times=2)


if __name__ == "__main__":
    asyncio.run(main())
