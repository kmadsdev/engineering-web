<!-- HP-05.76 | deep | M -->
# Event Loop
`HP-05.76` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Execution Models · about 61 minutes

An event loop is one helper who serves thousands, because she always does the next small thing and never waits beside anybody. Every web page that you open runs in such a loop, and so do many of the servers behind it. After this page you can explain at dinner why one slow function stops thousands of strangers, say which of your callbacks runs first, find the function that holds the others up, and build a loop of your own that serves 2,000 connections.

**Needs**: nothing for Level 1. For Level 2, [Sockets & Ports](../../../networking/tcp/sockets-ports/README.md) helps. **Leads to**: [Event-Driven Servers](../../../networking/high-performance-servers/event-driven-servers/README.md), [Futures & Async/Await](../futures-async-await/README.md), [Reactor & Proactor](../../concurrency-patterns/reactor-proactor/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 12 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Forty Boards</a></td><td>Why one master is enough for forty players</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Four Minutes at Board 17</a></td><td>How one player makes twenty-two others wait, and three ways out</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">One More!</a></td><td>How thirty quick moves become as bad as one slow one</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Event Loop</a></td><td>The same hall inside a computer, and the nine words for it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Turns & Queues -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Turns & Queues</h3>
    <h8>What runs when</h8></td>
    <td nowrap><code>TU-05</code></td><td><a href="#tu-05">Callbacks & Run-to-Completion</a></td><td>What the loop guarantees, and what it asks in return</td></tr>
    <tr><td nowrap><code>TU-06</code></td><td><a href="#tu-06">Timers</a></td><td>Why a timer comes late, and by how much</td></tr>
    <tr><td nowrap><code>TU-07</code></td><td><a href="#tu-07">Microtasks & Tasks</a></td><td>Why a promise overtakes a timer, and which order you may rely on</td></tr>
    <!-- Blocking -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Blocking</h3>
    <h8>One long callback, and everybody waits</h8></td>
    <td nowrap><code>BL-08</code></td><td><a href="#bl-08">Blocked Event Loop</a></td><td>How many moves wait for one upload, worked out by hand</td></tr>
    <tr><td nowrap><code>BL-09</code></td><td><a href="#bl-09">Chunks, Workers & Several Loops</a></td><td>Four ways to get 240 ms out of the way, and what each one costs</td></tr>
    <tr><td nowrap><code>BL-10</code></td><td><a href="#bl-10">Interleaving at await</a></td><td>How two players get the last seat although only one thread is running</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 20 minutes</td></tr>
    <!-- One Turn -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>One Turn</h3>
    <h8>From the kernel's list to the next question</h8></td>
    <td nowrap><code>OT-11</code></td><td><a href="#ot-11">One Turn in Slow Motion</a></td><td>Three hands, "one more!", the results sheet and the bell in 7 ms</td></tr>
    <tr><td nowrap><code>OT-12</code></td><td><a href="#ot-12">uv_run & _run_once</a></td><td>The lines of C and Python that decide who comes first</td></tr>
    <!-- Loop Delay -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Loop Delay</h3>
    <h8>What the others feel</h8></td>
    <td nowrap><code>LD-13</code></td><td><a href="#ld-13">JSON.parse, Measured</a></td><td>1, 10 and 40 MB in one function, and what 450 small requests see of it</td></tr>
    <tr><td nowrap><code>LD-14</code></td><td><a href="#ld-14">Chunks & Workers, Measured</a></td><td>Which cures work, and why a worker can be as bad as none</td></tr>
    <tr><td nowrap><code>LD-15</code></td><td><a href="#ld-15">Microtask Starvation</a></td><td>Thirty functions of 1 ms, and a bell that comes 25 ms late</td></tr>
    <tr><td nowrap><code>LD-16</code></td><td><a href="#ld-16">Event Loop Lag</a></td><td>The number that every loop server needs on its dashboard, and why its p99 lies</td></tr>
    <!-- Hidden Partners -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Hidden Partners</h3>
    <h8>Threads and frames</h8></td>
    <td nowrap><code>HI-17</code></td><td><a href="#hi-17">libuv Thread Pool</a></td><td>Four hidden threads that files, names and passwords share</td></tr>
    <tr><td nowrap><code>HI-18</code></td><td><a href="#hi-18">Frames & Long Tasks</a></td><td>The loop behind every screen, from the first Macintosh to the web page</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two reports by the engineers who found it</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Netflix: Ten Milliseconds an Hour (2014)</a></td><td>A list that grew by ten entries an hour, and every request walked through it</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">NGINX: The Read That Stops a Worker (2015)</a></td><td>Sixteen loops asleep in front of four disks, while the answer lies in memory</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From a queue to a server</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">Loop in Three Steps</a></td><td>Queue, timers and sockets, about 110 lines with their demos</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Five Rules & 2,000 Connections</a></td><td>Does it do what Level 3 says, also with a crowd?</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It: Yevgenia's Evening</a></td><td>Ulises, Paek, the second master and Basti on your own loop</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>A bell without drift, a real Paek, and one calculation</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Nine sentences that are heard often</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>The sums of the page, and its words</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
One chess master, forty boards, and three players who show what can go wrong. No computer needed, and no chess either.

<a id="id-01"></a>
## `ID-01` Forty Boards
<!-- The Idea | A scene | Why one master is enough for forty players -->
On a Saturday evening forty people sit down in the hall of a chess club. Each of them wants to play against Yevgenia, who is far better than all of them. Does the club need forty masters, or forty evenings? Neither. She plays against all forty at the same time.

![A chess master in a long dress stands at a long row of tables with chess boards. Players sit on the other side, one of them a child, and people stand around and watch](./figures/simul.jpg)
*Figure 1: One master, many boards. Everybody on the other side of the tables has time to think while the master is somewhere else. Fenny Heemskerk, the Dutch women's champion, in December 1952. Photo: Harry Pot for Anefo, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Fenny_Heemskerk_%28kampioen_schaken_dames%29_aan_het_simultaan_schaken_in_Bellevue,_Bestanddeelnr_905-4520.jpg). Scaled down.*

The tables stand in a horseshoe, and Yevgenia walks along its inside. Whoever has made a move raises a hand. She goes to that board, looks, makes her own move, and goes on to the next hand. One stop takes 8 seconds, the few steps to the next board included. She passes the boards without a hand.

![A horseshoe of tables seen from above, with forty boards. Hands are up at the boards 3, 9 and 23, and Yevgenia walks inside from one to the next](./figures/hall.svg)
*Figure 2: Three hands are up, so she has three stops to make. The other thirty-seven players are thinking, and need nothing from her.*

Why does this work? Not because she's so quick, but because the others are slow. A player thinks about 7 minutes for a move. If she sat down with only one of them, she would work for 8 seconds and then look out of the window for 7 minutes. With forty players she has 40 × 8 = 320 seconds of work in every 428 seconds. Three quarters of her time is used, and still nobody waits long: on an average evening the unluckiest player of all waits 51 seconds.

She has one more duty. On her hand is written: "Nine o'clock, ring the bell for the break." She looks at the clock only when she has been to all the hands that were up when she last looked around. So the bell may ring late, by whatever was left of that round.

<a id="id-02"></a>
## `ID-02` Four Minutes at Board 17
<!-- The Idea |  | How one player makes twenty-two others wait, and three ways out -->
At board 17 sits Ulises. He has prepared something at home, a position that Yevgenia has never seen. At eight o'clock she stops at his board and has to think. She thinks for four minutes.

![Three pictures. At eight Yevgenia stands at board 17 and thinks. Two minutes later eleven hands are up. After four minutes she has her move, and twenty-two hands are up](./figures/ulises.svg)
*Figure 3: Nobody in this hall is lazy. Yevgenia works the whole time, and that's exactly why nobody else gets a move.*

When she looks up, 22 hands are in the air. The first of them went up just after she had stopped, so somebody has waited four minutes for 8 seconds of her time. And it isn't over: these 22 stops alone take three more minutes, while new hands go up. **She isn't slow. She's at the wrong place.**

There are three ways out:

![Three pictures. In the first, Yevgenia tells Ulises that she'll come back, after ten seconds. In the second, she gives a photo of the board to Paek, who thinks in the next room. In the third, a second master takes the boards 21 to 40](./figures/ways-out.svg)
*Figure 4: Think in small pieces, let somebody else think, or share the hall. Each of them costs something else.*

- **In pieces.** She thinks for ten seconds, says "I'll come back", serves the other hands, and thinks again at the next stop. Now the unluckiest of the others waits about 70 seconds on an average evening, and 110 on the worst of a hundred. Ulises pays for it: his four minutes are spread over 24 stops, and he gets his answer only after 11 minutes. And each time she must remember where she was in her thoughts.
- **Paek thinks.** She takes a photo of the board and gives it to Paek in the next room, who is a master too. When he has an answer, he raises a hand like everybody else. The others notice nothing. Ulises waits a little longer than four minutes, because there are two extra stops: handing over the photo, and fetching the answer.
- **A second master** takes the boards 21 to 40. That halves the work, and far fewer people have to wait for Ulises. But he still sits among twenty players, and the unluckiest of the other nineteen waits nearly as long as before.

We let a small program play a hundred such evenings, and the page builds it at the end:

| Ulises's four minutes, average evening | The unluckiest of the others waits | Others who wait more than 2 minutes | Ulises waits |
|---|---:|---:|---:|
| all in one stop | 245 s | 30 | 240 s |
| a second master | 224 s | 8 | 240 s |
| 24 stops of ten seconds | 70 s | 0 | 681 s |
| Paek thinks | 52 s | 0 | 263 s |

<a id="id-03"></a>
## `ID-03` One More!
<!-- The Idea |  | How thirty quick moves become as bad as one slow one -->
At board 9 sits little Basti. He answers every move at once, before Yevgenia can turn away. "One more!" She's polite, so she stays for one more.

Early in the evening that's harmless. It's 24 seconds before nine, and the hands 3, 9 and 23 are up. The player at board 3 gives up, and she'll write that on the results sheet when she's through with these three. Then come Basti's move, "one more!", "one more!", and board 23. Then the sheet, and only then she looks at the clock. The bell rings 24 seconds late.

![Five pictures with a clock. 24 seconds before nine the hands 3, 9 and 23 are up and the player at board 3 gives up. Then come three moves at Basti's board, during which it becomes nine. Then board 23, then the results sheet, and 24 seconds after nine the bell](./figures/bell.svg)
*Figure 5: It becomes nine just when Basti begins his second extra move, and nobody looks. The same minute comes back in Level 3, in a real program.*

On another evening Basti is in form:

![Three pictures. Basti says one more at his second move. At his thirtieth move he says it again, and twenty-two hands are up elsewhere. In the third picture Yevgenia looks up, and four minutes have passed](./figures/basti.svg)
*Figure 6: Each of these moves took 8 seconds, and not one of them was long. All thirty together are Ulises's four minutes.*

This one is harder to see. Ask Yevgenia what took so long, and she'll say, "Nothing. Every move was quick." The cure is a rule: **one stop, one move.** Whoever wants another raises a hand and waits for the next round, like everybody else.

![Two pictures. Yevgenia makes one move at board 9 and says until the next round. Then she's at board 23, while Basti's hand is up again](./figures/basti-cure.svg)
*Figure 7: Basti still gets his thirty moves. Only now the others get theirs in between.*

With this rule the unluckiest of the others waits about 64 seconds on an average evening, and Basti's thirty moves take 12 minutes instead of 4.

<a id="id-04"></a>
## `ID-04` Event Loop
<!-- The Idea |  | The same hall inside a computer, and the nine words for it -->
Now take a website on which people play chess. Ten thousand players are connected, and each looks at a board on a phone. Most of the time nothing happens: they think. A computer could keep a helper for every one of them, and each would look out of the window. Or it has one who walks around.

That's what an event loop is. The program has a list of what has happened: a move has arrived at board 3, another at board 9, it's nine o'clock. One helper takes the first entry, does the small piece of work that belongs to it, takes the next, and when the list is empty, she sleeps until something new arrives.

![Phones of the players 3, 9 and 23 on the left. In the middle a list of what has happened: a move at 3, a move at 9, a move at 23, and nine o'clock. On the right one helper who takes the entries one after the other and then asks for new ones](./figures/computer.svg)
*Figure 8: The hall in a computer. The raised hands have become a list, and the way from entry to entry and back to the list is a circle, a loop.*

| Word | In the hall | What it means |
|---|---|---|
| Connection | a board with its player | an open line between a phone and the server, the computer that answers |
| Event | a raised hand, or nine o'clock | the news that something has happened |
| Callback | one stop at a board | the small piece of program that runs when the event comes |
| Event loop | Yevgenia's walk from hand to hand | one helper who runs these pieces one after the other, forever |
| Timer | "nine o'clock" on her hand | a callback that's due at a certain time |
| Blocking | the four minutes at board 17 | one callback takes long, and everybody else waits |
| Chunk | ten seconds of thinking | a piece of long work, small enough for one stop |
| Worker | Paek | somebody else for long work, who computes while the loop goes on |
| Microtask | "one more!" | a callback that's served at once, before anybody else gets a turn |

**Where the picture stops being true.** Yevgenia goes along the tables, but a loop goes along its list, and most of the time that means: who came first is served first. She would notice the restless hall and look up. A callback can't look up, and nobody can tap it on the shoulder: the loop only moves on when the callback ends by itself. In a real exhibition Paek would be a scandal. In a computer he's good practice. And above all, people in a hall get angry, one after the other. On the internet they just leave. The loop doesn't see that until it gets to their entry in the list, and until then it may work for people who have gone.

**Where you've met it.** A web page sometimes freezes: you click, nothing happens, you click again, and then everything happens at once. That was a loop with an Ulises in it. Your clicks were hands in the air.

**In one breath.** One helper can serve ten thousand people, because they mostly think and she only does small things, one after the other. It works as long as every piece is short, because nobody can interrupt her. Long work is cut into pieces or handed to somebody else, and "one more!" has to go to the back of the line.

Who comes first when a move, a bell and "one more!" are all waiting? And how many of ten thousand players notice that somebody is thinking?

# Level 2: How it works
The hall grows to 10,000 boards. Yevgenia is now a program, written in JavaScript and run by **Node.js**, a common way to run JavaScript on a server. The words for this level:

- **Process**: a running program with its own memory. A **thread** is a helper inside it that does one thing after the other. A **core** is the part of a processor that runs one thread at a time, and a computer has several.
- **Kernel**: the inner part of the operating system. It takes the bytes from the network and tells a program which connections have something for it. Inside a program such a connection is called a **socket**.
- **I/O**, input and output: everything that a program reads or writes outside of its own memory, over the network or on a disk. Most of it is waiting.
- **Database**: a separate program that keeps data for good. Others ask it over a connection and wait for the answer.
- **Request**: a message to a server that wants an answer. Here that's nearly always a move.
- **Turn** (or round): the way of the loop from one question to the kernel to the next.
- **Task**: a callback that the loop takes from its list. A **microtask** is one that runs directly after the current callback.
- **Promise**: an object for a result that comes later. `await` waits for it: the rest of the function becomes a callback, and the loop goes on. Only a function marked `async` may do that.
- **JSON**: a common text format for data, such as `{"id": 7, "result": "1-0"}`. To **parse** it means to turn the text into objects.
- **ms**: a thousandth of a second.
- **p99**: the time that 99 of 100 requests stay below.

![On the left the kernel with the connections 3, 9 and 23. It hands a list to the loop. The loop runs one callback after the other. Beside it are the timers, sorted by time, and the microtasks, which are emptied after each callback](./figures/parts.svg)
*Figure 9: The loop has three main sources of work: the kernel, the timers and the microtasks. Only one callback runs at any moment.*

The way of one move:

1. At the start the program has said once: "When something arrives on connection 3, call this function."
2. The loop has nothing to do. It asks the kernel to wake it when something arrives, or at the latest when the next timer is due, and sleeps.
3. The move arrives. The kernel wakes the loop and hands it a list of connections, here only 3.
4. The loop calls the function. It checks the move, writes it down and sends it on to the opponent.
5. If it has left microtasks, they run now.
6. The loop takes the next entry. If there's none, it looks at the timers and asks the kernel again.

How the kernel does its part, with `epoll` on Linux and `kqueue` on a Mac, is told in [Event-Driven Servers](../../../networking/high-performance-servers/event-driven-servers/README.md#mo-05). This page stays inside the program: what runs when, and what one long function does to all others.

## Reference chess server
| Parameter | Value | Origin |
|---|---|---|
| Connections | 10,000 players | set |
| Requests | each player sends a move every 20 s: 10,000 / 20 = 500/s | set, calc |
| Work per move | 1 ms of JavaScript | set |
| So the loop is busy | 500 × 1 ms = 0.5 s in every second, 50 % | calc |
| Long work | Ulises uploads all games of his club: 194,000 games, 40 MB of JSON | set |
| Parsing them | 240 ms in one function. Measured on this page: 219 and 228 ms | set |
| Program | one Node.js 26 process on Linux, 8 cores | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. A stop of 8 seconds in the hall becomes a move of 1 ms. On the server Ulises does something new: he uploads a file, and to parse it holds the loop for the time of 240 moves. In the hall his four minutes were the time of 30 moves, so this stop is eight times as long.

<a id="tu-05"></a>
## `TU-05` Callbacks & Run-to-Completion
<!-- Turns & Queues | What runs when | What the loop guarantees, and what it asks in return -->
Yevgenia never leaves a board in the middle of a move. Neither does a loop: **a callback runs to its end before anything else gets a turn.** That's called run-to-completion.

```js
const board = { moves: [], turn: "white" };

socket.on("data", (text) => {
  const move = text.toString().trim();
  if (!allowed(board, move)) return socket.write("no\n");
  board.moves.push(move);                                   // between these two lines
  board.turn = board.turn === "white" ? "black" : "white";  // nobody else can look at the board
  opponent.write(move + "\n");
});
```

(The network may also deliver half a move, or two at once. How a server deals with that is in [Connection State](../../../networking/high-performance-servers/event-driven-servers/README.md#mo-06).)

- **What you get**: between two lines of a callback nothing else happens in this thread. With several threads somebody could see the board after the first of the two marked lines, with the move made and the wrong side to play. Then you'd need a **lock**, a sign "occupied" that all threads respect, and [Race Conditions](../../concurrency-basics/race-conditions-critical-sections/README.md) shows what happens without one. Here it needs nothing.
- **What you give**: nobody can interrupt a callback, not even the loop. If `allowed` runs for a second, the server stands still for a second.
- **What doesn't wait**: `opponent.write` doesn't wait until the opponent has the move. It hands over the bytes and returns. The whole style rests on that: start something, say what should happen afterwards, and return.
- **What that can cost**: if the opponent's phone takes nothing, the bytes pile up in the server's memory. `write` then returns `false`. Stop reading from the one who sends until the event `drain` says that the pile is gone, or close the slow connection. If nobody looks at the `false`, Node goes on storing until the memory is full, and the process ends [[24]](#r24). The server in [BY-22](#by-22) stops reading at its limit `FULL`.

| Your program | Take | Because |
|---|---|---|
| thousands of connections that mostly wait: chat, games, proxies | an event loop | a waiting connection costs a few objects, not a thread |
| heavy computing: video, large reports | processes or threads, one per core | the loop would be blocked all the time |
| libraries that wait inside a call, such as an old database driver | threads | the first such call blocks everybody |
| a screen: web page, desktop program | an event loop | only one thread may touch the screen, and it must stay free |

Sources: [[24]](#r24)

<a id="tu-06"></a>
## `TU-06` Timers
<!-- Turns & Queues |  | Why a timer comes late, and by how much -->
"Nine o'clock, ring the bell." Yevgenia looks at the clock once per round, and so the bell is late by whatever the round still holds. `setTimeout(ring, 3)` means: **in about 3 ms, and then as soon as the loop gets to it.** It can be late by any amount. It can also be up to 1 ms early, because Node counts in whole milliseconds: `order2.py` in [TU-07](#tu-07) starts 300 timers of 3 ms, and some fire before 3 ms, but none before 2 ms. So a timer that has fired is no proof that the time has passed. Node's manual makes no guarantee about the exact time, nor about the order of timers [[1]](#r1).

The loop needs only the timer that's due next, because that's how long it may sleep. So timers are kept in a structure that has the smallest on top, a **heap**. Taking the top one or adding one costs only a few steps, also with thousands of them. How that works is in [Heaps & Priority Queues](../../../data-structures-algorithms/trees/heaps-priority-queues/README.md).

| Where | What you should know |
|---|---|
| Node.js | A delay of 0 becomes 1 ms. A delay above 2,147,483,647 ms, 24.8 days, becomes 1 ms too: "remind me in 30 days" rings at once [[1]](#r1) |
| Browsers | A timer that's set inside a timer, more than five deep, waits at least 4 ms [[2]](#r2) |
| Python's asyncio | Two callbacks for exactly the same time run in an undefined order [[3]](#r3) |
| Everywhere | A timer that's no longer needed is canceled. Otherwise it keeps its objects in memory until it fires |

**After a long callback all late timers are due at once.** A server that checks something every 10 ms finds a pile after a block of 240 ms. [Exercise 1](#by-24) builds a repeating timer that leaves out what it has missed.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)

<a id="tu-07"></a>
## `TU-07` Microtasks & Tasks
<!-- Turns & Queues |  | Why a promise overtakes a timer, and which order you may rely on -->
Basti's "one more!" is served before board 23, although 23 had a hand up earlier. In JavaScript this is a rule: after each callback the loop first empties the line of microtasks, and only then does it take the next entry.

| You write | It becomes | It runs |
|---|---|---|
| `process.nextTick(f)` | Node's own first line | after the current callback, before the promises, if that callback isn't a microtask itself. Node calls it legacy and recommends `queueMicrotask` [[4]](#r4) |
| `promise.then(f)`, the rest after `await`, `queueMicrotask(f)` | a microtask | after the current callback, before any other event |
| `setImmediate(f)` | a task | asked for in the callback of a connection or a file: in the same turn, after the other connections. Asked for in a timer or in another `setImmediate`: in the next turn |
| `setTimeout(f, 0)` | a timer | after about 1 ms, sometimes much sooner, when the loop looks at the timers ([TU-06](#tu-06)) |

This program asks for all of them, first in the script and then in the callback of a file that has been read. `order.py` runs it ten times:

```js
setTimeout(() => note("setTimeout 0"), 0);
setImmediate(() => note("setImmediate"));
Promise.resolve().then(() => note("promise"));
process.nextTick(() => note("nextTick"));
note("the script itself");

fs.readFile(__filename, () => {
  const inside = [];
  setTimeout(() => { inside.push("setTimeout 0"); console.log(JSON.stringify([seen, inside])); }, 0);
  setImmediate(() => inside.push("setImmediate"));
  Promise.resolve().then(() => inside.push("promise"));
  process.nextTick(() => inside.push("nextTick"));
  inside.push("the callback itself");
});
```

```text
$ python3 order.py
asked for in the script:            the script itself > nextTick > promise > the other two, in no promised order
asked for in the callback of a file: the callback itself > nextTick > promise > setImmediate > setTimeout 0
```

- **What you may rely on**: the current code, then `nextTick`, then promises, then the loop goes on. Inside the callback of a file or a connection, `setImmediate` comes before `setTimeout(f, 0)`. Both are in Node's documentation [[4]](#r4)[[5]](#r5).
- **What you may not**: which of `setTimeout(f, 0)` and `setImmediate` comes first when the script itself asks for both. That depends on how fast the start was [[5]](#r5). In our tests of `order.js` both orders came up.

Three loops, three sets of rules. `order2.py` asks in other places of Node 26.14, then in asyncio, the loop of Python's standard library (the same with 3.9 and 3.15), and last in the loop that you build in [BY-21](#by-21):

```text
$ python3 order2.py
Node, in the callback of a timer: the code itself > nextTick > promise > setImmediate > setTimeout 0
Node, after an await: the code itself > promise > nextTick > setImmediate > setTimeout 0
Node, 300 timers of 3 ms: some fire before 3 ms: true - before 2 ms: false
Node, an ES module without await at its top level: the code itself > nextTick > promise
Node, an ES module with await at its top level: the code itself > promise > nextTick
asyncio, in a callback: the code itself > soon > timer of 0
asyncio, await: on after a ready result > somebody else > on after sleep(0)
the loop of build/, in a callback: the code itself > soon > timer of 0
```

- **After an `await` in Node** the order is turned around: promises first, then `nextTick`. The rest of an `async` function runs as a microtask itself, and that line is emptied before the loop looks at the other one. The same holds inside any `then`.
- **ES modules**, the newer kind of JavaScript file, often with the ending `.mjs`: Node's manual says that promises come first in them, because a module itself runs as a microtask [[4]](#r4). In Node 26.14 we saw that only with an `await` outside of all functions. Without one, a start file behaved like an ordinary script.
- **asyncio and your own loop** have one queue and no microtasks. `call_soon` always means the end of the queue, and a timer of 0 comes after those who already stand there.
- **An `await` in Python stops only if it has to.** If the result is already there, the function simply runs on, and nobody gets in between. `await asyncio.sleep(0)` does let the others in.

If your program is only right in one of these orders, don't rely on the table. Say it in the code: call `b` at the end of `a`, or `await` it.

Sources: [[4]](#r4)[[5]](#r5)

<a id="bl-08"></a>
## `BL-08` Blocked Event Loop
<!-- Blocking | One long callback, and everybody waits | How many moves wait for one upload, worked out by hand -->
Ulises uploads his 40 MB. The program calls `JSON.parse`, and that's one function that runs for 240 ms. How many of the others notice?

1. **The pile.** In 240 ms 500 × 0.24 = 120 moves arrive. None of them is served.
2. **Clearing it.** Then the loop serves 1,000 moves a second, but 500 new ones arrive in each second. The pile shrinks by 500 a second: 120 / 500 = 240 ms.
3. **Together** it takes 480 ms, and all moves of this time had to wait: 500 × 0.48 = **240 moves**. The first of them waited 240 ms, for 1 ms of work.

![Two panels over the same time. Above, the moves in the line: they climb from 0 to 120 in 240 ms and fall back to 0 in the next 240 ms. Below, the wait of a move that arrives at that moment: 240 ms at the start of the import, falling in a straight line to 0](./figures/pile.svg)
*Figure 10: The import lasts 240 ms, the damage twice as long. At 50 % load the way down is as long as the way up. Computed by sums.py and draw.py from the values of the reference table.*

At a higher load it gets worse quickly. With 800 moves a second the way down takes four times as long as the way up, because only a fifth of the loop's time is free.

**Why nobody sees it on the graphs.** Say one such import comes per minute. It adds 0.4 % to the processor's load. And 240 of 30,000 moves in this minute are 0.8 %. The p99 looks only at the fastest 99 %. All 240 late moves are among the slowest 1 %, so it looks as clean as ever. The longest wait shows it. So does the delay of the loop, the time that an entry stands in the list before its turn. [LD-16](#ld-16) measures it.

**Some have left meanwhile.** A player whose app gives up after 100 ms closes the connection, or sends the move again. The loop learns that only when it gets to the entry. A move that has already been read is worked out for nobody, and one that's sent twice makes the pile longer.

<a id="bl-09"></a>
## `BL-09` Chunks, Workers & Several Loops
<!-- Blocking |  | Four ways to get 240 ms out of the way, and what each one costs -->
Ulises can be refused, cut into pieces, handed to Paek, or shut in with a quarter of the players. In this order you should think about them:

| Way | In code | Costs | Doesn't help if |
|---|---|---|---|
| **Refuse** | a limit for the size of a request, checked before the parsing | Ulises has to send smaller files | the long work is your own |
| **Chunks** | do a few ms, then `setImmediate(next)` | the work itself takes longer, and its state has to be kept between the pieces | it can't be cut: `JSON.parse` has no pause |
| **Worker** | `worker_threads`: a second thread with a loop and memory of its own | a thread, and the data has to get there and back | the result is as large as the input, see [LD-14](#ld-14) |
| **Several loops** | one process per core, 1,250 connections each | what the processes share must live elsewhere, such as in a database | it only divides the damage: 1 of 8 loops, 12.5 % of the players, still waits |

The second way, as the measuring program [lag.js](./lag.js) does it. `data` holds `[`, then one game per line with commas between them, then `]`, so the first game begins at byte 2. `count` adds up the moves of a list of games.

```js
function pieces(data, done) {                // 512 KB of whole lines, then everybody else gets a turn
  let from = 2, sum = 0;
  (function piece() {
    const cut = data.indexOf("\n", from + 524288);
    const to = cut < 0 || cut >= data.length - 2 ? data.length - 2 : cut - 1;      // the end, or up to the comma
    try {
      sum += count(JSON.parse("[" + data.toString("utf8", from, to) + "]"));
    } catch {
      return done(null);                     // not a list of games. Without this one bad line ends the server
    }
    from = to + 2;
    if (from < data.length - 2) setImmediate(piece); else done(sum);
  })();
}
```

The core of the third way:

```js
// server.js: upload is the Buffer with the 40 MB
const block = new Uint8Array(upload).buffer;       // one copy, into a block of memory of its own
const worker = new Worker("./import.js");
worker.once("message", (count) => socket.write(count + " games\n"));
worker.once("error", () => socket.write("not a list of games\n"));
worker.postMessage(block, [block]);                // the block changes hands. Here it's empty from now on

// import.js
parentPort.once("message", (block) => {
  const games = JSON.parse(Buffer.from(block).toString());
  parentPort.postMessage(games.length);            // only the number goes back
});
```

`postMessage` sends something to the other thread, and its second argument lists what changes hands instead of being copied. That has to be the plain block of memory, in JavaScript an `ArrayBuffer`. A `Buffer`, in which Node hands over what has arrived, is only a window onto such a block, often onto one that it shares with others. With a `Buffer` in the list, `postMessage` throws an error. `Worker` and `parentPort` come from `node:worker_threads`.

- **A bad line in the middle** is found only when the pieces before it are done. So write nothing for good until the last piece is parsed.
- **`setImmediate`, not a promise.** A new `setImmediate` waits for the next turn, so everybody else gets in first. A piece that's continued with `await` or `queueMicrotask` is Basti: the pieces run one after the other, and nobody gets in between. [LD-15](#ld-15) measures that.
- **The pieces need a format that can be cut.** Here each game stands on its own line, so the program looks for the next end of a line after 512 KB (524,288 bytes) and cuts there, without parsing. A single object of 40 MB has no such place.
- **How large is a piece?** As large as the wait that you can bear. Each piece makes everybody wait once, so 3 ms are fine and 50 ms aren't.
- **Several loops are for load, not for blocking.** They serve 8 times as many moves. How they share one address is in [Workers on One Port](../../../networking/high-performance-servers/event-driven-servers/README.md#sc-18).
- **A worker is for computing.** Work that only waits, such as a question to a database, is already out of the way. Node's manual says that workers "do not help much with I/O-intensive work" [[6]](#r6).

Sources: [[6]](#r6)

<a id="bl-10"></a>
## `BL-10` Interleaving at await
<!-- Blocking |  | How two players get the last seat although only one thread is running -->
Run-to-completion holds for one callback. An `async` function is more than one: **each `await` that has to wait cuts it, and between the pieces anybody can come by.** A tournament has one free seat. Ana and Ben click at the same moment.

```mermaid
sequenceDiagram
    autonumber
    participant A as Ana's request
    participant S as Free seats
    participant B as Ben's request
    A->>S: look: 1 is free
    Note over A: await the database
    B->>S: look: 1 is free
    Note over B: await the database
    A->>S: take one: 0 left
    B->>S: take one: -1 left
```
*Figure 11: One thread, no two steps at the same time, and still two players on one seat. Between Ana's look and her step lies an `await`.*

The same in Python. `asyncio` is the event loop in its standard library, and at an `await` that has to wait it does what Node does: the rest of the function comes later. `async def` is JavaScript's `async function`, and `allowed` asks a database whether somebody may play:

```python
async def careless(name, seats, players):
    if seats["free"] > 0:                     # looks
        if await allowed(name):               # asks the database, and the others get a turn
            seats["free"] -= 1                # writes, on the strength of what it saw earlier
            players.append(name)


async def careful(name, seats, players):
    if seats["free"] > 0:
        seats["free"] -= 1                    # looks and takes in one go, nobody can come between
        yes = False
        try:
            yes = await allowed(name)
        finally:
            if not yes:
                seats["free"] += 1            # refused, or the database failed: give the seat back
        if yes:
            players.append(name)
```

```text
$ python3 race.py
careless  Ana and Ben  seats left: -1, players: ['Ana', 'Ben']
careful   Ana and Ben  seats left:  0, players: ['Ana']
careful   Eve          seats left:  1, players: []
```

The cure is to look and to take in one piece, without an `await` in between, and to give the seat back if the player is refused or the rest fails. Or let the database decide in one command, which you need anyway as soon as there are two processes: `UPDATE tournament SET free = free - 1 WHERE id = 7 AND free > 0`. It says "take one seat of tournament 7, but only if one is free", and nobody can come between the look and the taking. The answer says how many rows were changed. With 0, there was no seat left.

A lock around an `await` is possible too. Then everybody who wants this seat waits for the slowest database call.

Which callback runs when, to the millisecond? And do the cures hold what the table promises?

# Level 3: Under the hood
One turn of a real loop, callback by callback, and the lines of code that decide the order. Then measurements: what 40 MB of JSON do to the others, which cures work, and how you find the culprit when every single function looks innocent.

**Words of this level.** **libuv**: the library in C that contains Node's loop. **V8**: the engine that runs the JavaScript. **Phase**: a part of a turn in which one kind of callback runs. **[Thread pool](../../concurrency-patterns/thread-pool-pattern/README.md)**: a few threads that wait for jobs. **Percentile**: p50 is the value that half of all samples stay below, p99 the one for 99 of 100. **Structured clone**: the way in which JavaScript copies an object from one thread to another.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz | the computer used |
| Node.js | 26.14.0 with libuv 1.53.0 | the version used |
| Python | 3.9 and newer for `build/`, asyncio's source at 3.14.7 | the version used |
| Small request | 1 ms of computing in the loop, 500 a second, each on a connection of its own | set |
| Big body | up to 40 MB of JSON, one game per line, already in the server's memory. Its way over the network comes on top | set |

`lag.py`, the measuring program of this level, ran twelve times, six times for each of its two tables, and every run is the median of three rounds. In nine runs 40 MB in one function took 213 to 255 ms. The other three took 269 to 354 ms and were left out by hand. In two of them the row that should be harmless, "worker, answer back", had risen too, to 29 and 80 ms, so something else was slowing the computer. For the third the reason isn't known. Each table below shows one run.

<a id="ot-11"></a>
## `OT-11` One Turn in Slow Motion
<!-- One Turn | From the kernel's list to the next question | Three hands, "one more!", the results sheet and the bell in 7 ms -->
It's 24 seconds before nine, and the hands 3, 9 and 23 are up. The same scene in Node: three moves arrive while the loop is busy, a timer is due in 3 ms, and every callback computes for 1 ms.

![Slow motion of one turn. The kernel hands over three entries. Board 3 runs, then board 9, then two promises of Basti, then board 23, then the setImmediate of board 3, and last the timer, which was due at 3 ms and starts at 6 ms](./figures/turn.svg)
*Figure 12: Watch the entry of board 23. It was there from the start, and two promises that didn't exist yet at 1 ms run before it.*

```text
$ python3 turn.py
 0 to 1 ms   turn 1   board 3: its move
 1 to 2 ms   turn 1   board 9: Basti's move
 2 to 3 ms   turn 1   promise: one more!
 3 to 4 ms   turn 1   promise: one more!
 4 to 5 ms   turn 1   board 23: its move
 5 to 6 ms   turn 1   setImmediate, asked for by board 3
 6 to 7 ms   turn 1   timer, due at 3 ms: the bell
```

The order and the numbers of the turns are real: libuv counts its turns, and the program prints the counter. The clock is set to 1 ms per callback.

| Time | In the hall | In the loop |
|---:|---|---|
| 0 ms | hands 3, 9 and 23 are up | the kernel returns three connections in one answer |
| 0 to 1 ms | board 3 gives up, "I'll write that down after these three" | its callback runs and asks for `setImmediate` |
| 1 to 2 ms | Basti's move | the callback of 9 runs and leaves a promise |
| 2 to 4 ms | "One more!", "one more!" | the microtasks run until none is left, although 23 has been waiting since 0 |
| 3 ms | it's nine | the timer is due, and nobody looks |
| 4 to 5 ms | board 23 | its callback runs |
| 5 to 6 ms | the results sheet | the phase for `setImmediate` |
| 6 to 7 ms | the bell, 24 seconds late | the timers are looked at, 3 ms late |

<a id="ot-12"></a>
## `OT-12` uv_run & _run_once
<!-- One Turn |  | The lines of C and Python that decide who comes first -->
Yevgenia's evening fits into a dozen lines. This is the heart of libuv 1.53, shortened at the dots [[7]](#r7):

```c
while (r != 0 && loop->stop_flag == 0) {
  ...
  uv__run_pending(loop);
  uv__run_idle(loop);
  uv__run_prepare(loop);
  ...
  uv__io_poll(loop, timeout);          /* asks the kernel, and runs the callbacks of the connections */
  ...
  uv__run_check(loop);                 /* setImmediate */
  uv__run_closing_handles(loop);       /* "close" callbacks */

  uv__update_time(loop);
  uv__run_timers(loop);                /* setTimeout, setInterval */
  ...
}
```

- **The poll can sleep.** `timeout` is the time until the next timer. If a `setImmediate` is waiting, it's 0: a quick look, no sleep.
- **Timers come last in a turn.** Many drawings on the internet show them first, and that was true until libuv 1.45, which came with Node 20. Since then they run after the poll, and once more before the first turn [[5]](#r5).
- **Microtasks don't appear at all.** libuv knows nothing about them. Node empties them each time one of these callbacks returns from JavaScript, first its own line, then V8's, and again from the start if new ones have been added [[8]](#r8):

```js
do {
  while ((tock = queue.shift()) !== null) {        // process.nextTick
    ...
  }
  runMicrotasks();                                 // promises, until none is left
} while (!queue.isEmpty() || ...);
```

Browsers do the same by the standard: "while the event loop's microtask queue is not empty", run the oldest [[9]](#r9). Nothing in these lines counts. **That's the hole through which Basti comes.**

Python's asyncio has one queue for everything, and it does count [[10]](#r10):

```python
ntodo = len(self._ready)
for i in range(ntodo):
    handle = self._ready.popleft()
    if handle._cancelled:
        continue
    ...
```

The comment above it says why: callbacks that are added meanwhile "will be run the next time (after another I/O poll)". In asyncio a [coroutine](../virtual-threads-coroutines/README.md) that has waited comes back as such an entry, at the end of the queue, so it can't overtake anybody.

One more detail, which only a long-running server notices. libuv takes a canceled timer out of its heap at once [[23]](#r23). In asyncio, and in the loop that you build below, it stays there until its time comes. A server that sets a 30-second deadline per request and cancels it 1 ms later would carry 500 × 30 = 15,000 dead entries. asyncio sweeps them out once there are more than 100 entries and more than half of them are canceled [[10]](#r10).

Sources: [[5]](#r5)[[7]](#r7)[[8]](#r8)[[9]](#r9)[[10]](#r10)[[23]](#r23)

<a id="ld-13"></a>
## `LD-13` JSON.parse, Measured
<!-- Loop Delay | What the others feel | 1, 10 and 40 MB in one function, and what 450 small requests see of it -->
Now Ulises really uploads. A second program sends a small request every 2 ms, each on its own connection, and writes down how long the answer takes, counted from the moment at which the request was due. At 200 ms the big body is parsed in the loop.

```text
$ python3 lag.py sizes
median of 3 rounds, times in ms. 450 small requests in each
the big body           MB   done after   longest wait   over 10 ms   loop delay: p50    p99    max  samples   over 10 ms by hand
none                    0            0              6            0               11     11     11       88                    -
at once                 1            5              7            0               11     12     13       88                    0
at once                10           50             52           43               11     26     56       83                   40
at once                40          228            229          223               11    234    234       50                  218
...
```

![The wait of each small request against the time at which it was sent. With 1 MB there's a tiny bump. With 10 MB the wait jumps to about 50 ms and falls back within 100 ms. With 40 MB it jumps to about 240 ms and falls in a straight line for nearly 500 ms](./figures/sizes.svg)
*Figure 13: The same triangle as in the calculation, only drawn by a real server. Median of 3 rounds, measured by lag.py on the reference machine.*

- **The calculation nearly holds.** With T for the parsing, the damage lasts 2 × T at 50 % load, and 500 × 2 × T requests have to wait. For those that wait more than 10 ms it's 500 × 2 × (T − 10 ms). With T = 228 ms that makes 218, the last column. The program counted 223. The calculation leaves out what it costs to read and write a request on top of its 1 ms.
- **1 MB is harmless here**, 10 MB can be felt. The time grows with the size, about 50 ms for 10 MB. Node's guide gives 1.3 s for 50 MB [[11]](#r11). Its text consists of deeply nested small objects, so it isn't comparable by size alone. Measure with your own data.
- **One millisecond is the normal wait**, because a request computes for that long. The rest up to about 2 ms is the way between the two programs and the clock of the sender.

Sources: [[11]](#r11)

<a id="ld-14"></a>
## `LD-14` Chunks & Workers, Measured
<!-- Loop Delay |  | Which cures work, and why a worker can be as bad as none -->
Four ways to do the same work: at once, in pieces of 512 KB, and twice in a worker. The first worker sends all games back as objects. The second counts the moves itself and sends back only the number.

```text
$ python3 lag.py cures
median of 3 rounds, times in ms. 600 small requests in each
the big body           MB   done after   longest wait   over 10 ms   loop delay: p50    p99    max  samples   over 10 ms by hand
at once                40          219            221          234               11    112    219       78                  209
pieces                 40          382              7            0               10     14     16      113                    -
worker, all back       40          594            229          226               11    119    232       78                    -
worker, answer back    40          214              6            0               11     12     14      118                    -
...
```

![Four curves of the wait of small requests. At once: a jump to over 200 ms directly after the upload. The worker that sends everything back: the same jump, only later. Pieces: a low plateau of a few milliseconds. The worker with a small answer: a flat line](./figures/cures.svg)
*Figure 14: The worker that sends everything back only moves the triangle to the right. Median of 3 rounds, measured by lag.py.*

- **"Worker, all back" cures nothing.** The parsing did leave the loop. But then the whole result has to come back, and JavaScript's threads don't share objects. The answer is copied by structured clone: packed in the worker, and rebuilt object by object **in the loop's thread**. Rebuilding 194,000 games takes about as long as parsing them. Paek has thought it all through, and then he reads the whole analysis to Yevgenia at the board.
- **"Worker, answer back" is the real cure.** The body goes to the worker without a copy, as a transferred block of bytes, and a single number comes back. So let the worker do everything up to the last step: parse, check, and write into the database.
- **"Pieces" cost the others a few milliseconds, and Ulises more.** His work takes 382 ms instead of 219, because the others get half of the loop's time in between.
- The program checks that all ways count the same number of moves.

| If the work | Then |
|---|---|
| can be cut, and takes seconds at most in all | pieces: no thread, no copy |
| has a small result | a worker |
| has a large result that the loop must send on | let the worker produce the finished bytes, and transfer them |
| comes often | a few workers that are kept, not a new one per job |

<a id="ld-15"></a>
## `LD-15` Microtask Starvation
<!-- Loop Delay |  | Thirty functions of 1 ms, and a bell that comes 25 ms late -->
"Every move was quick." Here are Basti's thirty moves of 1 ms, in four ways, and a timer that's due after 5 ms:

```text
$ python3 basti.py
30 moves of 1 ms as         the bell for 5 ms rings after (median of 15)
one function with 30 moves   30.1 ms
30 promises in a chain       30.1 ms
30 x nextTick                30.2 ms
30 x setImmediate             5.1 ms
```

- **To cut work with promises isn't to cut it.** The loop doesn't get a turn until the last one is done. An `async` function that loops over 10,000 rows with `await` on values that are already there blocks like one long function.
- **`setImmediate` does cut it.** The bell is on time, because each move belongs to a new turn: the phase runs only what was asked for before it began, like `range(len(self.ready))` in [BY-21](#by-21).
- **An endless chain is the end.** If every microtask adds another one, no event is ever served again, although the program computes all the time and not one of its functions hangs. Node's manual warns of this for `nextTick` [[4]](#r4).

In the profile of such a server the longest function takes 1 ms. That leads to the question of how you find it.

Sources: [[4]](#r4)

<a id="ld-16"></a>
## `LD-16` Event Loop Lag
<!-- Loop Delay |  | The number that every loop server needs on its dashboard, and why its p99 lies -->
How long does a raised hand wait? You measure it with a timer that should fire every 10 ms: whatever comes on top is the delay of the loop. Node has this built in, `monitorEventLoopDelay` [[12]](#r12), and the right half of the two tables above is its output. The 10 ms of the timer are included in its numbers.

**Look at the last three columns.** With 40 MB in one function the program collected only 50 samples instead of 88. While the loop is blocked, its measuring timer is blocked too. So **a stop of 240 ms is one sample, exactly like a quiet 11 ms.** A few more long ones follow, because the pile is cleared in rounds, and the timers have to wait for a whole round: the 120 moves of the stop take 120 ms, the 60 that came meanwhile 60, then 30, then 15. That's where the p99 of 112 ms in the second table comes from.

In these tables the p99 is high only because the window is about one second long. Over a minute with one import there are about 5,400 samples, and 5 of them are long: 0.09 %. The p99 shows a perfect loop, while 0.8 % of the players waited. **Put the maximum on the dashboard**, per 10 seconds or per minute, and not only a percentile.

**Let the loop name the culprit.** Python's asyncio does it in debug mode, which you switch on with `asyncio.run(main(), debug=True)`. This is the real line that `slow.py` provokes with a large JSON text. It also sets `loop.slow_callback_duration = 0.05`, because the limit is 0.1 s otherwise. Only the folder is left out:

```text
$ python3 slow.py
WARNING:asyncio:Executing <Handle import_games() at slow.py:20 created at slow.py:27> took 0.258 seconds
```

| Part | Says |
|---|---|
| `WARNING:asyncio` | the level, and that the loop itself reports, not your code |
| `Executing <Handle import_games() at slow.py:20` | the callback, with file and line of the function |
| `created at slow.py:27` | who put it into the queue. Often that's the line you're looking for |
| `took ... seconds` | from its start to its end. Below the limit nothing is logged [[13]](#r13) |

nginx has the same in its commercial version: `stall_threshold` reports a turn of more than 1,000 ms [[14]](#r14).

**The fault that takes hours**: the processor stands at 30 %, requests are slow, and every function in the profile is fast.

| What you see | Likely cause | How you prove it |
|---|---|---|
| Large maximum of the delay, one long function in the profile | an Ulises: parsing, sorting, a regular expression | the asyncio line, or a profile with `node --cpu-prof`, which writes a file at the end of the process [[15]](#r15) |
| Large maximum, but only short functions | a Basti: a chain of microtasks | look at the time between two turns, not at single functions. `samplePerIteration` counts by turn [[12]](#r12) |
| Large maximum, no long function of yours | garbage collection: the runtime clears up its memory, and for a part of that time the loop's thread stands still [[25]](#r25) | `node --trace-gc` prints each collection with the time it took [[26]](#r26). Compare the times |
| Small delay, slow requests that touch files or names | the hidden pool is full, [HI-17](#hi-17) | the same request with a larger pool |
| Small delay, all requests slow | the loop is waiting for somebody else, such as a database | time each `await` |
| One core full, 8 cores in the machine | too much load for one loop. The graph of the machine shows 12.5 % | the load per thread, or `performance.eventLoopUtilization()`: the share of its time in which the loop wasn't asleep [[12]](#r12) |

Sources: [[12]](#r12)[[13]](#r13)[[14]](#r14)[[15]](#r15)[[25]](#r25)[[26]](#r26)

<a id="hi-17"></a>
## `HI-17` libuv Thread Pool
<!-- Hidden Partners | Threads and frames | Four hidden threads that files, names and passwords share -->
Node has a few Paeks from the start. A file on a disk can't tell the kernel "I'm ready" as a connection can. So libuv lets a thread of a pool do the reading, and the thread waits instead of the loop. **There are four, for the whole process.** Files, name lookups with `dns.lookup`, `zlib` and the slow functions of `crypto`, such as hashing a password, all share them [[15]](#r15)[[16]](#r16).

So four people who log in can stop everybody who needs a file:

```text
$ python3 pool.py
median of 5, in ms   one hash alone   read a small file while 0, 3, 4 hashes run   a 5 ms timer beside 4 hashes
pool of 4 threads                 28         0.1         0.2        27.2                             6.3
pool of 5 threads                 29         0.1         0.2         0.2                             6.4
```

- **With three hashes there's no difference, with four a small file waits for the first hash to end.** That's the control: the pool has four threads, and the fourth hash takes the last one. With five threads the file is quick again.
- **The timer beside them was on time.** The loop was free all along, so the delay of the loop shows nothing.
- **The cure** is `UV_THREADPOOL_SIZE`, set before the process starts, up to 1,024 [[16]](#r16). For work that computes, more threads than cores bring nothing. For names there's `dns.resolve`, which asks over the network and doesn't use the pool.

Sources: [[15]](#r15)[[16]](#r16)[[17]](#r17)

<a id="hi-18"></a>
## `HI-18` Frames & Long Tasks
<!-- Hidden Partners |  | The loop behind every screen, from the first Macintosh to the web page -->
Event loops are older than web servers. A program with windows waits for a click, a key, a moving mouse, and serves one after the other. Apple's manual for Macintosh programmers of 1992 already calls this part of a program the event loop. The loop in its example begins by asking for the next event, like the poll of today: `gotEvent := WaitNextEvent(everyEvent, event, ...)` [[18]](#r18).

![A beige Macintosh of 1984 with its small screen, keyboard and mouse, in an exhibition](./figures/macintosh.jpg)
*Figure 15: One person, one screen, and already a loop: programs on this kind of computer asked the system for the next event, served it, and asked again. A Macintosh 128K of 1984 in the exhibition Neo Preistoria, Milan 2016. Photo: Sailko, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0), [source](https://commons.wikimedia.org/wiki/File:Computer_macintosh_128k,_1984_%28all_about_Apple_onlus%29.jpg). Scaled down.*

In a web page the same loop has one more duty: to draw. A screen with 60 pictures a second wants a new one every 1,000 / 60 = 16.7 ms. The scripts, the layout and the painting have to fit in there.

![Two timelines of 300 ms with a mark for each of 18 pictures. Above, short tasks between the pictures, and a click is answered in the next one. Below, one task of 240 ms covers 14 pictures, and the click waits until it ends](./figures/frames.svg)
*Figure 16: The click below isn't lost. It's a hand in the air. Drawn by draw.py for a task of 240 ms.*

- **A long task is one above 50 ms.** The limit comes from a calculation: a person should get an answer within 100 ms. If the running task ends within 50, and serving the click takes no more than 50, that holds [[19]](#r19).
- **The number for a whole page is Interaction to Next Paint**: from the click to the next picture. Up to 200 ms counts as good, more than 500 as poor, measured at the 75th percentile of all visits [[20]](#r20).
- **The browser draws between tasks, and only after the microtasks.** A chain of promises therefore freezes the picture just as one long function does.

Sources: [[9]](#r9)[[18]](#r18)[[19]](#r19)[[20]](#r20)

<a id="rc-19"></a>
## `RC-19` Netflix: Ten Milliseconds an Hour (2014)
<!-- Real Cases | Two reports by the engineers who found it | A list that grew by ten entries an hour, and every request walked through it -->
**What people saw.** Netflix was building its new website with Node.js. Some requests took 1 ms after a start, and 10 ms more with every hour. At around 60 ms the servers were restarted, which was the workaround. The processors worked more and more [[21]](#r21).

**The first suspicion was wrong.** The engineers thought of a memory leak in their own code for the requests. They measured it: 1 ms, constant. The memory stood at about 1.2 GB. Something around their code was getting slower.

**What happened inside.** A **flame graph** shows in which functions a processor spends its time, the wider the more. Here it showed very tall towers of `router.handle` and `router.handle.next`. That's the part of the library Express that looks for the function belonging to an address. Express kept these functions in one list and walked through it from the front, for each request. The list was growing by 10 entries an hour, all of them the same one: the function for static files. Merely going past one of them cost about 1 ms.

![A line that climbs from 1 ms after the start to 31 ms after three hours and 61 ms after six hours, where a restart brings it back to 1 ms](./figures/netflix.svg)
*Figure 17: 1 ms for the request itself, and 1 ms more for each copy in the list, with a new copy every 6 minutes. Computed by draw.py from the numbers in the report, not copied from its graph.*

**The cause.** Ten times an hour a function refreshed the routes from an outside source: remove the old ones, add the new ones. By mistake it also added the function for static files each time and never removed it. The copies stood before the real routes, so every request had to pass them all. Express allows several functions for the same address and doesn't complain.

**What was changed.** The code no longer adds the copies. Latency fell to 1 ms and stayed there. The report also says that they were moving to another library, Restify, to see more of what happens inside.

**For the loop** this is worse than for one request. If 61 ms of a request are computing, one loop can serve at most 1,000 / 61 = 16 requests a second (**calc**, the report gives no rate). No function hangs, no single step is long. Yevgenia passes a row of empty chairs before each stop, and every six minutes somebody adds another chair.

Sources: [[21]](#r21)

<a id="rc-20"></a>
## `RC-20` NGINX: The Read That Stops a Worker (2015)
<!-- Real Cases |  | Sixteen loops asleep in front of four disks, while the answer lies in memory -->
**What people saw.** This one is a test by the makers of nginx, built to show the worst mix. A server with two Xeon E5645 processors and 48 GB of memory offers 256 GB of files of 4 MB each, on four hard disks. nginx 1.9.0 runs 16 workers, each of them one event loop. The first client asks for random files over 200 connections, and these nearly always come from the disks. The second one asks for one and the same file over 50 connections, and this file lies in memory. It should be answered at once. It took 7.42 s on average [[22]](#r22).

**What happened inside.** On a connection nginx never waits. But reading a file that isn't in memory puts the whole worker to sleep until the disk has delivered. In the output of `top` nearly all workers stood in state `D`, which means asleep in the kernel, waiting for a disk. The processor was idle for most of the time. With 200 such connections for 16 workers, nearly every worker was asleep for one of them.

![Sixteen workers in two rows, all asleep in front of four disks. A request for a file that lies in memory stands in front of them and waits](./figures/nginx.svg)
*Figure 18: The file in memory could be sent at once. But whoever would have to send it is asleep. Drawn after the setup in the report.*

**What was changed.** nginx 1.7.11 got thread pools: the worker hands the read to a thread and serves the next event. In an nginx that was built with `--with-threads`, one line in the configuration switches it on: `aio threads;`. The default pool has 32 threads and room for 65,536 waiting jobs [[14]](#r14).

| The file in memory | Without a pool | With a pool |
|---|---:|---:|
| Requests a second | 8.08 | 250.57 |
| Mean wait | 7.42 s | 0.226 s |
| Whole server, over the network | about 1 Gbit/s | 9.5 Gbit/s, the limit of its network card |

**The report limits its own title.** The "9x" is the last row: the whole server, in a test that was built for it. "Don't hurry", its author writes. If your files fit into memory, nginx already works best without a pool, because handing work over costs something. The gain is for servers whose popular files don't fit.

**In the hall**: sixteen masters, and each of them has gone to the cellar to fetch a chess set. The players who only want to hear "check" wait upstairs. The pool is a boy who runs to the cellar.

Sources: [[14]](#r14)[[22]](#r22)

# Build your own
A loop in three steps, with the standard library of Python 3.9 or newer. Then five rules that it has to keep, 2,000 connections, and Yevgenia's evening. It runs on macOS and Linux. Put all files into one folder, because each step imports the one before. They're all in [build](./build/), the short ones to type along, the longer ones to save.

<a id="by-21"></a>
## `BY-21` Loop in Three Steps
<!-- Build Your Own | From a queue to a server | Queue, timers and sockets, about 110 lines with their demos -->
**Step 1: a queue and a round.** The most important line is `for _ in range(len(self.ready))`. It fixes how many are served in this round, before the first one can say "one more!".

```python
# Step 1: a queue and a round.
# Run: python3 step1.py
from collections import deque


class Entry:                                  # one callback that stands in the queue
    def __init__(self, job, args):
        self.job, self.args, self.canceled = job, args, False

    def cancel(self):
        self.canceled = True


class Loop:
    def __init__(self):
        self.ready = deque()

    def soon(self, job, *args):
        self.ready.append(Entry(job, args))
        return self.ready[-1]

    def alive(self):
        return bool(self.ready)

    def collect(self):
        pass                                  # steps 2 and 3 fill the queue here

    def run_round(self):
        for _ in range(len(self.ready)):      # only those who stand in the queue now
            entry = self.ready.popleft()
            if not entry.canceled:
                try:
                    entry.job(*entry.args)
                except Exception as error:
                    print("a callback failed:", repr(error))

    def run(self):
        while self.alive():
            self.collect()
            self.run_round()


if __name__ == "__main__":
    loop = Loop()

    def visit(board, more=0):
        print("board", board)
        if more:
            loop.soon(visit, board, more - 1)

    loop.soon(visit, 3)
    loop.soon(visit, 9, 2)                    # Basti wants two more moves
    loop.soon(visit, 23)
    loop.run()
```

```text
$ python3 step1.py
board 3
board 9
board 23
board 9
board 9
```

Basti gets his two extra moves, but only after board 23.

**Step 2: timers.** A heap holds the times. The number in the middle of each entry keeps two timers with the same time in their order. The loop sleeps until the first one is due.

```python
# Step 2: "look in on board 31 in ten minutes". Timers in a heap, and a loop that sleeps until the next one.
# Run: python3 step2.py
import heapq
import itertools
import time
from step1 import Entry, Loop


class TimerLoop(Loop):
    def __init__(self):
        super().__init__()
        self.timers = []                      # a heap of (when, number, entry)
        self.numbers = itertools.count()

    def now(self):
        return time.monotonic()

    def sleep(self, pause):
        if pause:
            time.sleep(pause)

    def later(self, delay, job, *args):
        if not 0 <= delay < float("inf"):
            raise ValueError("a delay is a number of seconds from 0 up")
        entry = Entry(job, args)
        heapq.heappush(self.timers, (self.now() + delay, next(self.numbers), entry))
        return entry

    def alive(self):
        return bool(self.ready or self.timers)

    def collect(self):
        while self.timers and self.timers[0][2].canceled:
            heapq.heappop(self.timers)
        if self.ready:
            pause = 0                         # there's work, so only a quick look
        elif self.timers:
            pause = max(0, self.timers[0][0] - self.now())
        else:
            pause = None                      # no timer: sleep until somebody calls
        self.sleep(pause)
        now = self.now()
        while self.timers and self.timers[0][0] <= now:
            self.ready.append(heapq.heappop(self.timers)[2])


if __name__ == "__main__":
    loop = TimerLoop()
    loop.later(0.02, print, "20 ms: the bell for the break")
    loop.later(0.01, print, "10 ms: look in on board 31")
    loop.later(0.015, print, "15 ms: never seen").cancel()
    loop.soon(print, "now: board 3")
    loop.run()
```

```text
$ python3 step2.py
now: board 3
10 ms: look in on board 31
20 ms: the bell for the break
```

**Step 3: sockets.** Only the sleeping changes. The loop now sleeps in the kernel, which wakes it for a connection or when the time is up.

```python
# Step 3: sockets. The loop sleeps in the kernel, and wakes up for a hand or for the time.
# Run: python3 step3.py
import selectors
import socket
from step2 import TimerLoop
from step1 import Entry

READ, WRITE = selectors.EVENT_READ, selectors.EVENT_WRITE


class SocketLoop(TimerLoop):
    def __init__(self):
        super().__init__()
        self.selector = selectors.DefaultSelector()      # kqueue on a Mac, epoll on Linux

    def watch(self, sock, events, job):
        self.unwatch(sock)
        self.selector.register(sock, events, Entry(job, (sock,)))

    def unwatch(self, sock):
        if sock in self.selector.get_map():
            self.selector.unregister(sock).data.cancel()  # also if it already stands in the queue

    def alive(self):
        return super().alive() or bool(self.selector.get_map())

    def sleep(self, pause):
        if pause is None and not self.selector.get_map():
            return                                        # nobody is left who could call
        for key, _ in self.selector.select(pause):
            self.ready.append(key.data)


if __name__ == "__main__":
    loop = SocketLoop()
    door = socket.create_server(("127.0.0.1", 0))         # port 0: the system picks a free one
    player = socket.create_connection(door.getsockname())
    master, _ = door.accept()

    def move(sock):
        print("master hears", sock.recv(100))
        sock.sendall(b"e7e5\n")
        loop.unwatch(sock)

    def answer(sock):
        print("player hears", sock.recv(100))
        loop.unwatch(sock)

    loop.watch(master, READ, move)
    loop.watch(player, READ, answer)
    loop.later(0.02, player.sendall, b"e2e4\n")           # the player thinks for 20 ms
    loop.run()
    print("nothing left to wait for, so the loop ends")
```

```text
$ python3 step3.py
master hears b'e2e4\n'
player hears b'e7e5\n'
nothing left to wait for, so the loop ends
```

That's a whole event loop. Without comments, demos and empty lines it has 85 lines.

<a id="by-22"></a>
## `BY-22` Five Rules & 2,000 Connections
<!-- Build Your Own |  | Does it do what Level 3 says, also with a crowd? -->
**The rules.** [rules.py](./build/rules.py) tests the loop, and then five loops that each break one rule on purpose. A test that a broken loop passes would prove nothing.

```text
$ python3 rules.py
a new callback runs in the next round      holds. Broken on purpose, Endless gives ['again', 'again', 'again', 'again', 'timer']
same time, same order                      holds. Broken on purpose, Backwards gives ['c', 'b', 'a']
a canceled timer stays silent              holds. Broken on purpose, Deaf gives ['kept', 'canceled']
a socket closed in the round stays silent  holds. Broken on purpose, Forgetful gives [b'move', 'read from a closed socket']
an error doesn't end the loop              holds. Broken on purpose, Fragile gives ['the loop is dead']
```

The fourth rule is the one that people forget. The kernel has reported two boards at once. The callback of the first closes both. The second one is still in the queue, and its callback would read from a closed socket, or from a new connection that has got the same number meanwhile. In the loop above, `unwatch` cancels the entry, also when it already stands in the queue:

```python
    def unwatch(self, sock):
        if sock in self.selector.get_map():
            self.selector.unregister(sock).data.cancel()  # also if it already stands in the queue
```

**The crowd.** [step4.py](./build/step4.py) is a small chess server. It answers `ok e2e4` to a move and `what?` to anything else. Each board has a deadline of 30 seconds, and nobody may send lines without an end or refuse to read the answers. This excerpt is the callback of one board:

```python
    def turn(self, sock):
        try:
            if self.out:
                try:
                    self.out = self.out[sock.send(self.out):]
                except (BlockingIOError, InterruptedError):
                    pass                      # the player takes nothing at the moment, but may have sent something
            if len(self.out) < FULL:
                data = sock.recv(4096)
                if not data:
                    return self.close()
                self.note += data
        except (BlockingIOError, InterruptedError):
            pass                              # nothing has arrived, the turn was for sending
        except OSError:
            return self.close()               # the player has left
        *lines, self.note = self.note.split(b"\n")
        for line in lines:
            self.out += b"ok " + line + b"\n" if MOVE.fullmatch(line) else b"what?\n"
            self.hall.moves += 1
        if len(self.note) > LONGEST:
            return self.close()
        if lines:
            self.deadline.cancel()
            self.deadline = self.hall.loop.later(SILENCE, self.close)
        self.watch()
```

A second process plays 2,000 players with the same loop. They wait until all are in, then each plays three moves with pauses to think. `time` adds the last line:

```text
$ python3 step4.py 2000 time
2,000 connections open at the same time, 1 thread
6,000 moves arrived, 6,000 right answers, 0 wrong
1.03 s, of which the loop worked 0.38 s and slept 0.65 s
```

Each connection is an open file, and many shells allow a program only 256 of them. The program raises that limit for itself. If it can't, it says how many players are possible. Run one copy at a time: five at once worked here, but with six or more, players didn't get in. Which limit of macOS that is, we don't know. And even with 2,000 players the loop slept for a good part of the time.

<a id="by-23"></a>
## `BY-23` Break It: Yevgenia's Evening
<!-- Build Your Own |  | Ulises, Paek, the second master and Basti on your own loop -->
Now put a slow function in. [hall.py](./build/hall.py) plays the evening of Level 1 on the loop of step 2. It replaces the clock: `now` returns a number, and `sleep` adds to it. So two hours take a moment, and every run gives the same result.
```text
$ python3 hall.py
mean of 100 evenings, in seconds      stops  longest wait  waits over 120  hands up then  he is done after  longest of all
nothing special                         643            51               0              -                 -              95
Ulises: 4 minutes in one stop           627           245              30             22               240             292
Ulises: 24 stops of 10 s                636            70               0              4               681             110
Ulises: Paek thinks next door           641            52               0              1               263              95
Ulises: two masters, 20 boards each     649           224               8             11               240             253
Basti: 30 moves in one stop             628           248              29             22               240             292
Basti: one move per round               637            64               0              3               705              98
```

- **Ulises and Basti look alike**, 240 seconds in one stop, although one of them is a single long callback and the other thirty short ones.
- **The first numbers are means**, each of a whole evening. The last column is the worst wait in all hundred: even with a cure somebody can be unlucky.
- **`pieces` and `rounds` use the same cure**: `self.soon` puts the rest at the end of the queue.
- **`masters` has the most stops** and still a longest wait of 224 seconds. With two loops fewer people stand behind the blocked one, but the unluckiest of them waits nearly as long.
- **Ulises waits a little longer than Paek thinks**: 263 seconds for Paek are 8 for the photo, 240 for his thinking and 8 for the answer. In what's left, his raised hand had to wait like any other.

For a single evening of your choice, name it: `python3 hall.py calm paek`.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | A bell without drift, a real Paek, and one calculation -->
**1. A repeating bell** (easy). Build `every(period, job)` on step 2. It shouldn't drift, although each job takes time. And if a callback blocks for longer than a period, it leaves out the bells that it has missed, instead of ringing them one after the other.

<details>
<summary>Answer</summary>

Compute each time from the first start, never from the end of the last job. This is the core of [ex1.py](./build/ex1.py). The rest is a test with a clock that's turned by hand:

```python
class Bells(TimerLoop):
    def every(self, period, job):
        if not period > 0:
            raise ValueError("a period is longer than 0 seconds")
        first = self.now()

        def ring(number):
            try:
                job()
            finally:                                           # also after a job that has failed
                passed = int((self.now() - first) / period)   # bells that were due while a callback blocked
                number = max(number, passed) + 1               # are left out, not rung one after the other
                if not entry.stopped:
                    entry.next = self.later(max(0, first + number * period - self.now()), ring, number)

        class Handle:
            stopped = False

            def cancel(self):                                  # also from inside the job
                self.stopped = True
                self.next.cancel()

        entry = Handle()
        entry.next = self.later(period, ring, 1)
        return entry
```

```text
$ python3 ex1.py
rang at [20, 40, 60, 120, 140, 160]
```

The third job blocked from 60 to 110 ms. The bells for 80 and 100 are left out, and 120 is on time. The sixth one cancels the bell from inside, which is how most of them are stopped.
</details>

**2. Paek** (hard). Let a thread do long work, and get its result back into the loop. The difficulty: the loop is asleep in the kernel when the thread is done, and the queue belongs to the loop's thread. Think of the failing task, too.

<details>
<summary>Answer</summary>

The thread rings a bell that the kernel knows: it writes one byte into a socket that the loop is watching. Libuv and asyncio wake their loops in the same way. This is the core of [ex2.py](./build/ex2.py). The rest hashes a password a million times, once in the loop and once in a thread, beside a tick every 5 ms:

```python
class WorkLoop(SocketLoop):
    def __init__(self):
        super().__init__()
        self.results, self.running = queue.SimpleQueue(), 0
        self.ear, self.bell = socket.socketpair()              # a thread can't touch the queue, but it can ring
        self.ear.setblocking(False)
        self.bell.setblocking(False)

    def work(self, task, then):
        """Runs task() in a thread, and then(result, error) in the loop."""
        if not self.running:
            self.watch(self.ear, READ, self.collect_results)
        self.running += 1

        def paek():
            try:
                result = task(), None
            except Exception as error:
                result = None, error
            self.results.put((then, result))
            try:
                self.bell.send(b"!")
            except BlockingIOError:
                pass                                           # it has been ringing for long, that's enough
        threading.Thread(target=paek, daemon=True).start()

    def collect_results(self, ear):
        ear.recv(4096)
        while not self.results.empty():
            then, result = self.results.get()
            self.running -= 1
            self.soon(then, *result)
        if not self.running:
            self.unwatch(ear)                                  # or the loop would never end
```

```text
$ python3 ex2.py
the second task failed: ZeroDivisionError('division by zero')
in the loop:    more than 5 ticks during the work? False
in the thread:  more than 5 ticks during the work? True
```

`pbkdf2_hmac` computes in C and lets other threads run meanwhile. With a long loop in plain Python the thread would take turns with the event loop, and the ticks would be slower.
</details>

**3. By hand** (medium). The chess server grows to 800 moves a second. Somebody uploads 10 MB, and parsing takes 53 ms. How long does it take until everything is normal again, and how many moves had to wait?

<details>
<summary>Answer</summary>

The loop is 80 % busy, so 20 % of its time is left for clearing the pile. The pile holds 800 × 0.053 = 42.4 moves, 42.4 ms of work, and clearing it takes 42.4 / 0.2 = 212 ms. Together 53 + 212 = 265 ms, and 800 × 0.265 = 212 moves had to wait. Shorter: 53 / (1 − 0.8) = 265 ms. At 50 % load the same upload costs 106 ms and 53 moves.
</details>

The page's other programs are `order.py`, `order2.py`, `turn.py`, `lag.py`, `basti.py` and `pool.py`, which need Node.js, and `race.py`, `slow.py` and `sums.py`, which don't.

# Reference
The errors, the sums and the words of this page, and where its numbers come from.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that are heard often -->
| You hear | In truth |
|---|---|
| "Asynchronous means at the same time." | In the loop's thread one callback runs at a time. What happens meanwhile is waiting, or work in other threads |
| "The function is `async`, so it doesn't block." | Up to its first `await` it runs like any other, and after it again. `async` around `JSON.parse` changes nothing |
| "`setTimeout(f, 0)` runs at once." | It runs after the current callback and after all microtasks, when the loop next looks at its timers. Node makes 1 ms of the 0, and counts so coarsely that you can't rely on it |
| "There's one thread, so there are no races." | None between two lines. Every `await` that has to wait lets others in, [BL-10](#bl-10) |
| "Put it in a worker, and the loop is free." | Only if the result is small. A large one is rebuilt in the loop, [LD-14](#ld-14) |
| "The processor is at 50 %, so the loop is fine." | One stop of 240 ms per minute adds 0.4 % and makes 0.8 % of the players wait |
| "The p99 of the loop delay is fine." | A long stop gives a handful of samples among thousands. Look at the maximum, [LD-16](#ld-16) |
| "Node is single-threaded." | Your JavaScript is, as long as you start no workers. Files, names and hashes use four more threads, [HI-17](#hi-17) |
| "Timers run first in every turn." | Until Node 18. Since libuv 1.45 in Node 20 they run at the end, [OT-12](#ot-12) |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | The sums of the page, and its words -->
| Question | Formula | Reference server |
|---|---|---|
| How busy is the loop? | requests per second × time per request | 500 × 1 ms = 50 % |
| How many pile up in a stop? | requests per second × stop | 500 × 0.24 = 120 |
| Until when is it felt? | stop / (1 − load) | 240 / 0.5 = 480 ms |
| How many have to wait? | requests per second × stop / (1 − load) | 240 |
| What share per minute? | that, divided by the requests in a minute | 240 / 30,000 = 0.8 % |

All sums of the page are in `sums.py`. The formulas take requests that arrive evenly. If they come in bursts, more of them wait.

The words of Level 1 are in [ID-04](#id-04). These came later:

| Term | Everyday image |
|---|---|
| Turn, round, tick | once through all hands that are up now |
| Run-to-completion | she never leaves in the middle of a move |
| Poll | "Is a hand up?", and if not, she dozes until one is |
| `setImmediate` | "when I'm through with these" |
| Starvation | Basti for the whole evening |
| Loop lag | how long a hand is in the air before she comes |
| Thread pool | four Paeks for the whole club |
| Structured clone | dictating the whole analysis instead of saying the move |
| Long task | in a browser, a stop of more than 50 ms |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Node.js 26.14.0, Timers [link](https://raw.githubusercontent.com/nodejs/node/v26.14.0/doc/api/timers.md) | `read` |
| <a id="r2"></a>2 | HTML Standard, Timers, read December 2026 [link](https://html.spec.whatwg.org/multipage/timers-and-user-prompts.html) | `read` |
| <a id="r3"></a>3 | Python 3.14, asyncio, Event Loop [link](https://docs.python.org/3.14/library/asyncio-eventloop.html) | `read` |
| <a id="r4"></a>4 | Node.js 26.14.0, Process, `nextTick` and `queueMicrotask` [link](https://raw.githubusercontent.com/nodejs/node/v26.14.0/doc/api/process.md) | `read` |
| <a id="r5"></a>5 | Node.js, "The Node.js Event Loop", read December 2026 [link](https://nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick) | `read` |
| <a id="r6"></a>6 | Node.js 26.14.0, Worker threads [link](https://raw.githubusercontent.com/nodejs/node/v26.14.0/doc/api/worker_threads.md) | `read` |
| <a id="r7"></a>7 | libuv 1.53.0, `src/unix/core.c`, `uv_run` [link](https://raw.githubusercontent.com/libuv/libuv/v1.53.0/src/unix/core.c) | `read` |
| <a id="r8"></a>8 | Node.js 26.14.0, `lib/internal/process/task_queues.js` [link](https://raw.githubusercontent.com/nodejs/node/v26.14.0/lib/internal/process/task_queues.js) | `read` |
| <a id="r9"></a>9 | HTML Standard, Event loops, microtask checkpoint, read December 2026 [link](https://html.spec.whatwg.org/multipage/webappapis.html) | `read` |
| <a id="r10"></a>10 | CPython 3.14.7, `Lib/asyncio/base_events.py`, `_run_once` [link](https://raw.githubusercontent.com/python/cpython/v3.14.7/Lib/asyncio/base_events.py) | `read` |
| <a id="r11"></a>11 | Node.js, "Don't Block the Event Loop (or the Worker Pool)", read December 2026 [link](https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop) | `read` |
| <a id="r12"></a>12 | Node.js 26.14.0, Performance measurement, `monitorEventLoopDelay` [link](https://raw.githubusercontent.com/nodejs/node/v26.14.0/doc/api/perf_hooks.md) | `read` |
| <a id="r13"></a>13 | CPython 3.14.7, "Developing with asyncio", debug mode [link](https://raw.githubusercontent.com/python/cpython/v3.14.7/Doc/library/asyncio-dev.rst) | `read` |
| <a id="r14"></a>14 | nginx, Core functionality, `thread_pool` and `stall_threshold`, read December 2026 [link](https://nginx.org/en/docs/ngx_core_module.html) | `read` |
| <a id="r15"></a>15 | Node.js 26.14.0, Command-line options, `UV_THREADPOOL_SIZE` [link](https://raw.githubusercontent.com/nodejs/node/v26.14.0/doc/api/cli.md) | `read` |
| <a id="r16"></a>16 | libuv 1.53.0, Thread pool work scheduling [link](https://raw.githubusercontent.com/libuv/libuv/v1.53.0/docs/src/threadpool.rst) | `read` |
| <a id="r17"></a>17 | Node.js 26.14.0, DNS, implementation considerations [link](https://raw.githubusercontent.com/nodejs/node/v26.14.0/doc/api/dns.md) | `read` |
| <a id="r18"></a>18 | Apple, "Inside Macintosh: Macintosh Toolbox Essentials", 1992, chapter 2, Event Manager [link](https://developer.apple.com/library/archive/documentation/mac/pdf/MacintoshToolboxEssentials.pdf) | `read` |
| <a id="r19"></a>19 | W3C, Long Tasks API [link](https://www.w3.org/TR/longtasks-1/) | `read` |
| <a id="r20"></a>20 | web.dev, "Interaction to Next Paint (INP)" [link](https://web.dev/articles/inp) | `read` |
| <a id="r21"></a>21 | Yunong Xiao, "Node.js in Flames", The Netflix Tech Blog, November 19, 2014, in the Internet Archive [link](http://techblog.netflix.com/2014/11/nodejs-in-flames.html) | `read` |
| <a id="r22"></a>22 | "Thread Pools in NGINX Boost Performance 9x!", June 19, 2015 [link](https://www.f5.com/company/blog/nginx/thread-pools-boost-performance-9x) | `read` |
| <a id="r23"></a>23 | libuv 1.53.0, `src/timer.c`, `uv_timer_stop` [link](https://raw.githubusercontent.com/libuv/libuv/v1.53.0/src/timer.c) | `read` |
| <a id="r24"></a>24 | Node.js 26.14.0, Stream, `writable.write` and `drain` [link](https://raw.githubusercontent.com/nodejs/node/v26.14.0/doc/api/stream.md) | `read` |
| <a id="r25"></a>25 | V8, "Trash talk: the Orinoco garbage collector" [link](https://v8.dev/blog/trash-talk) | `read` |
| <a id="r26"></a>26 | Node.js, "Tracing garbage collection", read December 2026 [link](https://nodejs.org/en/learn/diagnostics/memory/using-gc-traces) | `read` |
