"use strict";
// The deepest plain recursion, 10,000,000 tail calls, and the deepest JSON. node stops.js, or jsc stops.js (Safari's engine)
const say = typeof process === "undefined" ? print : console.log;
let level = 0;
function down() { level++; return 1 + down(); }
function walk(n, sum) { return n === 0 ? sum : walk(n - 1, (sum * 31 + n) % 1000003); }
try { down(); } catch (e) { say(level + "|" + e); }
try { say("finished " + walk(10000000, 0)); } catch (e) { say(String(e)); }
const nested = n => { try { JSON.parse("[".repeat(n) + "]".repeat(n)); return ""; } catch (e) { return String(e); } };
const error = nested(1000000);
say(error || "1,000,000 levels of JSON: no error");
