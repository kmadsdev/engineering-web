// 500 small requests a second, 1 ms of work each, and at 200 ms somebody sends 40 MB of JSON. Who waits how long?
// Run: node --expose-gc lag.js sizes        or: node --expose-gc lag.js cures        or: python3 lag.py sizes
const net = require("node:net");
const { fork } = require("node:child_process");
const { monitorEventLoopDelay } = require("node:perf_hooks");
const { Worker, isMainThread, parentPort } = require("node:worker_threads");

const ROWS = {
  sizes: [["none", 0], ["at once", 1], ["at once", 10], ["at once", 40]],
  cures: [["at once", 40], ["pieces", 40], ["worker, all back", 40], ["worker, answer back", 40]],
};
const ROUNDS = 3, WINDOW = process.argv[2] === "cures" ? 1200 : 900, EVERY = 2, BIG_AT = 200;
const CLIENTS = WINDOW / EVERY;               // each connection sends one small request, like 450 or 600 players who move once

const count = (games) => games.reduce((sum, game) => sum + game.moves.length, 0);

function body(megabytes) {                   // an array with one game per line
  const moves = "e2e4 e7e5 g1f3 b8c6 f1b5 a7a6 b5a4 g8f6 e1g1 f8e7 f1e1 b7b5 a4b3 d7d6 c2c3 e8g8 h2h3 c6b8".split(" ");
  const lines = [];
  for (let size = 0, id = 1; size < megabytes * 1e6; id++) {
    const line = JSON.stringify({ id, white: "player" + id % 977, black: "player" + id % 991, result: "1-0", moves });
    lines.push(line);
    size += line.length + 2;
  }
  return Buffer.from("[\n" + lines.join(",\n") + "\n]");
}

function atOnce(data, done) {
  done(count(JSON.parse(data.toString())));
}

function pieces(data, done) {                // 512 KB of whole lines, then everybody else gets a turn
  let from = 2, sum = 0;
  (function piece() {
    const cut = data.indexOf("\n", from + 524288);
    const to = cut < 0 || cut >= data.length - 2 ? data.length - 2 : cut - 1;      // the end, or up to the comma
    try {
      sum += count(JSON.parse("[" + data.toString("utf8", from, to) + "]"));
    } catch {
      return done(null);                     // not a list of games. Without this one bad line ends the server
    }
    from = to + 2;
    if (from < data.length - 2) setImmediate(piece); else done(sum);
  })();
}

const answers = { "at once": atOnce, "pieces": pieces };

function server() {
  const delay = monitorEventLoopDelay({ resolution: 10 });
  const worker = new Worker(__filename);
  let data;
  const door = net.createServer((socket) => socket.setNoDelay().on("data", (text) => {
    for (const line of text.toString().trim().split("\n")) {
      if (line.startsWith("big")) {
        const way = line.slice(4), start = performance.now();
        const done = (sum) => socket.write(`big ${performance.now() - start} ${sum}\n`);
        if (answers[way]) answers[way](data, done);
        else {
          worker.once("message", (back) => done(typeof back === "number" ? back : count(back)));
          worker.postMessage([way, data.buffer], [data.buffer]);     // the 40 MB change hands, nothing is copied
        }
      } else {
        const end = performance.now() + 1;
        while (performance.now() < end);
        socket.write(line + "\n");
      }
    }
  }));
  process.on("disconnect", () => process.exit());      // never outlive the program that started us
  setTimeout(() => process.exit(1), 50000).unref();
  process.on("message", (megabytes) => {
    if (megabytes >= 0) {
      const text = body(megabytes);
      data = Buffer.from(new Uint8Array(text).buffer);
      gc(); worker.postMessage("gc");
      delay.reset(); delay.enable();
      process.send("ready");
    } else {
      delay.disable();
      process.send([delay.percentile(50), delay.percentile(99), delay.max, delay.count].map((x, i) => i < 3 ? x / 1e6 : x));
    }
  });
  door.listen(0, "127.0.0.1", () => process.send(door.address().port));
}

