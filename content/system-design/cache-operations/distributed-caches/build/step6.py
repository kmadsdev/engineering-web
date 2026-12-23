"""Step 6, break it again: a canceled read leaves its answer in the connection for the next user."""
import asyncio, sys
from step1 import pack
from step2 import Server, Timed

class Line:
    """One connection that all requests of a program take in turns."""
    def __init__(self, port, careful):
        self.port, self.careful, self.pipe = port, careful, None

    async def ask(self, *words, slow=0):
        if self.pipe is None:
            self.pipe = await asyncio.open_connection("127.0.0.1", self.port)
        reader, writer = self.pipe
        try:
            writer.write(pack(*words))
            await asyncio.sleep(slow)               # the answer is on its way, and we aren't back yet
            size = int((await reader.readline())[1:])
            return (await reader.readexactly(size + 2))[:-2].decode()
        except asyncio.CancelledError:
            if self.careful:                        # the cure: a connection with an open question is thrown away
                writer.close()
                self.pipe = None
            raise

async def main(careful):
    server = Server(Timed())
    for name in ("ana", "ben", "elif"):
        server.store.notes[b"user:" + name.encode()] = b"card of " + name.encode()
    line = Line(server.port, careful)
    request = asyncio.create_task(line.ask("GET", "user:ana", slow=0.2))
    await asyncio.sleep(0.05)
    request.cancel()                                # Ana closes the page
    await asyncio.wait([request])                   # let her request end before anybody takes the line
    for name in ("ben", "elif"):
        print(f"{name:5} asks for user:{name:5} and gets: {await line.ask('GET', 'user:' + name)}")

asyncio.run(main(careful="careful" in sys.argv))
