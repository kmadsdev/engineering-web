// One turn of Node's loop with three hands up. The order is real, the clock is set: every callback takes 1 ms.
// Run: node turn.js        or: python3 turn.py
const net = require("node:net");
const { performance } = require("node:perf_hooks");

let clock = 0;
const turns = () => performance.nodeTiming.uvMetricsInfo.loopCount;
let first;
function work(what) {                       // really computes for 1 ms, so that the timer becomes due meanwhile
  const end = performance.now() + 1;
  while (performance.now() < end);
  console.log(`${String(clock).padStart(2)} to ${clock + 1} ms   turn ${turns() - first + 1}   ${what}`);
  clock += 1;
}

const boards = {
  3: () => { work("board 3: its move"); setImmediate(() => work("setImmediate, asked for by board 3")); },
  9: () => {
    work("board 9: Basti's move");
    Promise.resolve().then(() => work("promise: one more!")).then(() => work("promise: one more!"));
  },
  23: () => work("board 23: its move"),
};

const players = [];
const server = net.createServer((socket) => {
  socket.on("data", (data) => {
    first ??= turns();
    boards[data.toString()]();
    if (data.toString() === "23") setTimeout(() => { players.forEach((one) => one.destroy()); server.close(); }, 20);
  });
});
server.listen(0, "127.0.0.1", async () => {
  for (const _ of [3, 9, 23]) {
    const player = net.connect(server.address().port, "127.0.0.1");
    await new Promise((done) => player.once("connect", done));
    players.push(player);
  }
  setTimeout(() => setImmediate(() => {     // all three moves arrive while the loop is busy here
    [3, 9, 23].forEach((board, i) => players[i].write(String(board)));
    setTimeout(() => setTimeout(() => work("timer, due at 3 ms: the bell"), 3), 1);
    Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, 20);
  }), 50);
});
