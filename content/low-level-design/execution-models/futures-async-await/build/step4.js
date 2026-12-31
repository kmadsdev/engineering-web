// The deadline, and a cancel that really arrives at the cobbler.
const { all, race, sleep, run, say } = require("./step3.js");

const within = (ms, begin, instead) => {
  const stop = new AbortController();
  const answer = race([begin(stop.signal), sleep(ms, stop.signal).then(() => instead)]);
  const end = () => stop.abort(new Error("not needed any more"));
  answer.then(end, end);                               // decided: everybody may go home
  return answer;
};
async function cobbler(signal) {
  let steps = 0;
  try {
    while (steps < 10) { await sleep(90, signal); steps += 1; }
    return "yellow shoes, new soles";
  } finally { say(`the cobbler puts down his hammer after ${steps} of 10 steps`); }
}
module.exports = { within, cobbler };

if (require.main === module) {
  const heard = process.argv[2] !== "deaf";
  within(300, signal => cobbler(heard ? signal : undefined), "sneakers")
    .then(shoes => say("Nikolaj leaves in: " + shoes));
  run();
}
