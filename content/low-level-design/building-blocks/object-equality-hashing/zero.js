// JavaScript's answers. Started by zero.py
const yes = (b) => (b ? "yes" : "no");
const other = new Float64Array(new BigUint64Array([0x7ff8000000000001n]).buffer)[0];
for (const [name, a, b] of [["0.0 and -0.0", 0.0, -0.0], ["NaN and itself", NaN, NaN], ["two NaN", NaN, other],
  ["1 and 1.0", 1, 1.0], ["1 and true", 1, true]])
  console.log(`${name}|${yes(a === b)}, ${yes(Object.is(a, b))}, ${new Map([[a, "x"], [b, "y"]]).size}`);
