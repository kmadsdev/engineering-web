# Step 1: pass it on. The server knows who is connected, and has no pigeonholes. Run: python3 step1.py
import asyncio, json

def put(line, **frame):                                     # one frame is one line of JSON
    if not line.is_closing(): line.write(json.dumps(frame).encode() + b"\n")

async def until(true, seconds=10):                          # wait for something that the network will bring
    for _ in range(seconds * 100):
        if true(): return
        await asyncio.sleep(0.01)
    raise TimeoutError("this should have happened by now")

class Server:
    def __init__(self): self.online = {}                    # who is at home: name -> open line
    async def start(self, port=0):
        self.tcp = await asyncio.start_server(self.connection, "127.0.0.1", port)
        return self.tcp.sockets[0].getsockname()[1]
    async def connection(self, reader, line):               # runs once for each connected phone
        me = None
        try:
            async for raw in reader:
                frame = json.loads(raw)
                if frame["type"] == "HELLO": me = frame["me"]; self.online[me] = line
                self.on(me, line, frame)
        except ConnectionError: pass
        if self.online.get(me) is line: del self.online[me]
    def on(self, me, line, frame):
        if frame["type"] != "SEND": return
        to, text = frame["to"], frame["text"]
        if to in self.online: put(self.online[to], type="DELIVER", sender=me, text=text)
        else: print(f"  server: {to} isn't connected, '{text}' is gone")

class Phone:
    def __init__(self, name, port): self.name, self.port, self.screen = name, port, []
    async def connect(self, **more):
        reader, self.line = await asyncio.open_connection("127.0.0.1", self.port)
        put(self.line, type="HELLO", me=self.name, **more)
        self.task = asyncio.create_task(self.listen(reader))
    async def listen(self, reader):
        try:
            async for raw in reader: self.on(json.loads(raw))
        except ConnectionError: pass
    def on(self, frame):
        if frame["type"] == "DELIVER": self.screen.append(frame["text"])
    def send(self, to, text): put(self.line, type="SEND", to=to, text=text)

async def main():
    server = Server(); port = await server.start()
    ana, rui = Phone("ana", port), Phone("rui", port)
    await ana.connect(); await rui.connect(); await until(lambda: len(server.online) == 2)
    ana.send("rui", "Are you there?"); await until(lambda: rui.screen)
    print("Rui's screen:", rui.screen)
    rui.line.close(); await until(lambda: "rui" not in server.online)
    ana.send("rui", "Bring a cake"); await asyncio.sleep(0.2)
    await rui.connect(); await asyncio.sleep(0.2)
    print("Rui is back: ", rui.screen)

if __name__ == "__main__": asyncio.run(main())
