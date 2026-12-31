// Two versions of the same hash: murmur2 as KafkaJS had it until 2.0, and as Java has it. Run: node kafkajs.js
// The old one is shortened from legacy/murmur2.js of KafkaJS (MIT licence). Each of its two mistakes can be switched off.
function murmur2(key, { wholeBlocks, exact }) {
  const data = Buffer.from(key), n = data.length, M = 0x5bd1e995
  const times = (a) => exact ? Math.imul(a, M) : a * M        // a * M can need 62 bits, a number in JavaScript keeps 53
  let h = 0x9747b28c ^ n
  const blocks = wholeBlocks ? Math.floor(n / 4) : n / 4      // 7 letters: 1.75 blocks, so i = 0 and i = 1
  for (let i = 0; i < blocks; i++) {
    const at = i * 4                                          // past the end, data[...] & 0xff is 0
    let k = (data[at] & 0xff) + ((data[at + 1] & 0xff) << 8) + ((data[at + 2] & 0xff) << 16) + ((data[at + 3] & 0xff) << 24)
    k = times(k); k ^= k >>> 24; k = times(k)
    h = times(h); h ^= k
  }
  const rest = n & ~3
  switch (n % 4) {
    case 3: h ^= (data[rest + 2] & 0xff) << 16
    case 2: h ^= (data[rest + 1] & 0xff) << 8
    case 1: h ^= data[rest] & 0xff; h = times(h)
  }
  h ^= h >>> 13; h = times(h); h ^= h >>> 15
  return h
}
const java = (key) => murmur2(key, { wholeBlocks: true, exact: true })
const old = (key) => murmur2(key, { wholeBlocks: false, exact: false })
const partition = (h, n) => (h & 0x7fffffff) % n
module.exports = { java, old }
if (require.main === module) {
  const { equal } = require('assert')
  equal(java('foobar'), -790332482)                           // from the tests of Kafka itself
  equal(java('21'), -973932308)
  equal(java('a-little-bit-long-string'), -985981536)
  equal(old('100:48069'), 1713501762)                         // both numbers stand in the bug report
  equal(java('100:48069'), 1009543857)
  for (const [key, n] of [['100:48069', 12], ['cart:42', 64]]) {
    console.log(`${key}: partition of ${n} with Java ${partition(java(key), n)}, with the old KafkaJS ${partition(old(key), n)}`)
  }
  const share = (first, version) => {
    let same = 0
    for (let i = first; i < first + 9000; i++) same += partition(java(`cart:${i}`), 64) === partition(version(`cart:${i}`), 64)
    return (same / 90).toFixed(1).padStart(5) + ' %'
  }
  console.log('same partition as Java, 9,000 keys per row')
  console.log('letters in the key      as it was  blocks repaired  products repaired  both')
  for (const [n, first] of [[9, 1000], [10, 10000], [11, 100000], [12, 1000000]]) {
    const row = [old, k => murmur2(k, { wholeBlocks: true, exact: false }), k => murmur2(k, { wholeBlocks: false, exact: true }), java]
    console.log((`${String(n).padStart(2)}, cart:${first} on`.padEnd(24) + row.map(v => share(first, v).padEnd(16)).join('')).trimEnd())
  }
}