if (!isMainThread) {
  parentPort.on("message", (message) => {
    if (message === "gc") return gc();
    const games = JSON.parse(Buffer.from(message[1]).toString());
    parentPort.postMessage(message[0] === "worker, all back" ? games : count(games));
  });
} else if (process.send) server();
else main();

async function main() {
  setTimeout(() => { console.log("no answer for 40 s, so it ends"); process.exit(1); }, 40000).unref();
  const rows = ROWS[process.argv[2]];
  if (!rows) return console.log("Run: node --expose-gc lag.js sizes, or cures");
  const child = fork(__filename, { execArgv: ["--expose-gc"] });
  const hear = () => new Promise((done) => child.once("message", done));
  const port = await hear();
  const sockets = [];
  let window;
  for (let i = 0; i <= CLIENTS; i++) {
    const socket = net.connect(port, "127.0.0.1").setNoDelay();
    await new Promise((done) => socket.once("connect", done));
    let rest = "";
    socket.on("data", (text) => {
      const lines = (rest + text).split("\n");
      rest = lines.pop();
      for (const line of lines) window(line);
    });
    sockets.push(socket);
  }
  const results = rows.map(() => []);
  for (let round = 0; round < ROUNDS; round++) {
    for (let r = 0; r < rows.length; r++) {
      const [way, size] = rows[(r + round) % rows.length];
      child.send(size);
      await hear();
      const waits = [], start = performance.now() + 20;
      let sent = 0, big = way === "none" ? [0, 0] : null, asked = big !== null;
      await new Promise((done) => {
        window = (line) => {
          if (line.startsWith("big")) big = line.split(" ").slice(1).map(Number);
          else waits[line] = performance.now() - start - line * EVERY;      // from the moment it was due
          if (big && waits.filter((x) => x !== undefined).length === CLIENTS) done();
        };
        (function send() {
          const now = performance.now() - start;
          if (!asked && now >= BIG_AT) { asked = true; sockets[CLIENTS].write(`big ${way}\n`); }
          for (; sent < CLIENTS && sent * EVERY <= now; sent++) sockets[sent].write(sent + "\n");
          if (sent < CLIENTS || !asked) setTimeout(send, 1);
        })();
      });
      child.send(-1);
      results[(r + round) % rows.length].push({ waits, big, delay: await hear() });
    }
  }
  child.disconnect();
  const middle = (list) => [...list].sort((a, b) => a - b)[list.length >> 1];
  console.log(`median of ${ROUNDS} rounds, times in ms. ${CLIENTS} small requests in each`);
  console.log("the big body           MB   done after   longest wait   over 10 ms   loop delay: p50    p99    max  samples   over 10 ms by hand");
  rows.forEach(([way, size], r) => {
    const all = results[r], column = (f, digits, width) => middle(all.map(f)).toFixed(digits).padStart(width);
    console.log(way.padEnd(20) + String(size).padStart(5) + column((x) => x.big[0], 0, 13) + column((x) => Math.max(...x.waits), 0, 15)
      + column((x) => x.waits.filter((w) => w > 10).length, 0, 13) + column((x) => x.delay[0], 0, 17) + column((x) => x.delay[1], 0, 7)
      + column((x) => x.delay[2], 0, 7) + column((x) => x.delay[3], 0, 9)
      + (way === "at once" ? column((x) => Math.max(0, x.big[0] - 10), 0, 21) : "-".padStart(21)));   // 500/s x 2 x (T - 10 ms)
  });
  rows.forEach(([way, size], r) => {         // for the graph: the median wait of every 10th request
    const line = [];
    for (let i = 0; i < CLIENTS; i += 10) line.push(middle(results[r].map((x) => x.waits[i])).toFixed(1));
    console.log(`points ${way} ${size}: ${line.join(" ")}`);
  });
  const sums = new Set(results.flat().filter((x) => x.big[1]).map((x) => x.big[1]));
  if (process.argv[2] === "cures" && sums.size !== 1) throw new Error("the ways don't count the same moves");
}
