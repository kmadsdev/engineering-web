// The JavaScript service: the letters as the language stores them, UTF-16 units
const mask = (1n << 64n) - 1n;
for (const name of process.argv.slice(2)) {
  let h = 0xcbf29ce484222325n;
  for (let i = 0; i < name.length; i++) h = (h ^ BigInt(name.charCodeAt(i))) * 0x100000001b3n & mask;
  console.log(h.toString(16).padStart(16, "0"));
}
