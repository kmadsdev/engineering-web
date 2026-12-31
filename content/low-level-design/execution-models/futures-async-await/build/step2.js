// A ticket that keeps the rules of JavaScript's own Promise.
class Ticket {
  #state = "pending"; #value; #waiters = [];

  constructor(begin) {
    const { resolve, reject } = this.#ends();
    try { begin(resolve, reject); } catch (error) { reject(error); }
  }
  #ends() {                                            // the shop's half: only its first word counts
    let used = false;
    const once = go => value => { if (!used) { used = true; go(value); } };
    return { resolve: once(value => this.#resolve(value)), reject: once(error => this.#settle("failed", error)) };
  }
  #resolve(value) {
    if (value === this) return this.#settle("failed", new TypeError("a ticket can't wait for itself"));
    let then;
    try { then = Object(value) === value ? value.then : undefined; } catch (error) { return this.#settle("failed", error); }
    if (typeof then !== "function") return this.#settle("done", value);
    const { resolve, reject } = this.#ends();          // the value is a ticket itself: wait for that one
    queueMicrotask(() => { try { then.call(value, resolve, reject); } catch (error) { reject(error); } });
  }
  #settle(state, value) {
    this.#state = state;
    this.#value = value;
    for (const call of this.#waiters) queueMicrotask(call);
    this.#waiters = [];
  }
  then(onDone, onFailed) {
    return new Ticket((resolve, reject) => {           // every then gives a new ticket
      const call = () => {
        const done = this.#state === "done", handler = done ? onDone : onFailed;
        if (typeof handler !== "function") return (done ? resolve : reject)(this.#value);
        try { resolve(handler(this.#value)); } catch (error) { reject(error); }
      };
      if (this.#state === "pending") this.#waiters.push(call);
      else queueMicrotask(call);
    });
  }
  catch(onFailed) { return this.then(undefined, onFailed); }
  static resolve(value) { return value instanceof Ticket ? value : new Ticket(resolve => resolve(value)); }
  static reject(error) { return new Ticket((_, reject) => reject(error)); }
}
module.exports = { Ticket };

if (require.main === module) {
  const papers = new Ticket((_, reject) => setTimeout(() => reject(new Error("machine broken")), 120));
  papers.then(value => console.log("never printed", value))
        .catch(error => { console.log("caught two tickets later:", error.message); return "show them on the phone"; })
        .then(plan => new Ticket(resolve => setTimeout(() => resolve(plan), 10)))
        .then(plan => console.log("plan B:", plan));
}
