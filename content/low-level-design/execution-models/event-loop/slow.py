# Python's own loop tells on a slow callback, if you ask it to. Run: python3 slow.py
import asyncio
import json
import logging
import os
import sys


class Short(logging.Formatter):
    def format(self, record):                 # the usual form, only without the folder of this file
        return super().format(record).replace(os.path.dirname(os.path.abspath(__file__)) + os.sep, "")


output = logging.StreamHandler(sys.stdout)
output.setFormatter(Short("%(levelname)s:%(name)s:%(message)s"))
logging.getLogger().addHandler(output)
text = json.dumps([{"id": n, "moves": ["e2e4", "e7e5", "g1f3", "b8c6"]} for n in range(400_000)])


def import_games():
    json.loads(text)


async def main():
    loop = asyncio.get_running_loop()
    loop.slow_callback_duration = 0.05        # seconds. Without this line it's 0.1
    loop.call_soon(import_games)
    await asyncio.sleep(0.01)

asyncio.run(main(), debug=True)
