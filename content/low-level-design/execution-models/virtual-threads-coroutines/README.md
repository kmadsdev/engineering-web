<!-- HP-05.75 | deep | L -->
# Virtual Threads & Coroutines
`HP-05.75` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Execution Models · about 71 minutes

A virtual thread or a coroutine is a piece of work that can pause, pack up where it was, and make room for somebody else until its answer comes. That's how one computer keeps hundreds of thousands of conversations open with eight processor cores. After this page you can explain at dinner why waiting needs a box and not a desk, say what a million waiting tasks cost in five kinds of box, find out why a server with virtual threads stands still, and build a small scheduler of your own.

**Needs**: nothing for Level 1. For Level 2, [Event Loop](../event-loop/README.md) helps. **Leads to**: [Mutex](../../synchronization-primitives/mutex/README.md), [Event-Driven Servers](../../../networking/high-performance-servers/event-driven-servers/README.md), [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Eight Desks</a></td><td>Why eight people can sit in a full room while nobody reads</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">A Box on the Shelf</a></td><td>What a reader needs in order to leave the desk and come back</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Laptop on the Chain</a></td><td>Two readers whom the rule doesn't help</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Thursday</a></td><td>How four chains and one key stop a whole room</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">Virtual Threads & Coroutines</a></td><td>The same room inside a computer, and the nine words for it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 19 minutes</td></tr>
    <!-- Ways to Wait -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Ways to Wait</h3>
    <h8>One desk per visitor, a box in Java, a box in Python</h8></td>
    <td nowrap><code>WT-06</code></td><td><a href="#wt-06">Thread per Request</a></td><td>Why 200 threads are plenty on Monday and far too few on Tuesday</td></tr>
    <tr><td nowrap><code>WT-07</code></td><td><a href="#wt-07">Virtual Threads in Java</a></td><td>How the same code runs in a box without being rewritten</td></tr>
    <tr><td nowrap><code>WT-08</code></td><td><a href="#wt-08">async & await</a></td><td>How a function says itself where it may be paused</td></tr>
    <!-- What's in the Box -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>What's in the Box</h3>
    <h8>The two designs, and what each asks from you</h8></td>
    <td nowrap><code>BX-09</code></td><td><a href="#bx-09">Stackful & Stackless</a></td><td>Pack the whole desk, or only one sheet</td></tr>
    <tr><td nowrap><code>BX-10</code></td><td><a href="#bx-10">Cooperative & Preemptive</a></td><td>Who decides when somebody else gets the desk</td></tr>
    <tr><td nowrap><code>BX-11</code></td><td><a href="#bx-11">Function Coloring</a></td><td>Why one await changes all functions above it</td></tr>
    <!-- Rules for Many Tasks -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Rules for Many Tasks</h3>
    <h8>Three habits from the time of costly threads</h8></td>
    <td nowrap><code>RL-12</code></td><td><a href="#rl-12">One Task, One Virtual Thread</a></td><td>Why a pool of cheap things is a mistake</td></tr>
    <tr><td nowrap><code>RL-13</code></td><td><a href="#rl-13">Limits for What Stays Scarce</a></td><td>What four thousand cheap tasks do to ten connections</td></tr>
    <tr><td nowrap><code>RL-14</code></td><td><a href="#rl-14">Thread-Locals</a></td><td>A drawer in every desk, when there are thousands of them</td></tr>
    <tr><td nowrap><code>RL-15</code></td><td><a href="#rl-15">When to Take Which</a></td><td>Four questions before you decide</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 31 minutes</td></tr>
    <!-- Stackful, Step by Step -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Stackful, Step by Step</h3>
    <h8>From the call to the next carrier, and what's in the heap meanwhile</h8></td>
    <td nowrap><code>SM-16</code></td><td><a href="#sm-16">One Wait in Slow Motion</a></td><td>Adaeze's request on two carriers, with real times</td></tr>
    <tr><td nowrap><code>SM-17</code></td><td><a href="#sm-17">A Switch in 26 Instructions</a></td><td>How a program walks out of a function and into another one</td></tr>
    <tr><td nowrap><code>SM-18</code></td><td><a href="#sm-18">Adaeze's Box in Java</a></td><td>The bytes of a parked virtual thread, read out of the heap</td></tr>
    <tr><td nowrap><code>SM-19</code></td><td><a href="#sm-19">Deep Calls & Growing Stacks</a></td><td>What a box costs when the task is a hundred functions deep</td></tr>
    <!-- Stackless, Step by Step -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Stackless, Step by Step</h3>
    <h8>One sheet of paper instead of the whole desk</h8></td>
    <td nowrap><code>SL-20</code></td><td><a href="#sl-20">A Paused Python Function</a></td><td>What yield leaves behind, and why the idea is from the time of tape</td></tr>
    <tr><td nowrap><code>SL-21</code></td><td><a href="#sl-21">A C++ Frame, Byte by Byte</a></td><td>How small a box can be, and when there's none at all</td></tr>
    <tr><td nowrap><code>SL-22</code></td><td><a href="#sl-22">Futures in Rust, Continuations in Kotlin</a></td><td>Two languages with the same sheet and different owners</td></tr>
    <!-- What It Costs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>What It Costs</h3>
    <h8>Bytes and nanoseconds on one computer</h8></td>
    <td nowrap><code>CO-23</code></td><td><a href="#co-23">Memory per Waiting Task, Measured</a></td><td>Seven kinds of box, from 10,000 to a million of them</td></tr>
    <tr><td nowrap><code>CO-24</code></td><td><a href="#co-24">The Time of a Switch, Measured</a></td><td>From 1 ns to 3 µs, and why it matters less than you'd think</td></tr>
    <!-- When the Box Won't Close -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>When the Box Won't Close</h3>
    <h8>Chains, hidden waits, and the picture of a standstill</h8></td>
    <td nowrap><code>PN-25</code></td><td><a href="#pn-25">What Still Pins in Java 26</a></td><td>Six ways to spend 100 ms, tried with 64 tasks on 8 carriers</td></tr>
    <tr><td nowrap><code>PN-26</code></td><td><a href="#pn-26">Waits That Hide</a></td><td>Files, names of servers, and full disks</td></tr>
    <tr><td nowrap><code>PN-27</code></td><td><a href="#pn-27">A Dump of Thursday</a></td><td>How to find the key when everything stands still</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two who found chains, one who said no</h8></td>
    <td nowrap><code>RC-28</code></td><td><a href="#rc-28">Netflix: Where Is the Lock? (2024)</a></td><td>Thursday in production, and six threads that wait for one lock</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">JEP 491: The Chain Comes Off (2025)</a></td><td>Why synchronized pinned at all, and what had to change</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">Open Liberty: No, Thank You (2024)</a></td><td>A team that measured, and kept its thread pool</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From 22 lines to a room with several desks</h8></td>
    <td nowrap><code>BY-31</code></td><td><a href="#by-31">Scheduler in Four Steps</a></td><td>Take turns, wait, use several threads, understand await</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Every Small Room, and Two Bad Ones</a></td><td>Prove the scheduler with 54,241 cases, then break it twice</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">A Million Boxes</a></td><td>How long it takes to pack them, on a real clock</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Exercises</a></td><td>Four tasks with answers that have run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-35</code></td><td><a href="#rf-35">What People Get Wrong</a></td><td>Nine sentences that are heard often</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Formulas & Glossary</a></td><td>The sums of the page, and its words</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
An old library, eight desks, and a rule about boxes. No computer needed.

<a id="id-01"></a>
## `ID-01` Eight Desks
<!-- The Idea | A scene | Why eight people can sit in a full room while nobody reads -->
The reading room of an old library has eight desks. Whoever wants to read an old book fills in a slip, and somebody goes down to the cellar for it. That takes twenty minutes.

![A long reading room with two rows of wooden tables, white lamps on them and shelves up to the ceiling. Nobody sits at the tables](./figures/reading-room.jpg)
*Figure 1: Desks, lamps, quiet, and always too few places. The main reading room of the university library in Graz, 2003. Photo: Dr. Marcus Gossler, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), [source](https://commons.wikimedia.org/wiki/File:Graz_University-Library_reading-room.jpg). Scaled down.*

A visit goes like this: five minutes at the desk to find out which book you need, twenty minutes for the way to the cellar, five more minutes with the book. In the old days you kept your desk the whole time. Where else would you have put your notes?

So on a busy afternoon eight people sit at eight desks and look at the ceiling. The queue reaches down to the street. In the four hours that the room is open, 64 readers get through.

![Eight desks seen from the front. At six of them people wait for a book, at two somebody reads. At the door stands a queue](./figures/kept.svg)
*Figure 2: Every desk is taken, and most of the time nobody works at them. A visitor needs a desk for 10 minutes and keeps it for 30.*

More desks would help, but a desk costs a room, a lamp and heating. There's something much cheaper.

<a id="id-02"></a>
## `ID-02` A Box on the Shelf
<!-- The Idea |  | What a reader needs in order to leave the desk and come back -->
Ms. Paszkowska, who runs the room, puts up a shelf with empty boxes, and a rule: **whoever waits for a book leaves the desk.** Notes, pencil and bookmark go into a box, the name goes on it, and the box goes on the shelf. When the book comes, any free desk will do.

![Four pictures. Adaeze reads page 118 at desk 1. She packs her notes and the bookmark into a box. Bruno sits down at desk 1 while she waits. Her book has come, and she goes on at desk 2 on page 118](./figures/box.svg)
*Figure 3: Adaeze goes on at another desk, in the middle of the sentence, because everything that she needs came with the box.*

Adaeze asks for two books that afternoon, works at three different desks, and hardly notices. And the same eight desks now serve 184 readers instead of 64, nearly three times as many. Nobody reads faster, and nobody's book comes sooner. The desks are simply no longer used for waiting.

The price is a shelf. On that afternoon at most 32 boxes stand on it at the same time. If the way to the cellar took ten hours instead of twenty minutes, it would be many more boxes, but still only eight desks. **Waiting doesn't need a desk. It needs a place for "where was I?"**

<a id="id-03"></a>
## `ID-03` The Laptop on the Chain
<!-- The Idea |  | Two readers whom the rule doesn't help -->
Severin has chained his laptop to the desk, for fear of thieves. He asks for a book like everybody else. But when it's time to pack, he can't: the laptop doesn't go into the box, and he won't leave it alone. So he stays and looks at the ceiling, as in the old days.

![Two pictures. Severin has asked for a book and can't leave the desk because his laptop is chained to it. In the second picture a visitor asks for the desk, and Severin says that he's only waiting](./figures/chain.svg)
*Figure 4: One chain, one desk less. With eight desks that's a pity, but the room still works.*

Bruno is another case. One day he comes with a thick novel and reads for four hours. He never waits for the cellar, so he never packs, and that's his good right. The others have one desk less, and seven that work as before. The rule makes room where people wait. It doesn't help against people who work, and Ms. Paszkowska doesn't tap anybody on the shoulder.

<a id="id-04"></a>
## `ID-04` Thursday
<!-- The Idea |  | How four chains and one key stop a whole room -->
On Thursday the painters are in, and only four desks are open. There's also a cabinet with old maps, and it has one key.

Emeka comes first. He takes the key, needs one more book for his map, packs his box like a good reader, and stands by the shelf. The key is in his pocket. Then four people with chained laptops sit down at the four desks: Severin, Dagny, Milo and Pilar. After a while each of them needs the map cabinet. The key is gone, so they wait for it, at their desks, because of the chains.

Emeka's book comes. He needs five minutes at a desk, then he'll bring the key back.

![Four people sit at four desks, each with a laptop on a chain, and each wants the key. Emeka stands on the right with the key and a box and asks for a desk. Behind him waits a queue](./figures/thursday.svg)
*Figure 5: The four wait for the key. The key waits for a desk. The desks wait for the four.*

Nobody does anything wrong here, and nothing moves any more. The queue at the door grows, and it has nothing to do with maps. A visitor who asks "What's everybody busy with?" gets a strange answer: with nothing.

Without the chains the same Thursday is harmless:

![Three pictures. The four have put their boxes on the shelf and the desks are empty. Emeka sits down with his map. He gives the key to Severin](./figures/thursday-cure.svg)
*Figure 6: Whoever waits for the key can wait in a box as well. Then there's always a desk for the one who has it.*

<a id="id-05"></a>
## `ID-05` Virtual Threads & Coroutines
<!-- The Idea |  | The same room inside a computer, and the nine words for it -->
Now take a web shop. You open a page, and the shop's computer has to ask another one for the price. For the computer that's a trip to the cellar: it has a few thousandths of a second of work, and then it waits much longer for the answer. In the meantime four thousand other visitors want something too.

The computer has a small number of places where work gets done, and each of them costs memory. If every visitor keeps one of them while waiting, they run out. So a modern program packs the box: it notes in a small piece of memory where it was, gives the place to the next visitor, and goes on when the answer is there.

![On the left thousands of visitors. In the middle a shelf with thousands of small boxes, each of them a waiting visitor. On the right eight places where work gets done](./figures/computer.svg)
*Figure 7: Thousands wait, eight work. A box is a few hundred to a few thousand letters long, and a place usually costs many times as much.*

| Word | In the reading room | What it means |
|---|---|---|
| Task | a reader's visit | one piece of work, such as answering one visitor of a website |
| Thread | a desk | a place where work gets done. The computer's own ones are few and costly |
| Saved state | the box | the notes of a paused task: where it was, and what it had in hand |
| Virtual thread, coroutine | a reader who follows the rule | a task that can leave its place while it waits |
| Scheduler | Ms. Paszkowska | the part of the program that says who goes on next, and where |
| Pinned | the laptop on the chain | a task that waits and can't leave its place |
| Long computation | Bruno's novel | work without a pause. It keeps its place too, and rightly |
| Lock | the key to the map cabinet | something that only one task may have at a time |
| Deadlock | Thursday | everybody waits for somebody who waits too |

**Where the picture stops being true.** On a real Thursday somebody looks round and says: "Emeka, give me the key, I'll be quick." Programs don't look round. This room stands still until somebody restarts it. Packing a box takes a reader a minute, and a computer less than a millionth of a second, so it packs even for short waits. And in some systems Ms. Paszkowska does tap people on the shoulder. Level 2 says in which.

**Where you've met it.** When you write in a chat, the server at the other end keeps a line open to you for hours, and nearly all of that time nothing happens. It holds many thousands of such lines, and each is a box on a shelf or something very much like it.

**In one breath.** Most of what computers do for us is waiting for an answer from somewhere else. If each waiting job keeps its place, a few are enough to fill the house, so the job packs its notes into a small box and frees the place for others. It works as long as everybody can pack, and it stops when those who can't leave are waiting for the one who can't get in.

What exactly goes into the box? And if boxes are so cheap, what happens when four thousand of them come back at the same moment?

# Level 2: How it works
The library now has a website. Every visitor's **request** (a message that wants an answer) becomes a task on a server. It computes, asks the slow computer in the cellar, waits, and computes again. The words for this level:

- **Core**: the part of a processor that does the computing. This server has eight, so at most eight tasks compute at the same moment.
- **Kernel**: the inner part of the operating system. It decides which thread runs on which core.
- **Kernel thread**: a thread that the kernel knows. Java calls it a **platform thread**. This is the desk.
- **Carrier**: a kernel thread that virtual threads take turns on. To **mount** means to sit down at it, to **unmount** to leave it, to **park** to pause until somebody says "go on".
- **Function call, frame, stack**: when a function calls another one, its own variables and the place to return to stay behind in a **frame**. The frames of a thread lie on top of each other in its **stack**. This is what has to go into the box.
- **Heap**: the memory for everything that lives longer than a function call. This is the shelf.
- **[Thread pool](../../concurrency-patterns/thread-pool-pattern/README.md)**: a fixed number of threads that are made once and shared by all requests. Whoever gets none waits in a line.
- **Event loop**: one single thread that takes the first task in the queue, runs it until it has to wait, and takes the next one, forever. If nobody can go on, it sleeps until the kernel reports an answer. It's a reading room with one desk, and [Event Loop](../event-loop/README.md) tells the rest.
- **Blocking call**: a function that returns only when the answer is there, such as "read from the network".
- **Library**, from here on: ready-made code that others wrote and your program calls. Not the reading room.
- **ms**, **µs**, **ns**: a thousandth, a millionth and a billionth of a second. **KB**, **MB**: a thousand and a million bytes.

![Tasks that may go on stand in a queue. The scheduler puts them on eight carriers, which are kernel threads, and the kernel puts those on eight cores. A task that waits goes into the heap, and back into the queue when its answer comes](./figures/parts.svg)
*Figure 8: Two schedulers on top of each other. The kernel knows only the eight carriers. The thousands of tasks are the program's own business.*

The way of one request:

1. A request comes in. The program makes a new virtual thread for it and puts it into the queue.
2. A carrier is free and mounts it. It computes for 5 ms.
3. It asks the cellar and calls "read the answer". There's none yet.
4. Java's own code under this call notes at a **poller**, a helper thread that asks the kernel for news, "wake me when something arrives on this connection". Then it parks the virtual thread: its frames move into the heap.
5. The carrier takes the next task from the queue. The kernel notices nothing of all this.
6. After 20 ms the answer comes. The kernel tells the poller, and that one puts the virtual thread back into the queue.
7. Any free carrier mounts it, and "read the answer" returns, as if it had simply taken 20 ms.

## Reference service
| Parameter | Value | Origin |
|---|---|---|
| Requests | 400 a second | set |
| Work per request | 5 ms before the question to the cellar, 5 ms after it | set |
| The cellar's answer | 20 ms on a normal day, 10 s on a slow one | set |
| Cores and carriers | 8. They're busy to 400 × 10 ms / 8 = 50 % | set, calc |
| Classic setup | 200 threads, the default of the web server Tomcat [[1]](#r1) | set |
| Database behind it | 10 connections, 5 ms for each question. Whoever gets no connection within 1 s gives up | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. A minute in the reading room has become a millisecond: 5 to read, 20 for the cellar, 5 to read.

<a id="wt-06"></a>
## `WT-06` Thread per Request
<!-- Ways to Wait | One desk per visitor, a box in Java, a box in Python | Why 200 threads are plenty on Monday and far too few on Tuesday -->
The simplest server gives every request a thread of its own until the answer is out: the old reading room. It's easy to write and to read, because each request is one story from top to bottom.

How many threads does it need? By [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md) it's the rate times the time that each request stays: 400/s × 30 ms = 12. With 200 threads there's plenty of room. Then comes a slow day, and the cellar answers after 10 s: 400/s × 10.01 s = 4,004 requests are inside at the same time, and only 200 of them have a thread.

```text
$ python3 sums.py pool
  the answer    200 threads  virtual threads   waiting at 400/s
       20 ms          800/s            800/s                  8
      100 ms          800/s            800/s                 40
      490 ms          400/s            800/s                196
    1,000 ms          198/s            800/s                400
   10,000 ms           20/s            800/s              4,000
```

![Two curves on logarithmic axes. With 200 threads the server can finish 800 requests a second until the answer takes about a quarter of a second, falls below the 400 that arrive at 490 ms, and does 20 at 10 seconds. With virtual threads it stays at 800](./figures/slowday.svg)
*Figure 9: The processor could do 800 requests a second all day. At an answer of 490 ms the 200 threads fall below the 400 that arrive, and from then on a line grows. The curve for virtual threads assumes that no other limit is reached, such as open files or connections. Computed by sums.py.*

At 10 s it's 200 / 10.01 = 20 requests a second. The other 380 wait outside or are turned away, 95 of 100, and the processor has nearly nothing to do.

**Why not 4,000 threads?** That would work here. A waiting thread took about 54 KB in Java when we measured it, so 4,000 take some 215 MB. The trouble is that you must guess the number before the slow day comes, and that it ends somewhere: this Mac allows 16,384 threads per process. Virtual threads take away the guessing, and they move the end by a factor of ten to a hundred.

Sources: [[1]](#r1)

<a id="wt-07"></a>
## `WT-07` Virtual Threads in Java
<!-- Ways to Wait |  | How the same code runs in a box without being rewritten -->
Java's answer is a second kind of thread. It's used exactly like the first, but it's made by Java and not by the kernel, and it packs its box whenever it has to wait. They came as a finished feature with Java 21 in September 2023 [[2]](#r2)[[26]](#r26). One bad chain was left, and Java 24 took it off. This page runs Java 26.

```java
Thread.ofVirtual().name("adaeze").start(() -> handle(request));     // one

try (var tasks = Executors.newVirtualThreadPerTaskExecutor()) {     // one for each task
    for (var request : requests) tasks.submit(() -> handle(request));
}                                                                   // waits here until all are done
```

`handle` stays as it was: it calls `read`, `Thread.sleep` or `lock.lock()`, and Java parks the virtual thread inside of them. Here are 10,000 tasks that each wait 100 ms:

```text
$ python3 many.py
200 platform threads:       5407 ms
a virtual thread per task:  115 ms
```

200 threads need 10,000 / 200 = 50 rounds of 100 ms, so 5 s at least. With a virtual thread for each task they all wait at the same time.

**They aren't faster threads.** They run the same code at the same speed on the same cores. Java's designers say it themselves: they exist to provide scale, not speed [[2]](#r2). If your tasks compute instead of waiting, nothing is gained.

| Setting | Default in Java 26 | Meaning |
|---|---|---|
| `jdk.virtualThreadScheduler.parallelism` | number of cores | how many carriers there are |
| `jdk.virtualThreadScheduler.maxPoolSize` | 256, or the parallelism if that's larger | how many there may be for a while, when a few calls block a carrier |

Extra carriers don't come whenever something blocks, but only where Java's own code asks for one before the call: [PN-26](#pn-26) has an example of each kind. Both settings are given when the program is started, as in `java -Djdk.virtualThreadScheduler.parallelism=4 Shop` [[3]](#r3). Nearly nobody has to.

Sources: [[2]](#r2)[[3]](#r3)[[26]](#r26)

<a id="wt-08"></a>
## `WT-08` async & await
<!-- Ways to Wait |  | How a function says itself where it may be paused -->
The other way is to let the programmer mark the places at which a function may leave the desk. Such a function is a **coroutine**. In Python, JavaScript, C# and Rust the word for it is `await`, in Kotlin it's the keyword `suspend` on the function.

```python
async def handle(request):            # may be paused
    question = prepare(request)       # 5 ms, keeps the desk
    book = await cellar(question)     # box on the shelf, others go on
    return answer(book)               # 5 ms
```

| Language | Start a task | Wait for 20 ms in it | Who runs them |
|---|---|---|---|
| Java 21+ | `Thread.startVirtualThread(task)` | `Thread.sleep(20)` | carriers, one per core |
| Go | `go task()` | `time.Sleep(20 * time.Millisecond)` | one thread per core |
| Kotlin | `launch { task() }` | `delay(20)` | depends on the dispatcher: one thread, or a pool |
| Rust with Tokio | `tokio::spawn(task())` | `sleep(Duration::from_millis(20)).await` | one thread per core, or a single one if you ask for it |
| Python | `asyncio.create_task(task())` | `await asyncio.sleep(0.02)` | one thread, an event loop |
| JavaScript | `task()` | `await new Promise(r => setTimeout(r, 20))` | one thread, an event loop |

(Java, Python and Node run on the computer of this page. The lines for Go, Kotlin and Rust follow their manuals.)

The last column is a decision of its own. With one thread, two tasks never run at the same moment, and between two `await`s nobody else touches your data. With several, you need locks as with any thread. The coordination of several results in [Futures & Async/Await](../futures-async-await/README.md).

<a id="bx-09"></a>
## `BX-09` Stackful & Stackless
<!-- What's in the Box | The two designs, and what each asks from you | Pack the whole desk, or only one sheet -->
There are two ways to pack. **Stackful**: take everything that lies on the desk, whatever it is. **Stackless**: agree beforehand on one sheet with a line for each thing that will be needed, and leave the rest.

![On the left a stack with four frames, handle, load, query and read. All four are copied into the box as they are. On the right each async function has a small object of its own with its variables and the number of its pause, and they're linked](./figures/stackful.svg)
*Figure 10: Four functions deep in both cases. Stackful, any function can wait, also one that knows nothing about it. Stackless, each function in the chain is a small object, and has to be written for it.*

| | Stackful | Stackless |
|---|---|---|
| Examples | Java's virtual threads, Go's goroutines, Lua | `async` in Python, JavaScript, C#, Rust, C++, Kotlin |
| In the box | the frames of all functions that are open | one record per open `async` function |
| Size | grows with the depth of the calls | known to the compiler, often tens to hundreds of bytes |
| Who may pause | any function, also an old library | only a function that's marked for it |
| Needs | a language that can move or grow stacks | a compiler that cuts a function into pieces |
| Calls into C code | troublesome: C's frames can't be packed | no problem while it runs, but it can't pause inside C |

Neither is the modern one and the other the old one. Rust and C++ chose stackless, because a box must cost nothing that the programmer doesn't see. Java chose stackful, because millions of lines of existing code should profit without being rewritten.

Sources: Lua [[27]](#r27), C# [[28]](#r28)

<a id="bx-10"></a>
## `BX-10` Cooperative & Preemptive
<!-- What's in the Box |  | Who decides when somebody else gets the desk -->
What about Bruno, who reads for four hours? That depends on who decides about the desk.

- **Cooperative**: the task itself gives it up, at a wait or an `await`. Nobody can take it away.
- **Preemptive**: somebody else interrupts it when its time is over, wherever it is.

| System | Leaves the desk when it waits | Can be interrupted while it computes |
|---|---|---|
| Kernel threads | yes | yes, by a clock, many times a second |
| Go | yes | yes, since version 1.14 of 2020, also in a loop without calls [[4]](#r4) |
| Java's virtual threads | yes, without your asking | no. "The scheduler does not currently implement time sharing" [[2]](#r2) |
| Python, JavaScript, Kotlin, Rust, C++ | only at an `await` or a suspending call | no |

So a computing task of 240 ms keeps a carrier for 240 ms. With eight carriers that's a pity. With one thread everybody waits, and it's worth cutting the work into pieces or giving it to other threads: [Event Loop, BL-09](../event-loop/README.md#bl-09) does both.

For a service whose requests mostly compute, take kernel threads, about as many as there are cores.

Sources: [[2]](#r2)[[4]](#r4)

<a id="bx-11"></a>
## `BX-11` Function Coloring
<!-- What's in the Box |  | Why one await changes all functions above it -->
In 2015 Bob Nystrom gave this problem its name in an essay [[5]](#r5). Imagine that every function is either blue or red. Blue ones are ordinary. Red ones may pause. A red function can call a blue one, but a blue one can't call a red one, because it can't wait for it. In real life red is `async`.

```mermaid
flowchart LR
    A["show_page()<br/>becomes async"] --> B["total()<br/>becomes async"]
    B --> C["price()<br/>asks a server now"]
    B --> D["add_tax()<br/>stays as it is"]
    T["nightly_report()<br/>becomes async"] --> B
```
*Figure 11: Only `price` has something to wait for. But everybody above it has to wait for its result, so the color climbs up to the start of the program.*

What happens if you forget one? Here are the same three functions with and without the color:

```python
async def price(book):
    await asyncio.sleep(0)                      # asks another server
    return 40


def total(books):                               # an ordinary function
    return sum(price(b) for b in books)


async def total_async(books):                   # the same, repainted
    return sum([await price(b) for b in books])

```

```text
$ python3 colors.py
price('atlas') gives a coroutine
total(): unsupported operand type(s) for +: 'int' and 'coroutine'
total_async(): 80
```

The first line is the reason: a call of an async function doesn't run it, it only makes the box. The ordinary `total` then tries to add boxes.

- **It costs work when you change an old program.** Every caller of a repainted function is repainted, and libraries often exist twice, once in each color.
- **It also tells you something.** Every `await` marks a place at which others may have changed your data. In a stackful system that isn't visible.
- **Java and Go have only one color.** The price is under the hood: every blocking call of the standard library had to learn to park, and what hadn't learned it yet was the chain on Severin's laptop.

Sources: [[5]](#r5)

<a id="rl-12"></a>
## `RL-12` One Task, One Virtual Thread
<!-- Rules for Many Tasks | Three habits from the time of costly threads | Why a pool of cheap things is a mistake -->
You keep eight desks and share them, because desks are costly. Nobody shares cardboard boxes. So don't put virtual threads into a pool: **make a new one for each task, and throw it away.** Java's own text says that they should never be pooled [[2]](#r2).

```java
Executors.newFixedThreadPool(200, Thread.ofVirtual().factory());    // no: 200 boxes, and the line is back
Executors.newVirtualThreadPerTaskExecutor();                        // yes
```

The first line compiles, runs, and quietly brings back the slow day of [WT-06](#wt-06): only 200 requests can wait at the same time.

But an old pool did a second thing that nobody had ordered. It let at most 200 requests through to whatever lies behind the server. That protection goes when the pool goes.

Sources: [[2]](#r2)

<a id="rl-13"></a>
## `RL-13` Limits for What Stays Scarce
<!-- Rules for Many Tasks |  | What four thousand cheap tasks do to ten connections -->
On the worst slow day the cellar stops answering for 10 s and then answers all questions at once. 4,000 boxes come back to life within a moment. Suppose that each task now writes one line into the database before it does anything else, as an extra to the reference service. For that it needs a **connection**, an open line to the database. Each costs memory and a process or thread at the other end, so there are only ten. They lie in a **connection pool**, and a task takes one, asks, and puts it back. Whoever gets none within a second gives up with an error.

Ten connections with 5 ms each do 2,000 questions a second. Before the 2,000th in line come 199 full groups of ten, so it waits for 199 × 5 ms = 995 ms and is served. The next ten come just in time. All behind them, nearly half, fail:

![The waiting time against the place in the line. It climbs in a straight line from 0 to 2 seconds at place 4,000. At a second lies the patience of the pool, which is reached at place 2,010](./figures/database.svg)
*Figure 12: Every ten places cost 5 ms more. With the old 200 threads the last in line waited for 95 ms. Computed by sums.py.*

The same with real virtual threads, and with two kinds of door in front of the pool. A **semaphore** is a counter with a line: it lets a set number in and makes the others wait, or sends them away.

```text
$ python3 database.py
all run to the pool                  1413 served, 2587 errors after 1 s,    0 turned away at once, done after 1.2 s
a door for 10, waits without limit   4000 served,    0 errors after 1 s,    0 turned away at once, done after 2.5 s
a door for 100, no waiting outside    110 served,    0 errors after 1 s, 3890 turned away at once, done after 0.1 s
```

A sleep of 5 ms takes about 7 on this computer, so even fewer are served here than in the calculation. ("Errors" waited a second for a connection in vain. "Turned away" were stopped at the door and didn't wait at all. A semaphore stands in for the pool, no real database was asked.)

- **No door**: thousands of errors, although the database worked the whole time without a pause. The wave is the danger, not the slowness: answers that simply take 10 s each come back at 400 a second, a fifth of what the database can do.
- **A door that lets ten in and makes the others wait**: no errors, and the last one still waits for more than two seconds. The work isn't less, only the line has moved to a place without a time limit. That's right for a night's report, and wrong for a visitor who has gone after a second.
- **A door for 100 that sends the others away**: whoever gets in is served quickly, the others hear "no" at once and can come back later. That's right for visitors, but here it turns away most of a wave that would have been over after about three seconds.

```java
static final Semaphore door = new Semaphore(100);

if (!door.tryAcquire()) return tooBusy();       // or tryAcquire(200, MILLISECONDS)
try { return askTheDatabase(); } finally { door.release(); }
```

**The database isn't the only scarce thing.** Each of the 4,000 also holds its visitor's connection and one to the cellar. Look up the limit for open files, the limits of your HTTP client and those of the web server, give every call to the cellar a time limit, and decide how many may be out at once.

**The most common accident**: a task takes a connection first and then waits for the cellar with it. Then ten slow answers block the database for everybody. Ask the cellar first, take the connection after that, give it back at once.

<a id="rl-14"></a>
## `RL-14` Thread-Locals
<!-- Rules for Many Tasks |  | A drawer in every desk, when there are thousands of them -->
Every thread has a drawer: with a **thread-local variable** each thread sees its own value. Old libraries use it for things that are costly to make, such as a buffer of 64 KB, which the 200 threads of a pool then use again and again.

- With 200 threads: 200 × 64 KB = 12.8 MB, made once.
- With 4,000 virtual threads: 4,000 × 64 KB = 256 MB, made for each request, and never used a second time.

It still works, which is why it's easily overlooked. Look for `ThreadLocal` in libraries before you switch, and share costly things through a small pool of their own. For the other use, handing something like the user's name down through many functions, Java 25 has **scoped values**: they can't be changed on the way, and they end with the block that set them [[6]](#r6).

Sources: [[2]](#r2)[[6]](#r6)

<a id="rl-15"></a>
## `RL-15` When to Take Which
<!-- Rules for Many Tasks |  | Four questions before you decide -->
```mermaid
flowchart TB
    A{"Do the tasks<br/>mostly wait?"} -->|"no, they compute"| K["Kernel threads,<br/>one per core"]
    A -->|yes| B{"More than about<br/>1,000 at once?"}
    B -->|no| P["A thread pool.<br/>It's enough"]
    B -->|yes| C{"What does your<br/>language offer?"}
    C -->|"Java 24+, Go"| V["Virtual threads,<br/>goroutines"]
    C -->|"Python, Node, Rust,<br/>C#, Kotlin"| S["async / await"]
```
*Figure 13: The second question saves the most work. A pool of 200 threads that never fills up has no problem to solve.*

| Your case | Take | Because |
|---|---|---|
| a Java service that asks other services and a database | virtual threads, with a door before the database | the code stays as it is |
| the same on Java 21 to 23 | virtual threads too, but look for waits inside `synchronized` first, Java's built-in lock | those versions still have the chain, see [RC-29](#rc-29) |
| a chat server with 100,000 open lines in Python or Node | async | a box is about a kilobyte |
| pictures are made smaller, 100 ms each | a pool with one thread per core | nobody waits |
| a small device with 64 KB of memory | stackless coroutines in C++ or Rust | the size of the box is known before the program runs |
| a driver in C that blocks inside | a small pool of kernel threads just for it | its frames can't be packed, see [PN-25](#pn-25) |

All that is decided from outside. But how does a program walk away from the middle of a function, and come back into it on another processor core? And what did Thursday look like in a real server?

# Level 3: Under the hood
One wait, followed from carrier to carrier. Then the boxes are opened: a Java stack in the heap, a paused Python function, a C++ frame of 32 bytes. After that the bill for a million of them, the chains that are left in Java 26, and three teams that found out the hard way.

**Words of this level.** **Register**: one of the few dozen storage places inside a core, where all computing happens. **Stack pointer**: the register that holds the address of the stack's end. **Hexadecimal**: a way to write numbers in which one digit stands for four bits, so `76` is 7 × 16 + 6 = 118. **Interpreter**: the part of Java that runs a function that isn't translated into machine code yet. **Monitor**: the lock that belongs to every Java object, and that `synchronized` takes. **Mutex**: a lock in general. **JDK**: the Java software itself, in numbered versions. **JFR**: the JDK's built-in recorder of events.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | the computer used |
| Versions | Java 26.0.1, Python 3.15.3, Node.js 26.14.0, Apple clang with `-O2` | the versions used |
| Carriers | set for each program: 1, 2, 4 or 8 | set |
| Memory page | 16,384 bytes on this Mac, 4,096 on most Linux servers | the computer used |
| Threads per process | 16,384 (`sysctl kern.num_taskthreads`) | the computer used |

Go, Rust and Kotlin weren't run here. What's said about them rests on their own documents and source code. All measurements took place between other programs' work, so times are the fastest of several rounds.

<a id="sm-16"></a>
## `SM-16` One Wait in Slow Motion
<!-- Stackful, Step by Step | From the call to the next carrier, and what's in the heap meanwhile | Adaeze's request on two carriers, with real times -->
Adaeze comes back as a request, and the two desks of her comic are two carriers. Chiara's request is computing on the second one. This is a real run in Java, with 1 ms for each minute:

```text
$ python3 wait.py
  0.0 ms  carrier 1  Adaeze   starts, page 118
  1.0 ms  carrier 2  Chiara   is reading
  5.0 ms  carrier 1  Adaeze   asks the cellar and waits
  5.2 ms  carrier 1  Bruno    sits down at the free desk
 22.0 ms  carrier 2  Chiara   is done
 25.0 ms                      the book is here
 25.1 ms  carrier 2  Adaeze   goes on, page 118
 30.0 ms  carrier 2  Adaeze   is done
```

![Slow motion of one wait. Adaeze runs on carrier 1. At 5 ms her frames are copied into the heap, and Bruno is mounted on carrier 1. At 25 ms her answer comes and she's put into the queue. Carrier 2 is free, her frames are copied back onto its stack, and she goes on](./figures/wait.svg)
*Figure 14: Watch the box. For 20 ms it's all that's left of Adaeze, and no thread knows her. Times from the run above, sizes from [SM-18](#sm-18).*

| Time | In the reading room | In Java |
|---:|---|---|
| 0 ms | Adaeze sits down at desk 1 | `mount`: carrier 1 runs her virtual thread |
| 5 ms | she asks for a book and packs | `park`: her frames are copied into a heap object, her state becomes `PARKED` |
| 5.2 ms | Bruno takes desk 1 | carrier 1 takes the next task from its queue |
| 22 ms | Chiara leaves desk 2 | carrier 2 looks for work and finds none |
| 25 ms | the book is here | `unpark`: Adaeze's virtual thread is put into the queue |
| 25.1 ms | she sits down at desk 2, on page 118 | carrier 2 was asleep and is woken by the kernel. The frames are copied onto its stack |
| 30 ms | she's done | the virtual thread ends, and its box becomes garbage |

The two gaps, after 5 ms and after 25 ms, aren't the box. Copying takes less than a microsecond, as [CO-24](#co-24) shows. The second one contains the way of waking a sleeping kernel thread. What fills the first one we didn't take apart: this program has run only a few times when it's printed, and writing down the line takes time too. On a busy server the carriers don't sleep, and there the gap is the line in front of them.

**Who says "go on"?** In this program another thread calls `unpark`. For a socket it's the **poller**: before parking, Java notes the connection and the virtual thread in the poller's table, and hands the connection to the kernel's `epoll` or `kqueue`. When something arrives, the poller finds the thread in its table and calls `unpark` [[25]](#r25). Go has the same under the name netpoller. How `epoll` works is in [Event-Driven Servers](../../../networking/high-performance-servers/event-driven-servers/README.md#mo-05). And the queue is really several: Java's scheduler is a `ForkJoinPool` with a queue per carrier, first come, first served, and a carrier without work takes some from another's queue [[2]](#r2).

One thing the reader of the code never sees: `Thread.currentThread()` says "Adaeze" before and after, although another kernel thread is running. A library in C that asks the kernel for the number of its thread gets two different answers.

Sources: [[2]](#r2)[[3]](#r3)[[25]](#r25)

<a id="sm-17"></a>
## `SM-17` A Switch in 26 Instructions
<!-- Stackful, Step by Step |  | How a program walks out of a function and into another one -->
How does a processor leave a function in the middle? It never knows that it does. A running function is a set of registers and a stack, and whoever exchanges both has exchanged the function. This is a complete switch between two tasks for an Arm processor:

```cpp
// --- 1. a switch of our own: save 20 registers, change the stack, load 20 registers
extern "C" void swap(void **save, void *load);
asm(R"(
.globl _swap
.p2align 2
_swap:
    sub  sp, sp, #160
    stp  x19, x20, [sp, #0]
    stp  x21, x22, [sp, #16]
    stp  x23, x24, [sp, #32]
    stp  x25, x26, [sp, #48]
    stp  x27, x28, [sp, #64]
    stp  x29, x30, [sp, #80]
    stp  d8,  d9,  [sp, #96]
    stp  d10, d11, [sp, #112]
    stp  d12, d13, [sp, #128]
    stp  d14, d15, [sp, #144]
    mov  x9, sp
    str  x9, [x0]
    mov  sp, x1
    ldp  x19, x20, [sp, #0]
    ldp  x21, x22, [sp, #16]
    ldp  x23, x24, [sp, #32]
    ldp  x25, x26, [sp, #48]
    ldp  x27, x28, [sp, #64]
    ldp  x29, x30, [sp, #80]
    ldp  d8,  d9,  [sp, #96]
    ldp  d10, d11, [sp, #112]
    ldp  d12, d13, [sp, #128]
    ldp  d14, d15, [sp, #144]
    add  sp, sp, #160
    ret
)");
```

- **`stp` and `str` pack.** They put 20 registers onto the task's own stack, 160 bytes, and note the stack's address in `*save`. That address is now the whole box: everything else already lies on the stack.
- **`mov sp, x1` is the change of the desk.** Before this line the processor works on one stack, after it on another.
- **`ldp` unpacks, and `ret` goes on.** `ret` jumps to the address in register `x30`, and that has just been loaded from the other stack. So this function is entered by one task and left by another.

Why only 20 registers, when an Arm core has 31 general ones and 32 for floating point? The switch is a function call, and by the rules for calls on Arm the caller has already saved everything else that it still needs [[7]](#r7). The kernel interrupts at any instruction, so it must save all of them, and it has to be entered and left. Our swap takes 16.0 ns, a change between two kernel threads in the test of [CO-24](#co-24) 1,900 to 3,000. But that test contains more than the registers: one thread has to wake the other, which mostly sleeps on another core.

A task with this switch still needs a stack of its own, reserved in full from the start. Where to get a million of them is the question that Java and Go answer differently.

Sources: [[7]](#r7)

<a id="sm-18"></a>
## `SM-18` Adaeze's Box in Java
<!-- Stackful, Step by Step |  | The bytes of a parked virtual thread, read out of the heap -->
Java doesn't give a virtual thread a stack. It runs on the stack of its carrier, and when it parks, its frames are copied into an ordinary heap object of the class `StackChunk`. The next program opens that object while Adaeze waits, and prints the frame of her function `handler(long page)`. (The addresses are others in each run, here and in the next programs.)

```text
$ python3 wait.py box
jdk.internal.vm.StackChunk: room for 212 words, used from word 2, that's 210 words = 1680 bytes
  96  fffffffffffffff6  the desk begins here
  97  000000013e401414  where in the code: bytecode pointer
  98  0000000000000003
  99  000000013e402720  constants of the class
 100  0000007000887140  the class
 101  fffffffffffffff0
 102  0000000000000000
 103  000000013e401440  the function: handler
 104  fffffffffffffff6
 105  0000000000000002
 106  000000000000000e  the caller's frame
 107  000000011973cc70  return address
 108  0000000000000076  page
functions in the box: 6 and Java's own few below them
```

- **Word 108 is her page number**: hexadecimal `76` is 118. Here it is, in the middle of the box.
- **Word 97 is the bookmark**, the address of the instruction at which `handler` goes on. Word 103 says which function that is.
- **Words 106 and 107 lead to the caller**: where its frame is, and to which code to return. 106 isn't an address but a distance. The interpreter's inner pointers are turned into distances when a frame is packed, because it will be unpacked at another place [[8]](#r8).
- **1,680 bytes for one page number** and the few calls around it sounds like much. The functions were still running in the interpreter, which keeps a dozen words of administration per frame. Translated ones are far smaller, and [CO-23](#co-23) shows how much.

The authors of this code wrote their budget into it: about 100 to 150 ns for packing and the same for unpacking, because it happens at every read, every lock and every message [[8]](#r8). That's why the usual case is a plain copy of memory. It also explains a trick: a box of less than 500 words (4,000 bytes) comes back whole, but from a larger one only the topmost frame is copied. The return address below it is replaced by one that fetches the next frame when the function returns. Whoever parks again at once has saved the way.

In the source of `VirtualThread` a parked thread has the state `PARKED`, one that waits without leaving has `PINNED` [[3]](#r3). Only the second one costs a carrier.

Sources: [[3]](#r3)[[8]](#r8)[[9]](#r9)

<a id="sm-19"></a>
## `SM-19` Deep Calls & Growing Stacks
<!-- Stackful, Step by Step |  | What a box costs when the task is a hundred functions deep -->
A box holds what's on the desk, so a messy desk makes a large box. Here each task calls itself 1 to 400 times before it waits:

```text
$ python3 memory.py depth
     depth  virtual thread, bytes platform thread, bytes
         1                  2,249                 59,049
        10                  2,110                 59,287
        50                  3,242                 58,853
       100                  4,658                 58,345
       200                  7,118                 58,648
       400                 12,852                 74,065
```

![Bytes per waiting thread against the depth of the calls. The line of the virtual thread rises from 2 to 12 KB. The dots of the platform thread stay at 58 KB up to 200 and jump by one page at 400](./figures/depth.svg)
*Figure 15: The box grows with every open function. The kernel's stack is there anyway, and grows by a whole page of 16 KB when the last one is full. Measured by memory.py.*

About 25 bytes per call is little, because this function is tiny and translated. In a real web framework a request is often a hundred functions deep (typ), with more variables in each.

**Go chose another way.** Each goroutine has a stack of its own that really moves: 2,048 bytes at the start [[10]](#r10). At the beginning of nearly every function a few instructions compare the stack pointer with a limit. If there's too little room, the runtime takes a stack of twice the size, copies everything, and corrects all pointers that point into the old one. That works because Go's compiler knows where on the stack a pointer lies. Until version 1.2 a stack was a chain of pieces instead, and a loop that crossed the end of a piece again and again was slow. The numbers behind such a border are in [Amortized Analysis](../../../data-structures-algorithms/asymptotic-analysis/amortized-analysis/README.md#rc-20).

What a frame looks like in C is in [Recursion](../../../data-structures-algorithms/algorithm-paradigms/recursion/README.md#fr-11).

Sources: [[10]](#r10)[[11]](#r11)

<a id="sl-20"></a>
## `SL-20` A Paused Python Function
<!-- Stackless, Step by Step | One sheet of paper instead of the whole desk | What yield leaves behind, and why the idea is from the time of tape -->
The oldest form of the box can be looked at in any Python. A function with `yield` in it pauses there, and `send` puts a value into the place where it stopped:

```python
def adaeze(page):
    notes = ["see p. 90"]
    book = yield "book 1, please"
    notes.append(book)
    book = yield "book 2, please"
    notes.append(book)
    return page + len(notes)
```

```text
$ python3 paused.py
asks:   book 1, please
where:  line 3, step 18 (RESUME)
desk:   {'page': 118, 'notes': ['see p. 90']}
asks:   book 2, please
where:  line 5, step 62 (RESUME)
desk:   {'page': 118, 'notes': ['see p. 90', 'the atlas of 1794'], 'book': 'the atlas of 1794'}
result: 121
desk:   None
box:    224 bytes for this function, Python 3.15
```

- **"where" is the bookmark**: `f_lasti`, the number of the last step in the function's compiled form. (Python 3.9 stands on `YIELD_VALUE` there. In 3.15 it's another number, and the step is called `RESUME`.)
- **"desk" is all of the box's content**: the variables, and nothing about any caller. Who calls `next` the next time is of no interest to it.
- **At the end the frame is gone.** `gi_frame` is `None`.

`async def` and `await` are built on this. `await` hands the pause of the inner function up through all outer ones, as [BY-31](#by-31) does in its fourth step. They came to Python in 2015 [[12]](#r12), ten years after `send` was proposed for exactly this use [[13]](#r13).

The word **coroutine** is much older. In 1963 Melvin Conway described a compiler as a row of small programs, each "acting as if it were the master program" [[14]](#r14). Program A writes something, program B reads it. In a machine with enough memory they hand the control to each other at every item. In a small one, without any other change, A writes all its items on a tape, the tape is rewound, and B reads them.

![Three tall cabinets side by side, each with two large tape reels behind glass, two of them with blue reels and one with orange ones](./figures/tape-drives.jpg)
*Figure 16: What a coroutine saves. Without it, the first half of the work goes onto such a tape, is rewound, and is read by the second half. IBM 2401 tape drives at the Computer History Museum. Photo: Don DeBold, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:IBM_2401_tape_drives_at_the_Computer_History_Museum.jpg). Scaled down.*

Sources: [[12]](#r12)[[13]](#r13)[[14]](#r14)

<a id="sl-21"></a>
## `SL-21` A C++ Frame, Byte by Byte
<!-- Stackless, Step by Step |  | How small a box can be, and when there's none at all -->
In C++ the compiler writes the sheet. It looks for the variables that are needed after a pause, and makes an object with exactly these:

```cpp
long read_pages;
Task adaeze(long page) {
    long notes = 7;
    co_await std::suspend_always{};                            // asks for the first book
    notes++;
    co_await std::suspend_always{};                            // and for a second one
    read_pages = page + notes;
}
__attribute__((noinline)) long nobody_else_sees_it() {         // starts, goes on twice and ends in here
    Task t = adaeze(118);
    t.handle.resume();
    t.handle.resume();
    return read_pages;
}
```

`given_away`, the second case of the output, hands the box to its caller. So this box has to live on after the call.

```text
$ python3 frame.py
a coroutine that never leaves its caller: result 126, 0 boxes asked for
one that is given away: 1 box of 32 bytes
waiting for the first book
  +0   00000001005c8808
  +8   00000001005c8834
  +16  0000000000000000
  +24  0000000000000076
waiting for the second book
  +0   00000001005c8808
  +8   00000001005c8834
  +16  0000000000000100
  +24  0000000000000076
```

| Bytes | Content | Meaning |
|---|---|---|
| 0 to 7 | address of a function | "go on" |
| 8 to 15 | address of a function | "throw the box away" |
| 16 | nothing | place for the promise, an object of the programmer's own. Ours is empty |
| 17 | 00, then 01 | the number of the pause. This is the bookmark |
| 24 to 31 | `76` | page 118 |

(An Arm processor writes the lowest byte first, so byte 17 is the second digit pair from the right in the line `+16`.)

- **`notes` is missing.** The compiler sees that it's always 7 at the first pause and 8 at the second, so it needn't be stored.
- **The first line has no box at all.** If a coroutine begins and ends inside its caller, and the compiler can see that, the frame may lie on the caller's stack, or vanish. The C++ standard says that an implementation "may need to allocate" memory [[15]](#r15), and clang uses the freedom here. Don't count on it: one call through a pointer, and the box is back.
- **The usual accident**: a parameter that's a reference. The box stores the address, not the thing. If the caller's text is gone when the coroutine goes on, it reads freed memory.

Sources: [[15]](#r15)

<a id="sl-22"></a>
## `SL-22` Futures in Rust, Continuations in Kotlin
<!-- Stackless, Step by Step |  | Two languages with the same sheet and different owners -->
Rust and Kotlin compile an async function into the same thing: an object with a number for the pause, the variables, and a function that jumps to the right place. What differs is who holds it.

This is what Kotlin's design document shows for a function with two pauses, in pseudo-Java, shortened [[16]](#r16):

```java
int label = 0;  A a;  Y y;                      // the box
void resumeWith(Object result) {
    if (label == 0) goto L0;
    if (label == 1) goto L1;  ...
L0: a = a();
    label = 1;
    result = foo(a).await(this);                // "this" is the way back
    if (result == COROUTINE_SUSPENDED) return;  // the desk is free
L1: y = (Y) result;
    ...
```

- **Kotlin passes the box on.** Each `suspend` function gets one more parameter, the **continuation**: "call this when you're ready". So the waiting function is found from below, by the one who has the answer. The boxes are ordinary heap objects, one per open function.
- **Rust nests the boxes.** Calling an `async fn` gives a **future**, a plain value. The future of the outer function contains the inner one as a field, so the whole chain is one object, and its size is known when the program is compiled. Tokio adds one allocation and 64 bytes per task [[17]](#r17).
- **That's why Rust needs `Pin`.** If a variable of the function points to another variable of the same function, the box holds a pointer into itself. Copy the box to another place, and the pointer still shows the old one. `Pin` is a promise in the types: from the first run on this value isn't moved [[18]](#r18). Java meets the same problem and solves it with the distances of [SM-18](#sm-18), and Go corrects the pointers.

Sources: [[16]](#r16)[[17]](#r17)[[18]](#r18)

<a id="co-23"></a>
## `CO-23` Memory per Waiting Task, Measured
<!-- What It Costs | Bytes and nanoseconds on one computer | Seven kinds of box, from 10,000 to a million of them -->
The program starts 500 tasks, asks the kernel for the memory of the whole process, starts 10,000 or 100,000 more, waits until all of them wait, and asks again. The difference, divided by their number, is what one costs. For Java and Node the size of the live heap stands in brackets. Kernel threads were tried with 4,000 only.

```text
$ python3 memory.py
bytes per waiting task                    10,000                   100,000
Java platform thread           53,774 (heap 290)              not possible
Python thread                             47,296              not possible
Java virtual thread           4,132 (heap 2,037)          1,568 (heap 980)
Python asyncio task                        1,139                     1,137
Python generator                             259                       250
Node async function               688 (heap 425)            656 (heap 410)
C++ coroutine                                 34                        32
```

With a million, a virtual thread takes 1,025 bytes, an asyncio task 1,139 and a C++ frame 32:

![Memory of the process against the number of waiting tasks, both axes logarithmic. Threads of Java and Python run from 40 and 50 MB per thousand up to the limit of 16,384. Virtual threads, asyncio tasks, Node functions, generators and C++ frames lie one below the other, and a million of them take from 32 MB to about a gigabyte](./figures/memory.svg)
*Figure 17: A million Java virtual threads take about as much as twenty thousand kernel threads would. The curves for threads end where macOS refuses. Measured by memory.py. The points for threads are computed from the cost with 4,000.*

- **A kernel thread costs 47 to 54 KB in these two languages.** That's about three pages of 16 KB for a thread that does nearly nothing. A thread in plain C needs one: 16,667 bytes in [Event-Driven Servers](../../../networking/high-performance-servers/event-driven-servers/README.md#mo-03). The often-heard "1 MB or 8 MB per thread" is the address space that's reserved, not the memory that's used.
- **Java's boxes get smaller while you watch.** The first ones hold frames of the interpreter. After some thousands of calls Java has translated the function, and its frames shrink. That's also why the row for 10,000 is a snapshot: it lay between 4,100 and 5,800 bytes in our runs. The control run forbids the translation:

```text
$ python3 memory.py interpreted
as usual                 heap per virtual thread:  2,384 bytes with 10,000,  1,005 with 100,000
never compiled (-Xint)   heap per virtual thread:  2,698 bytes with 10,000,  2,768 with 100,000
```

- **Python's asyncio pays for more than the box.** The bare generator takes 250 bytes, the asyncio task 1,137: the coroutine, a `Task` object, a future to wait for, and their entries in lists.
- **These tasks have empty hands.** A real request holds the text that it has read, a user, a half-finished answer. Often that's several kilobytes (typ), and then the kind of box matters less than what's in it.

For the reference service on its slow day: 4,000 boxes are less than 25 megabytes in every row but the first two. The choice of the language doesn't hang on this table.

<a id="co-24"></a>
## `CO-24` The Time of a Switch, Measured
<!-- What It Costs |  | From 1 ns to 3 µs, and why it matters less than you'd think -->
How long does it take to leave one task and be inside the next? Two tasks hand each other the turn, a few hundred thousand times:

```text
$ python3 switch.py
one switch, fastest round                  ns
C++ coroutine                             1.3
a function call in C                      2.6
our own swap                             16.0
Python generator                         21.2
Node, await                              32.5
two virtual threads, 1 carrier            268
Python asyncio, 1,000 tasks               874
two kernel threads in C                 1,928
two platform threads in Java            2,173
```

![A logarithmic axis from 1 nanosecond to 10 microseconds with nine dots. C++ coroutine and function call lie near 1 to 3, our own swap at 16, Python's generator at 21, Node at 33, Java's virtual threads at 270, asyncio near 900, kernel threads near 2,000](./figures/switch.svg)
*Figure 18: Between a coroutine and a kernel thread lie three powers of ten. The axis is logarithmic. Measured by switch.py, fastest of 9 to 12 rounds.*

- **The C++ coroutine costs about as much as a function call.** Both are a jump and a few memory accesses. Which of the two is ahead depends on the test loop, so don't read anything into it.
- **Our swap** saves and loads 160 bytes, about 39 cycles.
- **Java's virtual thread** needs 268 ns for packing, queue, scheduler and unpacking. The budget in its source, twice 100 to 150 ns, has the same size.
- **The kernel threads** pay for more than a switch: one has to wake the other, which mostly sleeps on another core. They're the rows that change most: in our runs they lay anywhere between 1,900 and 3,000 ns, so the order of the two says nothing.

**What it means for a request**: it parks once and is mounted twice, so in Java it pays well under 1 µs for 10 ms of work, a ten-thousandth. With kernel threads it would be a few µs, still nothing. So the reason for virtual threads is the number of tasks and not the speed of the switch. The time counts where tasks do tiny things, such as handing on a message.

**What the table doesn't show**: after a long wait the task's data is no longer in the processor's fast memory. Then the first accesses take around 100 ns each (typ) instead of a few, in every design alike.

<a id="pn-25"></a>
## `PN-25` What Still Pins in Java 26
<!-- When the Box Won't Close | Chains, hidden waits, and the picture of a standstill | Six ways to spend 100 ms, tried with 64 tasks on 8 carriers -->
Who still has a laptop on a chain? This program starts 64 virtual threads on 8 carriers, and each spends 100 ms in one of six ways. If the carriers are free meanwhile, all 64 are done after 100 ms. If not, they need 64 / 8 = 8 rounds, 800 ms.

```text
$ python3 pinned.py
Java 26, 8 carriers, 64 tasks of 100 ms, fastest of 3 rounds
what each task does             all in    threads used
sleep                           103 ms               8
sleep in synchronized           110 ms               8
sleep in a callback from C      868 ms               8
sleep in a class initializer    861 ms               8
sleep inside C                  832 ms               8
compute                         805 ms               8
```

![Six bars. Sleep, and sleep in synchronized, take about 100 ms. Sleep in a callback from C, in a class initializer and inside C, and computing take 800 to 870 ms](./figures/pinned.svg)
*Figure 19: A factor of eight, with eight carriers. The second bar would be long in Java 21 to 23. Measured by pinned.py with Java 26.*

- **`synchronized` is harmless** since JDK 24, see [RC-29](#rc-29).
- **A callback from C**: Java calls a C function, C calls a Java function, and that one waits. Between the Java frames there's now one that belongs to C. Its compiler has put addresses into it that nobody but C knows, so it can't be moved, and nothing above it can either.
- **A class initializer**: the block `static { ... }` that runs once when a class is first used. It's called by the virtual machine itself, which is written in C++, so it's the same case. JDK 26 has cured a neighbor of it: whoever only waits for somebody else's initializer now leaves the carrier in most cases [[19]](#r19).
- **C that waits by itself**: `usleep`, or an old database driver. Java isn't even asked.
- **Computing** isn't a fault. The cores are busy, and more threads wouldn't help.

Java's recorder reports pinned threads, but only two of the three chains:

```text
$ python3 pinned.py events
8 tasks each                   events of the kind jdk.VirtualThreadPinned
sleep                          0 []
sleep in synchronized          0 []
sleep in a callback from C     8 [Native or VM frame on stack]
sleep in a class initializer   8 [VM call to <clinit> on stack]
sleep inside C                 0 []
compute                        0 []
```

**The most dangerous row is "sleep inside C": 0 events.** It's the third chain. The recorder notes when a virtual thread wants to park and can't. C never wants to park. Such a call is found in a thread dump, as the top line of a carrier that never changes.

**And short chains are missing by default.** This program records every event. Java's own settings keep only those of 20 ms or more [[2]](#r2), so a chain of 5 ms never shows, however often it's there. Ask for all of them with `-XX:StartFlightRecording:filename=r.jfr,jdk.VirtualThreadPinned#threshold=0ms` (in quotation marks, or the shell reads the `#`), and count with `jfr summary r.jfr`.

**The cure for all of them**: a small pool of kernel threads for these calls, and the virtual thread waits for the result with `Future.get()`, which parks properly.

Sources: [[2]](#r2)[[19]](#r19)[[20]](#r20)

<a id="pn-26"></a>
## `PN-26` Waits That Hide
<!-- When the Box Won't Close |  | Files, names of servers, and full disks -->
Reading a file looks like reading from the network, but it isn't. The kernel can say "tell me when something arrives on this connection". For ordinary files it has no such answer: a read returns when it's done, and the thread stands still until then.

| Call in Java 26 | While it waits | Source |
|---|---|---|
| `Socket`, `HttpClient` | the virtual thread parks, the carrier is free | [[2]](#r2) |
| `InetAddress.getByName`, which asks for a server's address | the carrier is blocked, but Java may start another one for the time | [[21]](#r21) |
| `FileInputStream.read` | the carrier is blocked, and nobody takes its place | [[22]](#r22) |

The last row contradicts the text with which virtual threads were introduced. It says that file operations make up for the captured thread with an extra carrier [[2]](#r2). In the source of JDK 26 the call goes straight to C, without that step, and a test agrees ([pipe.py](./pipe.py), Java 26 on macOS): while two virtual threads on two carriers read from a pipe in which nothing arrives, a third isn't served. While the two sleep, it is. For a file on a local drive that's reasonable: the read often takes microseconds, and starting a thread costs more. On a network drive that hangs, eight such reads stop everything. Move them to a pool of their own.

In a single-threaded loop, as in Python and Node, there's no second carrier, and one such call stops all tasks. [Event Loop](../event-loop/README.md#bl-08) has the cases.

Sources: [[2]](#r2)[[21]](#r21)[[22]](#r22)

<a id="pn-27"></a>
## `PN-27` A Dump of Thursday
<!-- When the Box Won't Close |  | How to find the key when everything stands still -->
Thursday can be ordered. The program has 4 carriers and 4 readers who ask for a lock out of a callback from C, so they're pinned. Emeka holds the lock and is parked:

```text
$ python3 thursday.py
4 desks, 4 readers wait for the key, chained to their desks
Emeka's book is here, he may go on
2 seconds later: Emeka still has no desk, and nobody can move
a new guest came and never sat down
```

(With `python3 thursday.py free`, without the chains, all of them get through.) The processor does nothing, no error appears, and the newest visitor isn't served although they want no lock at all. What do you do on a real server? `jstack`, the old tool, doesn't show virtual threads. This does:

```bash
jcmd <process number> Thread.dump_to_file -format=json dump.json
```

Three of its entries, with their stacks shortened to the lines of this program:

```text
$ python3 thursday.py dump
{"tid": "36",
 "virtual": true,
 "name": "a new guest",
 "state": "RUNNABLE",
 "stack": []}
{"tid": "27",
 "virtual": true,
 "name": "Emeka",
 "state": "RUNNABLE",
 "parkBlocker": {"object": "java.util.concurrent.CountDownLatch$Sync@48cf768c"},
 "stack": ["java.base/java.lang.VirtualThread.park(VirtualThread.java:760)",
           "Thursday.lambda$main$0(Thursday.java:34)"]}
{"tid": "29",
 "virtual": true,
 "name": "reader 1",
 "state": "WAITING",
 "parkBlocker": {"object": "java.util.concurrent.locks.ReentrantLock$NonfairSync@65ae6ba4", "owner": "27"},
 "stack": ["java.base/java.lang.VirtualThread.parkOnCarrierThread(VirtualThread.java:835)", "java.base/java.lang.VirtualThread.park(VirtualThread.java:773)",
           "Thursday.wantTheKey(Thursday.java:18)",
           "Thursday.lambda$main$1(Thursday.java:48)"],
 "carrier": "28"}
```

Read it from the bottom up:

1. **Reader 1 has a `carrier`, but waits.** `parkOnCarrierThread` is the pinned kind of parking.
2. **What it waits for has an `owner`**: the thread with the number of Emeka's `tid`.
3. **Emeka is `RUNNABLE`, and has no `carrier`.** He could go on, and nobody lets him. That's the whole of Thursday in two fields.
4. **The new guest has an empty `stack`**: never started. On a real server you'd find thousands of these.

The field `owner` is the best thing about this dump. In Java 21 it didn't exist, and the next case shows what that cost.

<a id="rc-28"></a>
## `RC-28` Netflix: Where Is the Lock? (2024)
<!-- Real Cases | Two who found chains, one who said no | Thursday in production, and six threads that wait for one lock -->
In July 2024 Netflix described a fault in services that had just moved to Java 21 with virtual threads, on the web server Tomcat [[23]](#r23).

**What people saw.** Now and then requests ran into time limits, and single servers stopped answering, though the program was still running. The number of connections that the other side had already closed (`closeWait`) grew and grew. The usual thread dumps showed a completely idle Java. Only a dump with `jcmd` showed the virtual threads: thousands without a name and without a stack, about as many as there were such connections. Each was a request that had never begun.

**What happened inside.** The server that they examined had 4 virtual cores, so 4 carriers.

![Four carriers, each occupied by a pinned virtual thread that waits for the lock. The lock is free, and it's the turn of virtual thread 119516, which has no carrier. A platform thread waits as well. Behind them a queue of thousands of requests that never started](./figures/netflix.svg)
*Figure 20: The moment in which it stood still. Six threads want one lock, and the one whose turn it is can't get onto a carrier.*

1. When a step of a request ended, a library for tracing (it records how long each step took) reported it. That happened inside a `synchronized` block, and in it the code asked for a `ReentrantLock`. In Java 21, waiting inside `synchronized` pins.
2. Four virtual threads did that at the same time. All 4 carriers were taken.
3. A fifth virtual thread, number 119516, wanted the same lock and wasn't pinned. So it had left its carrier. A sixth, an ordinary platform thread, waited too.
4. The lock became free, and it was 119516's turn. It was woken, and needed a carrier to take the lock.

**The cause, as Netflix puts it**: a variation of the classic [deadlock](../../concurrency-challenges/deadlock/README.md), but with one lock and a semaphore of 4 permits, the carriers, instead of two locks. How they found it is worth remembering: no dump of Java 21 said who owned the lock. They took a **heap dump**, a copy of the whole memory, found the lock object in it, and read its inner list. It was in a state that normally lasts for a moment: released by one, not yet taken by the next.

**What was changed** isn't told. The post hopes for Java 23 "and beyond". The cure in Java itself is the next case.

**In the reading room**: that's Thursday, with one difference. The key wasn't in Emeka's pocket but on the counter, with his name called out. He still needed a desk to come and get it.

Sources: [[23]](#r23)

<a id="rc-29"></a>
## `RC-29` JEP 491: The Chain Comes Off (2025)
<!-- Real Cases |  | Why synchronized pinned at all, and what had to change -->
Why did Java tie virtual threads down for its own most common lock? The proposal that ended it, number 491, gives the reason [[20]](#r20).

**What people saw.** Virtual threads that waited inside `synchronized` kept their carrier. The authors of many libraries rewrote their code to use other locks, which don't pin.

**What happened inside.** For each monitor Java notes who holds it. It noted the platform thread, not the virtual one. In the reading room: the list for the map cabinet said "the key is at desk 3" instead of "Severin has the key". If Severin had left desk 3, the next reader there would have counted as the owner of the key. Two threads in one `synchronized` block, and the lock would be worth nothing. So Java forbade leaving. **The chain was no oversight. It protected the lock.**

```mermaid
flowchart LR
    M1["Java 21 to 23:<br/>monitor"] -->|"held by"| C1["carrier 3"]
    C1 -.-|"so it must stay"| V1["virtual<br/>thread 17"]
    M2["Java 24 and later:<br/>monitor"] -->|"held by"| V2["virtual<br/>thread 17"]
    V2 -.-|"sits at any, or none"| C2["carrier"]
```
*Figure 21: One entry changed its meaning, and with it the reason for the chain.*

**What was changed.** Since JDK 24, of March 2025 [[29]](#r29), a virtual thread takes, holds and releases monitors under its own name. It can leave its carrier while it holds one, while it waits for one, and in `Object.wait()`. Our run in [PN-25](#pn-25) confirms the first of these. The option `jdk.tracePinnedThreads`, which many older guides recommend, was removed and does nothing now.

**The lesson**: write down who holds something, not where they sit. The same mistake is made by every program that uses the number of a thread as the name of a user.

Sources: [[20]](#r20)[[29]](#r29)

<a id="rc-30"></a>
## `RC-30` Open Liberty: No, Thank You (2024)
<!-- Real Cases |  | A team that measured, and kept its thread pool -->
Open Liberty is IBM's open application server for Java. Its thread pool adjusts its own size. In 2024 its performance team asked whether virtual threads should replace it, and published what they measured [[24]](#r24).

**What they saw**, mostly with Java 21.0.1:

| Test | Virtual threads against Liberty's pool |
|---|---|
| Tasks that compute, few cores | in some setups 10 to 40 % less throughput |
| From idle to full load | clearly faster, before the pool was changed |
| Many tasks that wait | about the same: the pool was 2 to 3 % ahead |
| Memory | smaller per thread, but not always in the whole process |
| Tiny requests of 0.05 to 0.10 ms, 2 cores, Linux 4.18 | as little as 50 to 55 % of the throughput |

**What happened inside** the last row: the pool that provides Java's carriers put one of its two threads to sleep for 10 to 13 ms at a time, although there was work.

![Two lanes, one per carrier, over 14 ms. Carrier 1 works through many tiny requests. Carrier 2 works for a moment, sleeps for 12 ms and works again](./figures/liberty.svg)
*Figure 22: In 12 ms a carrier could have done more than a hundred such requests. A sketch with the numbers of the report, not a recording.*

The team traced it to the way in which this pool and Linux's own scheduler work together. On newer kernels (5.14 and 6.2) it looked different and was still 20 to 30 % slower. For the first row they found no cause: it's "currently unclear" in their own words.

**What they changed**: their own pool. It used to decide every 1.5 s whether another thread would help, and needed tens of minutes to grow to thousands. Since version 23.0.0.10 it grows faster when cores are idle and its queue is long. After a sudden load it then reached its peak only 20 to 30 s after the virtual threads.

**What they decided**: to keep the pool for now. Users can still start virtual threads in their own code. Whether the gap still exists with today's Java isn't in the report, so measure with your version.

**In the reading room**: whoever has eight desks, a clever doorman and readers who hardly ever wait gains nothing from a shelf.

Sources: [[24]](#r24)

# Build your own
A reading room in Python: tasks that pack themselves, a shelf with a clock, several desks, and `await`. Everything is in `build/`. It runs with Python 3.9 or newer.

<a id="by-31"></a>
## `BY-31` Scheduler in Four Steps
<!-- Build Your Own | From 22 lines to a room with several desks | Take turns, wait, use several threads, understand await -->
**Step 1: a queue.** `yield` is the moment in which a reader stands up. The rest is a line of people.

```python
# Step 1: one desk, and readers who get up by themselves.
# Run: python3 step1.py
from collections import deque


def reader(name, pages):
    for page in pages:
        print(name, "reads page", page)
        yield                                   # "the desk is free, my things are in the box"


def run(tasks):
    ready = deque(tasks)
    while ready:
        task = ready.popleft()
        try:
            next(task)                          # box down, go on where the last yield was
        except StopIteration:
            continue                            # that was the last page
        ready.append(task)


if __name__ == "__main__":
    run([reader("Adaeze", [118, 119, 120]), reader("Bruno", [7]), reader("Chiara", [40, 41])])
```

```text
$ python3 step1.py
Adaeze reads page 118
Bruno reads page 7
Chiara reads page 40
Adaeze reads page 119
Chiara reads page 41
Adaeze reads page 120
```

**Step 2: the cellar.** Whoever waits goes onto a shelf that's sorted by the time at which the book comes, a [heap](../../../data-structures-algorithms/trees/heaps-priority-queues/README.md). The clock belongs to the program: `read` moves it forward, so a run of four hours takes no time.

```python
# Step 2: the way to the cellar. A clock, and a shelf that's sorted by it.
# Run: python3 step2.py, or python3 step2.py long
import heapq
import sys
from collections import deque


class Room:
    def __init__(self):
        self.now = 0                            # minutes. The clock is ours, so nobody really waits
        self.ready = deque()                    # who may go on
        self.shelf = []                         # (when the book comes, number, task)
        self.number = 0

    def start(self, task):
        self.ready.append(task)

    def read(self, minutes):                    # a plain function: the desk stays taken
        self.now += minutes

    def next_task(self):
        return self.ready.popleft()             # who came first goes first

    def run(self):
        while self.ready or self.shelf:
            if not self.ready:
                self.now = max(self.now, self.shelf[0][0])      # nothing to do until the next book
            while self.shelf and self.shelf[0][0] <= self.now:
                self.ready.append(heapq.heappop(self.shelf)[2])
            task = self.next_task()
            try:
                wait = next(task)
            except StopIteration:
                continue
            if wait:
                self.number += 1                # two books in the same minute: the older box first
                heapq.heappush(self.shelf, (self.now + wait, self.number, task))
            else:
                self.ready.append(task)


def reader(room, name, first, second=5):
    print("%3d  %-7s sits down" % (room.now, name))
    room.read(first)
    print("%3d  %-7s asks for a book, box on the shelf" % (room.now, name))
    yield 20
    print("%3d  %-7s goes on" % (room.now, name))
    room.read(second)
    print("%3d  %-7s is done" % (room.now, name))


if __name__ == "__main__":
    room = Room()
    room.start(reader(room, "Adaeze", 5))
    room.start(reader(room, "Bruno", 240 if "long" in sys.argv else 5))
    room.start(reader(room, "Chiara", 5))
    room.run()
```

```text
$ python3 step2.py
  0  Adaeze  sits down
  5  Adaeze  asks for a book, box on the shelf
  5  Bruno   sits down
 10  Bruno   asks for a book, box on the shelf
 10  Chiara  sits down
 15  Chiara  asks for a book, box on the shelf
 25  Adaeze  goes on
 30  Adaeze  is done
 30  Bruno   goes on
 35  Bruno   is done
 35  Chiara  goes on
 40  Chiara  is done
```

`read` is an ordinary function and keeps the desk. `yield 20` leaves it. That's the whole difference between working and waiting.

**Step 3: several desks.** Each desk is a kernel thread, and all of them run the same loop. This is the heart of it, to read and not to type: take the whole file [step3.py](./build/step3.py). `bell` is the lock around the lists, with which the desks also wake each other. `open` counts the readers who aren't through.

```python
    def desk(self):                             # what each kernel thread does all day
        while True:
            with self.bell:
                while True:
                    now = time.monotonic()
                    while self.shelf and self.shelf[0][0] <= now:       # whose book has come
                        self.ready.append(heapq.heappop(self.shelf)[2])
                    if self.ready:
                        break
                    self.bell.wait(self.shelf[0][0] - now if self.shelf else None)
                task = self.ready.popleft()
                self.moves += 1
            try:
                wish = next(task)               # outside of the lock, or only one could read
            except StopIteration:
                with self.bell:
                    self.open -= 1
                    self.bell.notify_all()
                continue
```

Then, under the `bell` again, the desk looks at what the reader wished for. Minutes: the box goes onto the shelf. A `Key`: the reader gets it, or joins the line of tasks that wait for it. Nothing: back into the queue. The other way to wait for a key is this one:

```python
    def wait_at_the_desk(self, key):            # the chain: this blocks the kernel thread itself
        with self.bell:
            while key.holder is not None:
                self.bell.wait()
            key.holder = "somebody chained"
```

```text
$ python3 step3.py
200 readers, 8 desks: 200 are through, each page once and in order: True
somebody worked at more than one desk: True
```

It doesn't `yield`, it blocks the kernel thread itself: a chain.

**Step 4: `await`.** Python's `async` functions fit into the room of step 2 without a change to it. An object with `__await__` says `yield`, and the pause climbs through all functions in between.

```python
# Step 4: the same room for Python's own async functions.
# Run: python3 step4.py
from step2 import Room


class Cellar:                                   # something that can be awaited
    def __init__(self, minutes):
        self.minutes = minutes

    def __await__(self):
        yield self.minutes                      # goes through every await above it, up to the room
        return "the book"


async def fetch(title):                         # a function between the reader and the wait
    book = await Cellar(20)
    return book + " " + title


async def reader(room, name):
    room.read(5)
    book = await fetch("on bridges")
    print("%3d  %s has %s" % (room.now, name, book))


def steps(coroutine):                           # Room calls next(), a coroutine wants send(None)
    while True:
        try:
            yield coroutine.send(None)
        except StopIteration:
            return


if __name__ == "__main__":
    room = Room()
    room.start(steps(reader(room, "Adaeze")))
    room.start(steps(reader(room, "Bruno")))
    room.run()
```

```text
$ python3 step4.py
 25  Adaeze has the book on bridges
 30  Bruno has the book on bridges
```

A real loop such as asyncio adds the kernel: it sleeps until a connection has something, instead of moving a clock. [Event Loop, BY-21](../event-loop/README.md#by-21) builds that part.

<a id="by-32"></a>
## `BY-32` Every Small Room, and Two Bad Ones
<!-- Build Your Own |  | Prove the scheduler with 54,241 cases, then break it twice -->
One good run proves little. `build/every_room.py` plays every set of up to four readers with up to three pauses each, and checks four promises: everybody gets through, each step runs exactly once and in order, nobody goes on before the book is there, and while somebody who could go on waits, nobody else is served twice.

```text
$ python3 every_room.py
54,241 sets of readers, 696,094 steps: all four promises hold
```

Can the test fail at all? Here's a room that always serves the one who came last:

```text
$ python3 every_room.py last
set 18 fails. ((), (0,)): somebody was served twice while reader 0 waited
```

Two more mistakes are caught as well: a box that's put into the line twice (`python3 every_room.py twice`), whose reader goes on before the book is there, and a box that's forgotten (`python3 every_room.py lost`), whose reader never gets through.

**Break it, first way: Bruno's novel.** He reads for 240 minutes instead of 5.

```text
$ python3 step2.py long
  0  Adaeze  sits down
  5  Adaeze  asks for a book, box on the shelf
  5  Bruno   sits down
245  Bruno   asks for a book, box on the shelf
245  Chiara  sits down
250  Chiara  asks for a book, box on the shelf
250  Adaeze  goes on
255  Adaeze  is done
265  Bruno   goes on
...
```

Adaeze's book came at 25. She goes on at 250, after 225 minutes in which she was ready. The test's promise still holds: nobody was served twice before her. **Fair turns don't help when one turn is long.**

**Second way: Thursday.** Four desks, four chains, and the key in the pocket of somebody without a desk:

```text
$ python3 step3.py thursday
chained: 0 are through, 5 are stuck
```

```text
$ python3 step3.py boxes
with boxes: 5 are through, 0 are stuck
```

The program gives up when nobody has moved for two seconds. Java's scheduler doesn't look, and stays as it is.

<a id="by-33"></a>
## `BY-33` A Million Boxes
<!-- Build Your Own |  | How long it takes to pack them, on a real clock -->
Now with a real clock: each reader waits for one second. Start with `python3 million.py 100000`, and take a million if your computer has a gigabyte to spare.

```text
$ python3 million.py 1000000
1,000,000 readers, each waits 1 s: all through after 3.6 s
writing the boxes took 1.92 s, one box with its place on the shelf 709 bytes
```

- **All of them waited at the same time**, in one kernel thread. One after the other, a million seconds would be eleven and a half days.
- **The first reader is ready before the last box is packed.** With a million, packing alone takes longer than a second, so the first ones wait for the desk and not for the book. Waiting is free, but starting and ending isn't.
- **A box is larger here than in [CO-23](#co-23)**, because its place on the shelf counts too: the time, a number, and the heap's list.

<a id="by-34"></a>
## `BY-34` Exercises
<!-- Build Your Own |  | Four tasks with answers that have run -->
**1. Polite Bruno.** Let Bruno read his 240 minutes in pieces of 5 and go to the back of the line after each. When does Adaeze go on now, and what does it cost Bruno?

<details><summary>Answer</summary>

```python
def polite(room, name, minutes, piece):
    while minutes > 0:
        room.read(min(piece, minutes))
        minutes -= piece
        yield 0                                 # to the back of the line
    print("%3d  %-7s is done" % (room.now, name))
```

The whole program is [pieces.py](./build/pieces.py):

```text
$ python3 pieces.py
...
 30  Adaeze  goes on
 35  Adaeze  is done
 40  Chiara  goes on
 45  Chiara  is done
260  Bruno   is done
```

Adaeze goes on at 30 instead of 250. Bruno is done at 260 instead of 245, because all 20 minutes of the others' reading now lie before his end, and not only Adaeze's first 5. In a real system each change of desk costs a little on top. This is what Go's runtime does to a long loop, only without asking.

</details>

**2. The number of boxes.** The reference service gets 400 requests a second with 10 ms of work each. The cellar takes 2 s. How many tasks are inside at once? What do 200 threads manage, and what share is turned away?

<details><summary>Answer</summary>

400/s × 2.01 s = 804 tasks. 200 threads finish 200 / 2.01 s = 99.5 a second. Turned away: 1 − 99.5 / 400 = 75 %. With virtual threads all 400 are served, and the cores stay at 50 %, because waiting doesn't need them.

</details>

**3. Somebody goes home.** A reader has the key, puts the box on the shelf, and leaves for good: the request was canceled. What happens to the key? Write it so that it comes back.

<details><summary>Answer</summary>

```python
def reader(keys, tidy):
    keys.append("map cabinet")
    try:
        yield 20                                # the box is on the shelf
        print("never printed")
    finally:
        if tidy:
            keys.remove("map cabinet")


for tidy in (False, True):
    keys = []
    task = reader(keys, tidy)
    next(task)
    task.close()                                # the box is thrown away, but its "finally" still runs
    print("with a finally that returns the key:" if tidy else "without it:", "keys missing", keys)
```

```text
$ python3 close.py
without it: keys missing ['map cabinet']
with a finally that returns the key: keys missing []
```

`close()` lets the box run once more, only to clean up. Kotlin and asyncio do it with an exception at the place of the pause. A Rust future is simply dropped, and its variables are cleaned up. A task without a `finally` loses the key for good.

</details>

**4. Find the key.** Write a program that reads the dump of [PN-27](#pn-27) and says who holds a lock that others want, and whether the holder has a carrier.

<details><summary>Answer</summary>

The program [who.py](./who.py) lies beside this page and not in `build/`. It starts `thursday.py` by itself and needs Java 26. It goes through all threads, collects those whose `parkBlocker` names an `owner`, and looks up that owner:

```text
$ python3 who.py
Emeka holds a lock that 4 threads want, 4 of them on a carrier.
Emeka is RUNNABLE and has no carrier.
```

Runnable, without a carrier, while all who wait have one: that's the signature of Thursday.

</details>

The page's other programs print the tables of Level 2 and 3: `sums.py`, `many.py`, `database.py`, `colors.py`, `thursday.py`, `memory.py`, `switch.py`, `pinned.py`, `pipe.py`, `wait.py`, `paused.py` and `frame.py`.

# Reference
For looking things up: what's often said wrongly, the sums, the words, and the sources.

<a id="rf-35"></a>
## `RF-35` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that are heard often -->
| What people say | What's true |
|---|---|
| "Virtual threads make my program faster" | they make more tasks possible at once. A task that computes takes as long as before, and Liberty saw it take longer |
| "A thread costs 8 MB" | that's reserved address space. What it used here was 17 to 59 KB |
| "So nobody needs virtual threads" | with 4,000 waiting tasks that's nearly true. With 100,000 this Mac refuses, and a server would need 5 GB |
| "Put them into a pool, as always" | then only as many can wait as the pool has places. Make one per task |
| "Unlimited threads, so unlimited load" | the database behind them still has ten connections. The limit now has to be written down |
| "`synchronized` pins virtual threads" | until JDK 23. Since JDK 24 it's C code and class initializers that do |
| "No pinned events, so nothing is pinned" | a call that waits inside C is never reported, and a chain shorter than 20 ms only if you ask for it |
| "`await` starts a new thread" | it leaves the present one, so that others can use it |
| "With async there are no races" | with one thread none between two `await`s. But across an `await` everything may have changed |

<a id="rf-36"></a>
## `RF-36` Formulas & Glossary
<!-- Reference |  | The sums of the page, and its words -->
| What | Formula | Here |
|---|---|---|
| Tasks inside at once | rate × (work + wait) | 400/s × 10.01 s = 4,004 |
| Most that T threads can do | T / (work + wait) | 200 / 10.01 s = 20/s |
| Most that the cores can do | cores / work | 8 / 10 ms = 800/s |
| Longest wait at which T threads are enough | T / rate − work | 200 / 400 − 0.01 = 0.49 s |
| Memory of the boxes | tasks × (box + what it holds) | 4,000 × (4 KB + 12 KB) = 64 MB |
| Wait of the n-th in line for C connections | ⌊(n − 1) / C⌋ × time of one | ⌊3,999 / 10⌋ × 5 ms = 1,995 ms |
| Time with P pinned tasks on C carriers | ⌈P / C⌉ × wait | 64 / 8 × 100 ms = 800 ms |

| Word | Meaning |
|---|---|
| Continuation | "the rest of the function" as an object that can be called |
| Future, promise | an object for a result that comes later |
| Goroutine | Go's task with a small stack of its own that grows |
| Scoped value | a value for all functions called within a block, unchangeable |
| Stackful, stackless | the box holds the whole stack, or one record per function |
| Suspend point | a place at which a coroutine may pause, such as `await` |

<a id="rf-37"></a>
## `RF-37` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Apache Tomcat 11, HTTP Connector, `maxThreads` [link](https://tomcat.apache.org/tomcat-11.0-doc/config/http.html) | `read` |
| <a id="r2"></a>2 | JEP 444: Virtual Threads, delivered in JDK 21 [link](https://openjdk.org/jeps/444) | `read` |
| <a id="r3"></a>3 | OpenJDK, `VirtualThread.java` at jdk-26-ga [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/lang/VirtualThread.java) | `read` |
| <a id="r4"></a>4 | Go 1.14 Release Notes, Runtime [link](https://raw.githubusercontent.com/golang/go/go1.14/doc/go1.14.html) | `read` |
| <a id="r5"></a>5 | Bob Nystrom, "What Color is Your Function?", 2015 [link](https://journal.stuffwithstuff.com/2015/02/01/what-color-is-your-function/) | `read` |
| <a id="r6"></a>6 | JEP 506: Scoped Values, delivered in JDK 25 [link](https://openjdk.org/jeps/506) | `read` |
| <a id="r7"></a>7 | Arm, "Procedure Call Standard for the Arm 64-bit Architecture", registers that a function must keep [link](https://github.com/ARM-software/abi-aa/blob/2025Q1/aapcs64/aapcs64.rst) | `read` |
| <a id="r8"></a>8 | OpenJDK, `continuationFreezeThaw.cpp` at jdk-26-ga [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/hotspot/share/runtime/continuationFreezeThaw.cpp) | `read` |
| <a id="r9"></a>9 | OpenJDK, `frame_aarch64.hpp` at jdk-26-ga, the places in an interpreter's frame [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/hotspot/cpu/aarch64/frame_aarch64.hpp) | `read` |
| <a id="r10"></a>10 | Go 1.27, `runtime/stack.go` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/runtime/stack.go) | `read` |
| <a id="r11"></a>11 | Go 1.3 Release Notes, Stack [link](https://raw.githubusercontent.com/golang/go/go1.4/doc/go1.3.html) | `read` |
| <a id="r12"></a>12 | PEP 492: Coroutines with async and await syntax, 2015 [link](https://peps.python.org/pep-0492/) | `read` |
| <a id="r13"></a>13 | PEP 342: Coroutines via Enhanced Generators, 2005 [link](https://peps.python.org/pep-0342/) | `read` |
| <a id="r14"></a>14 | Melvin Conway, "Design of a Separable Transition-Diagram Compiler", Communications of the ACM, July 1963 [link](http://www.melconway.com/Home/pdf/compiler.pdf) | `read` |
| <a id="r15"></a>15 | C++ working draft N4950, Coroutine definitions [link](https://timsong-cpp.github.io/cppwp/n4950/dcl.fct.def.coroutine) | `read` |
| <a id="r16"></a>16 | Kotlin, coroutines proposal, State machines [link](https://raw.githubusercontent.com/Kotlin/KEEP/54993607f09e92444ccf64d985c37885c8ee6e22/proposals/coroutines.md) | `read` |
| <a id="r17"></a>17 | Tokio, Tutorial, Spawning, read December 2026 [link](https://tokio.rs/tokio/tutorial/spawning) | `read` |
| <a id="r18"></a>18 | Rust standard library, module `std::pin`, read December 2026 [link](https://doc.rust-lang.org/std/pin/index.html) | `read` |
| <a id="r19"></a>19 | JDK 26 Release Notes, JDK-8369238 [link](https://www.oracle.com/java/technologies/javase/26-relnote-issues.html) | `read` |
| <a id="r20"></a>20 | JEP 491: Synchronize Virtual Threads without Pinning, delivered in JDK 24 [link](https://openjdk.org/jeps/491) | `read` |
| <a id="r21"></a>21 | OpenJDK, `InetAddress.java` at jdk-26-ga [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/net/InetAddress.java) | `read` |
| <a id="r22"></a>22 | OpenJDK, `FileInputStream.java` at jdk-26-ga [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/io/FileInputStream.java) | `read` |
| <a id="r23"></a>23 | Netflix Technology Blog, "Java 21 Virtual Threads - Dude, Where's My Lock?", July 2024 [link](https://netflixtechblog.com/java-21-virtual-threads-dude-wheres-my-lock-3052540e231d) | `read` |
| <a id="r24"></a>24 | DeVal, Sundaresan, Hagarty, Cowen, "Java Virtual Threads: a Case Study", InfoQ, July 2024 [link](https://www.infoq.com/articles/java-virtual-threads-a-case-study/) | `read` |
| <a id="r25"></a>25 | OpenJDK, `Poller.java` at jdk-26-ga [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/sun/nio/ch/Poller.java) | `read` |
| <a id="r26"></a>26 | OpenJDK, JDK 21, General Availability on September 19, 2023 [link](https://openjdk.org/projects/jdk/21/) | `read` |
| <a id="r27"></a>27 | Lua 5.4 Reference Manual, Coroutines [link](https://www.lua.org/manual/5.4/manual.html) | `read` |
| <a id="r28"></a>28 | Microsoft, C# documentation, "Asynchronous programming scenarios", read December 2026 [link](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming/async-scenarios) | `read` |
| <a id="r29"></a>29 | OpenJDK, JDK 24, General Availability on March 18, 2025 [link](https://openjdk.org/projects/jdk/24/) | `read` |
