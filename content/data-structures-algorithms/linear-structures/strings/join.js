// Joins n parts of 10 letters, the smallest of 5 runs in ms. Started by joining.py
const plus = n => { let s = ""; for (let i = 0; i < n; i++) s += "Zoe & Finn"; return s; };
const flat = n => { const s = plus(n); return s.charCodeAt(5) + Buffer.from(s).length; };    // reading it makes one block
const array = n => { const a = []; for (let i = 0; i < n; i++) a.push("Zoe & Finn"); return a.join(""); };
for (const [name, way] of [["Node s += part", plus], ["Node s += part and read", flat], ["Node parts.join", array]]) {
  for (let i = 0; i < 300; i++) way(1000);
  console.log(name + "," + process.argv.slice(2).map(n => {
    let best = 1e9;
    for (let r = 0; r < 5; r++) { const t = performance.now(); way(+n); best = Math.min(best, performance.now() - t); }
    return best.toFixed(3);
  }).join(","));
}
