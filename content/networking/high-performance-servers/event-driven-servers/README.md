<!-- NW-11.69 | deep | M -->
# Event-Driven Servers (the C10k Problem)
`NW-11.69` [Networking](../../README.md) › Traffic Delivery › High-Performance Servers · about 64 minutes

A chat server holds the lines of many thousand people, and at any moment nearly all of them are silent. In 1999 ten thousand such clients were too many for most servers, although the machines were strong enough. That was called the C10k problem: C for clients, 10k for ten thousand. The answer was to stop giving each client a helper of its own, and to let one worker ask "who needs me?" for all of them at once. After this page you can say what a silent connection costs in both designs, build such a server, find out what stops it, and explain why a machine can be slow at 12 % load.

**Needs**: [Sockets & Ports](../../tcp/sockets-ports/README.md), [Processes vs Threads](../../../low-level-design/concurrency-basics/processes-vs-threads/README.md). **Leads to**: [Worker Processes & Accept Queues](../worker-processes-accept-queues/README.md), [Proxy Servers (NGINX, Envoy, HAProxy)](../../proxies-cdns/proxy-servers/README.md), [Event Loop](../../../low-level-design/execution-models/event-loop/README.md), [WebSockets](../../../apis-backend/push-streaming-styles/websockets/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Night Ward</a></td><td>How one nurse looks after forty rooms, and what she must never do</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Event Loop</a></td><td>The same ward inside a computer that serves websites and chats</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Models -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Models</h3>
    <h8>One nurse per room, one for all, and what lies between</h8></td>
    <td nowrap><code>MO-03</code></td><td><a href="#mo-03">Thread per Connection</a></td><td>What 10,000 waiting threads cost</td></tr>
    <tr><td nowrap><code>MO-04</code></td><td><a href="#mo-04">select & poll</a></td><td>Why asking for all doors at once can still be a walk past all doors</td></tr>
    <tr><td nowrap><code>MO-05</code></td><td><a href="#mo-05">epoll & kqueue</a></td><td>How the kernel keeps the list, so that silence costs nothing</td></tr>
    <tr><td nowrap><code>MO-06</code></td><td><a href="#mo-06">Connection State</a></td><td>The note on the door, as a record in the program</td></tr>
    <tr><td nowrap><code>MO-07</code></td><td><a href="#mo-07">Worker Thread Pools</a></td><td>How work that takes long leaves the loop and comes back</td></tr>
    <tr><td nowrap><code>MO-08</code></td><td><a href="#mo-08">Server Design Comparison</a></td><td>Five designs for the same 10,000 clients, and when each one is right</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 29 minutes</td></tr>
    <!-- One Turn -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>One Turn</h3>
    <h8>From the lamp to the answer</h8></td>
    <td nowrap><code>OT-09</code></td><td><a href="#ot-09">Loop Turns in Slow Motion</a></td><td>Three questions to the panel, two requests, one of them in two pieces</td></tr>
    <tr><td nowrap><code>OT-10</code></td><td><a href="#ot-10">kevent & epoll_event</a></td><td>What goes into the kernel, what comes back, and which lists lie behind it</td></tr>
    <tr><td nowrap><code>OT-11</code></td><td><a href="#ot-11">Idle Connection Cost</a></td><td>select, poll and kqueue with 10 to 4,000 silent connections</td></tr>
    <tr><td nowrap><code>OT-12</code></td><td><a href="#ot-12">Level vs Edge Triggered</a></td><td>Lamp or bell, and the wish that nobody hears</td></tr>
    <tr><td nowrap><code>OT-13</code></td><td><a href="#ot-13">Partial Writes</a></td><td>The client that asks for much and reads slowly</td></tr>
    <tr><td nowrap><code>OT-14</code></td><td><a href="#ot-14">Timers in a Loop</a></td><td>How one sleeping thread keeps ten thousand deadlines</td></tr>
    <!-- Blocked Loops -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Blocked Loops</h3>
    <h8>One long visit, and everybody waits</h8></td>
    <td nowrap><code>BL-15</code></td><td><a href="#bl-15">Blocked Loop, Measured</a></td><td>What 100 ms of computing does to all others</td></tr>
    <tr><td nowrap><code>BL-16</code></td><td><a href="#bl-16">Hidden Blocking Calls</a></td><td>Things that stop the loop although every socket is non-blocking</td></tr>
    <tr><td nowrap><code>BL-17</code></td><td><a href="#bl-17">Finding a Blocked Loop</a></td><td>The processor at 12 %, everything slow, and how you prove the reason</td></tr>
    <!-- More Cores -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>More Cores</h3>
    <h8>One loop is one core</h8></td>
    <td nowrap><code>SC-18</code></td><td><a href="#sc-18">Workers on One Port</a></td><td>Why one of four workers gets nearly everything</td></tr>
    <tr><td nowrap><code>SC-19</code></td><td><a href="#sc-19">From C10k to C10M</a></td><td>What stopped servers at ten thousand, and what stops them at ten million</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>When it went wrong outside</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Cloudflare: One Busy Worker (2017)</a></td><td>Why the load of a web server lay on one process</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Realm: The Bell That Fell Silent (2021)</a></td><td>How apps stood still because Linux became more exact</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Canva: A Lock on the Loop (2024)</a></td><td>How a design site went down for almost an hour in a stampede</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Four steps, then break it</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Ward Server</a></td><td>From a blocking server to a loop with states and a pool</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It: One Read per Bell</a></td><td>You lose a blanket, and see why</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Four tasks, from a sum to a fair loop</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Eight beliefs about loops and threads, and what's true</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Formulas & Glossary</a></td><td>The sums of this page, and the words in one place</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A hospital ward at night, with forty rooms. No computer needed.

<a id="id-01"></a>
## `ID-01` Night Ward
<!-- The Idea | A scene | How one nurse looks after forty rooms, and what she must never do -->
In the old days of this ward a nurse sat in every room. Forty rooms, forty nurses, and most of them read a book all night. It was simple, and nobody ever waited. But it's a lot of nurses for a few glasses of water, and a hospital with ten thousand rooms could never do it.

![A long, straight, empty hospital corridor under ceiling lights, with a wide red stripe along the right wall](./figures/corridor.jpg)
*Figure 1: Behind which door does somebody need help? From here you can't tell. A corridor in the hospital of Trollhättan, Sweden. Photo: W.carter, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Corridor_on_the_second_level_-_N%C3%84L_hospital_1.jpg). Scaled down.*

Today one nurse looks after all forty rooms at night. Her name is Thandi. How does she find out who needs her? At first she walks. She opens a door, asks "Anything?", hears "No", and goes to the next one. With 15 seconds a door she's through all forty in 10 minutes, and then she starts again. Whoever needs something just after she has passed waits 10 minutes. With ten thousand rooms one round would take almost 42 hours.

Then the hospital hangs a panel in her office, with one lamp for each room. Whoever needs something presses a button by the bed. Thandi looks at the panel, sees 7 and 23, and goes to these two. The other thirty-eight cost her nothing, not even a step.

![Three ways to look after the ward: a nurse in every room, Thandi walking from door to door, and Thandi in front of a panel on which the lamps 7 and 23 are lit](./figures/three-ways.svg)
*Figure 2: The rooms are the same three times. What changes is who has to find out that somebody needs something.*

**She never stays, and she writes everything down.** At 23:00 the lamps 7 and 23 are on. In 7 the patient begins a sentence and starts to cough. If Thandi waits beside the bed, 23 waits too. So she writes on the note at the door what she has heard so far, and goes on:

![Three pictures. At 23:00 the patient in 7 says could you bring me a, and coughs. At 23:01 Thandi brings water to room 23. At 23:06 the lamp of 7 is on again, the patient says blanket, and Thandi reads the first half on the note at the door](./figures/note.svg)
*Figure 3: Half a sentence isn't lost, because it hangs on the door. A nurse who sat in the room would simply have remembered it.*

**Then comes the night on which it goes wrong.** In room 12 a machine has recorded a heart on a long strip of paper, and somebody has to read through it. That takes half an hour. At 2:00 Thandi sits down with the strip herself.

![Three pictures. At 2:00 Thandi sits down with the strip in room 12. At 2:15 five lamps are on and the patient in 23 asks whether anybody is there. At 2:30 she comes out, and ten lamps are on](./figures/strip.svg)
*Figure 4: She works the whole time, and does nothing wrong in room 12. But for half an hour nobody looks at the panel.*

On this ward a lamp goes on every 3 minutes, and a visit takes 1 minute. So after half an hour ten lamps are on. While she works through them new ones light up, and it takes another 15 minutes until the panel is dark. One long task has spoiled three quarters of an hour for people who only wanted a glass of water.

**The cure**: whatever takes long goes to Dr. Leopold and his two assistants. They have a table of their own, and a lamp on Thandi's panel.

![Three pictures. At 2:00 Thandi lays the strip on the doctors' table. At 2:03 she brings water to room 23 while Dr. Leopold reads. At 2:30 the doctors' lamp is on, and she takes the result to room 12](./figures/doctors.svg)
*Figure 5: The strip still takes half an hour. The patient in 12 waits as long as before, and nobody else does.*

**Lamp or bell?** A lamp stays on as long as somebody in the room still needs something. The hospital could also buy a bell that strikes once, when a new wish comes. That's quieter. But with a bell Thandi has to ask in the room, "Is there anything else?", until the answer is no. If she takes one wish and leaves, the second one is forgotten, because the bell won't strike for it again.

<a id="id-02"></a>
## `ID-02` Event Loop
<!-- The Idea |  | The same ward inside a computer that serves websites and chats -->
Now give every bed a tablet with a button for water, for light, for a blanket. All tablets are connected to one computer, and each keeps its line open all night, so that a wish arrives at once. For the computer a line is a room. Most of the time, nothing comes over it.

A program on this computer can do what the hospital did: hire a helper for each line, ask one line after the other, or have a panel. The panel is built into the operating system, the program that runs the machine for all others. It knows on which line something has arrived, because it's the one that takes it from the network.

![Tablets of rooms 7, 12 and 23 are connected to the operating system, which has a panel with a lamp for each line. Above it one worker takes the lit ones, and hands long work to three others](./figures/computer.svg)
*Figure 6: Thandi's round as a computer does it. Asking, serving and asking again is a circle, and that's why it's called a loop.*

| Word | On the ward | What it means |
|---|---|---|
| Server | the ward with its staff | a computer, or a program on it, that waits for others and answers them |
| Connection | a room | an open line between a tablet and the server |
| Thread | a nurse | a worker inside a program. It does one thing after the other |
| Event | a lamp that goes on | the news that something has arrived on a line |
| Event loop | Thandi's round: look, serve, look again | one thread that serves all lines, one short visit at a time |
| State | the note on the door | what the program writes down about an unfinished conversation |
| Blocking | reading the strip in room 12 | staying with one task while everybody else waits |
| Thread pool | Dr. Leopold and his two assistants | a few extra threads for work that takes long |

**Where the picture stops being true.** Ten thousand rooms that call as often as these forty would need 84 nurses, panel or not: what the panel saves is the walking, not the visits. One loop can serve ten thousand lines because a visit of the computer takes some millionths of a second. Thandi would also hear a scream while she reads the strip, and run. A loop hears nothing until it comes back to the panel by itself. And she might remember the half sentence even without a note. A loop that has left a line knows nothing about it except what's written down.

**Where you've met it.** Websites that show new messages without being reloaded usually keep a line open for you, and you're one of thousands of silent rooms. The apps on your phone work in the same way: one thread looks after the screen, and if it reads a long strip, the app freezes and your taps are answered later, all at once.

**In one breath.** A server with a worker for each client is simple, but most of the workers only wait. An event-driven server has one worker who asks the operating system which clients need something, serves those briefly, and writes down where each conversation stands. It can hold ten thousand quiet clients, as long as it never stays with one of them.

What does a waiting line really cost, and how does a program ask for ten thousand at once?

# Level 2: How it works
The ward becomes a chain of hospitals: 10,000 beds with a tablet each, all connected to one server. The words for this level:

- **Process**: a running program with its own memory. A **thread** is a worker inside it, and each one needs a **stack**, a piece of memory for what it's doing at the moment. A **core** is the part of a processor that runs one thread at a time.
- **Kernel**: the inner part of the operating system. A program asks it for something with a **system call**, such as `read` or `write`.
- **Socket**: the end of a connection inside a computer. The program knows it by a small number, its **file descriptor**. How that works is in [Sockets & Ports](../../tcp/sockets-ports/README.md).
- **Buffer**: memory in which bytes wait. Each socket has one for what has arrived and one for what has yet to leave.
- **Ready**: a socket is ready to read if `read` would return at once, because bytes are there or because the other side has hung up.
- **Blocking and non-blocking**: on a blocking socket `read` sleeps until something arrives. On a non-blocking one it comes back at once and says "nothing there" (the error `EAGAIN`).
- **TCP**: what makes a connection. It delivers the bytes of each side completely and in order, but it knows nothing of messages: it's one long row of bytes.
- **Handler**: the piece of the program that serves one event.
- **Idle**: a connection over which nothing runs.
- **p99**: the time that 99 of 100 requests stay below.
- **ms and µs**: a thousandth and a millionth of a second.

![Three tablets connected to a server. In the kernel each connection has a socket, and a panel, the epoll or kqueue object, watches all of them. In the program are one loop, its notes, and a pool of three threads](./figures/parts.svg)
*Figure 7: The parts. The panel belongs to the kernel, the notes belong to the program.*

This is the way of one request, `water` from room 23:

1. At the start the loop has told the kernel once which sockets it's interested in.
2. It asks "which are ready?" and falls asleep, because none is.
3. The bytes `water` arrive. The kernel puts them into the buffer of socket 23, puts the socket on its list of ready ones, and wakes the loop.
4. The call returns with a list that has one entry: 23.
5. The loop reads the bytes and adds them to its note for 23. The line is complete, so it works out the answer.
6. It writes the answer and asks again. If ten others have become ready meanwhile, the list has ten entries.

## Reference server
| Parameter | Value | Origin |
|---|---|---|
| Connections | 10,000 tablets, open all night | set |
| Load | 4,000 requests a second over all of them | set |
| Work per request | 50 µs on one core, its system calls included | set |
| So the loop is busy | 4,000 × 50 µs = 0.2 s in every second, 20 % | calc |
| Slow request | `heart`, the strip of room 12: 100 ms of computing | set |
| Doctors | a pool of 3 threads | set |
| Machine | Linux 6.18, 8 cores | set |
| Measurements | Apple M1 Max with macOS 27.3, at most 4,000 connections at a time | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Half an hour on the ward becomes 100 ms here, so the 6 minutes until the lamp of 7 is on again become 20 ms.

<a id="mo-03"></a>
## `MO-03` Thread per Connection
<!-- Models | One nurse per room, one for all, and what lies between | What 10,000 waiting threads cost -->
A nurse in every room is the simplest server that can be written. Each connection gets its own thread, and the thread reads like a story: read a line, answer, read the next line. While it waits, it sleeps in `read` and uses no processor time. What it does use is memory.

This is the memory of the same small server in both designs, after each connection has sent one byte and got it back:

```text
$ python3 measure.py memory
middle of 5 runs (lowest to highest)
design    open  KiB in all        bytes per connection         one echo, us
threads    500       8,144    16,679 (16,647 to 16,679)       6.2 (4.2 to 6.4)
threads   1000      16,272    16,663 (16,663 to 16,663)       8.6 (6.5 to 10.3)
threads   2000      32,545    16,663 (16,663 to 16,663)       9.3 (6.2 to 11.6)
threads   4000      65,106    16,667 (16,663 to 16,667)      10.1 (7.5 to 12.1)
loop       500         160       328 (328 to 328)      11.5 (9.0 to 13.3)
loop      1000         288       295 (295 to 295)      11.6 (9.8 to 15.4)
loop      2000         528       270 (270 to 270)      11.1 (10.6 to 12.0)
loop      4000       1,008       258 (258 to 258)      11.1 (10.2 to 12.6)
```

![Memory of the process against the number of connections. The line for threads climbs to about 64 MiB at 4,000, the line for the loop stays at the bottom at about 1 MiB](./figures/memory.svg)
*Figure 8: A sleeping thread costs 16,667 bytes here, a note on the door of 248 bytes 258. Measured by measure.py on an Apple M1 Max, middle of 5 runs: the memory that macOS counts for the process. What the kernel keeps for sockets and threads comes on top. In every repetition the memory was the same to within 0.2 %. The echo was not, because other programs were running.*

- **16,384 bytes are one page** on this Mac. The kernel hands out memory only in whole pages, like sheets of paper. That's nearly all of what a thread costs here: these threads do so little that one page of stack is enough. A real handler that goes deeper into its stack touches more pages, and keeps them.
- **The note is our choice**: a record of 248 bytes, two numbers and 240 bytes for text. The notes of a real server, with buffers and the state of its encryption, often take several kilobytes (typ).
- **For 10,000 connections** that's 10,000 × 16,667 = 167 MB against 2.6 MB. On Linux the kernel adds a second stack per thread for its own work, 16 KiB on x86-64, the processors of most servers [[1]](#r1): another 164 MB.
- **The stack that's reserved is much larger**: 512 KiB per thread on this Mac, of which one page is used here. On Linux the size follows a limit of the shell [[2]](#r2), usually 8 MiB (typ). For 10,000 threads that makes 78 GiB of addresses. They cost nothing as long as nobody touches them, and a 64-bit machine has plenty. On the 32-bit machines of 1999 it was the end: with 2 MB per stack and 1 GB of addresses, 512 threads were the limit [[3]](#r3).
- **The echo is no argument.** With one request at a time, neither design is clearly faster: which one came out ahead changed from one repetition of this program to the next. Waking a thread and waking the loop are the same kind of work.

So 10,000 threads aren't impossible today. They need some hundred megabytes where a loop needs a few. **What really hurts is the limit that people set because of it.** Many servers have a pool of threads, for example 200. If 200 clients open a connection and say nothing, and each holds a thread, then everybody else waits, on a machine that does nothing. Tomcat, a widely used server for Java, therefore mixes the two: a thread is only needed for the time of a request, at most 200 by default, while up to 8,192 connections may stay open [[4]](#r4).

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)

