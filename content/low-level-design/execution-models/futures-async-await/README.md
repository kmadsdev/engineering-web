<!-- HP-05.77 | deep | L -->
# Futures & Async/Await
`HP-05.77` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Execution Models · about 67 minutes

A future is a ticket for something that isn't there yet: a clean suit, a printed page, an answer from another computer. With it a program can start three things at once, go on, and collect the results later. Nearly every app and every website works this way. After this page you can explain at dinner what a ticket has to do with a slow web page, say what a function with `await` becomes inside, build a promise yourself that keeps the same rules as the one in your browser, and find the two faults that cost most: waiting in a row, and work that nobody stopped.

**Needs**: nothing for Level 1. For Level 2, the [Event Loop](../event-loop/README.md) helps. **Leads to**: [Structured Concurrency](../structured-concurrency/README.md), [Virtual Threads & Coroutines](../virtual-threads-coroutines/README.md), [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Three Errands and a Chair</a></td><td>Why three short errands can take the whole afternoon</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Three Tickets</a></td><td>What a slip of paper is good for that isn't a suit</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Yellow Sneakers</a></td><td>Too late, broken, and still at work: three things that can happen to a ticket</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Future</a></td><td>The same Saturday inside a computer, and the eight words for it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 19 minutes</td></tr>
    <!-- Begin & Wait -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Begin & Wait</h3>
    <h8>The ticket itself</h8></td>
    <td nowrap><code>BW-05</code></td><td><a href="#bw-05">Future: Three States</a></td><td>What a future knows, and why it changes only once</td></tr>
    <tr><td nowrap><code>BW-06</code></td><td><a href="#bw-06">await</a></td><td>What stops at an await, and what goes on</td></tr>
    <tr><td nowrap><code>BW-07</code></td><td><a href="#bw-07">Eager & Lazy Futures</a></td><td>Whether the work begins when you call, or only when you wait</td></tr>
    <tr><td nowrap><code>BW-08</code></td><td><a href="#bw-08">Promise: The Other Half</a></td><td>Who's allowed to settle a ticket, and how old code gets one</td></tr>
    <!-- Several Tickets -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Several Tickets</h3>
    <h8>Sum or maximum</h8></td>
    <td nowrap><code>ST-09</code></td><td><a href="#st-09">One by One & Together</a></td><td>How four seconds hide in a loop in which every call is fast</td></tr>
    <tr><td nowrap><code>ST-10</code></td><td><a href="#st-10">all, allSettled, race & any</a></td><td>What each of them gives you when one part fails, and when one never ends</td></tr>
    <tr><td nowrap><code>ST-11</code></td><td><a href="#st-11">Ten at a Time</a></td><td>How to begin many things without flooding whoever does the work</td></tr>
    <!-- When It Goes Wrong -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>When It Goes Wrong</h3>
    <h8>Too late, broken, stopped</h8></td>
    <td nowrap><code>GW-12</code></td><td><a href="#gw-12">Deadline</a></td><td>How to leave at 300 ms with what you have</td></tr>
    <tr><td nowrap><code>GW-13</code></td><td><a href="#gw-13">Errors in a Future</a></td><td>Who reads a failure if nobody asks, and why a try can miss it</td></tr>
    <tr><td nowrap><code>GW-14</code></td><td><a href="#gw-14">Cancellation</a></td><td>What a cancel is: a request, and never a switch</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Inside an Async Function -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Inside an Async Function</h3>
    <h8>Where it stands</h8></td>
    <td nowrap><code>IL-15</code></td><td><a href="#il-15">load_profile in Slow Motion</a></td><td>Which code runs at which millisecond of the bad day</td></tr>
    <tr><td nowrap><code>IL-16</code></td><td><a href="#il-16">State Machine Transformation</a></td><td>How a function can stop in the middle: a number and a few variables</td></tr>
    <tr><td nowrap><code>IL-17</code></td><td><a href="#il-17">Frames & Captured Variables</a></td><td>What a waiting call keeps in memory, and which line makes it a hundred times as much</td></tr>
    <tr><td nowrap><code>IL-18</code></td><td><a href="#il-18">Poll & Waker</a></td><td>The other design: a future that does nothing until somebody asks it</td></tr>
    <!-- What It Costs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>What It Costs</h3>
    <h8>Two measurements</h8></td>
    <td nowrap><code>WC-19</code></td><td><a href="#wc-19">Await Without Waiting</a></td><td>The price of an await when the answer is already there</td></tr>
    <tr><td nowrap><code>WC-20</code></td><td><a href="#wc-20">Fan-Out & the Slowest Part</a></td><td>Why a page of a hundred parts is slow, although each part nearly never is</td></tr>
    <!-- The Hard Part: Stop -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Hard Part: Stop</h3>
    <h8>Kalina's phone call, step by step</h8></td>
    <td nowrap><code>HS-21</code></td><td><a href="#hs-21">Who Hears a Cancel</a></td><td>How many steps the cobbler still takes after the call</td></tr>
    <tr><td nowrap><code>HS-22</code></td><td><a href="#hs-22">Cancel Safety</a></td><td>How a call that arrives at the wrong moment loses something</td></tr>
    <tr><td nowrap><code>HS-23</code></td><td><a href="#hs-23">Deadline Propagation</a></td><td>How a limit reaches a computer that nobody can call</td></tr>
    <tr><td nowrap><code>HS-24</code></td><td><a href="#hs-24">Vanishing Tasks</a></td><td>How Python tidies away a job in the middle of its work</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What it cost others</h8></td>
    <td nowrap><code>RC-25</code></td><td><a href="#rc-25">Node.js 15: Nobody Read It (2020)</a></td><td>How a warning became the end of the program</td></tr>
    <tr><td nowrap><code>RC-26</code></td><td><a href="#rc-26">C#: Don't Block on Async Code (2012)</a></td><td>Two that wait for each other: a button and the rest of its own function</td></tr>
    <tr><td nowrap><code>RC-27</code></td><td><a href="#rc-27">Oxide: Futurelock (2025)</a></td><td>The key goes to somebody who's next in line and whom nobody lets go on</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Start here</h8></td>
    <td nowrap><code>BY-28</code></td><td><a href="#by-28">Promise in Four Steps</a></td><td>From twenty lines to a deadline that calls the cobbler</td></tr>
    <tr><td nowrap><code>BY-29</code></td><td><a href="#by-29">Test Against Node's Promise</a></td><td>Whether your promise and the one in Node really do the same</td></tr>
    <tr><td nowrap><code>BY-30</code></td><td><a href="#by-30">Break It</a></td><td>Take away one rule at a time and see who notices</td></tr>
    <tr><td nowrap><code>BY-31</code></td><td><a href="#by-31">Exercises</a></td><td>Four tasks: each is a function that real libraries have</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-32</code></td><td><a href="#rf-32">What People Get Wrong</a></td><td>Nine sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-33</code></td><td><a href="#rf-33">Formulas & Glossary</a></td><td>Five sums and the words that came after Level 1</td></tr>
    <tr><td nowrap><code>RF-34</code></td><td><a href="#rf-34">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Three shops in one street, one Saturday, and an interview at four. No computer needed.

<a id="id-01"></a>
## `ID-01` Three Errands and a Chair
<!-- The Idea | A scene | Why three short errands can take the whole afternoon -->
It's Saturday, one o'clock, and Nikolaj is nervous. At four he has an interview at the puppet theater, his first in two years. The suit has a stain. The black shoes have a hole. And his papers, a hundred pages with photos of the puppets he has made, still have to be printed.

All three shops are in the same street. The dry cleaner needs forty minutes, the copy shop an hour, the cobbler two hours.

![A narrow cobbled street with small workshops and closed wooden doors. Worn leather shoes stand on a shelf in front](./figures/shoe-street.jpg)
*Figure 1: Whoever leaves shoes here doesn't have to stay beside them. A street of cobblers in Çorum, Turkey, in 2004. Photo: Dosseman, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:%C3%87orum_Shoe_repair_street_3281.jpg). Cropped and scaled down.*

Nikolaj has a plan. One thing after the other, so that nothing goes wrong. He takes the suit to the cleaner, sits down on the chair by the door, and waits.

![Three shops in a row. In front of the dry cleaner Nikolaj sits on a chair with the shoes and the papers still in his arms. The copy shop and the cobbler have nothing to do](./figures/chair.svg)
*Figure 2: He is busy waiting. Two of three shops could be working for him already, and they don't know that he exists.*

You see it at once. Forty minutes, then an hour, then two hours: he'd be done at twenty to five, and the interview is at four. Every single shop is quick enough. Only the order is wrong, and nobody in the street does anything wrong except the man on the chair.

It looks silly with a chair. In programs it's one of the most common mistakes there is, because there nobody sees the chair.

<a id="id-02"></a>
## `ID-02` Three Tickets
<!-- The Idea |  | What a slip of paper is good for that isn't a suit -->
His friend Kalina comes by, sees him sitting there, and pulls him up. She runs into all three shops, one after the other. That takes a few minutes, and then she has three small tickets in her hand.

![Two rows of bars from one o'clock to five. In the upper row the suit, the papers and the shoes follow each other and end at 4:40, after the interview has begun. In the lower row all three begin at one, and the last ends at three](./figures/plans.svg)
*Figure 3: The same three shops with the same work. One by one the times add up. Together only the longest one counts.*

The last shop would be done at three, a whole hour before the interview. No cobbler has worked faster for it.

A ticket isn't a suit. Nobody can wear it. But it can do a few things that a suit can't:

- You have it **at once**, long before the suit is clean.
- You can put it in your pocket, or give it to somebody else, who then picks up the suit.
- You can hold **several** and decide: I need all three. Or: whichever is ready first.
- You can leave your phone number with it: "Call me when there's news."

And one day there *is* news. Either the suit is clean, or something has gone wrong. From then on that ticket is settled, and it never changes again.

<a id="id-03"></a>
## `ID-03` Yellow Sneakers
<!-- The Idea |  | Too late, broken, and still at work: three things that can happen to a ticket -->
At twenty to two the cleaner calls. The suit is ready. At two the copy shop calls: the machine is broken, there will be no papers today. Is the interview off? No. Nikolaj has the photos on his phone, and he can show them there.

The cobbler doesn't call. He has taken off the old sole and found that the heel is rotten as well. At half past three Nikolaj has to leave, whatever is ready by then. He goes in his suit, and in yellow sneakers.

![Four pictures. At 1:40 the cleaner says that the suit is ready. At 2:00 the copy shop says that the machine is broken. At 3:30 Nikolaj leaves in a suit and yellow sneakers. At 8:30 in the evening the cobbler holds up a finished shoe in an empty street](./figures/afternoon.svg)
*Figure 4: One ticket went well, one failed, one was too late. The fourth picture is the one that programs forget.*

The interview goes well. The director likes the sneakers. But look at the last picture. Nobody has told the cobbler. He works until half past eight in the evening, very neatly, on a pair of shoes that nobody needs today any more. Five hours of work after Nikolaj has left.

**The cure is one phone call.** At half past three Kalina calls the cobbler: "Please stop, we don't need them today." He doesn't drop the shoe at that second. He sews the seam to its end, so that no shoe lies there half open, and then he puts down his needle.

![Two pictures. At 3:30 Kalina calls the cobbler and says please stop. A few minutes later the seam is closed and the cobbler serves somebody else](./figures/call.svg)
*Figure 5: Going away isn't enough. Somebody has to call, and the other one has to pick up the phone.*

That evening Kalina finds a fourth ticket in her winter coat. It's for an umbrella, from last February. She never left a number, and she never went back. The umbrella couldn't be repaired. That has been written on a card in the shop for ten months, and nobody has read it.

<a id="id-04"></a>
## `ID-04` Future
<!-- The Idea |  | The same Saturday inside a computer, and the eight words for it -->
Now the same Saturday in a web shop. Nikolaj opens his page there. To build it, the shop's computer needs his name, his orders, and a few suggestions of what he might like. Each of these is kept by another computer, and each takes a moment to answer.

![On the left the program that builds the page, with three tickets in its hand: name, orders, suggestions. From each ticket an arrow leads to another computer that works on it](./figures/computer.svg)
*Figure 6: The name has just arrived, two answers are still on their way. The program holds a ticket for each of the three.*

The program can sit on the chair: ask for the name, wait, ask for the orders, wait, ask for the suggestions, wait. Or it asks all three, and holds three tickets. Such a ticket is called a **future**, and in some languages a **promise**.

| Word | On that Saturday | What it means |
|---|---|---|
| Future | the ticket | a thing that stands for a result that isn't there yet |
| Pending | the shop is still at work | nobody knows yet how it will end |
| Done, failed | "your suit is ready", "the machine is broken" | the two ways in which it can end, and it ends only once |
| Await | waiting for the news of one ticket | this piece of the program goes on only when the result is there |
| Together | three tickets in the pocket | begin everything first, and wait only then |
| Deadline | half past three | the moment at which you go, with what you have |
| Cancel | Kalina's phone call | asking somebody to stop, because nobody needs the result |
| Unread failure | the card on the umbrella | something went wrong, and no one ever asked |

**Where the picture stops being true.** The shops call by themselves, because Kalina left her number. A program that never asks and leaves no number gets no news, and then every failure ends like the umbrella. A shop is full of people. A ticket in a program doesn't bring anybody along: if nobody else does the work, it's the program itself that has to do it, and three tickets for its own hard work are no faster than none. The cobbler can hang up and go on, but he's a polite man. Many programs have no phone at all, and calling them does nothing. And a suit is picked up once. A result can be read by as many as have the ticket, as often as they like.

**Where you've met it.** A page appears, and in one corner there's still a gray box where a picture will be. Or the page is there and says "suggestions can't be shown right now". Somebody decided that you'd rather go in sneakers than miss the interview. And a page on which one thing appears after the other, slowly, in a row? That could be a chair.

**In one breath.** A future is a ticket for a result that isn't there yet, so a program can begin many things at once and wait for them later. Then only the slowest one counts, and not the sum. But a ticket can also fail or come too late, and whoever goes away without it has to call and say: stop.

What does a program do while it waits for a ticket? And how does it know that the cobbler has really stopped?

# Level 2: How it works
The web shop builds Nikolaj's page with one function, `load_profile(42)`. He is customer number 42. The function asks three **services**, other programs on other computers, and puts their answers together. A question and its answer over the network is a **call**, here in HTTP, the language in which browsers and servers talk. It runs over a **connection**, a line between two programs that stays open for a while. Times are now in **milliseconds** (ms), thousandths of a second, and the Saturday fits in: **one minute of the scene is 2 ms**.

```mermaid
sequenceDiagram
    participant P as load_profile(42)
    participant U as user
    participant O as orders
    participant R as recommendations
    P->>U: who is 42?
    P->>O: what did 42 buy?
    P->>R: what might 42 like?
    Note over P: waits, and the server<br/>does other people's work
    U-->>P: Nikolaj (80 ms)
    O-->>P: order 5018 (120 ms)
    R-->>P: yellow sneakers (240 ms)
    Note over P: returns the page<br/>after 240 ms
```
*Figure 7: A good day. The function sends all three questions before it waits for any answer.*

1. The browser asks for the page, and the shop's server starts `load_profile(42)`.
2. The function sends three questions. For each it gets a future at once.
3. It waits. Meanwhile the server does other people's work, because a function that waits doesn't hold anybody up. Who keeps this going is the [event loop](../event-loop/README.md): one helper that always runs the next piece that can go on. The one line of work that it runs on is a **thread**.
4. The answers come in, each in its own time, and each settles its future.
5. When all three are settled, or when the time is up, the function goes on and returns the page.

## Reference call
| Parameter | Value | Origin |
|---|---|---|
| `user`: name of the customer | 80 ms (suit, 40 min) | set |
| `orders`: what they bought | 120 ms (papers, 60 min). On the bad day it fails after 120 ms with the answer 503, "not available now" | set |
| `recommendations`: what they might like | 240 ms (shoes, two hours as promised). On the bad day 900 ms (seven and a half hours) | set |
| Deadline of the page | 300 ms (half past three) | set |
| Sending a question | counted as 0 ms | set |
| Small call in the measurements | the server waits 20 ms and then answers | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="bw-05"></a>
## `BW-05` Future: Three States
<!-- Begin & Wait | The ticket itself | What a future knows, and why it changes only once -->
A future knows two things: how it stands, and, once it has ended, the result or the error.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Pending: work begins
    Pending --> Done: a value
    Pending --> Failed: an error
    Done --> [*]
    Failed --> [*]
```
*Figure 8: Two arrows lead away from Pending, and none leads back. That's what makes a future safe to hand around.*

- **It ends once.** Whoever asks later gets the same answer as whoever asked first. A second word from the shop is ignored, also "failed" after "done".
- **It isn't the work.** The work goes on somewhere else, whether anybody holds the ticket or not. Losing the ticket doesn't stop the cobbler, with two exceptions that Level 3 shows: [a future in Rust](#il-18) and [a gap in Python](#hs-24).
- **It isn't a worker either.** Three futures for three calls over the network overlap, because other computers do the work. Three futures for three long calculations on one thread are calculated one after the other. That needs [workers](../event-loop/README.md#bl-09).
- **Python and C# know a third end**, "canceled". In JavaScript a canceled promise is simply a failed one, with a special error.

The idea is from the seventies. Baker and Hewitt wrote about "futures" in 1977, Liskov and Shrira about "promises" for calls between computers in 1988. The names stuck to different languages:

| Language | The ticket | "Call me" | Wait for it |
|---|---|---|---|
| JavaScript | `Promise` | `p.then(f)` | `await p` |
| Python | `asyncio.Future`, and `Task` for a running function | `t.add_done_callback(f)` | `await t` |
| Java | `CompletableFuture` | `f.thenAccept(g)` | `f.join()`, which blocks the thread |
| C# | `Task`, `Task<T>` | `t.ContinueWith(f)` | `await t` |
| Rust | a value of the type `Future` | none, see [Poll & Waker](#il-18) | `f.await` |

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)[[5]](#r5)[[6]](#r6)

<a id="bw-06"></a>
## `BW-06` await
<!-- Begin & Wait |  | What stops at an await, and what goes on -->
`await ticket` means: "I can't go on without this. Somebody else may use the thread. When there's news, let me go on in the next line."

```python
async def load_name(number):
    ticket = asyncio.create_task(get("user", number))    # begin: the ticket is there at once
    print("asked")
    name = await ticket                                  # wait: this function stops here, others run
    return name
```

- **The function stops, the thread doesn't.** Nikolaj can still sit on his chair: if he awaits one ticket before he begins the next errand, his errands run in a row. But only he waits, and the server serves others meanwhile. Much worse is a line such as `time.sleep(1)`: then the one helper herself sits down, and everybody's work stands still. For Nikolaj the time passes in both cases. [An `await` still waits](../../../system-design/core-trade-offs/synchronous-vs-asynchronous-communication/README.md#ho-11).
- **Only functions marked `async` may contain it**, because the **compiler**, the program that translates your code for the machine, builds them differently: they must be able to stop in the middle and go on later. How, is the first half of Level 3. JavaScript also allows it at the top of a module.
- **An `async` function always gives back something to wait for**, even if its body only says `return 1`. So its callers need `await` too, and theirs as well, up to the event loop.
- **An error comes out at the `await`.** If the ticket failed, `await ticket` throws that error (such a thrown error is also called an **exception**), and an ordinary `try` around it catches it. A `try` around the line that *begins* the work catches nothing.
- **Between two `await`s nobody interrupts you. At an `await` everybody may.** What you checked before it can be different after it: [Interleaving at await](../event-loop/README.md#bl-10).

One thing must never happen on the event loop's thread: calling the function that really sits down (`.result()`, `.Result`, `.join()`) for a ticket whose work needs this same thread. That's [one of the real cases](#rc-26).

Sources: [[7]](#r7)[[8]](#r8)

<a id="bw-07"></a>
## `BW-07` Eager & Lazy Futures
<!-- Begin & Wait |  | Whether the work begins when you call, or only when you wait -->
Does the cobbler begin when he gets the shoes, or only when you come back and stand in front of him? Languages differ, and code carried over from one to another quietly becomes slow.

| Language | `f()` of an async function | So two calls without `await` in between |
|---|---|---|
| JavaScript, C# | runs at once: in JavaScript up to the first `await`, in C# up to the first one that has to wait | overlap |
| Python | does nothing yet, and gives back a **coroutine**: a function that can stop in the middle and go on later, and that hasn't begun | run one after the other, unless `asyncio.create_task(f())` begins them |
| Rust | does nothing until somebody drives it | don't overlap, unless `join!` or a spawned task drives both |

The Python line is the trap. `a = f()` and `b = f()`, then `await a` and `await b`, looks like Kalina and is the chair: the second one begins when the first has finished. And a coroutine that nobody awaits never runs at all. Python then prints "coroutine 'f' was never awaited".

Sources: [[5]](#r5)[[7]](#r7)[[9]](#r9)

<a id="bw-08"></a>
## `BW-08` Promise: The Other Half
<!-- Begin & Wait |  | Who's allowed to settle a ticket, and how old code gets one -->
A ticket at the dry cleaner has two halves with the same number. You keep one, the other is pinned to the suit. Only the shop, which has the suit, can say that it's ready.

A future has these two halves too: the **reading end**, which waits, and the **writing end**, which settles it. In most code you never see the writing end, because `async` holds it for you. You need it when the news comes from somewhere else, such as an old function that takes a **callback**, a function of yours that it calls when it has finished:

```js
const { promise, resolve, reject } = Promise.withResolvers();
oldPrinter.print(pages, (error, paper) => error ? reject(error) : resolve(paper));
const paper = await promise;
```

In Python it's `loop.create_future()` with `set_result`, in Java `complete`, in C# a `TaskCompletionSource`. C++ even has a type for each half, `std::promise` to write and `std::future` to read. Three rules keep the writing end out of trouble:

- **Settle it in every case.** A callback that's never called leaves a ticket that never ends, and whoever waits for it waits forever. There's no error to see. That's why each wait on something foreign gets a deadline.
- **Settle it with an error, not only with a value.** An exception inside a callback doesn't find its way into the ticket by itself.
- **Hand out only the reading end.** Whoever holds the writing end can lie about the suit.

Sources: [[2]](#r2)[[3]](#r3)[[10]](#r10)[[29]](#r29)[[30]](#r30)

<a id="st-09"></a>
## `ST-09` One by One & Together
<!-- Several Tickets | Sum or maximum | How four seconds hide in a loop in which every call is fast -->
The chair, in code:

```python
name = await get("user", 42)                     # 80 ms
orders = await get("orders", 42)                 # 120 ms
liked = await get("recommendations", 42)         # 240 ms, in all 440 ms

name, orders, liked = await asyncio.gather(      # all three begin, 240 ms
    get("user", 42), get("orders", 42), get("recommendations", 42))
```

One by one takes 80 + 120 + 240 = 440 ms, and the page misses its 300 ms on the *best* day. Together it takes as long as the slowest, 240 ms. Real calls over HTTP to a small server on the same computer, which waits 20 ms before each answer:

```text
$ python3 together.py
calls  one after the other  together  together, the server has 5 places
    1                23 ms     22 ms     22 ms
    2                46 ms     22 ms     23 ms
    3                67 ms     23 ms     23 ms
    5               111 ms     23 ms     22 ms
    6               135 ms     24 ms     47 ms
   10               224 ms     23 ms     46 ms
   15               341 ms     26 ms     68 ms
   20               448 ms     25 ms     89 ms
```

![A line that climbs steadily from about 23 ms for one call to about 450 ms for twenty. A second line stays flat near 25 ms. A third stays flat up to five calls and then climbs in steps to about 90 ms](./figures/together.svg)
*Figure 9: One after the other, each call adds its own time. Together they don't, as long as the other side has room. Measured by together.py.*

- **The upper line is a sum**: 20 calls take 448 ms, 23 ms for one. The 2 or 3 ms above the server's 20 are the way there and back, and the timer.
- **The line in the middle is what the other side has to say about it.** This server works on five requests at a time, and lets the others wait in line. From the sixth call on they come in rounds: 20 calls are four rounds. "Together" moves the waiting, it doesn't remove it.

**The fault that takes hours to find is the same thing in a loop.** `for (const id of ids) await load(id)` with 200 numbers and 20 ms each: every single call is fast, no log shows a slow one, and the page takes 200 × 20 ms = 4 s. Look for `await` inside `for`, and ask one question: does the second call need the answer of the first? If yes, the loop is right. If not, it's a chair. (If all 200 calls go to one service, one call that asks for 200 things is better still.)

<a id="st-10"></a>
## `ST-10` all, allSettled, race & any
<!-- Several Tickets |  | What each of them gives you when one part fails, and when one never ends -->
Four ways to turn several tickets into one. They differ in what they do when a part fails, and when one never ends.

| JavaScript | On that Saturday | In Python |
|---|---|---|
| `Promise.all` | "I need all three. If one fails, tell me at once" | `asyncio.gather(...)` |
| `Promise.allSettled` | "Tell me how each of them ended" | `gather(..., return_exceptions=True)` |
| `Promise.race` | "The first news, good or bad" | `asyncio.wait(..., return_when=FIRST_COMPLETED)`, which leaves the choice to you |
| `Promise.any` | "The first *good* news" | no ready function, a loop over `as_completed` |

A program plays all 40 ways in which up to three parts can end, and holds each answer against a rule written by hand. Nine of them are below. On the left stands how the three parts end, and the leftmost ends first. So the row `done done done` says: all three went well. `all` gives the three values, `allSettled` three notes on how each one ended, and `race` and `any` only the value of part 1, because it came first. "Never" means that the new ticket stays pending for good.

```text
$ python3 outcomes.py
three parts             all              allSettled    race      any
(no part at all)        values []        values []     never     0 errors
done done done          values [1,2,3]   3 notes       value 1   value 1
done done never         never            never         value 1   value 1
done failed done        error 2          3 notes       value 1   value 1
failed done done        error 1          3 notes       error 1   value 2
failed done never       error 1          never         error 1   value 2
failed failed failed    error 1          3 notes       error 1   3 errors
never done done         never            never         value 2   value 2
never never never       never            never         never     never
40 rows, 160 answers as the rules say
```

- **`all` fails early but not completely.** The row `failed done done` gives the error of part 1 at once, and the good results of the others are thrown away. If two parts fail, you see the first error only.
- **`race` takes bad news as well.** If you ask two copies of a service and one is broken, the broken one is often the quickest to answer. `race` then hands you its error, and `any` waits for the healthy one.
- **An empty list is a case of its own**, the first row. `all` of nothing is done at once, `race` of nothing never ends, and `any` fails.
- **None of the four stops the losers.** Python's `gather` doesn't either when a part fails, in 3.9 as in 3.15. They go on until they're finished, and nobody reads them. (Python's `TaskGroup`, since version 3.11, does cancel the others. That's the idea of [structured concurrency](../structured-concurrency/README.md).)

Sources: [[2]](#r2)[[7]](#r7)[[11]](#r11)

<a id="st-11"></a>
## `ST-11` Ten at a Time
<!-- Several Tickets |  | How to begin many things without flooding whoever does the work -->
Nikolaj has three errands. A program that updates 5,000 customers has 5,000, and "all together" would send 5,000 requests in the same moment: more connections than many services allow, and on the other side a queue, a line of requests that wait, in which the last ones run into their time limits.

The cure is between chair and crowd: ten helpers share one list. Each takes the next number, waits for its answer, and takes another one.

```js
async function tenAtATime(ids, load) {
  let next = 0;
  const helper = async () => { while (next < ids.length) await load(ids[next++]); };
  await Promise.all(Array.from({ length: 10 }, helper));
}
```

```text
$ python3 together.py 200
200 calls of 20 ms
one after the other   4540 ms
ten at a time          453 ms
all together            29 ms
```

With ten at a time, 200 calls are 20 rounds of 20 ms, so about 400 ms plus the way (**calc**). The last row is the quickest only because this small server has room for all 200. How many is right? As many as the other side can work on at the same time, and that's a number that they have to tell you. Above it you only move their queue. The number of new connections has a limit of its own: when a program on this Mac opened 400 in one moment, between none and 186 of them were refused, a different number in each run. The waiting room for new connections holds 128 here, and with 16 places even 100 connections were too many ([`crowd.js`](./crowd.js), which counts and doesn't measure time). The limit counts for this one program: with 30 copies of it, ten each are 300. And one error ends `Promise.all`, while nine helpers go on. [Exercise 4](#by-31) builds a limiter that survives errors.

Python has a ready-made door with ten places, `asyncio.Semaphore(10)`. Each call goes through it (`async with door:`) and gives its place back when it's done. Beginning 5,000 tasks that wait at the semaphore is harmless for the other side, but not free: each keeps [its memory](#il-17).

<a id="gw-12"></a>
## `GW-12` Deadline
<!-- When It Goes Wrong | Too late, broken, stopped | How to leave at 300 ms with what you have -->
On the bad day the orders fail after 120 ms, and the recommendations would need 900. Here is the same function, written in four ways, on both days:

```text
$ python3 load42.py plans
                good day            bad day             work after the answer
one_by_one      3 parts at 440 ms   error at 200 ms     0 ms
together        3 parts at 240 ms   error at 120 ms     780 ms
deadline_only   3 parts at 240 ms   1 part  at 300 ms   600 ms
load_profile    3 parts at 240 ms   1 part  at 300 ms   0 ms
load_profile itself is canceled at 50 ms, stopped at 50 ms: user, orders, recommendations
```

![Four pairs of bars on a time axis from 0 to 1,100 ms for the bad day. One by one ends with an error at 200. Together ends with an error at 120 and works on until 900. With a deadline the page goes out at 300 and the work goes on until 900. With a deadline and a cancel everything ends at 300](./figures/bad-day.svg)
*Figure 10: The bad day. Black is the moment at which the browser gets something. Everything to the right of it is a cobbler who hasn't been told. Computed by load42.py.*

- **`one_by_one`** misses the deadline on the good day. On the bad day it stops at the orders, and the browser gets an error.
- **`together`** is quick on the good day. On the bad day one broken part takes the whole page with it, and the recommendations work on for 780 ms.
- **`deadline_only`** gives a page in every case. But it goes away without a word: 600 ms of work for nobody, for each visitor, and that on a day on which the service is slow already.
- **`load_profile`** makes the phone call. It also makes it if it's stopped itself, because the visitor has closed the page: then it has to pass the call on, and that's the last line.

Its core, whole in [`load42.py`](./load42.py):

```python
async def load_profile(number):
    user = asyncio.create_task(get("user", number))
    orders = asyncio.create_task(get("orders", number))
    recommendations = asyncio.create_task(get("recommendations", number))
    try:
        ready, _ = await asyncio.wait([user, orders, recommendations], timeout=0.300)
    finally:                                         # the time is up, or somebody has canceled load_profile itself
        for ticket in user, orders, recommendations:
            ticket.cancel()                          # does nothing to one that has ended
    page = {"id": number, "name": user.result()}
    for part, ticket in ("orders", orders), ("recommendations", recommendations):
        if ticket in ready and not ticket.exception():
            page[part] = ticket.result()
        else:
            page.setdefault("missing", []).append(part)
    return page

```

`asyncio.wait` doesn't throw when a part fails. It comes back when all are finished or the time is up, and gives two sets, those that have ended and those that haven't. It doesn't stop anybody, not even if it's canceled itself. That's why the call stands in `finally`, which runs on every way out. (`await task` and `gather` do pass a cancel on. All of this is the same in Python 3.9 and 3.15.) The browser gets this, as JSON, a text form for data with names and values:

```json
{"id": 42, "name": "Nikolaj", "missing": ["orders", "recommendations"]}
```

**Say what's missing.** An empty list of orders would tell Nikolaj that he never bought anything. And each part needs a decision beforehand: without the name there's no page (the line `user.result()` throws if the user failed or is late), without orders there is one with a gap. [One page from many parts](../../../distributed-systems/failure-models/partial-failure/README.md#fs-17) computes how often such gaps occur.

<a id="gw-13"></a>
## `GW-13` Errors in a Future
<!-- When It Goes Wrong |  | Who reads a failure if nobody asks, and why a try can miss it -->
A failed ticket is silent. It holds its error and waits for somebody to ask. If nobody ever does, it's the umbrella. So the runtimes look for such tickets, each in its own way:

```text
$ python3 unread.py
nobody reads it          Node                       -                    exit code 1   Error: orders: 503
nobody reads it          Node, the old default      still alive          exit code 0   UnhandledPromiseRejectionWarning
nobody reads it          Python                     still alive          exit code 0   never retrieved
try around both awaits   Node                       -                    exit code 1   Error: orders: 503
try around both awaits   Python                     caught, still alive  exit code 0
try around all           Node                       caught, still alive  exit code 0
try around all           Python                     caught, still alive  exit code 0
```

- **Node ends the whole program**, with code 1, if a failed promise has nobody waiting for it. "Still alive" is never printed. That's how it has been [since version 15](#rc-25).
- **Python writes a line, "Task exception was never retrieved", and goes on.** It does so when it throws the ticket away, and that can be much later than the failure.
- **The second group is the trap.** Both calls begin, and there's a `try` around both `await`s. The orders fail after 20 ms, while the function still waits for the user. At that moment nobody is waiting for the orders, so Node ends the program, although the `await` with its `try` would have come 40 ms later. In Python the same code works.

**The rule**: from the moment a ticket exists, somebody has to be waiting for it. `await Promise.all([a, b])` does that for both at once. If you really want to begin something and go on, give it its own `catch` that writes the error down.

Two errors at the same time are a smaller trap: `all` reports the first, and the second is counted as read and disappears. If you need both, take `allSettled`.

Sources: [[7]](#r7)[[12]](#r12)

<a id="gw-14"></a>
## `GW-14` Cancellation
<!-- When It Goes Wrong |  | What a cancel is: a request, and never a switch -->
Kalina's call has two halves: she calls, and he picks up. In a program it's the same. Canceling means **asking**, and the work has to be written so that it listens.

| Language | The call | How the work hears it | If it doesn't listen |
|---|---|---|---|
| JavaScript | `controller.abort()` | it was given `controller.signal`, and passes it on to `fetch` or looks at it | nothing happens |
| Python | `task.cancel()` | a special exception, `CancelledError`, is thrown at the `await` at which it stands | goes on, if an `except` swallows the exception |
| Java | `future.cancel(true)` | the thread is interrupted | goes on. A `CompletableFuture` never passes the call on |
| C# | `source.Cancel()` | it was given the `CancellationToken` | nothing happens |
| Rust | the future is dropped | it's never driven again, and disappears at the `.await` at which it stands | it can't refuse. But a task begun with `tokio::spawn` goes on when its ticket is dropped, and needs `abort()` |

- **A deadline cancels only if the tool says so.** `race` against a timer and `asyncio.wait` just stop *waiting*. Python's `asyncio.wait_for(work, 0.3)` and `async with asyncio.timeout(0.3):` (from 3.11) cancel the work as well. In JavaScript `fetch(url, { signal: AbortSignal.timeout(300) })` stops the request.
- **What's computing can't hear.** All five arrive only where the work waits or looks. A loop without an `await` in it runs to its end.
- **A canceled call may have worked.** The question can have reached the service before you hung up, so a payment that you canceled may still be booked. That's the [third outcome](../../../distributed-systems/failure-models/partial-failure/README.md#ao-05), "unknown", and the way out is a request that can be [repeated safely](../../../apis-backend/correctness-patterns/idempotency/README.md).
- **Clean up in `finally`.** It runs on every way out, also on this one.

Sources: [[5]](#r5)[[7]](#r7)[[8]](#r8)[[13]](#r13)[[14]](#r14)[[31]](#r31)

Where does a function stand while it waits, if not on a chair? Who wakes it? And why is hanging up in the middle of a sentence so dangerous that a company wrote a guide of many pages about it?

# Level 3: Under the hood
What the compiler makes of `load_profile`, where it stands while it waits, what each wait costs, and how work is stopped without breaking anything.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | the computer used |
| Python | 3.9 and newer. Sizes and bytes are from 3.15, or as printed | the versions used |
| Node.js | 26.14.0 | the version used |
| Java | 26 | the version used |
| Rust, C# | not installed here. What's said about them and about C++ comes from their manuals and reports, and wasn't run | |

<a id="il-15"></a>
## `IL-15` load_profile in Slow Motion
<!-- Inside an Async Function | Where it stands | Which code runs at which millisecond of the bad day -->
Nikolaj's bad Saturday, now as a program. To see it exactly, it runs in Python's own event loop, but on a clock that's only a number: as soon as nobody has anything to do, the clock jumps to the next alarm ([`numberclock.py`](./numberclock.py), 40 lines). So it's the same on every run.

```text
$ python3 load42.py
  time  who              what
   0 ms  load_profile     runs 5 lines, waits at: ready, _ = await asyncio.wait
   0 ms  user             begins
   0 ms  orders           begins
   0 ms  recommendations  begins
  80 ms  user             done
 120 ms  orders           fails
 300 ms  load_profile     runs 7 lines, ends with: return page
 300 ms  recommendations  is stopped
answer: {"id": 42, "name": "Nikolaj", "missing": ["orders", "recommendations"]}
```

![Slow motion in seven steps. load_profile creates three tickets and stops. The user is done at 80 ms, the orders fail at 120, and nothing in load_profile runs. At 300 ms the alarm rings, load_profile cancels the third ticket and returns the page, and only then the recommendations hear of it](./figures/slow-load42.svg)
*Figure 11: Between 0 and 300 ms no line of load_profile runs. Slow motion, the same steps as in the table.*

| Time | Runs | What happens | In the scene |
|---|---|---|---|
| 0 ms | `load_profile`, 5 lines | three tasks are created, none has begun. It sets an alarm for 300 ms and stops | Kalina gets three tickets |
| 0 ms | `user`, `orders`, `recommendations` | each begins, sends its question, and stops | the shops begin |
| 80 ms | `user` | done, its future holds "Nikolaj" | the suit is ready |
| 120 ms | `orders` | failed, its future holds the error. Nobody else notices | the machine is broken |
| 300 ms | `load_profile`, 7 lines | the alarm. It cancels all three, which only the late one notices, reads the two others, and returns | he goes in sneakers |
| 300 ms | `recommendations` | hears the request at its `await`, one turn later | the phone rings at the cobbler's |

- **`load_profile` ran twice**, 5 lines and 7 lines. In the 300 ms between them it was no thread and no loop, only an object in memory.
- **"Failed" at 120 ms woke nobody**, because `asyncio.wait` waits here for all of them or for the alarm. The tickets collect the news.
- **The cobbler hears it after the page has gone.** `cancel()` only leaves a mark, and Python throws the error into the work at the next turn of the loop. So the last line of `load_profile` runs first. Who needs to know that the work has really ended must `await` the canceled task too.

With real time instead of the number:

```text
$ python3 load42.py real
answer after 302 ms: {"id": 42, "name": "Nikolaj", "missing": ["orders", "recommendations"]}
news: user done at 82, orders fails at 122
```

Sources: [[7]](#r7)

<a id="il-16"></a>
## `IL-16` State Machine Transformation
<!-- Inside an Async Function |  | How a function can stop in the middle: a number and a few variables -->
A bookmark is enough to stop reading in the middle: the page number, and what you remember of the story. An `async` function that waits is exactly that, **a number that says where to go on, and the variables that are still needed**. The compiler cuts the function into pieces at each `await`, and makes an object that knows which piece is next.

![A woven silk bookmark with a portrait of Shakespeare and the date April 23, 1864](./figures/bookmark.jpg)
*Figure 12: It holds a place, and it isn't reading. What stays of a function at an `await` is no more than that, and a few variables. A bookmark for Shakespeare's 300th birthday, Auckland War Memorial Museum. Photo: Auckland Museum, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:Bookmark,_commemorative_%28AM_1966.32-1%29.jpg). Cropped and scaled down.*

![A function with two awaits, cut into three pieces. Under it the object that stays in memory between the pieces: first state 1 with the number, then state 2 with the number and the user](./figures/pieces.svg)
*Figure 13: Two waits, three pieces. Between them only the object below exists.*

A smaller function shows it better, with two waits. On the left as you write it, in the class below it as a machine by hand:

```python
async def greeting(number):
    user = await ask(f"user {number}")
    orders = await ask(f"orders of {user}")
    return f"{user}: {len(orders)} orders"
```

```python
class Greeting:                          # the same function as a state number and the variables that survive
    def __init__(self, number):
        self.state, self.number = 0, number

    def send(self, answer):
        if self.state == 0:
            self.state = 1
            return f"user {self.number}"
        if self.state == 1:
            self.user = answer
            self.state = 2
            return f"orders of {self.user}"
        if self.state == 2:
            orders = answer
            self.state = -1
            raise StopIteration(f"{self.user}: {len(orders)} orders")
        raise RuntimeError("this ticket has already been handed in")
```

Both are driven by the same loop: call `send`, get a question, answer it with the next `send`. And here is what each of them carries while it waits:

```text
$ python3 machine.py
async def  waits for 'user 42'                byte  46, {'number': 42}
async def  waits for 'orders of Nikolaj'      byte  94, {'number': 42, 'user': 'Nikolaj'}
async def  returns 'Nikolaj: 1 orders'
by hand    waits for 'user 42'                state 1, {'number': 42}
by hand    waits for 'orders of Nikolaj'      state 2, {'number': 42, 'user': 'Nikolaj'}
by hand    returns 'Nikolaj: 1 orders'
```

The questions, the answers and the variables are the same. Only the number differs: by hand it's 1 and 2, in the real one it's the place in the compiled code, a byte. You can look at it yourself: `cr_frame.f_lasti` is the number, `cr_frame.f_locals` the variables, and `cr_await` is what it waits for. This is the first `await` in bytes:

```text
$ python3 machine.py bytes
Python 3.15.3
byte  34  45 00  GET_AWAITABLE
byte  36  1f 00  PUSH_NULL
byte  38  50 07  LOAD_COMMON_CONSTANT         None
byte  40  69 04  SEND                         to L2
byte  44  77 01  YIELD_VALUE
byte  46  80 03  RESUME
byte  50  4b 06  JUMP_BACKWARD_NO_INTERRUPT   to L1
byte  52  0a 00  END_SEND
byte  54  6f 01  STORE_FAST                   user
```

`GET_AWAITABLE` asks the thing behind `await` for something that can be driven, and `SEND` drives it one step. If it has finished, `SEND` jumps to the end, and `STORE_FAST` puts the result into `user`. If it hasn't, `YIELD_VALUE` **leaves the function here** and hands the question to whoever drives us. `RESUME` is where we come back in, byte 46, the number in the output above. Then `JUMP_BACKWARD_NO_INTERRUPT` goes back to `SEND` with the answer. The other three only lay values ready and clear them away.

C#'s compiler writes such a machine as a type of its own. Its first field is `public int <>1__state`, the parameters and the surviving variables follow, and one method `MoveNext` holds the `switch` over the state. JavaScript describes the same in its standard as "suspend this function, and go on here when the promise is settled".

One thing follows that surprises people: **the cut is there, but if nothing has to wait, it isn't used.** In Python and C# an `await` on a coroutine that returns at once runs straight on to the next line, without a turn of the loop. In JavaScript an `await` always lets the waiting microtasks, small jobs that the loop runs before anything else, go first, even for a finished value ([Microtasks & Tasks](../event-loop/README.md#tu-07)).

Sources: [[5]](#r5)[[9]](#r9)[[15]](#r15)

<a id="il-17"></a>
## `IL-17` Frames & Captured Variables
<!-- Inside an Async Function |  | What a waiting call keeps in memory, and which line makes it a hundred times as much -->
The object between two pieces isn't on the thread's stack, it's on the heap, and it holds every variable that's still there. With one call you never notice. With thousands of visitors who all wait for a slow service, you do:

```text
$ python3 frames.py
Python 3.15.3
bare       1.0 KB for each waiting call
small      1.1 KB for each waiting call
big      101.1 KB for each waiting call
```

`bare` only waits. `small` makes a text of 100,000 letters, takes its length, and lets it go with `del` before the wait. `big` still needs the text after the wait, so it has to survive. For 10,000 waiting visitors that's 1 KB each, about 10 MB, or 101 KB each, about 1 GB. **So on a bad day slowness turns into memory**: the slower the service, the more calls stand there at the same moment, each with everything in its arms.

- **Read the body, take what you need, let the rest go, and only then `await`.** In Python that needs `del` or a function of its own, because a variable lives until the function ends.
- **In Rust the size is known to the compiler**: a future is as large as its largest set of survivors, and the futures inside it are part of it.

Sources: [[5]](#r5)

<a id="il-18"></a>
## `IL-18` Poll & Waker
<!-- Inside an Async Function |  | The other design: a future that does nothing until somebody asks it -->
JavaScript, Python and C# work with "call me": the ticket holds a list of phone numbers. In Python's source the class `Future` begins with `_state = _PENDING`, `_result = None` and `_exception = None`, and each new ticket gets its own empty list, `_callbacks = []`. That's nearly all there is.

Rust turns it around. A future has one function, `poll`, which means "go on as far as you can". It answers `Ready(value)` or `Pending`. The documentation says it plainly: "Futures alone are inert; they must be actively polled for the underlying computation to make progress".

If somebody had to ask all day long, that would be a waste. So with each `poll` the caller hands over a **waker**, and whoever makes the future wait keeps it and calls it once when there's something new. It says only "ask me again", not what has happened.

| | "Call me" (JavaScript, Python, C#) | "Ask me again" (Rust) |
|---|---|---|
| Who drives the work | the work itself, once begun | whoever polls it, and nobody else |
| Losing the ticket | the work goes on | the work ends at the `await` at which it stands, unless it was begun as a task of its own (`tokio::spawn`) |
| Memory | an object for each ticket and each callback | one block for the whole chain of futures |
| The typical fault | work that nobody stopped | work that stands still because nobody asks |

The last line is what happened at [Oxide](#rc-27).

Sources: [[6]](#r6)[[16]](#r16)[[31]](#r31)[[32]](#r32)

<a id="wc-19"></a>
## `WC-19` Await Without Waiting
<!-- What It Costs | Two measurements | The price of an await when the answer is already there -->
What does the ticket itself cost, if there's nothing to wait for? The smallest of 40 short rounds, each with thousands of calls:

```text
$ python3 cost.py
Python 3.15  a call                                    41.8 ns
Python 3.15  await a coroutine that needn't wait       87.6 ns
Python 3.15  await a future that's done                60.2 ns
Python 3.15  await sleep(0), one turn of the loop   13558.2 ns
Python 3.15  asking the system for news, alone      12085.7 ns
Python 3.15  await create_task(...)                 27498.2 ns
Python 3.15  gather of 5,000 tasks, each             2599.6 ns
Node 26      a call                                     2.1 ns
Node 26      await a number                            31.5 ns
Node 26      await a promise that's done               34.6 ns
Node 26      await an async function                   40.0 ns
```

![Eleven dots on an axis in powers of ten. In Node a call takes about 2 ns or less, an await 31 to 40 ns. In Python a call and an await of something finished stay below 100 ns, while a turn of the loop and a new task take many thousand](./figures/cost.svg)
*Figure 14: An await is cheap. A turn of Python's loop is what's expensive, here on macOS. The axis goes in powers of ten. Measured by cost.py.*

- **In Node an `await` costs about 31 ns** where a plain call costs about 2 ns or less (too short to be measured well in this way), because it goes through the microtask queue even for a finished value. A million of them in one loop are about 30 ms, and that's when it begins to matter: `await` inside the innermost loop over numbers.
- **In Python the `await` of something finished costs as much as one and a half to two function calls**, because the loop isn't asked at all.
- **A task of its own is another matter**: 27,498 ns. It takes two turns of the loop, one in which the task runs and one in which the waiting function hears of it, and in each turn Python asks the operating system for news. On macOS that question alone takes 12,085 of the 13,558 ns of a turn. Linux has another call for it, so don't carry these two times over. Tasks that begin together share these turns: with 5,000 at once it's 2,599 ns for each.
- **Against a call over the network it's nothing.** 80 ms are 80,000,000 ns. Nobody makes a page faster by saving `await`s. You make it faster by having fewer of them stand in a row.

C# has a type of its own for calls that mostly needn't wait: `ValueTask` saves the object on the heap when the answer is there at once.

Sources: [[5]](#r5)[[15]](#r15)

<a id="wc-20"></a>
## `WC-20` Fan-Out & the Slowest Part
<!-- What It Costs |  | Why a page of a hundred parts is slow, although each part nearly never is -->
"Only the slowest one counts" has a price. A service is slow once in a hundred answers. Nikolaj's page asks three. A page that asks forty meets a slow one much more often:

chance of at least one slow part = 1 − 0.99ⁿ, for 40 parts 1 − 0.99⁴⁰ = 1 − 0.669 = **33.1 %** (**calc**).

```text
$ python3 tail.py
parts  formula  simulated
    1    1.0 %    1.0 %
    3    3.0 %    3.0 %
   10    9.6 %    9.6 %
   20   18.2 %   18.1 %
   40   33.1 %   32.9 %
   69   50.0 %   50.5 %
  100   63.4 %   62.5 %
  200   86.6 %   86.9 %
```

![A curve that rises quickly and then bends. 1 part: 1 %. 40 parts: 33 %. 69 parts: 50 %. 100 parts: 63 %. 200 parts: 87 %. Simulated dots lie on it](./figures/tail.svg)
*Figure 15: Each part is slow once in a hundred times. With 69 parts, every second page is. Formula and simulation from tail.py.*

- **From 69 parts on, more than every second page is slow**, and that although every team can say that 99 % of its answers are quick.
- **The sum assumes that the parts are slow independently of each other.** If they share a database, they're often slow together, and then fewer pages are hit, but those completely.
- **A deadline with gaps turns "slow page" into "page with a gap".** Only parts that may be missing can be cut off like this. For those that can't, a second copy can be asked after a while, and `any` takes the first good answer. That's extra load, so it's done only for the slowest few. "The Tail at Scale" by Dean and Barroso describes both. More belongs to [Tail Latency](../../../reliability-performance/performance-laws/tail-latency/README.md).

Sources: [[17]](#r17)

<a id="hs-21"></a>
## `HS-21` Who Hears a Cancel
<!-- The Hard Part: Stop | Kalina's phone call, step by step | How many steps the cobbler still takes after the call -->
A cobbler with ten steps to do is called right after the third. How many does he finish? The program really starts the work in three languages, calls, and then waits until it has ended:

```text
$ python3 cancel.py
Python      task.cancel()                                   3 of 10 steps
Python      the same, but the work swallows the exception  10 of 10 steps
JavaScript  Promise.race, and nobody calls the loser       10 of 10 steps
JavaScript  AbortController, and the work gets the signal   3 of 10 steps
JavaScript  AbortController, and the signal isn't passed on 10 of 10 steps
Java        ExecutorService, Future.cancel(true)            3 of 10 steps
Java        CompletableFuture.cancel(true)                 10 of 10 steps
```

Three is a call that arrived, ten is one that didn't. Four of seven don't arrive, and nothing tells the caller that the work goes on:

- **`Promise.race` against a timer** is the most common "timeout" in JavaScript, and it stops nothing.
- **The signal has to be handed on**, through every function down to the one that waits. One function in between that forgets it, and everything below is deaf.
- **An `except` that catches everything** (in Python `except BaseException`, or a bare `except:`) swallows the call. Python's manual says so: `cancel()` "does not guarantee that the Task will be cancelled". `except Exception` is harmless here since version 3.8.
- **Java's `CompletableFuture.cancel(true)` settles the ticket and doesn't touch the work.** The parameter is called `mayInterruptIfRunning`, and the documentation says that it "has no effect in this implementation". The older `Future` of an `ExecutorService` does interrupt its thread.

**How to find out**: don't test that the caller comes back in time. Test that the work has stopped: count its steps, or its requests, a second later.

Sources: [[7]](#r7)[[8]](#r8)[[13]](#r13)

<a id="hs-22"></a>
## `HS-22` Cancel Safety
<!-- The Hard Part: Stop |  | How a call that arrives at the wrong moment loses something -->
The cobbler sewed his seam to the end. If he had dropped everything at the first ring, a shoe would lie there half open. That's the other half of the problem: **a cancel that does arrive can arrive between two things that belong together.**

Ten parcels go through a hatch that has room for one, and the other side needs 250 ms for each. Every 100 ms the sender breaks off to do something else, and then comes back:

```python
async def put(hatch, free, parcel):
    await free.acquire()                             # may take a while
    hatch.append(parcel)


async def careless(parcels, hatch, free):
    lost = 0
    while parcels:
        parcel = parcels.pop(0)                      # taken off the pile first ...
        try:
            await asyncio.wait_for(put(hatch, free, parcel), 0.1)
        except asyncio.TimeoutError:                 # ... and in nobody's hands now
            lost += 1
    return lost


async def careful(parcels, hatch, free):
    while parcels:
        try:
            await asyncio.wait_for(free.acquire(), 0.1)
        except asyncio.TimeoutError:                 # nothing has been touched yet, so breaking off is harmless
            continue
        hatch.append(parcels.pop(0))                 # from here on there's no await, so nobody can break in
    return 0
```

```text
$ python3 lost.py
careless  arrived: [1, 4, 7, 10]
careful   arrived: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```

![Two rows. Above, a parcel is taken from the pile, then comes the wait for a free place, and the bell rings during the wait: the parcel is in nobody's hands. Below, the wait for a free place comes first, and only then the parcel is taken and handed over in one go](./figures/hatch.svg)
*Figure 16: The same three steps in another order. Nothing may lie in your hands while you wait.*

Six of ten are gone, without an error message. The careless one takes the parcel from the pile, waits for the hatch, and is called away during the wait. It comes back, and takes the *next* parcel. The careful one waits first, with empty hands. When there's room, it takes a parcel and puts it down, and between the two there's no `await`, so nobody can call it away there. It has a price: whoever breaks off loses their place in line, and if others want the hatch too, starts again at the end.

This is an example from Oxide's guide for its own engineers, RFD 400 ("request for discussion"), here in Python. There the method is called `send`, on a channel of Rust's library Tokio. If the future is dropped while it waits for room, the message is dropped with it. The way out is the same as in the program: first `reserve` a place, then send. A function that can be broken off at each of its `await`s without any harm is called **cancel-safe**.

What to do, from the cheapest on:

1. **Put the waiting first and the change last**, with no `await` in between.
2. **Write down what's half done**, so that the next try can go on there.
3. **Don't let the call in at all**, for the few steps that must be finished: a charge and its entry in the books. In Python: a task of its own, kept in a set until it's done ([Vanishing Tasks](#hs-24)), and `await asyncio.shield(task)`. `shield` alone isn't enough: the caller is canceled all the same, and then nobody may be holding the task. Whoever does this keeps the work beyond the deadline on purpose, so it has to be short, and the program must wait for it before it shuts down.

None of this helps if the program itself is killed. Then only what's stored outside counts: a [transaction](../../../apis-backend/correctness-patterns/idempotency/README.md) and a request that can be repeated.

Sources: [[14]](#r14)

<a id="hs-23"></a>
## `HS-23` Deadline Propagation
<!-- The Hard Part: Stop |  | How a limit reaches a computer that nobody can call -->
Kalina can call the cobbler. But he has sent the heel to somebody in the next town, and nobody has the number. If `recommendations` asks a search service, a cancel in the web shop doesn't reach that search by itself. Often it's just a connection that closes, and the search notices when it wants to send its answer.

So the limit travels along with the question. The page has 300 ms, and that's what it writes on its question to `recommendations`. This service first needs 80 ms to read what Nikolaj bought before. Then it asks the search, and writes on that question what's left, 220:

```text
$ python3 budget.py
each service has its own 500 ms  search was given 500 ms, stops at 580, works 280 ms for nobody
the deadline travels along       search was given 220 ms, stops at 300, works 0 ms for nobody
```

With 500 ms of its own, the search works from 80 to 580, although the page went out at 300: 280 ms for nobody (**calc**). With the limit on the question it stops at 300, and nobody had to call.

- **Send what's left, or the moment at which it ends?** What's left is safe if the clocks of two computers differ, but it leaves out the time on the way. gRPC, a widely used system for such calls, sends what's left.
- **gRPC doesn't always pass it on by itself.** In Java and Go that's the default, in C++ it has to be switched on.
- **Before each larger step, look at what's left.** With 5 ms to go nobody has to begin a search of 100.

Google's book on reliable operation (SRE) counts what happens without it: servers use up their time on requests whose senders have long gone, and get no other work done. More belongs to [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md).

Sources: [[18]](#r18)[[19]](#r19)

<a id="hs-24"></a>
## `HS-24` Vanishing Tasks
<!-- The Hard Part: Stop |  | How Python tidies away a job in the middle of its work -->
Python has a case in which work stops although nobody asked for it. The manual on `asyncio.create_task`: "Save a reference to the result of this function, to avoid a task disappearing mid-execution." The loop itself keeps only a weak reference, a note that doesn't stop Python's memory cleaner from throwing the task away.

It happens rarely, and that's what makes it bad. The program calls the cleaner itself, at the right moment:

```text
$ python3 vanish.py
nobody holds it, waits for a private future gone         Task was destroyed but it is pending!
the same, but the result is kept           still there
nobody holds it, waits for the clock       still there
```

The first task is gone in the middle of its work, and Python only writes a line. The third isn't held by anybody either, and survives: it waits for the clock, and the loop's list of alarms holds the future, which holds the task. So `asyncio.sleep` in a test never shows the fault. It needs work that waits for something that only the task itself knows, for example two tasks that wait only for each other's news.

The cure is one line: keep the task in a set until it's done. Better is a `TaskGroup` (from 3.11), which holds its tasks, waits for them, and hands on their errors.

```python
running = set()
task = asyncio.create_task(send_mail(42))
running.add(task)
task.add_done_callback(running.discard)
```

Sources: [[7]](#r7)

<a id="rc-25"></a>
## `RC-25` Node.js 15: Nobody Read It (2020)
<!-- Real Cases | What it cost others | How a warning became the end of the program -->
**What people saw.** A promise fails, and nobody is waiting for it. You can try it with one line, `node -e 'Promise.reject(new Error("503")); setTimeout(() => console.log("still alive"), 100)'`:

| Node | What it writes | The program | Exit code |
|---|---|---|---:|
| 7 to 14 | a warning, and that one day this will end the program | goes on, "still alive" | 0 |
| 15 and newer | the error | ends | 1 |

**The cause.** For an error in ordinary code Node ends the program. For the same error in an `async` function it didn't. A program could go on with half its work undone and exit with code 0, "all is well", which is what a script that starts it looks at. On 23 April 2020 Dan Fabulich proposed the change, for everybody who wants "to terminate the process when you throw an uncaught Error in an async function". It was disputed. One objection in the same thread: the language's standard doesn't intend a failed promise to end a program. In August 2020 the steering committee asked users in a survey.

**What was changed.** Node 15, October 2020: without a hook of your own, an unhandled rejection is thrown like any other uncaught error, and the program ends. The reason given in IBM's post on the release: "to align with community expectations and to help surface problems that would otherwise be hard to locate and debug". `--unhandled-rejections=warn` brings the old behavior back. That's how the old row was run [above](#gw-13), with today's Node.

**In the language of the scene**: a card on the umbrella is no longer enough. If nobody has asked about a failure, the whole shop shuts its doors, with everybody else's things still on the bench.

Sources: [[12]](#r12)[[20]](#r20)[[21]](#r21)[[22]](#r22)[[23]](#r23)

<a id="rc-26"></a>
## `RC-26` C#: Don't Block on Async Code (2012)
<!-- Real Cases |  | Two that wait for each other: a button and the rest of its own function -->
**What people saw.** A click on a button, and the window freezes forever. No error, no load. Stephen Cleary wrote in July 2012 that this was, as far as he could tell, the question asked most by newcomers to `async` who had learned the basics.

**The cause** is one word, `.Result`:

```csharp
public static async Task<JObject> GetJsonAsync(Uri uri) {
    var jsonString = await client.GetStringAsync(uri);
    return JObject.Parse(jsonString);          // has to run on the window's thread again
}
public void Button1_Click(...) {               // runs on the window's thread
    textBox1.Text = GetJsonAsync(...).Result;  // sits down on it and waits
}
```

After its `await`, a C# function goes back to where it came from, to the **synchronization context**. For a window that's its one thread, so that the code may write into its text boxes. But `.Result` holds that thread fast, until exactly this function has ended.

![A circle of two arrows. The button's function holds the window's thread and waits for the ticket. The rest of GetJsonAsync would settle the ticket and waits for the window's thread](./figures/hang.svg)
*Figure 17: Each has what the other needs. The answer from the network arrived long ago.*

C# isn't installed here. The same hang with one Python thread for the window, and a time limit of 2 s so that it ends:

```text
$ python3 block.py
sits down, and the rest needs the same thread: hung: nothing for 2 seconds
sits down, and the rest runs on another thread: the answer
awaits: the answer
```

**What was advised.** First: don't sit down, use `await` all the way up. Second, for libraries: `ConfigureAwait(false)`, "I don't need to go back", and the rest then runs on another thread. That's the second line of the output. It ends the hang, but the window is still frozen while it waits. ASP.NET, Microsoft's system for websites, had such a context as well, and hung the same way. Its successor ASP.NET Core has none, so there this hang is gone. Blocking still costs a thread for each visitor.

**In the language of the scene**: Nikolaj stands in the only door of the shop and doesn't move until he has his suit. The suit is ready, and it would have to come in through this door.

Sources: [[24]](#r24)[[25]](#r25)

<a id="rc-27"></a>
## `RC-27` Oxide: Futurelock (2025)
<!-- Real Cases |  | The key goes to somebody who's next in line and whom nobody lets go on -->
Oxide builds server racks together with the software that runs them. One of its programs, Nexus, answers all requests about a rack, and it's written in Rust.

**What people saw.** On 19 October 2025 a colleague reported that one of three Nexus programs on a rack at Oxide itself no longer answered. A request for an address that doesn't exist got its 404 at once. Nearly everything else hung, because nearly everything first looks into the database to see what the user may do. The processors had almost nothing to do, and the database had no stuck queries.

**The search.** The engineers traced single function calls with DTrace. All requests stood before the same small door, a channel with one place, through which one asks for a connection to the database. And whoever empties that channel looked into it regularly, and found it empty. Requests that wait to get in, before an empty room.

**The cause.** Such a door is fair: a free place goes to the first in line, not to the quickest. First in line was a job that collected data for a support file. In a loop, that job was run beside a clock ("whichever comes first"). The clock came first. The loop then did what it does at every tick: it asked the database whether it should stop. So it stood in line behind its own job, and while it waited there, nobody drove that job. A Rust future does nothing by itself. It was next, the place was held for it, and it couldn't step in.

![The place at the door is held for the support job. Behind it in line stand the check and all requests. The check and the support job belong to the same task, and that task drives only the check](./figures/futurelock.svg)
*Figure 18: No lock is held by a sleeper here. It's reserved for somebody who isn't allowed to wake up.*

Oxide gave it a name, **futurelock**. Rebuilt by hand in Python, with a fair lock and a loop that drives only one of two jobs ([`futurelock.py`](./futurelock.py)):

```text
$ python3 futurelock.py
one task drives only the check:
  after 1,000 turns: the key belongs to the bundle, in line: ['the check']
the bundle has a driver of its own:
  the bundle has the key and gives it back
  the check has the key and gives it back
  all done after turn 1
```

**What was changed.** The repair was merged on 24 October 2025. The loop around the choice is gone. The check now repeats itself inside a function of its own, and one single "whichever comes first" gets both, the check and the support job. If the check says stop, the job is thrown away, and its place in line with it. A first draft had started a task of its own for the check, but that wasn't what was merged. The risk had been there for a while. One of the engineers guesses that a change of a few days before had made the hang much more likely, because it added more database calls to that support file. The second half of `futurelock.py` shows the general advice in Oxide's report: give the job a driver of its own, and never stop driving a future that you have begun to drive. Also be careful with an `await` in the branch of a `select!`. It also names two cures that don't work: a larger channel, and trying to keep futures from depending on each other.

JavaScript's promises and Python's tasks don't hang in this way, because there the loop drives each piece of work that has begun. But the fair door is everywhere, also in a pool of database connections: whoever holds one connection and waits for a second one can stand in line behind themselves.

**In the language of the scene**: the cobbler's only machine is reserved for Nikolaj. He sits in the waiting room and doesn't hear his name, because he's waiting for his friend, who stands in line for the machine right behind him.

Sources: [[16]](#r16)[[26]](#r26)[[27]](#r27)

# Build your own
A promise that keeps the rules of the real one, `all` and `race` on top of it, a deadline, and a cancel that reaches the cobbler. In JavaScript, because there you can hold it against the original.

<a id="by-28"></a>
## `BY-28` Promise in Four Steps
<!-- Build Your Own | Start here | From twenty lines to a deadline that calls the cobbler -->
You need Node.js, a program that runs JavaScript outside the browser. Its installer is on [nodejs.org](https://nodejs.org). Open a terminal, the window in which you type commands. Put the files into one folder. `python3 run.py step1` only finds Node and starts `node step1.js`, so you can type that instead.

**Step 1: the ticket**, `step1.js`. A state, a value, and a list of phone numbers:

```js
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
```

```text
$ python3 run.py step1
ticket in hand: pending
Nikolaj is called: clean suit
state: done
Kalina asks later: clean suit
```

- `settle` looks at the state first, so "a second stain" is ignored: the first word counts.
- `then` has two cases. If the ticket is pending, leave your number. If it's settled, you get your answer all the same, but a moment later, through `queueMicrotask`. So your own line is always finished first, and "state: done" comes before Kalina's answer.

**Step 2: the rules**, `step2.js`. What's missing? `then` has to give back a new ticket, so that one can follow another. An error has to travel down the chain until somebody catches it. And if a ticket is settled *with a ticket*, it has to wait for that one:

```js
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
```

```text
$ python3 run.py step2
caught two tickets later: machine broken
plan B: show them on the phone
```

- **`#ends` is the shop's half.** `used` and the state aren't the same thing: a ticket that was settled with another ticket is still pending, but its fate is decided, and a second word no longer counts.
- **`resolve(handler(...))` is the whole secret of the chain.** What the handler returns settles the next ticket. If it throws, the next one fails. If nobody has a handler for errors, the error is handed on.
- **The real `Promise` asks whether anybody reads a failure.** Ours doesn't, so its failures stay as silent as the umbrella.

**Step 3: several tickets, and a clock**, `step3.js`. For the tests, time is again only a number, so nobody has to wait:

```js
// What to do with several tickets, and a clock that's only a number.
const { Ticket } = require("./step2.js");

const all = tickets => new Ticket((resolve, reject) => {
  const values = [];
  let missing = tickets.length;
  if (missing === 0) resolve(values);
  tickets.forEach((ticket, i) => Ticket.resolve(ticket).then(value => {
    values[i] = value;                                 // the place in the list, not the order of arrival
    if (--missing === 0) resolve(values);
  }, reject));
});
const race = tickets => new Ticket((resolve, reject) => {
  for (const ticket of tickets) Ticket.resolve(ticket).then(resolve, reject);
});

const clock = { now: 0, alarms: [] };
const sleep = (ms, signal) => new Ticket((resolve, reject) => {
  if (signal?.aborted) return reject(signal.reason);
  const alarm = { at: clock.now + ms, ring: resolve };
  clock.alarms.push(alarm);
  signal?.addEventListener("abort", () => {
    clock.alarms = clock.alarms.filter(other => other !== alarm);
    reject(signal.reason);
  }, { once: true });
});
const run = () => setImmediate(() => {                 // everybody who could go on has done so
  if (clock.alarms.length === 0) return;
  clock.alarms.sort((a, b) => a.at - b.at);
  const next = clock.alarms.shift();
  clock.now = next.at;
  next.ring();
  run();
});
const say = words => console.log(String(clock.now).padStart(4) + " ms  " + words);
module.exports = { Ticket, all, race, clock, sleep, run, say };

if (require.main === module) {
  const suit = () => sleep(80).then(() => "suit"), papers = () => sleep(120).then(() => "papers");
  const shoes = () => sleep(240).then(() => "shoes");
  all([shoes(), suit(), papers()]).then(things => say("all: " + things));
  race([shoes(), suit(), papers()]).then(first => say("race: " + first));
  run();
}
```

```text
$ python3 run.py step3
  80 ms  race: suit
 240 ms  all: shoes,suit,papers
```

`all` gives the shoes first, because they were first in the list, although they came last. And look at `race`: it has no line that stops anybody.

**Step 4: the deadline and the phone call**, in `step4.js`:

```js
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
```

```text
$ python3 run.py step4
 300 ms  Nikolaj leaves in: sneakers
 300 ms  the cobbler puts down his hammer after 3 of 10 steps
```

The signal goes in at the top (`begin(stop.signal)`) and comes out at the bottom, in `sleep`, the only place that really waits. There it takes the alarm off the clock and fails the ticket. The `await` in the cobbler throws, and `finally` runs. The timer for the 300 ms gets the same signal: if the shoes are ready in time, nobody needs that alarm any more.

<a id="by-29"></a>
## `BY-29` Test Against Node's Promise
<!-- Build Your Own |  | Whether your promise and the one in Node really do the same -->
`rules.js` plays 38 small cases, first with Node's own `Promise` and then with yours, and writes down what happened in which order. The first and the last ones ([the file](./build/rules.js) has them all):

```text
$ python3 run.py rules
begins at once                     inside after           inside after           equal
answer comes after the line        line 1                 line 1                 equal
three waiters in order             x1 x2 x3               x1 x2 x3               equal
asked again much later             x                      x                      equal
second word doesn't count          1                      1                      equal
error after success                1                      1                      equal
...
```

```text
$ python3 run.py rules
...
two chains take turns              a1 b1 a2 b2 a3 b3      a1 b1 a2 b2 a3 b3      equal
a returned ticket costs two turns  1 2 3 a 4              1 2 3 a 4              equal
usable with await                  awaited caught bad     awaited caught bad     equal
38 of 38 cases are equal
```

The line before the last two is the strictest. Two chains run side by side, and one of them returns a ticket from its `then`. It loses two turns by that, exactly as many as in Node. The standard of the language, ECMAScript, fixes all of this, down to the number of turns. Some cases use a **thenable**, any object with a function `then`, which a promise treats like another promise. The older and shorter text "Promises/A+" covers only `then`: handlers run later, never at once, and a returned ticket is taken over. It says nothing about how a ticket is made, or how many turns that takes. Thirty-eight equal rows are no proof. They're cases that somebody thought of, and these two aren't equal:

```text
$ python3 run.py rules differences
await beside another chain         awaited 1 2 3          1 2 awaited 3          DIFFERENT
made without a function            escaped TypeError      a failed ticket        DIFFERENT
0 of 2 cases are equal
```

`await` knows Node's own promises and goes on after one turn. Our ticket is only a thenable to it, and that costs two turns more. And `new Promise(5)` throws at once, while ours makes a failed ticket.

Sources: [[2]](#r2)[[28]](#r28)

<a id="by-30"></a>
## `BY-30` Break It
<!-- Build Your Own |  | Take away one rule at a time and see who notices -->
**The deaf cobbler.** Leave out the signal, and the race is won all the same:

```text
$ python3 run.py step4 deaf
 300 ms  Nikolaj leaves in: sneakers
 900 ms  the cobbler puts down his hammer after 10 of 10 steps
```

Nikolaj sees no difference. The cobbler works 600 ms longer, five hours in the scene.

**Three rules, taken away one by one.** `rules.js` changes one line of `step2.js` and plays all cases again.

Call the waiters at once, without a microtask:

```text
$ python3 run.py rules at-once
answer comes after the line        Node: line 1           ours: 1 line
then gives back its own ticket     Node: TypeError        ours: ReferenceError
handler added between two chains   Node: a c late b d     ours: a late b c d
a returned failure costs two turns Node: 1 2 3 bad 4      ours: 1 2 3 4 bad
two chains take turns              Node: a1 b1 a2 b2 a3 b3 ours: a1 a2 a3 b1 b2 b3
a returned ticket costs two turns  Node: 1 2 3 a 4        ours: 1 2 3 4 a
32 of 38 cases are equal
```

In the first row `then` runs before your next line. It does so only if the ticket was settled already, and otherwise after it. In the last rows two chains no longer take turns. Code that works with a slow service then breaks with a quick one.

The other two are `python3 run.py rules last-word`, where every word counts and not only the first (seven cases go wrong), and `no-takeover`, where a ticket settled with a ticket simply holds it (eleven cases, and most show `[object Object]`).

<a id="by-31"></a>
## `BY-31` Exercises
<!-- Build Your Own |  | Four tasks: each is a function that real libraries have -->
**1. Everybody reports (easy).** Build `allSettled` from `all`. It never fails. What does it give for an empty list?

<details><summary>Answer</summary>

Give each ticket two handlers that both return a note. Then no ticket in the list can fail any more, and `all` does the rest. An empty list gives an empty list. The core of [`ex1.js`](./build/ex1.js), like the other answers, which in the files also have their first line and their test:

```js
const allSettled = tickets => all(tickets.map(ticket => Ticket.resolve(ticket).then(
  value => ({ state: "done", value }), error => ({ state: "failed", reason: error.message }))));
```

```text
$ python3 run.py ex1
   0 ms  []
 120 ms  [{"state":"done","value":"suit"},{"state":"failed","reason":"machine broken"}]
```

</details>

**2. Try again (medium).** Write `retry(begin, tries)`. Why does it take a function and not a ticket?

<details><summary>Answer</summary>

A ticket that has failed stays failed. Waiting for it three times gives the same error three times. Only a function can begin the work again ([`ex2.js`](./build/ex2.js)).

```js
async function retry(begin, tries) {
  for (let n = 1; ; n += 1) {
    try { return await begin(); } catch (error) {
      if (n >= tries) throw error;
      say(`try ${n}: ${error.message}`);
      await sleep(50 * n);
    }
  }
}
```

```text
$ python3 run.py ex2
  20 ms  try 1: paper jam
  90 ms  try 2: paper jam
 210 ms  with a function: 100 pages, begun 3 times
 230 ms  try 1: paper jam
 280 ms  try 2: paper jam
 380 ms  with a ticket: paper jam, begun 1 time
```

The last line shows it: with a ticket the work was begun once, and the pauses were for nothing. Before you use this for a payment, make sure that [repeating it is harmless](../../../apis-backend/correctness-patterns/idempotency/README.md).

</details>

**3. No open shoe (medium).** Each of the cobbler's steps now has two parts: he cuts the old seam (60 ms) and sews the new one (30 ms). With the signal from step 4 he stops in between. Repair it.

<details><summary>Answer</summary>

Look at the signal only between two steps, and don't give it to the waits inside a step. The price: he stops up to 90 ms later. The loop from [`ex3.js`](./build/ex3.js), which plays both cobblers:

```js
    while (steps < 10 && !signal.aborted) {
      open = true;
      await sleep(60, careful ? undefined : signal);   // cuts the old seam
      await sleep(30, careful ? undefined : signal);   // sews the new one
      open = false;
      steps += 1;
    }
```

```text
$ python3 run.py ex3
 300 ms  at once: stops after 3 steps, the shoe is OPEN
 360 ms  careful: stops after 4 steps, the shoe is closed
```

At 300 ms he had finished three steps and cut open the fourth shoe at 270. The careful one sews it up until 360.

</details>

**4. Ten places (hard).** Build `limit(places)`. It gives back a function that takes a `begin` and gives a ticket at once, but never lets more than `places` begin at the same time. A call that fails must not keep its place.

<details><summary>Answer</summary>

A line of those who wait, and a count of those who are in ([`ex4.js`](./build/ex4.js)):

```js
const limit = places => {
  const line = [];
  let busy = 0;
  const next = () => {
    if (busy >= places || line.length === 0) return;
    busy += 1;
    const { begin, resolve } = line.shift();
    const job = new Ticket(begun => begun(begin()));   // also catches a begin that throws
    const leave = () => { busy -= 1; next(); };
    job.then(leave, leave);
    resolve(job);
  };
  return begin => new Ticket(resolve => { line.push({ begin, resolve }); next(); });
};
```

```text
$ python3 run.py ex4
 400 ms  200 calls, at most 10 at a time, 4 failed
```

200 calls of 20 ms in 20 rounds: 400 ms. Four fail, and the others don't notice. `new Ticket(begun => begun(begin()))` also catches a `begin` that throws before it has given a ticket. With `job.then(leave)` alone, each failure would keep a place forever, and after ten of them nothing would move any more.

</details>

The other programs of this page print its tables: `load42.py`, `outcomes.py`, `cancel.py`, `lost.py`, `futurelock.py`, `budget.py`, `vanish.py`, `unread.py`, `machine.py`, `frames.py`, `block.py`, `tail.py`, `together.py` and `cost.py`.

# Reference
What people get wrong, the sums and words of this page, and the sources.

<a id="rf-32"></a>
## `RF-32` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that sound right, and what's true instead -->
| What people say | What's true |
|---|---|
| "It has `await` in front of it, so it runs in parallel" | `await` waits. Three of them in a row are a chair. What overlaps is what you begin before you wait |
| "A future runs my function on another thread" | not by itself. It stands for a result. Who computes is another question |
| "With the timeout the work is over" | not with `Promise.race` or `asyncio.wait`: only the waiting is over. `asyncio.timeout` and `AbortSignal.timeout` also call the work, and it has to listen |
| "`cancel` stops it" | it asks. In four of seven rows of `cancel.py` nobody heard |
| "`Promise.race` cancels the losers" | none of the four does |
| "There's a `try` around it" | it catches at the `await`. A ticket that fails before anybody waits for it ends the Node program anyway |
| "I'll just retry the promise" | it's settled for good. Begin the work again |
| "`list.forEach(async x => ...)` waits for all" | `forEach` throws the tickets away. Use `Promise.all(list.map(...))`, or a `for` loop if they have to follow each other |
| "Async makes it faster" | one call takes as long as before, plus a little. The gain is what overlaps, and the thread that's free meanwhile |

<a id="rf-33"></a>
## `RF-33` Formulas & Glossary
<!-- Reference |  | Five sums and the words that came after Level 1 -->
| What | Formula | Here |
|---|---|---|
| One by one | sum of all times | 80 + 120 + 240 = 440 ms |
| Together | the largest time | 240 ms |
| At most k at a time, n equal calls | ⌈n / k⌉ × time | ⌈200 / 10⌉ × 20 = 400 ms |
| At least one slow part | 1 − (1 − p)ⁿ | 1 − 0.99⁴⁰ = 33.1 % |
| Work for nobody after a deadline | end of the work − deadline | 900 − 300 = 600 ms |

| Word | Meaning |
|---|---|
| Combinator | a function that makes one ticket out of several: `all`, `race` |
| Coroutine | a function that can stop in the middle and go on later. Python's word for what an `async` function gives back |
| Task | a coroutine that the event loop drives, together with its future |
| Rejection | JavaScript's word for a failed promise |
| Settled | done or failed, in any case no longer pending |
| Thenable | any object with a function `then`. `await` accepts it like a promise, two turns later |
| Continuation | the piece of a function after an `await` |
| Synchronization context | C#: where a function goes on after an `await` |
| Waker | Rust: what a future calls when it's worth asking it again |
| Cancel-safe | can be broken off at each `await` without harm |
| Futurelock | a future is next in line for something, and nobody drives it |

<a id="rf-34"></a>
## `RF-34` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Baker, Hewitt, "The Incremental Garbage Collection of Processes", August 1977 [link](https://doi.org/10.1145/872736.806932) | `lit` |
| <a id="r2"></a>2 | MDN, Promise, read December 2026 [link](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise) | `read` |
| <a id="r3"></a>3 | Java SE 25, `CompletableFuture` [link](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletableFuture.html) | `read` |
| <a id="r4"></a>4 | Liskov, Shrira, "Promises: Linguistic Support for Efficient Asynchronous Procedure Calls in Distributed Systems", June 1988 [link](https://doi.org/10.1145/960116.54016) | `lit` |
| <a id="r5"></a>5 | Stephen Toub, "How Async/Await Really Works in C#", Microsoft [link](https://devblogs.microsoft.com/dotnet/how-async-await-really-works/) | `read` |
| <a id="r6"></a>6 | Rust standard library, `Future`, read December 2026 [link](https://doc.rust-lang.org/std/future/trait.Future.html) | `read` |
| <a id="r7"></a>7 | Python 3.15.3, "Coroutines and tasks" [link](https://docs.python.org/3/library/asyncio-task.html) | `read` |
| <a id="r8"></a>8 | Java SE 25, `CompletableFuture.cancel` [link](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletableFuture.html#cancel(boolean)) | `read` |
| <a id="r9"></a>9 | PEP 492, "Coroutines with async and await syntax" [link](https://peps.python.org/pep-0492/) | `read` |
| <a id="r10"></a>10 | MDN, Promise.withResolvers [link](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/withResolvers) | `read` |
| <a id="r11"></a>11 | MDN, Promise.race [link](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/race) | `read` |
| <a id="r12"></a>12 | Node.js 15.0.0, release notes [link](https://nodejs.org/en/blog/release/v15.0.0) | `read` |
| <a id="r13"></a>13 | WHATWG, DOM Standard, `AbortController` [link](https://dom.spec.whatwg.org/#interface-abortcontroller) | `read` |
| <a id="r14"></a>14 | Rain Paharia, RFD 400, "Dealing with cancel safety in async Rust", Oxide [link](https://rfd.shared.oxide.computer/rfd/0400) | `read` |
| <a id="r15"></a>15 | Maya Lekova, Benedikt Meurer, "Faster async functions and promises", V8, November 2018 [link](https://v8.dev/blog/fast-async) | `read` |
| <a id="r16"></a>16 | David Pacheco, RFD 609, "Futurelock", Oxide [link](https://rfd.shared.oxide.computer/rfd/0609) | `read` |
| <a id="r17"></a>17 | Dean, Barroso, "The Tail at Scale", Communications of the ACM, February 2013 [link](https://research.google/pubs/the-tail-at-scale/) | `lit` |
| <a id="r18"></a>18 | gRPC, Deadlines, read December 2026 [link](https://grpc.io/docs/guides/deadlines/) | `read` |
| <a id="r19"></a>19 | Google, Site Reliability Engineering, chapter 22, "Addressing Cascading Failures" [link](https://sre.google/sre-book/addressing-cascading-failures/) | `read` |
| <a id="r20"></a>20 | Node.js, pull request 33021, "Change default --unhandled-rejections=throw" [link](https://github.com/nodejs/node/pull/33021) | `read` |
| <a id="r21"></a>21 | Node.js 15.0.0, Deprecated APIs, DEP0018 [link](https://raw.githubusercontent.com/nodejs/node/v15.0.0/doc/api/deprecations.md) | `read` |
| <a id="r22"></a>22 | Node.js Technical Steering Committee, "Promise reject use case survey", August 2020 [link](https://openjsf.org/blog/node-js-promise-reject-use-case-survey) | `read` |
| <a id="r23"></a>23 | IBM Developer, "Node.js 15 release", October 2020 [link](https://developer.ibm.com/blogs/nodejs-15-release-blog/) | `read` |
| <a id="r24"></a>24 | Stephen Cleary, "Don't Block on Async Code", July 2012 [link](https://blog.stephencleary.com/2012/07/dont-block-on-async-code.html) | `read` |
| <a id="r25"></a>25 | Stephen Cleary, "ASP.NET Core SynchronizationContext", March 2017 [link](https://blog.stephencleary.com/2017/03/aspnetcore-synchronization-context.html) | `read` |
| <a id="r26"></a>26 | Oxide, omicron issue 9259, "Nexus node timing out on API requests", October 2025 [link](https://github.com/oxidecomputer/omicron/issues/9259) | `read` |
| <a id="r27"></a>27 | Oxide, omicron pull request 9268, "Monitor for cancellation without accidental task-blocking" [link](https://github.com/oxidecomputer/omicron/pull/9268) | `read` |
| <a id="r28"></a>28 | Promises/A+, version 1.1.1 [link](https://promisesaplus.com/) | `read` |
| <a id="r29"></a>29 | cppreference, `std::promise`, read December 2026 [link](https://en.cppreference.com/w/cpp/thread/promise) | `read` |
| <a id="r30"></a>30 | Microsoft, .NET API, `TaskCompletionSource<TResult>`, read December 2026 [link](https://learn.microsoft.com/en-us/dotnet/api/system.threading.tasks.taskcompletionsource-1) | `read` |
| <a id="r31"></a>31 | Tokio 1.48.0, `JoinHandle` [link](https://docs.rs/tokio/1.48.0/tokio/task/struct.JoinHandle.html) | `read` |
| <a id="r32"></a>32 | CPython 3.15.0, `Lib/asyncio/futures.py` [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Lib/asyncio/futures.py) | `read` |
