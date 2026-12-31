// Bytes per entry of a JavaScript Map with small-integer keys and values. node --expose-gc mem.js
gc(); const before = process.memoryUsage().heapUsed;
const m = new Map();
for (let i = 0; i < 1e6; i++) m.set(i * 1009, i);
gc(); console.log(`Map: ${((process.memoryUsage().heapUsed - before) / m.size).toFixed(1)} bytes per entry, node ${process.version}`);