**The first limit that stops you is another one.** Each connection is a descriptor, and on Linux a process may have 1,024 of them unless somebody raises the limit. After that `accept` fails with `EMFILE`. Both designs need `LimitNOFILE=` in the service file or `ulimit -n` in the shell. All limits stand in [Sockets & Ports](../../tcp/sockets-ports/README.md#ca-18). `memory.c` raises its own to 10,240.

<a id="mo-04"></a>
## `MO-04` select & poll
<!-- Models |  | Why asking for all doors at once can still be a walk past all doors -->
The first panel that operating systems offered was only half a panel. One thread could ask for many sockets in a single call, and sleep until one was ready. But with each call the program hands over the whole list of rooms again, and the kernel goes past every door to look.

```c
struct pollfd rooms[10000];               /* 8 bytes each: number, interest, answer */
int n = poll(rooms, 10000, timeout);      /* 80,000 bytes to read in every call */
for (int i = 0; i < 10000; i++)           /* the answer says how many, not which */
    if (rooms[i].revents & POLLIN) serve(rooms[i].fd);
```

- **`select`** is the older one. Its list is a row of bits, one per descriptor. On Linux the row ends at 1,024: a descriptor with the number 1,024 or higher can't be watched at all, and the manual says that this will not change [[5]](#r5).
- **`poll`** takes a list of any length. The work is the same: the kernel looks at each socket, and the program looks at each answer.

**The price is per silent room.** On this Mac one `poll` over 4,000 sockets of which one is ready takes 1334.22 µs, so about 0.3 µs for each. At 10,000 that would be 3 ms for a single glass of water of 50 µs.

What would that do to our server? Let's take the Mac's price, because on Linux it's another one that wasn't measured here. The server doesn't break. While the kernel looks for 3 ms, further requests arrive, and the next answer contains all of them. A turn takes as long as the looking plus the work that came in during the turn: T = 3 ms + 4,000 × T × 50 µs, so T = 3 / (1 - 0.2) = 3.75 ms, with 15 requests in each. The core is 100 % busy, although only 20 % of it is useful, and every request waits some milliseconds. **`poll` is worst when most connections are silent.** The more of them are busy, the more its fixed price is shared. A study of 2004 found the same on Linux: without idle connections `select` and `poll` did about as well as `epoll` [[6]](#r6).

<a id="mo-05"></a>
## `MO-05` epoll & kqueue
<!-- Models |  | How the kernel keeps the list, so that silence costs nothing -->
The real panel is an object that lives in the kernel: `epoll` on Linux, `kqueue` on a Mac. A program creates it once and then talks to it through system calls. It turns the job around. The program tells the kernel once which rooms it has. The kernel keeps that list, and each time bytes arrive, it puts the socket on a second, short list: ready. Asking means reading the short list.

| Step | Linux: `epoll` | macOS and BSD: `kqueue` |
|---|---|---|
| Hang up a panel | `epoll_create1()` | `kqueue()` |
| Add a room | `epoll_ctl(ep, EPOLL_CTL_ADD, 23, …)` | `kevent()` with `EV_ADD` |
| Ask and sleep | `epoll_wait(ep, list, 256, timeout)` | `kevent(kq, …, list, 256, timeout)` |
| The answer | only the ready ones | only the ready ones, with the number of bytes that wait |

![Two flows side by side. With poll all 10,000 entries go into the kernel and come back in each call. With epoll 10,000 entries lie in the kernel, and only one comes back](./figures/poll-epoll.svg)
*Figure 9: With `poll` the list travels, with `epoll` it stays. What comes back is the work that there is.*

Measured on the same Mac, one `kqueue` call with one ready socket takes about a third of a microsecond, whether 10 or 4,000 are connected. So for 10,000 connections the core is about as busy as its requests make it, 20 %.

**What it doesn't help against**: requests that cost much. 10,000 clients who all compute need many cores in every design. And few connections with a lot of traffic on each gain little, because there's hardly any silence to save.

In practice nobody writes both columns. Libraries hide them behind one set of functions: `selectors` in Python, libuv below Node.js, Netty in Java.

Sources: [[7]](#r7)

<a id="mo-06"></a>
## `MO-06` Connection State
<!-- Models |  | The note on the door, as a record in the program -->
A thread knows where it is in the conversation, because it stands there. A loop comes back to a room after a hundred others, so everything that it needs has to be in a record. This is the smallest useful one:

| Field | On the door | Why |
|---|---|---|
| `inbox` | "Could you bring me a …" | the bytes of a line that isn't complete yet |
| `outbox` | "still owes: half of the log" | the part of an answer that didn't fit into the send buffer |
| `busy` | "strip is with the doctors" | a job runs elsewhere, so the next line has to wait |
| deadline | "look in by 23:40" | when to give up on a client that says nothing |

```mermaid
stateDiagram-v2
    [*] --> Listening: accept
    Listening --> Listening: half a line,<br/>keep it
    Listening --> Speaking: whole line
    Speaking --> Listening: answer is out
    Speaking --> Speaking: send buffer full,<br/>keep the rest
    Listening --> WithDoctors: heart
    WithDoctors --> Speaking: result is there
    Listening --> [*]: hung up, or<br/>silent for too long
```

*Figure 10: One room as a chain of short visits. Between two arrows no thread is busy with this room, only its record exists.*

**`read` returns what is there, and never "a message".** TCP is a stream of bytes. One `read` can bring half a line, or three lines and a bit. Forgetting this is a classic mistake in a first event-driven server, and it hides well: on your own machine short lines nearly always arrive in one piece.

<a id="mo-07"></a>
## `MO-07` Worker Thread Pools
<!-- Models |  | How work that takes long leaves the loop and comes back -->
Dr. Leopold is a pool of threads with a queue in front of it. The loop hands over a job and goes on at once. The way back needs more care, because the notes on the doors belong to the loop alone:

| Step | On the ward | In the program | Who |
|---:|---|---|---|
| 1 | the strip goes to the doctors' table | room off the panel, `busy` set, job in the queue | loop |
| 2 | Dr. Leopold reads | 100 ms of computing | a thread of the pool |
| 3 | the doctors' lamp goes on | the result on a list, and one byte into a second socket, whose other end is on the panel like any room | the same thread |
| 4 | Thandi takes the result to room 12 | takes the results, writes the answers, puts the rooms back on the panel | loop |

Step 3 is needed because the loop sleeps in the kernel. A result on a list wouldn't wake it.

**How many threads?** Rate times duration. With 10 strips a second of 100 ms each, 10 × 0.1 = 1 thread is busy on average ([Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md)). Three leave room for bad luck. At 30 a second all three would be busy all the time, and the queue would grow without end. So the queue needs a limit, and beyond it the honest answer is "busy, try again".

**When a pool doesn't help**: if the machine has no free core for it, if the job holds a lock that the loop needs too, or if the job is so short that handing it over costs more than doing it. Python is a special case. In its usual builds one lock guards the whole interpreter, and only the thread that holds it may run Python's steps. So a pool of threads helps only if the long work lets go of this lock while it computes. What happens otherwise is measured in [BL-15](#bl-15).

<a id="mo-08"></a>
## `MO-08` Server Design Comparison
<!-- Models |  | Five designs for the same 10,000 clients, and when each one is right -->
A small hospital with three rooms doesn't need a panel. The question is always how many wait, and how long a visit takes.

| Design | What waits | Good for | Loses when |
|---|---|---|---|
| Thread or process per connection | a whole thread | some hundred clients, simple code, calls that block | thousands are connected and silent |
| Loop for silence, threads for requests | a record, then a thread | ordinary web applications, such as on Tomcat | each request itself waits long for others |
| One loop | a record | many quiet clients, short work: chats, proxies | one request computes, or more than one core is needed |
| One loop per core | a record | the same on a large machine: NGINX | the clients land unevenly ([SC-18](#sc-18)) |
| Green threads | a small stack | many clients and straight code: Go, Java since version 21 [[8]](#r8) | a call blocks in a way that the runtime can't see |

**Green threads** are the loop in disguise. The program looks as if every room had its nurse. In truth the runtime, the part of a language that runs along inside each program, puts a waiting nurse aside with her small stack, and lets a few real threads carry on with others. Below it is the same panel: Go's runtime registers each socket with `epoll` [[9]](#r9), and a goroutine, Go's green thread, starts with a stack of 2,048 bytes [[10]](#r10), against the 16 KiB of a thread that has touched one page here. For Java, the subject [Virtual Threads](../../../low-level-design/execution-models/virtual-threads-coroutines/README.md) is its own.

If you start something new and have no special reason, take a language with green threads or a finished server, and write the loop to understand it. Its rules hold in all of them.

How long does one turn of the loop take, which bytes go back and forth, and how do you find the one request that holds up everybody else?

# Level 3: Under the hood
The same ward, one call at a time. `epoll` never ran for this page: every sentence about it comes from its manual and from the source of Linux 6.18. Everything measured here ran on macOS, which has `kqueue` instead. One more word: a **turn** is one round of the loop, from one question to the next.

| Value | Size | Origin |
|---|---|---|
| One system call in the slow motion | 1 µs | set, one `kqueue` call takes about a third of that here |
| Entry in an `epoll` panel | about 160 bytes in the kernel | [[7]](#r7) |
| Socket and file of a connection in the kernel | 4,224 bytes on Linux, without buffers | [Sockets & Ports](../../tcp/sockets-ports/README.md#ca-18) |

<a id="ot-09"></a>
## `OT-09` Loop Turns in Slow Motion
<!-- One Turn | From the lamp to the answer | Three questions to the panel, two requests, one of them in two pieces -->
At 23:00 the lamps 7 and 23 are on, and the patient in 7 only gets half a sentence out. The same night in the program: room 7 sends `blan`, room 23 sends `water`, and 20 ms later 7 sends the rest, `ket`. Room 12 is connected and silent.

![Three rooms with their sockets, the ready list, the loop and the notes on the doors in nine steps. The piece blan goes from socket 7 to the note of door 7 and stays there while room 23 gets its answer. After 20 ms ket arrives and the line is complete](./figures/turns.svg)
*Figure 11: Follow the piece `blan`. It lies in the note of door 7 for 20 ms, and in that time no thread is waiting for the rest.*

The calls, the bytes and the order are real, printed by a loop that serves three real sockets. The clock is set: 1 µs per call, 50 µs per request.

```text
$ python3 turns.py
     t, us  call                    returns
         0  kevent(room for 8)      nothing yet, so it sleeps
         1  ... it wakes up         [7: 4 bytes], [23: 6 bytes]
         2  read(7, 4096)            b'blan'   door 7: 'blan'
         3  read(23, 4096)           b'water\n'   door 23: 'water\n'
        52  write(23, b'noted: water\n') 13   door 23: ''
        52  kevent(room for 8)      nothing yet, so it sleeps
    20,001  ... it wakes up         [7: 4 bytes]
    20,002  read(7, 4096)            b'ket\n'   door 7: 'blanket\n'
    20,051  write(7, b'noted: blanket\n') 15   door 7: ''
    20,051  kevent(room for 8)      nothing yet, so it sleeps
worked 103 us of 20,051 = 0.5 %
```

| Time | On the ward | In the loop |
|---:|---|---|
| 0 µs | the panel is dark | the loop sleeps in `kevent` |
| 1 µs | 23:00, lamps 7 and 23 | both sockets come back in one answer |
| 2 µs | "Could you bring me a …" | reads `blan`, finds no end of a line, keeps it as the note of door 7 |
| 3 µs | she's in 23 | reads `water` and the end of the line |
| 52 µs | the water is there | the answer is written, the panel is dark again |
| 20,001 µs | 23:06, lamp 7 | one socket comes back |
| 20,002 µs | "… blanket" | `ket` is added to the note: `blanket` |
| 20,051 µs | the blanket is there | answer written, note empty |

- **Room 12 doesn't appear in any line.** That's the whole gain.
- **Two rooms in one answer**: 7 and 23 shared one call. Under load a turn collects many, and the price of asking is divided among them.
- **The half message cost one more turn**, a question and a `read`, 2 µs together. A client that sends its line byte by byte costs a turn per byte. That's why a server needs a deadline for a whole line, and not only for silence.

<a id="ot-10"></a>
## `OT-10` kevent & epoll_event
<!-- One Turn |  | What goes into the kernel, what comes back, and which lists lie behind it -->
What does the panel's answer look like in memory? These are the bytes of the first turn, eight to a group:

```text
$ python3 turns.py bytes
in:   0700000000000000 ffff010000000000 0000000000000000 07a0000000000000
out:  0700000000000000 ffff010000000000 0400000000000000 07a0000000000000
out:  1700000000000000 ffff010000000000 0600000000000000 17a0000000000000
...
```

The structure has 32 bytes [[11]](#r11), and the lowest byte of each number comes first:

| Bytes | Field | In the first `out` line | Meaning |
|---|---|---|---|
| 0 to 7 | `ident` | `07 00 …` | descriptor 7 |
| 8, 9 | `filter` | `ff ff` = -1 | ready to read |
| 10, 11 | `flags` | `01 00` | `EV_ADD`, as it was registered |
| 12 to 15 | `fflags` | 0 | an error number, if there's one |
| 16 to 23 | `data` | `04 00 …` | 4 bytes are waiting: `blan` |
| 24 to 31 | `udata` | `07 a0 …` = 0xa007 | whatever the program gave the kernel to keep |

**`udata` is the field that makes a loop fast.** Real servers put the address of their note there. The answer then leads straight to the record, without a search.

Linux keeps it shorter. Its `struct epoll_event` has a mask of 4 bytes and 8 bytes of the program's own data [[12]](#r12). On x86-64 the two are packed into 12 bytes, on other processors they take 16. How many bytes wait isn't in it.

![The epoll object with a tree of all watched sockets and a ready list with two entries. A packet arrives at socket 7, whose callback puts the entry on the ready list and wakes the sleeper](./figures/lists.svg)
*Figure 12: The tree is only used to add and remove rooms. In a turn nobody looks at it. Drawn after fs/eventpoll.c.*

Behind the `epoll` descriptor lies a `struct eventpoll` with two collections [[13]](#r13):

1. **A tree of everything that's watched**, sorted by file and descriptor. Adding room 10,000 takes about 14 comparisons.
2. **The ready list.** When data arrives, the socket calls back a function that `epoll` has left there. It appends the entry to this list and wakes the sleeper.

`epoll_wait` takes entries from the front and asks each socket once more whether it's truly ready. A socket that somebody has emptied meanwhile is dropped.

**A list of events can be out of date before you've read it.** If handling event 47 closes the connection of event 13, a later entry may still point to its record. The manual describes this case, and its cure: mark the record as gone, and free it at the end of the turn [[7]](#r7).

Sources: [[7]](#r7)[[11]](#r11)[[12]](#r12)[[13]](#r13)

<a id="ot-11"></a>
## `OT-11` Idle Connection Cost
<!-- One Turn |  | select, poll and kqueue with 10 to 4,000 silent connections -->
The claim of Level 2 was that silence costs nothing with a panel. One thread, socket pairs inside this Mac, and either one socket ready or 2 of every 100:

```text
$ python3 measure.py idle
microseconds for one call, fastest of 50 rounds
 open  ready    select      poll    kqueue
   10      1      0.72      2.84      0.33
  500      1     28.52    132.32      0.33
 1000      1     58.82    264.27      0.33
 2000      1    114.53    525.81      0.33
 4000      1    256.62   1334.22      0.33
 4000     80    262.97   1262.22      5.72
```

![Time for one call against the number of open connections. poll climbs steeply, select less steeply, kqueue lies flat on the axis](./figures/idle.svg)
*Figure 13: One socket is ready, all others are silent. The line of kqueue doesn't rise. Dots are the measured sizes, the fastest of 50 short rounds. Measured by measure.py and idle.c on an Apple M1 Max.*

- **`poll` and `select` grow with the open connections**, `kqueue` with the ready ones: 80 answers cost 5.72 µs, about 0.07 µs each.
- **`select` beats `poll` here**, because its list is short: a bit per descriptor against 8 bytes. That holds as long as the numbers are dense. `select` has to walk up to the highest descriptor, even if only three are watched.
- **It isn't Linux.** The shape follows from the work that each call does, and is the same there. The microseconds aren't. On a busy Mac ours were up to twice as high, in the same order.
- **With 10 connections nothing matters**: all three stay below 3 µs. That's why a small tool with `poll` is fine, and portable.

<a id="ot-12"></a>
## `OT-12` Level vs Edge Triggered
<!-- One Turn |  | Lamp or bell, and the wish that nobody hears -->
A panel can answer two different questions. **Level-triggered**, the lamp: is there something to read? **Edge-triggered**, the bell: has something new come since I was last told?

![A white wooden panel on a kitchen wall with two bells on top and five small windows with labels in a black field](./figures/annunciator.jpg)
*Figure 14: Both in one device: bells above, and below them a window for each place that can call. The kitchen annunciator of the Haas-Lilienthal House, San Francisco. Photo: Daderot, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Kitchen_annunciator_-_Haas-Lilienthal_House_-_San_Francisco,_CA_-_DSC05019.JPG). Scaled down.*

In Linux the difference is a few lines at the end of `epoll_wait` [[13]](#r13). A lamp goes back on the list each time it's reported, and is checked again in the next turn. A bell is taken off, and only new data puts it back. `kqueue` calls the bell `EV_CLEAR`.

![Two rows with a buffer of 14 bytes. In both, 8 bytes are read and 6 are left. With the lamp the next question returns the room again, with the bell the loop sleeps while 6 bytes lie in the buffer](./figures/edge.svg)
*Figure 15: Six bytes are left in both cases. Only the lamp mentions them again. The program of [BY-24](#by-24) does exactly this.*

Each one invites its own fault:

| | Lamp (level) | Bell (edge) |
|---|---|---|
| The typical fault | the loop spins: a room is reported in every turn, because nobody can or wants to do anything about it | the loop sleeps although bytes are waiting |
| How it comes about | asking "can I write?" all the time, although there's nothing to write. Or, on Linux, `accept` fails because the descriptors are used up, and the caller stays in the queue | one `read` per event |
| What you see | a core at 100 % without work | one client hangs, the rest is fine, and it wakes up when it sends more |
| The rule | watch only for what you need now | read until `EAGAIN`, or remember who isn't finished |
| Used by | Python's `selectors`, the default of `epoll` | Go's runtime [[9]](#r9) |

For the full descriptor table NGINX has a cure: after `EMFILE`, too many open files, it stops watching for new connections for a while and tries again by a timer [[14]](#r14). The server of [BY-23](#by-23) takes its entrance off the panel until a room leaves.

**"Read until nothing is left" has a price: fairness.** A fast client can send as quickly as you read, and then you never leave its room. The manual warns of this and advises to keep a list of one's own and go around it [[7]](#r7). The lamp has the same problem in small: one `read` of 4,096 bytes can hold 682 lines of `water`, and at 50 µs each that's 34 ms for one room. A budget cures it: ten lines per visit, then the next room ([exercise 4](#by-25)). NGINX limits a single `sendfile` call to 2 MB by default since version 1.21.4, because otherwise "one fast connection may seize the worker process entirely" [[15]](#r15).

Sources: [[7]](#r7)[[9]](#r9)[[13]](#r13)[[14]](#r14)[[15]](#r15)

<a id="ot-13"></a>
## `OT-13` Partial Writes
<!-- One Turn |  | The client that asks for much and reads slowly -->
A patient asks for the log of the whole night, 3 MB, and then falls asleep over the first page. `write` on a non-blocking socket takes what fits into the send buffer, returns that number, and leaves the rest to you.

| Moment | `outbox` | What the loop asks the panel for |
|---|---|---|
| nothing to say | empty | "7 has sent something" |
| `write` took only a part of the 3 MB | the rest | "7 has space again" |
| the lamp comes on, the next piece goes out | shorter | the same |
| all is out | empty | **back to reading** |

The last row is the one that's forgotten. A socket with space is always ready to write, so a loop that keeps asking for it spins.

**The outbox is where servers run out of memory.** If 1,000 of the 10,000 clients are on a slow line and each has asked for 3 MB, the server holds 3 GB. A panel doesn't help against this, a rule does: as long as a client hasn't taken its last answer, it gets no new one. Step 3 of [BY-23](#by-23) stops reading from such a room. Then its requests stay in the kernel's receive buffer, that one fills up, and [flow control](../../tcp/flow-control/README.md) makes the client itself wait. For messages that the client didn't ask for, such as a chat, that isn't enough: there you need an upper limit, and somebody has to decide what's dropped, the message or the client.

<a id="ot-14"></a>
## `OT-14` Timers in a Loop
<!-- One Turn |  | How one sleeping thread keeps ten thousand deadlines -->
"Look in on 31 by 23:40, if she hasn't called." A loop has a deadline for nearly every connection, and almost none of them is ever reached: each new line moves it. There's no thread that could sleep until then. So the loop asks with a time limit: `epoll_wait(…, timeout)` with the time until the nearest deadline. It returns either because of a lamp or because it's time.

The question is how to find the nearest one, with 4,000 deadlines a second being moved:

| Structure | Moving a deadline | Who does it |
|---|---|---|
| Sorted tree or heap | about 14 steps for 10,000 entries, 56,000 a second here. That's little | NGINX, a red-black tree [[16]](#r16) |
| One list per length of time | one step: new deadlines go to the end, so each list is in order | Node.js, whose lists stand in a queue by their first deadline [[17]](#r17) |
| Wheel: a ring of 64 buckets per level, coarser from level to level | one step: compute the bucket | the Linux kernel [[18]](#r18) |

Two tricks go with it. **Laziness**: NGINX leaves a deadline where it is if the new one differs by less than 300 ms [[16]](#r16). **Coarseness**: in the kernel's wheel, at 1,000 ticks a second, a timeout of 5 s may fire up to half a second late, because its level counts in steps of 512 ms. The comment in the source gives the reason: most timeouts are canceled anyway, and one that fires means that something has gone wrong already [[18]](#r18).

**A timer is only as punctual as the loop.** If a handler computes for 100 ms, every deadline in that time comes late. Under load that's dangerous: the answer has long arrived and lies in the buffer, but the loop looks at the clock first and gives up on it.

Sources: [[16]](#r16)[[17]](#r17)[[18]](#r18)

<a id="bl-15"></a>
## `BL-15` Blocked Loop, Measured
<!-- Blocked Loops | One long visit, and everybody waits | What 100 ms of computing does to all others -->
At 2:00 Thandi sits down with the strip. Here's the same half hour on this Mac. A tablet asks for water every 2 ms, each time another one. At 100 ms room 12 sends `heart`.

```text
$ python3 blocked.py
smallest of 9 runs, in ms. The strip alone: 99
asked at, ms   waits for its answer, ms:    none    nurse   doctor   python  python*
          91                                   0.1      0.2      0.2      0.1      0.2
          99                                   0.2      0.2      0.2      0.2      0.1
         101                                   0.2     97.8      0.2      4.5      0.4
         109                                   0.1     89.9      0.2      1.7      0.4
         125                                   0.1     74.0      0.1     16.3      0.5
         141                                   0.1     58.1      0.2     17.1      0.4
         157                                   0.1     42.2      0.2     17.9      0.4
         173                                   0.2     26.2      0.2     19.8      0.4
         189                                   0.2     10.3      0.2     12.1      0.4
         203                                   0.1      0.2      0.2      0.1      0.2
         219                                   0.2      0.1      0.1      0.1      0.1
longest wait of a run                            0       98        0       24        1
more than 5 ms, of 200                           0       47        0       43        0
```

![Waiting time of each question against the moment at which it was asked. With the strip in the loop it jumps to about 100 ms and falls in a straight line back toward zero. With a doctor it stays flat. With a doctor in pure Python it forms a hill in between](./figures/blocked.svg)
*Figure 16: Whoever asks first after the strip has begun waits longest. The straight line down is the sign by which you recognize a blocked loop. Measured by blocked.py on an Apple M1 Max. Each dot is the smallest of 9 runs.*

- **How to read it**: each number is the smallest of 9 runs, because other programs can only add time. For the two Python columns that's a lower bound, because their waits change from run to run by themselves.
- **`none` and `doctor` look the same.** The pool has taken the strip out of the way completely.
- **`nurse`**: a question at 101 ms waits 97.8 ms, the one at 189 ms only 10.3. Add the two numbers in each row up to there: they all give 199 ms, the moment at which the strip was finished.
- **`python`** is the trap: even in the best of the 9 runs somebody waited 24 ms. The strip is in the pool, but it's computed in Python's own steps, and in the usual builds of Python only one thread at a time may take such steps. A thread gives up its turn after 5 ms if another one wants it. The loop needs a turn after each of its system calls, so it gets a few short ones in 100 ms and falls behind. `python*` is the test of that reason: with a turn of 0.2 ms, everything else unchanged, the long waits are mostly gone. `heart` itself is an exception that works, because Python's hash function lets go of the lock while it computes.

**For the reference server, by hand.** In 100 ms 400 requests arrive. Then the loop can do 1 / 50 µs = 20,000 a second, but 4,000 new ones arrive in each second, so the pile shrinks by 16,000 a second: 400 / 16,000 = 25 ms. In these 125 ms 4,000 × 0.125 = 500 requests come in and have to wait, on average for 50 ms.

Now let one `heart` come every second. The core is 20 + 10 = 30 % busy, which looks healthy. But 500 of 4,000 requests, 12.5 %, land in the hole. **The p99 is 92 ms**, for a request of 50 µs. All sums are in `sums.py`.

<a id="bl-16"></a>
## `BL-16` Hidden Blocking Calls
<!-- Blocked Loops |  | Things that stop the loop although every socket is non-blocking -->
Nobody writes `sleep` into a loop. What blocks it looks harmless:

| What | Why it blocks | What to do |
|---|---|---|
| Looking up a name, `getaddrinfo` | it asks a DNS server and waits. The function has no other mode | in a pool: libuv, below Node.js, does it with its 4 threads [[19]](#r19) |
| Reading a file | a file on a disk always counts as ready. `epoll` refuses to watch it [[20]](#r20), and `read` waits for the disk | in a pool. libuv does all file operations there |
| Large JSON | the time grows with the size. Node's own guide measured 0.7 s to write and 1.3 s to parse 50 MB [[21]](#r21) | limit the size of a request |
| A regular expression | some patterns take exponentially long for certain inputs. Cloudflare was down for that in [July 2019](../../../apis-backend/http-status-codes/5xx-server-errors/README.md) | patterns without nested repeats, or an engine with a guaranteed time |
| Writing a log | to a pipe or terminal that nobody empties, `write` sleeps | a buffer with a limit, and drop lines |
| A lock | another thread holds it. That was a part of [Canva's outage](#rc-22) | nothing shared between loops |
| Cleaning up memory | the runtime stops all threads for a moment | fewer and smaller objects |

**Four threads for everything** is a trap of its own. Names and files share libuv's pool. If a DNS server doesn't answer, four lookups fill it, and then reading a file waits as well, while the loop itself is quite free.

Sources: [[19]](#r19)[[20]](#r20)[[21]](#r21)

<a id="bl-17"></a>
## `BL-17` Finding a Blocked Loop
<!-- Blocked Loops |  | The processor at 12 %, everything slow, and how you prove the reason -->
It's the classic fault that takes hours. The site is slow, the graph of the machine shows 12 % processor load, the database is bored. Everybody looks at the network. But the machine has 8 cores, and a loop has only one. **One full core of 8 is 12.5 %.**

![Eight bars for eight cores. The first is full, the other seven are empty, and a line marks the mean at 12.5 percent](./figures/cores.svg)
*Figure 17: The machine's graph shows the dashed line. The loop lives in the first bar. Computed by sums.py.*

1. **Look at each thread, not at the machine**: `top -H` on Linux. One thread at 100 % is a loop that computes or spins. A thread at 5 % that is slow all the same is asleep somewhere: in a lock or a blocking call.
2. **Measure the lag.** Set a timer for every 10 ms and write down how late it comes. That's the delay that every client feels. Node.js has it built in, `perf_hooks.monitorEventLoopDelay()` [[22]](#r22). Python's asyncio logs each callback above 100 ms in its debug mode [[23]](#r23).
3. **Catch it in the act.** The loop can't report itself while it's stuck, so a second thread has to watch: if the turn counter hasn't moved for 30 ms and the loop isn't asleep in the panel, print its stack. The name at the end of the stack is the culprit. [Exercise 3](#by-25) does it in a dozen lines.
4. **Read the shape.** Answers that all end at the same moment, with a straight line down as in [BL-15](#bl-15), mean one long visit. Everything a bit slower all the time means that the core is full.

**Put the lag on the dashboard, with its maximum.** The mean hides it: with one strip a second the mean wait of the reference server is 0.125 × 50 = 6 ms.

A health check that the loop answers itself is honest about this, sometimes too honest: during a long visit it fails, the load balancer takes the server out, and the others get its clients.

Sources: [[22]](#r22)[[23]](#r23)

<a id="sc-18"></a>
## `SC-18` Workers on One Port
<!-- More Cores | One loop is one core | Why one of four workers gets nearly everything -->
The hospital hires four Thandis, so that all cores have work. Each has a panel of her own, and all four panels show the bell at the entrance. Who opens the door for a new patient?

![Four loops with one entrance. New connections come to the listening socket, whose queue of waiting workers always starts with worker 1. Below, the shares of 71, 23, 5 and 1 percent](./figures/workers.svg)
*Figure 18: The kernel goes down the same list each time and takes the first one who's asleep.*

On Linux each worker's `epoll` leaves an entry in the waiting list of the listening socket. With the flag `EPOLLEXCLUSIVE`, since Linux 4.5, the kernel no longer wakes all of them but "one or more" [[20]](#r20). It walks the list from the front until an entry reports that it has woken a sleeper [[13]](#r13)[[24]](#r24). The list isn't rotated. So worker 1 gets every connection that arrives while it sleeps at its panel, and worker 2 only what arrives while 1 is busy.

**That's an old problem of telephone exchanges**, lines that are tried in a fixed order, and Erlang's formula solves it. Let 400 connections a second arrive, each with 1 ms of work at the start. That's 0.4 of a core. Worker 1 is found busy with the chance 0.4 / 1.4 = 28.6 %, so it gets 71.4 %:

```text
$ python3 workers.py
share of the connections, in %        w1    w2    w3    w4
same order, simulated               71.4  23.1   4.8   0.7
same order, Erlang's formula        71.4  23.2   4.7   0.6
to the end after every 16th         25.0  25.0  25.0  25.0
by lot, simulated                   25.0  25.0  25.0  25.0
later 40,000 requests a second of 50 us come over them, 2.0 cores of work. Each worker has one core:
same order                          143%   46%    9%    1%
by lot                               50%   50%   50%   50%
```

**The connections stay.** On this ward they're open all night. When the tablets become active in the morning, each worker has to serve those it once accepted, and worker 1 would need 143 % of a core while worker 4 sleeps. It was the friendliest moment, a quiet evening, that made the unfair distribution.

Cures, and what each one costs:

- **Go to the end of the list now and then.** NGINX knew the problem by name: its source says that most connections are handled by the first worker. Since version 1.21.6 of January 2022 a worker takes the listening socket off its panel and puts it back at every 16th connection, and so moves to the end [[14]](#r14)[[30]](#r30). In our model that makes the shares even. It helps only new connections: those that are open stay where they are.
- **A socket per worker with `SO_REUSEPORT`**: the kernel spreads new connections by a hash. The shares become even, but a connection in the queue of a busy worker waits, although others are free. [Sockets & Ports](../../tcp/sockets-ports/README.md#po-10) has the details, [Cloudflare's case](#rc-20) the numbers.
- **All threads share the connections**, as in Go: whoever is free takes the next event. Then the notes on the doors belong to nobody, and need locks.
- **Close long connections now and then**, for example after an hour, so that they're dealt out again.

On a Mac the picture is a third one:

```text
$ python3 door.py
way     connections per worker   woken for nothing (as last reported)
accept  [100, 100, 100, 100]     [0, 0, 0, 0]
panel   [6, 7, 103, 284]         [14, 87, 185, 105]
accept  [100, 100, 100, 100]     [0, 0, 0, 0]
panel   [5, 12, 94, 289]         [16, 89, 186, 100]
```

If the workers sleep in `accept` itself, they take turns. If they sleep at a panel, all four wake up, one gets the connection, and the others find an empty door: the last column counts these wake-ups for nothing. That's called the thundering herd, and it's what `EPOLLEXCLUSIVE` prevents on Linux. NGINX uses the flag since version 1.11.3 [[30]](#r30).

Sources: [[13]](#r13)[[14]](#r14)[[24]](#r24)[[30]](#r30)

<a id="sc-19"></a>
## `SC-19` From C10k to C10M
<!-- More Cores |  | What stopped servers at ten thousand, and what stops them at ten million -->
In 1999 one of the busiest download sites of the internet, cdrom.com, served 10,000 clients at once over a gigabit line. So it could be done, and Dan Kegel collected on a web page how [[3]](#r3). He computed for a machine of $1,200 with 1,000 MHz and 2 GB of memory: at 20,000 clients that's 50,000 cycles a second, 100 kB and 50 kbit/s for each. "So hardware is no longer the bottleneck." The bottleneck was the way in which programs asked the kernel.

| Year | Step |
|---|---|
| 1999 | Kegel's page gives the problem its name and lists the strategies: a loop with the lamp, a loop with the bell, asynchronous calls, a thread for each client, the server inside the kernel |
| 2000 | FreeBSD 4.1 gets `kqueue` [[25]](#r25) |
| a little later | Linux gets `epoll`, first in the development version 2.5.44 [[7]](#r7), then for everybody in 2.6 [[3]](#r3) |
| 2012 | WhatsApp shows 2,277,845 connections on one server ([Design a Chat App](../../../system-design/medium-system-problems/design-a-chat-app/README.md)) |
| 2013 | Robert Graham calls for C10M: 10 million connections, 10 million packets a second and 1 million new connections a second, on 8 cores and 64 GB [[26]](#r26) |

**Two of the strategies have won**: the loop, and the thread per client in its cheap form, the green thread.

**Why C10M is a different problem.** Hold it against the numbers of this page:

- **Memory**: 64 GB for 10 million connections is 6,400 bytes for each. The kernel's part is 4,224, which leaves 2,176 for the note. It fits, if the notes are small and hardly any buffer is in use. With a thread for each, Linux adds a stack of 16,384 in the kernel and at least one page of 4,096 in the program: 24,704 bytes, 247 GB in all.
- **Packets**: 10 million a second on 8 cores is 800 ns for each, for everything: the kernel's work, the copy, the answer. Here a panel no longer helps, because nothing is silent.

So C10k was about waiting, and C10M is about packets. Graham's way is to take the network card away from the kernel altogether. That's the subject of [Kernel Bypass](../kernel-bypass/README.md).

**A machine with a million connections has a new weakness: its end.** When it restarts, a million clients come back at once. If another server can take 10,000 logins a second, the last one waits 100 s, provided that nobody loses patience and tries twice. So clients wait a random time before they call again, and servers are emptied slowly before a restart.

Sources: [[3]](#r3)[[25]](#r25)[[26]](#r26)

<a id="rc-20"></a>
## `RC-20` Cloudflare: One Busy Worker (2017)
<!-- Real Cases | When it went wrong outside | Why the load of a web server lay on one process -->
Cloudflare answers for a large number of websites with NGINX, one loop per worker process. In October 2017 one of its engineers wrote about an odd picture [[24]](#r24).

- **What they saw**: in a test one worker did most of the work, 30 % of a core, while the last one had almost nothing to do.
- **What happened inside**: all workers watched the same listening socket with `epoll`. If they had slept in `accept`, they would have been served in turn. With `epoll` the same one was chosen again and again.
- **The cause**: the order in which the kernel wakes the sleepers. The article calls it "LIFO-like": last in, first out, so the worker that has just gone back to sleep is chosen. In the source of Linux 6.18 we read a list in a fixed order, in which the first one asleep wins ([SC-18](#sc-18)), and NGINX's own source describes it like that too [[14]](#r14). The article's small test fits that as well: of three processes, the one started first got all six connections. Either way nobody takes turns, and one worker gets most of the connections.
- **What they tried**: one socket per worker with `SO_REUSEPORT`. The load became even, between 9.3 and 13.2 % of a core. Then came the other side of it, in a test under heavy load:

| 100,000 requests, 200 at a time | One shared queue | One queue per worker |
|---|---:|---:|
| Mean | 30.39 ms | 31.37 ms |
| Median | 30.28 ms | 24.67 ms |
| Spread (standard deviation) | 1.58 ms | 25.27 ms |
| Longest | 72.65 ms | 144.55 ms |

- **What came of it**: no winner at the time. NGINX itself got a cure in 2022 ([SC-18](#sc-18)). The article recommends the separate queues where an even load matters, and warns of the waiting times under heavy load.

**On the ward**: the same nurse always opens the door, because she stands first in the list. If each nurse gets a door of her own, the work is even, but some patients stand in front of the one who's busy.

<a id="rc-21"></a>
## `RC-21` Realm: The Bell That Fell Silent (2021)
<!-- Real Cases |  | How apps stood still because Linux became more exact -->
Realm is a database inside many Android apps. When its data changes, it tells the app, so that the screen can follow.

- **What people saw**: on the emulator of Android 12 these messages no longer came, says a report of 5 May 2021 [[27]](#r27). Sandeep Patil, who brought the case to the kernel's developers, wrote that with Android's move to kernel 5.10 all applications with this library had stopped working [[28]](#r28).
- **What happened inside**: Realm used a pipe as a bell. Whoever changed something wrote a byte into it, and a thread slept at an `epoll` panel in edge-triggered mode. It left the bytes in the pipe and only emptied it when it was full. It even had a reason: several processes shared the pipe, and whoever emptied it would have taken the message from the others.
- **The cause**: a change in Linux 5.5 made the wake-up more exact [[27]](#r27)[[28]](#r28):

| One byte is written into a pipe that | before 5.5 | since 5.5 | since the commit of July 2021 |
|---|---|---|---|
| is empty | reader wakes | reader wakes | reader wakes |
| still holds old bytes | reader wakes | **silence** | reader wakes |

- **What was changed**: both sides. Realm now empties the pipe before each write, because Linux "may only notify on transition from not ready to ready", as the new comment says [[31]](#r31). And on 30 July 2021 Linus Torvalds brought back a wake-up for every write to a pipe, roughly the old behavior, although he said that the library had misused the interface: if programs break, it's an error of the kernel [[28]](#r28).

**On the ward**: with a bell you ask until nothing is left. Whoever leaves something lying there has no right to be called again, even if it happened to work for years.

<a id="rc-22"></a>
## `RC-22` Canva: A Lock on the Loop (2024)
<!-- Real Cases |  | How a design site went down for almost an hour in a stampede -->
Canva is a website for designing posters and slides. On 12 November 2024 it was unavailable from 9:08 to about 10:00 UTC, and the company published its first public report about it [[29]](#r29). Every request passes its API gateway, a group of servers built on Netty, a library for event loops in Java.

```mermaid
flowchart TB
    A["8:47 a new editor,<br/>a slow path from Singapore"] --> B["270,000 requests wait<br/>for one file"]
    B --> C["9:07 the file is there,<br/>all go on at once"]
    C --> D["1.5 million requests<br/>a second arrive"]
    L["a lock in the<br/>metrics library"] --> E
    D --> E["the loops slow down,<br/>requests pile up"]
    E --> F["the load balancers open<br/>still more connections"]
    F --> G["memory full, all gateways<br/>dead in 2 minutes"]
```

*Figure 19: Several causes met. The lock is the one that belongs to this page.*

- **What people saw**: canva.com didn't answer.
- **What happened inside**: 1.5 million requests a second were three times the usual peak. The loops fell behind, and what waits needs memory. New gateways were flooded as soon as they were declared healthy, and died as well.
- **The cause, as far as the loop goes**: a change to the library for measurements registered certain metrics again with every value, under a lock. The report states the rule itself: code on event loop threads "must not perform any blocking operations". The fault had already been found, and a repair was on its way to production. Its urgency had been underestimated.
- **What was changed**: at 9:29 they blocked all traffic in front of the gateways, let new ones start in peace, and then opened step by step, with users in Australia first. A patch for the lock was deployed. The gateways got more memory and more copies. Rules to turn away excess load and regular load tests were announced.

**On the ward**: each nurse has her own panel, but all of them must write into the same logbook, and there's one pen. On a quiet night nobody notices. When a hundred lamps go on, they stand in line for the pen.

# Build your own
The ward server, from one nurse who stays to a loop with a pool. Python 3.9 or later, nothing else. Save each step under its own name, `step1.py` to `step5.py`, in one folder, because the later ones use the earlier ones. Each step ends by itself in under two seconds and only listens on your own computer.

<a id="by-23"></a>
## `BY-23` Ward Server
<!-- Build Your Own | Four steps, then break it | From a blocking server to a loop with states and a pool -->
**Step 1: one nurse who stays.** The smallest server that works, and the tablet with which all steps are tested.

```python
# Step 1: one nurse who stays in a room until its guest hangs up.
# Run: python3 step1.py
import socket, threading

KNOWN = {"water", "blanket", "light"}

def answer(line):
    return f"noted: {line}\n" if line in KNOWN else "unknown request\n"

def serve(door):
    while True:
        room, _ = door.accept()                          # wait for a tablet
        try:
            with room, room.makefile("r", errors="replace") as lines:
                for line in lines:                       # wait for its next line, and for nobody else
                    room.sendall(answer(line.strip()).encode())
        except OSError: pass                             # the tablet broke off, on to the next one

class Tablet:                                            # the other end, for the demos
    def __init__(self, port): self.sock = socket.create_connection(("127.0.0.1", port), 5)
    def send(self, text): self.sock.sendall(text.encode())
    def line(self, wait=5):
        self.sock.settimeout(wait); got = b""
        while not got.endswith(b"\n"):
            try: piece = self.sock.recv(1)
            except socket.timeout: return None
            if not piece: return got.decode() or None
            got += piece
        return got.decode().strip()

if __name__ == "__main__":
    door = socket.create_server(("127.0.0.1", 0)); port = door.getsockname()[1]
    threading.Thread(target=serve, args=(door,), daemon=True).start()
    seven, twenty3 = Tablet(port), Tablet(port)
    seven.send("water\n"); print("room 7: ", seven.line())
    twenty3.send("water\n"); print("room 23, while 7 stays connected:", twenty3.line(0.3))
    seven.sock.close(); print("room 23, after 7 has hung up:    ", twenty3.line())
```

```text
$ python3 step1.py
room 7:  noted: water
room 23, while 7 stays connected: None
room 23, after 7 has hung up:     noted: water
```

`None` means that nothing came within 0.3 s. Room 23 isn't refused: the kernel has taken its connection and its bytes. Nobody comes to read them.

**Step 2: a nurse in every room.** The loop over the lines moves into a function of its own, `visit`, and `serve` starts a thread for each room. The problem is gone. These are the new lines, the demo below them is in [step2.py](./build/step2.py):

```python
def visit(room):
    try:
        with room, room.makefile("r", errors="replace") as lines:
            for line in lines: room.sendall(answer(line.strip()).encode())
    except OSError: pass

def serve(door):
    while True:
        room, _ = door.accept()
        threading.Thread(target=visit, args=(room,), daemon=True).start()
```

```text
$ python3 step2.py
room 23: noted: water
threads in the server: 51
```

50 threads for 50 rooms, and one at the entrance.

**Step 3: one nurse, a panel, and notes.** The largest step. `turn` is the loop, and `Room` is the note. The demo is at the end of [step3.py](./build/step3.py). Look for the two lines with `partition` and `del room.outbox[:sent]`: they're the half message and the half answer. `door_shut` is for the moment at which no descriptor is free.

```python
import errno, hashlib, selectors, socket, threading
from step1 import Tablet, answer
READ, WRITE = selectors.EVENT_READ, selectors.EVENT_WRITE

reading = threading.Event()                              # tells the demos that the work has begun

def heart():                                             # a tenth of a second of computing
    reading.set()
    return "heart: " + hashlib.pbkdf2_hmac("sha256", b"strip of room 12", b"salt", 700_000).hex()[:8] + "\n"

class Room:
    def __init__(self, sock):
        self.sock, self.inbox, self.outbox, self.busy = sock, bytearray(), bytearray(), False

class Ward:
    LONGEST = 100                                        # bytes in one line
    def __init__(self):
        self.door = socket.create_server(("127.0.0.1", 0), backlog=128); self.door.setblocking(False)
        self.port = self.door.getsockname()[1]
        self.panel = selectors.DefaultSelector()         # kqueue on a Mac, epoll on Linux
        self.panel.register(self.door, READ, None)
        self.rooms, self.door_shut = set(), False

    def turn(self):
        for key, lamp in self.panel.select():            # the only place where it sleeps
            if key.fileobj is self.door: self.admit()
            elif lamp & WRITE: self.speak(key.data)
            else: self.listen(key.data)

    def admit(self):
        try: sock, _ = self.door.accept()
        except OSError as e:                             # hung up already, or no descriptor is free
            if e.errno in (errno.EMFILE, errno.ENFILE) and self.rooms:       # its lamp would stay on, and the loop spin
                self.panel.unregister(self.door); self.door_shut = True      # until somebody leaves
            return
        sock.setblocking(False); room = Room(sock); self.rooms.add(room)
        self.panel.register(sock, READ, room)

    def listen(self, room):
        try: data = room.sock.recv(4096)                 # what is there, never more
        except BlockingIOError: return
        except OSError: data = b""
        if not data: return self.leave(room)
        room.inbox += data; self.work(room)

    def work(self, room):                                # whole lines only, and one answer at a time
        while b"\n" in room.inbox and not room.outbox and not room.busy:
            line, _, rest = room.inbox.partition(b"\n"); room.inbox = rest
            if len(line) > self.LONGEST: return self.leave(room)
            self.handle(room, line.decode(errors="replace").strip())
            if room not in self.rooms: return
        if not room.busy and b"\n" not in room.inbox and len(room.inbox) > self.LONGEST: self.leave(room)

    def handle(self, room, line):
        if line == "log": room.outbox += b"02:00 quiet\n" * 250_000      # 3 MB
        elif line == "heart": room.outbox += heart().encode()            # blocks everybody, see step 4
        else: room.outbox += answer(line).encode()
        self.speak(room, go_on=False)

    def speak(self, room, go_on=True):
        try: sent = room.sock.send(room.outbox)          # as much as the send buffer takes
        except BlockingIOError: sent = 0
        except OSError: return self.leave(room)
        del room.outbox[:sent]
        self.panel.modify(room.sock, WRITE if room.outbox else READ, room)   # which lamp to wait for
        if go_on and not room.outbox: self.work(room)

    def leave(self, room):
        self.rooms.discard(room); self.panel.unregister(room.sock); room.sock.close()
        if self.door_shut: self.panel.register(self.door, READ, None); self.door_shut = False

def start(ward):
    def loop():
        while True: ward.turn()
    threading.Thread(target=loop, daemon=True).start(); return ward
```

```text
$ python3 step3.py
room 23: noted: water
room 23: noted: light
room 7:  noted: blanket
rooms with a waiting answer: 1 | threads in the server: 1
room 12 got 3,000,000 bytes
```

One thread. Room 7 has sent its line in two pieces. Room 12 has asked for 3 MB and read one byte, and room 23 didn't notice. The rest of the log waited in the outbox until 12 read on. A room never owes more than one answer, so 3 MB is the most that one silent reader can cost.

**What it lacks**: a deadline. Whoever sends half a line and falls silent keeps a room and its descriptor for good ([exercise 2](#by-25)). Steps 1 and 2 also take a line of any length into memory. Only from step 3 on does a line of more than 100 bytes end the connection.

**Step 4: the doctors.** Only what's new, without the demo at the end of [step4.py](./build/step4.py). Until the result is there, room 12 is off the panel, so its `water` can't overtake its `heart`. The tablet relies on answers coming in the order of its questions.

```python
import socket, time
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from step1 import Tablet
from step3 import READ, Ward, heart, reading, start

class WardWithDoctors(Ward):
    WAITING = 20                                         # strips on the doctors' table, then "busy"
    def __init__(self, job=heart):
        super().__init__()
        self.job, self.doctors = job, ThreadPoolExecutor(3)
        self.finished, self.jobs = deque(), 0
        self.lamp, self.switch = socket.socketpair()     # the doctors' own lamp on the panel
        self.lamp.setblocking(False); self.switch.setblocking(False)
        self.panel.register(self.lamp, READ, self)

    def handle(self, room, line):
        if line != "heart": return super().handle(room, line)
        if self.jobs >= self.WAITING:
            room.outbox += b"busy, try again\n"; return self.speak(room, go_on=False)
        self.jobs += 1; room.busy = True
        self.panel.unregister(room.sock)                 # its next lines wait, so the order stays
        self.doctors.submit(self.job).add_done_callback(lambda job: self.done(room, job))

    def done(self, room, job):                           # runs in a doctor's thread
        self.finished.append((room, job))                # hand over the result, touch nothing else
        try: self.switch.send(b"!")
        except BlockingIOError: pass                     # the lamp is on already

    def listen(self, room):
        if room is not self: return super().listen(room)
        self.lamp.recv(4096)                             # first the lamp off, then empty the table
        while self.finished:
            room, job = self.finished.popleft(); self.jobs -= 1; room.busy = False
            self.panel.register(room.sock, READ, room)
            room.outbox += b"heart: failed\n" if job.exception() else job.result().encode()
            self.speak(room)
```

```text
$ python3 step4.py
nurse reads the strip  room 23 waits more than 20 ms | room 12: heart: 90f909e8, noted: water
a doctor reads it      room 23 waits less than 20 ms | room 12: heart: 90f909e8, noted: water
```

The demo also plays a stranger, room 31: a `heart`, and behind it 200 bytes without the end of a line. While a job runs, the loop may not throw the room out, because it isn't on the panel. So the check for lines that are too long waits until the doctors are done. Without `not room.busy` in `work`, this one client would stop the whole server.

If a tablet hangs up while the doctors read its strip, nothing special happens: the loop only learns of it when it writes the answer, and then it clears the room.

<a id="by-24"></a>
## `BY-24` Break It: One Read per Bell
<!-- Build Your Own |  | You lose a blanket, and see why -->
Room 7 presses two buttons quickly, `water` and `blanket`. Thandi has a bell and can carry 8 bytes at a time. The program uses `epoll` on Linux and `kqueue` on a Mac.

```python
# Step 5: break it. A bell that strikes once per arrival, and three ways to answer it.
# Run: python3 step5.py once, or python3 step5.py drain, or python3 step5.py lamp
import select, socket, sys

class Panel:
    def __init__(self, sock, bell):
        if hasattr(select, "epoll"):                     # Linux
            self.p = select.epoll(); self.p.register(sock, select.EPOLLIN | (select.EPOLLET if bell else 0))
            self.wait = lambda: self.p.poll(0.2)
        else:                                            # macOS, BSD
            flags = select.KQ_EV_ADD | (select.KQ_EV_CLEAR if bell else 0); self.p = select.kqueue()
            self.p.control([select.kevent(sock, select.KQ_FILTER_READ, flags)], 0)
            self.wait = lambda: self.p.control(None, 8, 0.2)

def run(way):
    nurse, room = socket.socketpair(); nurse.setblocking(False)
    panel, note = Panel(nurse, bell=way != "lamp"), b""
    room.sendall(b"water\nblanket\n")                    # 14 bytes, one arrival
    for turn in range(1, 5):
        if not panel.wait(): print(f"turn {turn}: silence. Heard: {note}"); break
        while True:
            try: piece = nurse.recv(8)                   # she can carry 8 bytes at a time
            except BlockingIOError: print(f"turn {turn}: nothing left"); break
            note += piece; print(f"turn {turn}: {piece}")
            if way != "drain": break                     # one read, and out of the room
    if note.count(b"\n") < 2:
        room.sendall(b"light\n"); panel.wait(); print("a new line arrives, the bell strikes, she reads", nurse.recv(8))

if __name__ == "__main__":
    way = sys.argv[1] if len(sys.argv) > 1 else ""
    if way in ("once", "drain", "lamp"): run(way)
    else: sys.exit("say how: once, drain or lamp")
```

She takes one load and leaves:

```text
$ python3 step5.py once
turn 1: b'water\nbl'
turn 2: silence. Heard: b'water\nbl'
a new line arrives, the bell strikes, she reads b'anket\nli'
```

Six bytes lie in the buffer, and the bell is silent. They come out only when the patient presses again, and then everything is one wish behind. The right way with a bell:

```text
$ python3 step5.py drain
turn 1: b'water\nbl'
turn 1: b'anket\n'
turn 1: nothing left
turn 2: silence. Heard: b'water\nblanket\n'
```

The lamp forgives the single read: `python3 step5.py lamp` reports the room a second time and gets the rest. It costs one more question to the panel, and nothing is lost.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Four tasks, from a sum to a fair loop -->
1. The reference server gets a `heart` of 200 ms instead of 100, once a second. How many requests are delayed, how long is the mean wait, and how busy is the core?
2. Every room gets a deadline of 60 s that starts again with each line. How do you find the next one that expires without searching, and what changes if some rooms get 5 s?
3. Write a watcher that prints in which function the loop is stuck.
4. A loud room sends 682 lines at once, each 50 µs of work. You allow ten lines per visit. How long does a quiet room wait at most for the loud one, and how many visits does the loud one need?

<details><summary>Answer 1</summary>

During the 200 ms 4,000 × 0.2 = 800 requests arrive. The pile shrinks by 16,000 a second, so it takes 800 / 16,000 = 50 ms. Delayed are 4,000 × 0.25 = 1,000 requests, a quarter of all. The first one waits 200 ms, the last one 0, on average 100. The core is 20 + 20 = 40 % busy. Twice the job makes four times the harm: twice as many wait, and each twice as long.

</details>

<details><summary>Answer 2</summary>

If all deadlines have the same length, the room that spoke last also expires last. So a plain list is enough: move the room to the end with each line, and look only at the front. With two lengths you keep two lists and compare their fronts. That's Node's design in [OT-14](#ot-14).

</details>

<details><summary>Answer 3</summary>

```python
# Exercise 3: find out what blocks the loop. A second thread looks at the turn counter and prints where the loop stands.
# Run: python3 watcher.py
import sys, threading, time, traceback
from step1 import Tablet
from step3 import Ward

class WatchedWard(Ward):
    turns, asleep = 0, True
    def __init__(self):
        super().__init__(); ask = self.panel.select
        def select(): self.asleep = True; lamps = ask(); self.asleep = False; self.turns += 1; return lamps
        self.panel.select = select

def loop():
    while True: ward.turn()

ward = WatchedWard(); room = Tablet(ward.port); nurse = threading.Thread(target=loop, daemon=True); nurse.start()
room.send("water\n"); print(room.line()); room.send("heart\n")
while True:
    before = ward.turns; time.sleep(0.03)
    if ward.turns == before and not ward.asleep: break   # the same turn, and it isn't waiting for anybody
stack = traceback.extract_stack(sys._current_frames()[nurse.ident])
print("stuck in:", " > ".join(f.name for f in stack if f.name in ("listen", "work", "handle", "heart"))); print(room.line())
```

```text
$ python3 watcher.py
noted: water
stuck in: listen > work > handle > heart
heart: 90f909e8
```

</details>

<details><summary>Answer 4</summary>

Ten lines take 0.5 ms, against 682 × 50 µs = 34 ms without a budget. The loud room needs 69 visits: 68 with ten lines and one with two. The trap: after a visit its bytes lie in your own `inbox` and no longer in the kernel, so no lamp reports them. The loop has to keep a list of rooms that aren't finished, and as long as it isn't empty, ask the panel without sleeping.

</details>

The programs of Levels 2 and 3 lie next to this page: `measure.py` (with `idle.c` and `memory.c`), `turns.py`, `blocked.py`, `workers.py`, `door.py` and `sums.py`.

# Reference
What to correct, what to compute, and where it comes from.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | To look things up | Eight beliefs about loops and threads, and what's true -->
| Belief | What's true |
|---|---|
| Event-driven servers are faster | They're cheaper at waiting. With one request at a time neither design was clearly faster here |
| 10,000 threads are impossible | They were on a 32-bit machine. Today they need some hundred megabytes. It's pools of 200 that run dry |
| `epoll` makes every server fast | It removes the price of silence. If all connections are busy, `poll` does about as well |
| Non-blocking sockets mean that nothing blocks | Files, names, locks, JSON and logs still do |
| One `read` is one message | It's whatever has arrived: half a line or three |
| Edge-triggered is the better mode | It saves a check per event and demands that you read until `EAGAIN`, or remember what you left |
| A pool makes slow work harmless | It moves it. The pool needs a free core, a limit on its queue, and work that holds no shared lock |
| 12 % load means that there's plenty of room | On 8 cores it can be one loop at its end |

<a id="rf-27"></a>
## `RF-27` Formulas & Glossary
<!-- Reference |  | The sums of this page, and the words in one place -->
With λ requests a second, w of work for each, and a job of length S in the loop:

| What | Formula | Here |
|---|---|---|
| Load of the loop | λ × w | 4,000 × 50 µs = 20 % |
| Turn with `poll` over N connections, c each | N × c / (1 - λw) | 10,000 × 0.3 µs / 0.8 = 3.75 ms, at the Mac's price |
| Time until the pile is gone | λS / (1/w - λ) | 400 / 16,000 = 25 ms |
| Requests delayed by one job | λS / (1 - λw) | 400 / 0.8 = 500 |
| Their mean wait | S / 2 | 50 ms |
| Threads in the pool, at least | jobs a second × length | 10 × 0.1 = 1 |
| Share of the first worker in a fixed order | 1 / (1 + a), with a = load in cores | 1 / 1.4 = 71 % |

| Word | Meaning |
|---|---|
| `epoll`, `kqueue` | the panel of Linux, and of macOS and BSD |
| `EPOLLEXCLUSIVE` | wake one or a few of several sleepers, not all |
| Loop lag | how late a timer fires in the loop |
| Thundering herd | many wake up for one thing, and all but one go back to sleep |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Linux 6.18, `arch/x86/include/asm/page_64_types.h`: `THREAD_SIZE` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/arch/x86/include/asm/page_64_types.h) | `read` |
| <a id="r2"></a>2 | pthread_create(3), Linux manual [link](https://man7.org/linux/man-pages/man3/pthread_create.3.html) | `read` |
| <a id="r3"></a>3 | Dan Kegel, "The C10K problem", since 1999 [link](http://www.kegel.com/c10k.html) | `read` |
| <a id="r4"></a>4 | Apache Tomcat 11.0.30, "The HTTP Connector" [link](https://tomcat.apache.org/tomcat-11.0-doc/config/http.html) | `read` |
| <a id="r5"></a>5 | select(2), Linux manual [link](https://man7.org/linux/man-pages/man2/select.2.html) | `read` |
| <a id="r6"></a>6 | L. Gammo, T. Brecht, A. Shukla, D. Pariag, "Comparing and Evaluating epoll, select, and poll Event Mechanisms", Ottawa Linux Symposium 2004 [link](https://www.kernel.org/doc/ols/2004/ols2004v1-pages-215-226.pdf) | `read` |
| <a id="r7"></a>7 | epoll(7), Linux manual [link](https://man7.org/linux/man-pages/man7/epoll.7.html) | `read` |
| <a id="r8"></a>8 | JEP 444, "Virtual Threads", Java 21 [link](https://openjdk.org/jeps/444) | `read` |
| <a id="r9"></a>9 | Go 1.26.0, `runtime/netpoll_epoll.go` [link](https://raw.githubusercontent.com/golang/go/go1.26.0/src/runtime/netpoll_epoll.go) | `read` |
| <a id="r10"></a>10 | Go 1.26.0, `runtime/stack.go`: `stackMin` [link](https://raw.githubusercontent.com/golang/go/go1.26.0/src/runtime/stack.go) | `read` |
| <a id="r11"></a>11 | kqueue(2), manual of macOS, also on every Mac with `man kqueue` [link](https://raw.githubusercontent.com/apple-oss-distributions/xnu/f6217f891ac0bb64f3d375211650a4c1ff8ca1ea/bsd/man/man2/kqueue.2) | `read` |
| <a id="r12"></a>12 | Linux 6.18, `include/uapi/linux/eventpoll.h` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/uapi/linux/eventpoll.h) | `read` |
| <a id="r13"></a>13 | Linux 6.18, `fs/eventpoll.c` and `kernel/sched/wait.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/fs/eventpoll.c) | `read` |
| <a id="r14"></a>14 | NGINX 1.29.4, `ngx_event_accept.c` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.29.4/src/event/ngx_event_accept.c) | `read` |
| <a id="r15"></a>15 | NGINX, `sendfile_max_chunk` [link](https://nginx.org/en/docs/http/ngx_http_core_module.html#sendfile_max_chunk) | `read` |
| <a id="r16"></a>16 | NGINX 1.29.4, `ngx_event_timer.h` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.29.4/src/event/ngx_event_timer.h) | `read` |
| <a id="r17"></a>17 | Node.js 26.4.0, `lib/internal/timers.js` [link](https://raw.githubusercontent.com/nodejs/node/v26.4.0/lib/internal/timers.js) | `read` |
| <a id="r18"></a>18 | Linux 6.18, `kernel/time/timer.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/kernel/time/timer.c) | `read` |
| <a id="r19"></a>19 | libuv, "Thread pool work scheduling" [link](https://docs.libuv.org/en/v1.x/threadpool.html) | `read` |
| <a id="r20"></a>20 | epoll_ctl(2), Linux manual, error `EPERM` [link](https://man7.org/linux/man-pages/man2/epoll_ctl.2.html) | `read` |
| <a id="r21"></a>21 | Node.js, "Don't Block the Event Loop (or the Worker Pool)" [link](https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop) | `read` |
| <a id="r22"></a>22 | Node.js, "Performance measurement APIs" [link](https://nodejs.org/api/perf_hooks.html) | `read` |
| <a id="r23"></a>23 | Python, "Developing with asyncio" [link](https://docs.python.org/3/library/asyncio-dev.html) | `read` |
| <a id="r24"></a>24 | Marek Majkowski (Cloudflare), "Why does one NGINX worker take all the load?", 23 October 2017 [link](https://blog.cloudflare.com/the-sad-state-of-linux-socket-balancing/) | `read` |
| <a id="r25"></a>25 | FreeBSD 4.1 Release Notes [link](https://www.freebsd.org/releases/4.1R/notes/) | `read` |
| <a id="r26"></a>26 | Robert Graham, "The C10M problem", 2013 [link](http://c10m.robertgraham.com/p/manifesto.html) | `read` |
| <a id="r27"></a>27 | realm-core, issue 4666, 5 May 2021 [link](https://github.com/realm/realm-core/issues/4666) | `read` |
| <a id="r28"></a>28 | Linus Torvalds, "pipe: make pipe writes always wake up readers", Linux commit 3a34b13a88ca, 30 July 2021 [link](https://github.com/torvalds/linux/commit/3a34b13a88caeb2800ab44a4918f230041b37dd9.patch) | `read` |
| <a id="r29"></a>29 | Brendan Humphreys (Canva), "Canva incident report: API Gateway outage", 20 December 2024 [link](https://canva.dev/blog/engineering/canva-incident-report-api-gateway-outage) | `read` |
| <a id="r30"></a>30 | NGINX, CHANGES, versions 1.11.3 and 1.21.6 [link](https://nginx.org/en/CHANGES) | `read` |
| <a id="r31"></a>31 | realm-core, commit 734ab0e, "Fix #4666 by draining pipe prior to writing to it", 26 May 2021 [link](https://github.com/realm/realm-core/commit/734ab0ef61270e735636aedbf22397fe396421ae.patch) | `read` |
