// How many of n new connections, opened in the same moment, does this computer let in? node crowd.js [places in its waiting room]
const net = require("net");
const server = net.createServer(socket => socket.on("error", () => {}));
server.listen(0, "127.0.0.1", Number(process.argv[2] || 511), async () => {
  for (const n of [100, 200, 400]) {
    const counts = [];
    for (let run = 0; run < 5; run += 1) {
      const all = await Promise.allSettled(Array.from({ length: n }, () => new Promise((resolve, reject) => {
        const socket = net.connect(server.address().port, "127.0.0.1", () => setTimeout(() => { socket.destroy(); resolve(); }, 50));
        socket.on("error", reject);
      })));
      counts.push(all.filter(x => x.status === "rejected").length);
    }
    console.log(n, "connections, refused in five runs:", counts.join(" "));
  }
  process.exit(0);
});
