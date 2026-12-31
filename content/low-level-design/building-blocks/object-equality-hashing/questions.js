// The same card in JavaScript's Map, which asks only: is it the same object? Started by questions.py
for (let port = 5433; port <= 5440; port++) {
  const key = { host: "db1", port: 5432 };
  const pools = new Map([[key, "pool"]]);
  key.port = port;
  const walked = [...pools.keys()].some((k) => k.host === key.host && k.port === key.port);
  console.log([0, pools.has(key), pools.has({ host: "db1", port }), pools.has({ host: "db1", port: 5432 }), walked]
    .map(Number).join(" "));
}
