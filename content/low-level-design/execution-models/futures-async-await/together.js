// 1 to 20 calls, one after the other and together, over HTTP to a server on this computer that needs 20 ms for each answer.
// node together.js            the table        node together.js 200      the same for 200 calls, with a limit of ten
const http = require("http");

const PLACES = 5;                                     // the small server works on five requests at a time
const agent = new http.Agent({ keepAlive: true, maxSockets: 300 });
const median = xs => xs.sort((a, b) => a - b)[Math.floor(xs.length / 2)];

function serve(places) {
  let free = places;
  const line = [];
  const start = answer => setTimeout(() => {
    answer.end("ok");
    const next = line.shift();
    if (next) start(next); else free += 1;
  }, 20);
  const server = http.createServer((_, answer) => { if (free > 0) { free -= 1; start(answer); } else line.push(answer); });
  server.keepAliveTimeout = 60000;                    // a connection may rest during the slow rows
  return new Promise(done => server.listen(0, "127.0.0.1", () => done(server)));
}
const call = server => new Promise((resolve, reject) => {
  http.get({ host: "127.0.0.1", port: server.address().port, agent }, answer => {
    answer.resume();
    answer.on("end", resolve);
  }).on("error", reject);
});
async function oneByOne(server, n) {
  for (let i = 0; i < n; i += 1) await call(server);
}
const together = (server, n) => Promise.all(Array.from({ length: n }, () => call(server)));
async function tenAtATime(server, n) {
  let next = 0;
  const helper = async () => { while (next < n) { next += 1; await call(server); } };
  await Promise.all(Array.from({ length: 10 }, helper));
}
async function time(way, server, n, runs) {
  const took = [];
  for (let r = 0; r < runs; r += 1) {
    const from = performance.now();
    await way(server, n);
    took.push(performance.now() - from);
  }
  return Math.round(median(took));
}
(async () => {
  const wide = await serve(Infinity), small = await serve(PLACES);
  await together(wide, 20);                           // open the connections before the clock runs
  await together(small, 20);
  if (process.argv[2] === "200") {
    for (const n of [50, 100, 150, 200]) await together(wide, n);   // a few new connections at a time
    console.log("200 calls of 20 ms");
    for (const [name, way] of Object.entries({ "one after the other": oneByOne, "ten at a time": tenAtATime, "all together": together })) {
      console.log(`${name.padEnd(20)} ${String(await time(way, wide, 200, way === oneByOne ? 1 : 5)).padStart(5)} ms`);
    }
  } else {
    console.log("calls  one after the other  together  together, the server has 5 places");
    for (const n of [1, 2, 3, 5, 6, 10, 15, 20]) {
      const row = [await time(oneByOne, wide, n, 3), await time(together, wide, n, 5), await time(together, small, n, 5)];
      console.log(`${String(n).padStart(5)}  ${String(row[0]).padStart(16)} ms  ${String(row[1]).padStart(5)} ms  ${String(row[2]).padStart(5)} ms`);
    }
  }
  process.exit(0);
})();
