// The smallest ticket: a state, a value, and the list of those who want to be called.
class Ticket {
  constructor(begin) {
    this.state = "pending";
    this.value = undefined;
    this.waiters = [];
    const settle = state => value => {
      if (this.state !== "pending") return;            // only the first news counts
      this.state = state;
      this.value = value;
      for (const call of this.waiters) queueMicrotask(call);
      this.waiters = [];
    };
    begin(settle("done"), settle("failed"));
  }
  then(onDone, onFailed) {
    const call = () => (this.state === "done" ? onDone : onFailed)(this.value);
    if (this.state === "pending") this.waiters.push(call);
    else queueMicrotask(call);
  }
}

const suit = new Ticket((done, failed) => {
  setTimeout(() => { done("clean suit"); failed("a second stain"); }, 80);
});
console.log("ticket in hand:", suit.state);
suit.then(value => {
  console.log("Nikolaj is called:", value);
  suit.then(again => console.log("Kalina asks later:", again));
  console.log("state:", suit.state);
});
