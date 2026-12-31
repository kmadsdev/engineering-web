<!-- HP-05.74 | deep | L -->
# Memory Models & Happens-Before
`HP-05.74` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Basics · about 73 minutes

A program with several threads hands things over: one part finishes something, raises a flag, and another part sees the flag and takes it. A memory model is the contract that says when the other part may trust the flag. Every lock, queue and web server stands on it. After this page you can explain at dinner why a raised flag may stand over an empty box, hand data between threads safely in five languages, watch the forbidden result come up on a real processor, and build a small checker that finds it without luck.

**Needs**: [Race Conditions & Critical Sections](../race-conditions-critical-sections/README.md). **Leads to**: [Atomics & Memory Barriers](../../synchronization-primitives/atomics-memory-barriers/README.md), [Mutex](../../synchronization-primitives/mutex/README.md), [Compare-and-Swap](../../synchronization-primitives/compare-and-swap/README.md), [Double-Checked Locking](../../concurrency-patterns/double-checked-locking/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 8 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">An Empty Box, a Proud Flag</a></td><td>How a raised flag can stand over an empty box, although nobody made a mistake</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Early Look</a></td><td>Why it can also go wrong when the sender does everything right</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">One Sentence for Both</a></td><td>The rule that makes the flag trustworthy, and why each side needs its half</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Box to Two Numbers in Memory</a></td><td>The words of the page, where the picture ends, and the whole idea in one breath</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Moved Lines -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Moved Lines</h3>
    <h8>Three Amadous</h8></td>
    <td nowrap><code>MV-05</code></td><td><a href="#mv-05">Who Moves Your Lines</a></td><td>What the compiler, the core and the write buffer may change, and what they may not</td></tr>
    <!-- The Rule -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Rule</h3>
    <h8>One chain</h8></td>
    <td nowrap><code>HB-06</code></td><td><a href="#hb-06">Happens-Before</a></td><td>The relation that decides what a thread may count on, and why it isn't about clocks</td></tr>
    <tr><td nowrap><code>HB-07</code></td><td><a href="#hb-07">Release & Acquire</a></td><td>The two words that make the bridge, in C, C++, Rust and Java</td></tr>
    <tr><td nowrap><code>HB-08</code></td><td><a href="#hb-08">One Flag, Many Fields</a></td><td>How one flag carries ten plain writes along, and which line it doesn't cover</td></tr>
    <tr><td nowrap><code>HB-09</code></td><td><a href="#hb-09">Bridges You Already Use</a></td><td>Lock, start, join, queue and channel, and what each of them promises to whom</td></tr>
    <!-- The Contract -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Contract</h3>
    <h8>What the language signs</h8></td>
    <td nowrap><code>LG-10</code></td><td><a href="#lg-10">Data Races & the Deal</a></td><td>Why you may think in simple steps if you keep one condition</td></tr>
    <tr><td nowrap><code>LG-11</code></td><td><a href="#lg-11">What Each Language Promises</a></td><td>What a forgotten bridge costs in C, Java, Go, Rust, JavaScript and Python</td></tr>
    <tr><td nowrap><code>LG-12</code></td><td><a href="#lg-12">Lock, Queue or Flag</a></td><td>Which tool to take, and when a bare flag is the right one</td></tr>
    <tr><td nowrap><code>LG-13</code></td><td><a href="#lg-13">Safe Publication</a></td><td>How to show a new object to other threads so that nobody sees it half built</td></tr>
    <tr><td nowrap><code>LG-14</code></td><td><a href="#lg-14">Five Neighbors, Five Questions</a></td><td>Race condition, coherence, happens-before and linearizability, told apart</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 35 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>Three mornings again</h8></td>
    <td nowrap><code>SM-15</code></td><td><a href="#sm-15">The Flag Overtakes, Step by Step</a></td><td>How a write buffer raises the flag over an empty box, step by step</td></tr>
    <!-- Litmus Tests -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Litmus Tests</h3>
    <h8>Small questions to a processor</h8></td>
    <td nowrap><code>LT-16</code></td><td><a href="#lt-16">The Box Test on Real Cores</a></td><td>How often the flag stands over an empty box, and what each half of the note is worth alone</td></tr>
    <tr><td nowrap><code>LT-17</code></td><td><a href="#lt-17">Two Empty Boxes</a></td><td>The result that release and acquire don't prevent, and that x86 shows as well</td></tr>
    <tr><td nowrap><code>LT-18</code></td><td><a href="#lt-18">Three Machines, Every Order</a></td><td>What one memory, a pocket and free order allow, and how six famous tests tell them apart</td></tr>
    <tr><td nowrap><code>LT-19</code></td><td><a href="#lt-19">Zero Times Is No Proof</a></td><td>What a test without a failure is worth, and what counts as proof instead</td></tr>
    <!-- The Compiler -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Compiler</h3>
    <h8>Amadou at his desk</h8></td>
    <td nowrap><code>CO-20</code></td><td><a href="#co-20">The Slip That Was Thrown Away</a></td><td>How a compiler raises the flag first, on x86 as well</td></tr>
    <tr><td nowrap><code>CO-21</code></td><td><a href="#co-21">Harmless Races</a></td><td>Why "it's only a counter" and "both write the same value" are no excuses in C</td></tr>
    <tr><td nowrap><code>CO-22</code></td><td><a href="#co-22">The Loop That Reads Once</a></td><td>What becomes of <code>while (!flag)</code> with an ordinary flag, and why the compiler is right</td></tr>
    <tr><td nowrap><code>CO-23</code></td><td><a href="#co-23">Right Order, Wrong Result</a></td><td>The machine code of the two words on ARM and x86, and what x86 gives you for free</td></tr>
    <tr><td nowrap><code>CO-24</code></td><td><a href="#co-24">Java's Loop That Never Ends</a></td><td>How often a waiting thread misses a plain flag for good, in 20 starts of each version</td></tr>
    <!-- The Edges -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Edges</h3>
    <h8>Where contracts get thin</h8></td>
    <td nowrap><code>ED-25</code></td><td><a href="#ed-25">Torn Values</a></td><td>When a single number or reference can be seen half old and half new</td></tr>
    <tr><td nowrap><code>ED-26</code></td><td><a href="#ed-26">volatile in C Is Another Word</a></td><td>One word, two meanings: threads in Java, devices in C</td></tr>
    <tr><td nowrap><code>ED-27</code></td><td><a href="#ed-27">Values Out of Nowhere</a></td><td>The hole that the standards close with a sentence instead of a rule</td></tr>
    <tr><td nowrap><code>ED-28</code></td><td><a href="#ed-28">Pointers, the Alpha & the Linux Kernel</a></td><td>An order that nearly every processor keeps, and a kernel with its own memory model</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three faults, one cause each</h8></td>
    <td nowrap><code>RC-29</code></td><td><a href="#rc-29">Plan 9, 1997: Two Empty Boxes at Bell Labs</a></td><td>An impossible result on machines with several Pentium Pros</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">HotSpot's park(), 2009: The Zero That Came Too Late</a></td><td>How a write in the pocket put Java threads to sleep for good</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">MariaDB, 2021: The Key That Was Already Gone</a></td><td>A crash on ARM in a table that had long been carried over, and a test that ran too short</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From every order to real cores</h8></td>
    <td nowrap><code>BY-32</code></td><td><a href="#by-32">The Box in Six Steps</a></td><td>A checker for three machines in Python, then the box in C and Java</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Break It: One Line Below the Flag</a></td><td>The commonest way to lose the promise, found by the checker in every machine</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Exercises</a></td><td>Four questions from counting results to a counter without a lock</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td nowrap><code>RF-35</code></td><td><a href="#rf-35">Common Mistakes & Formulas</a></td><td>What people get wrong about order, and the few sums worth keeping</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Glossary</a></td><td>The terms of this page, each in one sentence</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A mailbox at a country road, on three mornings. No computer needed.

<a id="id-01"></a>
## `ID-01` An Empty Box, a Proud Flag
<!-- The Idea | A scene | How a raised flag can stand over an empty box, although nobody made a mistake -->
Ginny keeps bees at the end of a long road. Every morning she writes on a slip how many jars of honey she can sell that day. The slip goes into the mailbox at the road. Fernanda, who drives the mail car, takes it to the shop in town.

![A mailbox with a rounded top on a wooden post, written all over. At its side a small flag stands straight up](./figures/flag-up.jpg)
*Figure 1: Flag up: there's something to collect. This box stands on Mailbox Peak and is written all over, but the flag at its side is the same as on any country road. Photo: Michael Cline, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Mailbox_Peak_mailbox.jpg). Scaled down.*

Fernanda doesn't stop at every box. She stops where the little red flag is up. So there are two steps: slip in, flag up. It has worked for years.

Today Ginny writes "42 jars" and gives the slip to Amadou, who's going out anyway. Amadou is practical. The path from the house reaches the box on the side of the flag, and the door of the box is on the other side, at the road. The garden gate behind him still has to be shut, too. So he raises the flag in passing, goes back to the gate, and then walks round the box with the slip. **For him it makes no difference.** In the end the slip is in and the flag is up.

At that very moment Fernanda comes along. Amadou is behind the hedge at the gate, she sees nobody. The flag is up. She opens the box: nothing. She writes "Ginny: 0 jars" on her list and drives on.

![Three pictures. A mailbox with a red flag and an open door. At 10:00 Amadou raises the flag, the slip is still in his pocket. At 10:01 Fernanda stands before the raised flag and the empty box. At 10:02 the slip with the 42 is in, and the mail car has gone](./figures/proud-flag.svg)
*Figure 2: Two steps in the other order. Nobody who only watches Amadou can see anything wrong.*

<a id="id-02"></a>
## `ID-02` The Early Look
<!-- The Idea |  | Why it can also go wrong when the sender does everything right -->
The next morning Ginny says: "First the slip, then the flag, please." Amadou does exactly that. And it goes wrong again.

It's hot, and the door of the box hangs open. Fernanda is just as practical as Amadou. While the car is still rolling round the bend, she already glances into the box: empty. She looks back at the road. When she reaches the box, she sees that the flag is up. She has looked into the box already, so she doesn't look again. "Ginny: 0 jars."

![Four pictures. At 10:00 Fernanda glances into the open box from the bend, it's empty. At 10:02 Amadou puts the slip in, and a moment later he raises the flag. At 10:03 Fernanda sees the flag and uses her glance from 10:00](./figures/early-look.svg)
*Figure 3: This time the sender keeps the order and the receiver doesn't. What she knows about the box is older than what she knows about the flag.*

Who's at fault? Both did their work correctly, seen by themselves. Amadou delivered everything. Fernanda looked at both things. But on the first morning he changed an order, and on the second she did, and each time it seemed to be nobody's business. It was somebody's business: the person on the other side.

<a id="id-03"></a>
## `ID-03` One Sentence for Both
<!-- The Idea |  | The rule that makes the flag trustworthy, and why each side needs its half -->
On the third morning a note hangs at the box, with one line for each side:

- **For whoever raises the flag**: everything that belongs to this flag is in the box *before* the flag goes up.
- **For whoever sees the flag**: look into the box only *after* you have seen the flag up.

![Three pictures. At 10:02 Amadou puts the slip in, and a moment later he raises the flag. At 10:03 Fernanda sees the flag up, and only then looks into the box: 42 jars](./figures/sentence.svg)
*Figure 4: Two halves of one promise. If one half is missing, the promise is gone.*

Look at what the note doesn't say. It doesn't say when the flag goes up. It doesn't say that Amadou has to hurry, or that Fernanda finds something every day. If she comes at 10:00, the flag is down and she drives on, and that's fine. The note only says: **if you see the flag, you also find what was put in before it.**

It also covers more than one slip. If Amadou puts in the slip, a jar to taste and a letter for the shop, and then raises the flag, Fernanda finds all three. One flag speaks for everything that came before it.

<a id="id-04"></a>
## `ID-04` From the Box to Two Numbers in Memory
<!-- The Idea |  | The words of the page, where the picture ends, and the whole idea in one breath -->
A computer does many things at once. Its processor has several **cores**, and each core works through a list of steps of its own. When one core has a result for another one, it does what Ginny does: it writes the result into memory, and then it writes a second number that means "ready".

![On the left Ginny's core with the steps "write jars = 42" and "write flag = up". In the middle the memory with the two numbers. On the right Fernanda's core with "look at the flag" and "look at the jars"](./figures/computer.svg)
*Figure 5: The same morning in a computer. The two numbers don't know that they belong together. Only the two programs know it.*

And there are Amadous everywhere. The tool that translates your program may swap two steps if the program itself can't tell. The core keeps results in its pocket for a moment and goes on working. The core on the other side looks at the second thing before it has finished with the first, to save time. All of them make programs much faster, and all of them look only at *one* list of steps.

| Word | In the scene | In plain words |
|---|---|---|
| Memory | the mailbox with its flag | the place where cores can leave numbers for each other |
| Thread | Ginny, Fernanda | one list of steps that's worked through |
| Flag | the red flag | a number that only says "the other thing is ready" |
| Reordering | Amadou raises the flag first | steps take effect in another order than written |
| Release | "in the box before the flag goes up" | the promise of the one who raises the flag |
| Acquire | "look only after you've seen the flag" | the promise of the one who sees it |
| Happens-before | slip, flag, Fernanda sees it, Fernanda looks | a chain of steps in which each one can count on those before it |
| Memory model | the note at the box | the contract of a language: which orders are promised, and to whom |

**Where the picture stops being true.** Fernanda is a person: a raised flag over an empty box makes her suspicious, and tomorrow she comes again. A program that has read 0 goes on with it at once, and nothing seems odd. Amadou is one man, and in a computer he's two different things: the translator of your program, and a small store inside the core. And a morning lasts minutes. The swaps inside a processor are mostly over in less than a millionth of a second, while what the translator does can last for ever: a program that was told to wait for the flag may look once and never again.

**Where you've met it.** Every app that loads a picture in the background and then shows it has such a flag inside. Your phone hands over data between its cores all day long. You notice nothing, because the people who built the system wrote both halves of the note.

**In one breath**: Computers do steps in another order than written, as long as the one who does them can't tell. Somebody else can tell, because they may see the flag before the thing that it announces. So both sides make a promise: everything in before the flag goes up, and no look inside before the flag is seen.

How do you tell a computer to keep that promise, and what does your language do if you forget?

# Level 2: How it works
Ginny's honey goes online. A thread computes how many jars are for sale, another one answers the customers, and between them lie two numbers in memory.

**Words of this level.** The ones that only one topic needs are explained there.

- **The machine.** *To read* and *to write*: to copy a number out of memory or into it. *Cache*: a small, fast memory close to a core, with copies of what it used last. *Write buffer* (also store buffer): a short waiting line inside a core for numbers on their way to memory. *Processor families*: x86 is the family of Intel and AMD, in most servers and PCs. ARM is the family in phones, in newer Macs and in more and more servers. A *nanosecond* (ns) is a billionth of a second.
- **The program.** *Compiler*: translates source code into steps for the processor. *C, C++, Java, Go, Rust, JavaScript, Python*: languages in which programs are written. *Atomic*: a number that the language lets several threads touch at once, always whole. *Lock* (or mutex): lets one thread at a time into a piece of code. *Queue*, or *channel* in Go: a waiting line into which one thread puts things and from which another one takes them. *To join* a thread: to wait until it has ended.
- **Java's words.** *`volatile`*: written before a field that several threads use. It makes the field a flag with both halves of the note, and more. *`final`*: a field that gets its value once and keeps it. *`static`*: a field that exists once for the whole class. *Constructor*: the code that fills in a new object, and `this` is that object. *`long`, `double`*: numbers of 64 bits, twice as wide as an `int`.

```mermaid
flowchart LR
  S["your lines:<br/>jars = 42<br/>flag = 1"] --> C["compiler<br/>may swap, drop<br/>or join them"]
  C --> K["core<br/>runs steps early<br/>if it can"]
  K --> B["write buffer<br/>holds writes back"]
  B --> M["memory and caches<br/>everybody sees it here"]
```

*Figure 6: Amadou's way to the box. Your two lines pass three places where their order can change, before another core can see them.*

One handover goes like this:

1. Ginny's thread writes 42 into `jars`.
2. It writes 1 into `flag`, with the word *release*: everything above has to be visible first.
3. Fernanda's thread reads `flag`, with the word *acquire*: everything below has to wait for this read.
4. If it reads 1, it reads `jars` and gets 42. If it reads 0, it comes back later.

## Reference box
| Parameter | Value | Origin |
|---|---|---|
| The slip | `jars`, 0 at the start, then 42 | set |
| The flag | `flag`, 0 at the start, then 1 | set |
| Ginny's thread | writes `jars`, then `flag` | set |
| Fernanda's thread | reads `flag` into `r1`, then `jars` into `r2` | set |
| The forbidden result | `r1 = 1` and `r2 = 0`: flag up, box empty | set |
| One minute of the scene | 50 ns | set |
| A number travels from core to core | 50 ns, one minute | set |
| A write whose place another core still has a copy of | 100 ns until it lands, two minutes | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Measured values come from one Apple computer, described at the start of Level 3.

<a id="mv-05"></a>
## `MV-05` Who Moves Your Lines
<!-- Moved Lines | Three Amadous | What the compiler, the core and the write buffer may change, and what they may not -->
Amadou may do things in any order, as long as Ginny gets what she asked for. Compilers and processors work by the same rule. A thread that runs alone must get the results it would have had line by line. This is often called the **as-if rule**. It says nothing about what *other* threads see.

| Who | What it does | Why it pays | What another thread may see |
|---|---|---|---|
| Compiler | keeps a number in the core instead of reading it again, drops a write that's overwritten later, swaps independent lines | fewer steps | a flag that never changes, or that goes up too early |
| Core | starts a read before earlier steps are done | a read can take as long as hundreds of steps | an old slip next to a new flag |
| Write buffer | keeps a write until its place in the cache is free for it | the core doesn't have to wait | your next read done before your write is visible, on x86 and ARM. On ARM also a flag before its slip |

Three things stay in order on every processor that you're likely to meet. Steps that need each other's result do. Reads and writes of the *same* place by one thread do. And all threads agree on the order in which one single place changed, which is the work of [cache coherence](../../../hardware-silicon/memory-hierarchy/cache-coherence/README.md). **The trouble always needs two places**: the slip and the flag.

That's also why you don't notice it while testing with one thread. Every shortcut is chosen so that this one thread can't tell.

<a id="hb-06"></a>
## `HB-06` Happens-Before
<!-- The Rule | One chain | The relation that decides what a thread may count on, and why it isn't about clocks -->
When may Fernanda count on the slip? When there's an unbroken chain from "slip in" to "I look". Every memory model builds this chain from three pieces:

1. **In one thread**, each line comes before the next one, as written.
2. **Between two threads**, a release comes before the acquire that sees its value. Such a bridge is called *synchronizes-with*. Locks, queues and starting a thread are bridges of the same kind ([HB-09](#hb-09)).
3. **Chains join**: if A comes before B, and B before C, then A comes before C.

![Two columns of steps. Left, Ginny's thread: write jars, write flag with release. Right, Fernanda's thread: read flag with acquire, read jars. An arrow goes from the write of the flag to the read that saw it, and the four steps form one chain](./figures/chain.svg)
*Figure 7: From "jars = 42" to the read of `jars` leads one unbroken chain. If the arrow in the middle is missing, the two columns have nothing to do with each other.*

If A happens before B, then B sees what A did, or something newer. That's the whole promise. Java's own specification says it in one line: the first is "visible to and ordered before the second" [[1]](#r1).

**It isn't about time.** Two steps can lie a whole second apart on the clock and still have no chain between them. Then the later one may see the old value. The other direction surprises as well: "A happens before B" doesn't force the machine to do A first. If nobody can tell the difference, it may still swap them, and Java's text says so [[1]](#r1). Happens-before is a promise about what's *seen*, not a timetable.

**If there's no chain in either direction**, the two steps are called *concurrent*. "It was surely done by then" isn't an argument. Neither is `sleep`: Java's specification warns that a compiler doesn't have to reload anything after a `Thread.sleep` [[1]](#r1).

Sources: [[1]](#r1)

<a id="hb-07"></a>
## `HB-07` Release & Acquire
<!-- The Rule |  | The two words that make the bridge, in C, C++, Rust and Java -->
The two lines of the note at the box are two words in a program. The one who raises the flag says **release**. The one who looks at it says **acquire**. Here in C:

```c
int jars;                 /* an ordinary number */
atomic_int flag;          /* the only one that both threads touch at any moment */

/* Ginny's thread */
jars = 42;
atomic_store_explicit(&flag, 1, memory_order_release);

/* Fernanda's thread */
if (atomic_load_explicit(&flag, memory_order_acquire) == 1)
    sell(jars);           /* always 42 */
```

- **Only the flag is special.** `jars` stays an ordinary number, because nobody touches it without having seen the flag.
- **Release**: no line that stands above it in the program may take effect after it. **Acquire**: no line that stands below it may take effect before it. In the other direction both let lines pass.
- **It takes both, and on the same place.** A release that nobody acquires makes no bridge. Nor does an acquire that reads an older value: if Fernanda sees the flag down, she's promised nothing.
- **It isn't a push.** Release doesn't hurry the write along. It only fixes the order.

Two more words belong to the family. `relaxed` is the weakest: the number is always whole and may be touched by many threads, but it promises nothing about other numbers. `seq_cst` is the strongest: like release and acquire, and in addition all `seq_cst` operations of the whole program stand in one single order, the same for every thread.

| Language | Raise the flag | Look at the flag |
|---|---|---|
| C, C++ | `memory_order_release` | `memory_order_acquire` |
| Rust | `flag.store(true, Ordering::Release)` | `flag.load(Ordering::Acquire)` |
| Java | write a `volatile` field, or `VarHandle.setRelease` | read a `volatile` field, or `VarHandle.getAcquire` |
| Go | `flag.Store(true)` of `sync/atomic` | `flag.Load()` |
| JavaScript | `Atomics.store(a, 0, 1)` | `Atomics.load(a, 0)` |

The atomic operations of Go and JavaScript in this table, Java's `volatile` and the default of C++ for atomics are of this strongest kind [[1]](#r1)[[2]](#r2)[[4]](#r4)[[19]](#r19). When you need that is shown in [LT-17](#lt-17). What each word costs, and which instruction it becomes, belongs to [Atomics & Memory Barriers](../../synchronization-primitives/atomics-memory-barriers/README.md).

Sources: [[1]](#r1)[[2]](#r2)[[4]](#r4)[[19]](#r19)

<a id="hb-08"></a>
## `HB-08` One Flag, Many Fields
<!-- The Rule |  | How one flag carries ten plain writes along, and which line it doesn't cover -->
Amadou can put three things into the box and raise one flag. It's the same in a program: the bridge carries **everything** that the first thread did before the release, whatever and however much it is.

```java
class Offer {
    int jars, cents;                 // ordinary fields
    String label;
    volatile boolean ready;          // one flag for all three

    void publish() { jars = 42; cents = 850; label = "linden"; ready = true; }
    String show()  { return ready ? jars + " x " + label + " at " + cents : "come back later"; }
}
```

Whoever sees `ready` sees all three fields. Libraries are built on this. Put an object into a `BlockingQueue`, Java's queue for threads, and the one who takes it out also sees everything that you did *before* putting it in, even in objects that were never in the queue.

Three ways to spoil it:

- **A line below the flag.** `ready = true; label = "linden";` isn't covered. Such a line comes in with a later change, looks harmless, and no test complains. [BY-33](#by-33) shows it.
- **A second round with the same flag.** If Ginny changes `jars` tomorrow while the flag is still up from today, Fernanda can read in the middle of it. Lowering the flag first doesn't help: she may have seen it up a moment before. One flag covers one handover. For repeated ones take a queue, a lock, or a new object each time.
- **Looking at another flag.** The bridge exists only between a release and an acquire of the same place.

<a id="hb-09"></a>
## `HB-09` Bridges You Already Use
<!-- The Rule |  | Lock, start, join, queue and channel, and what each of them promises to whom -->
Most programs never mention release or acquire, and still work. The tools that you use every day contain both.

| Tool | Everything before this ... | ... is visible after this | Promised by |
|---|---|---|---|
| Lock | `unlock` | the next `lock` of the *same* lock | C, C++, Java, Go, Rust [[1]](#r1)[[2]](#r2)[[3]](#r3)[[5]](#r5) |
| Starting a thread | the start | the first step of the new thread | Java [[1]](#r1), Go [[2]](#r2) |
| Waiting for its end | the last step of the thread | `join` returns | Java [[1]](#r1) |
| Channel | sending | receiving it is complete | Go [[2]](#r2) |
| `volatile` field | writing | a read that comes later | Java [[1]](#r1) |

- **The end of a goroutine is no bridge.** That's Go's kind of thread, and Go's document says that it isn't guaranteed to be synchronized before anything [[2]](#r2). Let it send something through a channel at its end, and wait for that.
- **A lock only helps those who take it.** Writing under the lock and reading without it leaves the reader without a bridge. It's one of the commonest mistakes, and it hides behind the thought "I'm only reading".
- **How a lock does it** is in [Mutex, MO-16](../../synchronization-primitives/mutex/README.md#mo-16): `lock` contains an acquire, `unlock` a release.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[5]](#r5)

<a id="lg-10"></a>
## `LG-10` Data Races & the Deal
<!-- The Contract | What the language signs | Why you may think in simple steps if you keep one condition -->
Nobody could write programs if they had to think about write buffers all day. So languages offer a deal. You keep one condition, and get a simple world for it.

- **Your side**: no **data race**. Two threads never touch the same place, one of them writing, without a chain between them, unless the place is atomic.
- **Their side**: then the program behaves as if there were *one* memory, and the steps of all threads happened in it one after the other, those of each thread as written. This simple world is called **[sequential consistency](../../../distributed-systems/consistency-models/sequential-consistency/README.md)**. Leslie Lamport described it in 1979 [[6]](#r6).

The deal is known as DRF-SC ("data-race-free programs are sequentially consistent"). Sarita Adve and Mark Hill formulated it for processors in 1990 [[7]](#r7), and today's languages took it over. Java's specification calls it "an extremely strong guarantee for programmers" and gives the reason: whoever looks for data races only has to look in the simple world [[1]](#r1).

So your question is never "could the processor swap these?" It's: **"Is there a pair of accesses without a chain?"** You can answer that with the source code alone, and a tool can help: [ThreadSanitizer](../race-conditions-critical-sections/README.md#fr-17) searches for exactly such pairs.

Two borders of the deal:

- **In C, C++ and Rust it holds as long as your atomics use the strongest order**, `seq_cst`. With release and acquire or `relaxed`, you leave the simple world on purpose.
- **Free of data races isn't free of mistakes.** "Look first, then act" can fail with perfect bridges. That's a race condition, and it belongs to [the neighbor page](../race-conditions-critical-sections/README.md#rs-05).

Sources: [[1]](#r1)[[6]](#r6)[[7]](#r7)

<a id="lg-11"></a>
## `LG-11` What Each Language Promises
<!-- The Contract |  | What a forgotten bridge costs in C, Java, Go, Rust, JavaScript and Python -->
What if you break the condition? Here the languages differ a lot. The question for each is: what can an ordinary number show if two threads touch it without a bridge?

| Language | A data race means | What a racy read of one number can give | Bridges |
|---|---|---|---|
| C, C++ | [undefined behavior](../../../languages-compilers/compiler-optimization/undefined-behavior/README.md): no promise for the whole program any more [[3]](#r3)[[5]](#r5) | anything, also things that no write put there | atomics, locks, threads |
| Rust | the same, but the compiler refuses ordinary code with a data race. Only blocks marked `unsafe`, in which the programmer vouches for the rules, can have one [[8]](#r8)[[9]](#r9) | anything | the same rules as C++20 [[8]](#r8) |
| Java | a legal program with odd results | a value that some write put there, perhaps an old one. `long` and `double` may come in two halves [[1]](#r1) | `volatile`, locks, start, join |
| Go | a mistake, and the program may stop and report it [[2]](#r2) | up to the size of a machine word, today 64 bits: a value that was really written. Larger things such as strings can be a mixture of two [[2]](#r2) | channels, locks, `sync/atomic` |
| JavaScript | "there is no undefined behaviour", but "astonishments" [[4]](#r4) | an old value, or a mixture. Only a special block of memory, a `SharedArrayBuffer`, can be shared at all | `Atomics` |
| Python | the manual lists, type by type, what several threads may do without a lock, and recommends locks all the same [[10]](#r10)[[11]](#r11) | in the usual build one thread runs at a time. The free-threaded build, a separate version of Python, lets them run side by side | `threading.Lock`, `queue.Queue` |

- **"Undefined" isn't "old value".** A C compiler may assume that there's no data race, and builds on it. [CO-22](#co-22) shows a loop that disappears for that reason.
- **Java can't afford "undefined"**: it was made to run programs of strangers without letting them touch anything else on the computer, however badly they're written. So it promises something even to broken programs.
- **Go stands in between**, and says so: a race is a mistake, but one with limits, so that it can still be found [[2]](#r2).

Go and Rust aren't installed on the computer of this page. Their rows follow their manuals.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)[[5]](#r5)[[8]](#r8)[[9]](#r9)[[10]](#r10)[[11]](#r11)

<a id="lg-12"></a>
## `LG-12` Lock, Queue or Flag
<!-- The Contract |  | Which tool to take, and when a bare flag is the right one -->
Most of the time you shouldn't write a flag at all. Go's document on its memory model puts the advice at the top: if you have to read the rest to understand your program, "you are being too clever" [[2]](#r2).

```mermaid
flowchart TB
  Q1{"Do two threads<br/>need the same data?"} -->|no| A["keep it in one thread"]
  Q1 -->|yes| Q2{"Does one hand it over<br/>and never touch it again?"}
  Q2 -->|yes| B["a queue or a channel"]
  Q2 -->|no| Q3{"Does it ever change<br/>after it's ready?"}
  Q3 -->|yes| C["a lock, for readers too"]
  Q3 -->|no| D["one flag or one reference:<br/>volatile, or release and acquire"]
```

*Figure 8: Four answers, from the simplest to the most delicate. The bare flag comes last, and only for data that stays as it is.*

| Take | When | It loses when |
|---|---|---|
| Queue or channel | one thread produces, another one consumes | both need the data at the same time |
| Lock | several fields change together, again and again | nearly everybody only reads, and very often |
| `volatile`, `seq_cst` on both sides | a flag "ready" or "stop", a reference to a finished object | you need "look and change in one step": that's [compare-and-swap](../../synchronization-primitives/compare-and-swap/README.md) |
| Release and acquire | the same handover, in a library where a measurement shows that the order costs something | two threads each write one place and read the other's: [LT-17](#lt-17) |
| `relaxed` | a counter for statistics that announces nothing | somebody concludes something else from its value |

A useful rule for reviews: every atomic that isn't `seq_cst` has a comment that names its partner, "pairs with the acquire in `show()`". If nobody can name the partner, there's no bridge.

Sources: [[2]](#r2)

<a id="lg-13"></a>
## `LG-13` Safe Publication
<!-- The Contract |  | How to show a new object to other threads so that nobody sees it half built -->
An object is a box with several slips. A thread builds it and then stores a reference to it where others can find it. **The reference is the flag.** Without a bridge, another thread can see the reference and still find empty fields behind it.

```java
offer = new Offer(42, 850);      // three steps: get memory, fill in the fields, store the reference
```

If `offer` is an ordinary field, the last step may become visible before the second. These ways are safe in Java, and each of them is a bridge that you already know:

| Way | The bridge |
|---|---|
| Store the reference in a `volatile` field | writing and reading that field |
| Store and read it under the same lock | unlock, lock |
| Put it into a concurrent queue or map | the library promises it in its documentation |
| Create it before the other thread is started | start |
| Create it in a `static` field with its initial value | the lock that Java takes while it initializes a class |
| Give it only `final` fields, and don't pass on `this` while it's being built | none is needed: whoever finds the object sees these fields as they were at the end of the constructor. The *reference* may still be an old one |

What `final` promises exactly is in [Immutable Objects, ME-17](../../building-blocks/immutable-objects/README.md#me-17). The famous mistake with a check before the lock has [a page of its own](../../concurrency-patterns/double-checked-locking/README.md).

Sources: [[1]](#r1)

<a id="lg-14"></a>
## `LG-14` Five Neighbors, Five Questions
<!-- The Contract |  | Race condition, coherence, happens-before and linearizability, told apart -->
Five terms are often mixed up, because all of them are about order. Each answers a question of its own:

| Term | Its question | In the scene |
|---|---|---|
| [Cache coherence](../../../hardware-silicon/memory-hierarchy/cache-coherence/README.md) | Do all cores agree on how *one* place changed? | everybody saw the same slips in the box, in the same order |
| [Hardware memory ordering](../../../hardware-silicon/instruction-sets/hardware-memory-ordering/README.md) | Which swaps of *two* places does this processor make? | how Amadou works |
| Memory model with happens-before | What does the *language* promise, whatever the processor does? | the note at the box |
| [Race condition](../race-conditions-critical-sections/README.md) | Do my steps break one of *my* rules in some order? | the shop sells 42 jars twice |
| [Linearizability](../../../distributed-systems/consistency-models/linearizability/README.md) | Does a whole system of servers look like one copy? | several boxes in several towns, and they answer like one |

Coherence is always there, and doesn't help here: the slip is coherent and the flag is coherent, and Fernanda still sees them in the wrong order. "The caches will sort it out" is an answer to another question.

Between servers the same thing happens again on a larger scale, with networks in the place of write buffers. The words change, the chain of happens-before stays. It even comes from there: Lamport introduced "happened before" in 1978 for computers that send each other messages.

So far this has been a contract. Does the forbidden result really come, on a computer like the one on your desk?

# Level 3: Under the hood
The three mornings in 200 nanoseconds. Then the same thing on real cores, in the compiler's machine code, and in three systems that were caught out by it.

## Reference machine
| Parameter | Value |
|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns. An ARM processor, 128-byte cache lines |
| C compiler | Apple clang 21 with `-O2`. The code for x86-64 is only compiled and shown here, it wasn't run |
| Java, Python | 26, and 3.9.6 from Apple |
| Counts | median of five runs, in brackets the lowest and the highest. Each program was the only measurement on the computer, other programs went on |

<a id="sm-15"></a>
## `SM-15` The Flag Overtakes, Step by Step
<!-- Slow Motion | Three mornings again | How a write buffer raises the flag over an empty box, step by step -->
Why should the flag be faster than the slip, if it was written later? Because the two numbers lie in different **cache lines**, the blocks of 64 or 128 bytes in which caches move memory about, and each block has its own story.

- Of the line with the **flag** nobody else has a copy. A write into it lands at once.
- Of the line with the **slip** Fernanda's core has an old copy, from yesterday. It has to be crossed out before the 42 may land. This takes 100 ns here, and until then the 42 waits in the write buffer.

An ARM core may let the second write land while the first one is still waiting [[12]](#r12). That's Amadou, who raises the flag first because it lies on his way.

![Slow motion in nine steps. On the left Ginny's core with a write buffer, in the middle the memory with jars and flag, on the right Fernanda's core with an old copy of the slip and her two notes. First the flag lands before the slip, then the early look, then the morning with both words](./figures/overtake.svg)
*Figure 9: Three mornings in slow motion, one minute of the scene is 50 ns. The three set times are in the table of Level 2, [slow.py](slow.py) computes the rest.*

```text
$ python3 slow.py
the flag overtakes, no words
    0 ns  both writes are in the buffer of Ginny's core
    0 ns  the flag lands
   50 ns  Fernanda's core gets the flag: up. It reads the slip from its old copy: 0
  100 ns  the slip lands, Fernanda's old copy is gone
the early look, release only
    0 ns  both writes are in the buffer of Ginny's core
    0 ns  Fernanda's core reads the slip from its old copy: 0
  100 ns  the slip lands, Fernanda's old copy is gone
  100 ns  the flag lands
  150 ns  it gets the flag: up. It uses the 0
release and acquire
    0 ns  both writes are in the buffer of Ginny's core
  100 ns  the slip lands, Fernanda's old copy is gone
  100 ns  the flag lands
  150 ns  Fernanda's core gets the flag: up. Only now it asks for the slip
  200 ns  it gets the slip: 42
```

- **The flag overtakes** at 0 ns, and at 50 ns Fernanda's core sees it and reads an empty box. The slip lands at 100, two minutes late. This is the first morning.
- **The early look** happens although Ginny's side has its word: with `release` the flag waits for the slip, and both land in the right order. But Fernanda's core takes its second read first, because the two don't need each other and the old copy of the slip lies right there. That read is done at 0 ns. For the flag it asks at 100, and the answer arrives at 150. She has two values from two different moments.
- **With both words** her read of the slip waits for the flag. By then the old copy is crossed out, so the slip has to be fetched, and arrives at 200 ns. The answer comes 150 ns later than on the first morning. That's the price, and she gets 42 for it.

The times are chosen so that they fit the scene. On the computer of this page a write lands sooner, within some 20 ns ([LT-17](#lt-17)).

Sources: [[12]](#r12)

<a id="lt-16"></a>
## `LT-16` The Box Test on Real Cores
<!-- Litmus Tests | Small questions to a processor | How often the flag stands over an empty box, and what each half of the note is worth alone -->
A program of a few lines that asks a processor one question is called a **litmus test**, after the paper strip that shows acid or not. The question here: can a core see the flag up and the box old? It's so well known that it has a name, *message passing*.

[litmus.c](litmus.c) asks it like this. One core writes 1, 2, 3 and so on into the box, and each time the same number on the flag behind it. The other core looks two million times at the flag and then into the box. If the number in the box is smaller than the one on the flag, that's the forbidden result: the flag says "day 7", and the slip is from day 6.

```text
$ python3 litmus.py box
flag up, box older: median (lowest to highest) of 5 runs of 2,000,000
no words              661,732 = 33.0866 %   (650,090 to 677,142)
release only                1 =  0.0001 %   (0 to 61)
acquire only              142 =  0.0071 %   (69 to 43,883)
both                        0 =  0.0000 %   (0 to 0)
```

- **Without words** it isn't rare at all: 33.0866 % of all looks. Don't take that as a rate: it moves widely from run to run, and on a busy computer the same program has also shown only a few dozen. What counts is that it comes at all. This test is built to provoke it, because the two cores fight for both lines without a rest. In an ordinary program it may be one case in millions.
- **One half of the note isn't enough.** The bad result still came: with release alone the median was 1, with acquire alone 142. Read these two rows as "it comes", not as a rate. The 0 in brackets is a run of two million looks with release alone that didn't show it once. Whoever tests only that version, and only once, may take it for correct.
- **With both** it didn't come in any run. The count alone doesn't prove that it can't ([LT-19](#lt-19)), the chain in [HB-06](#hb-06) does.

It's the processor alone that does this. All four versions use atomic numbers, and the machine code of the first has the two writes and the two reads exactly in the order of the program ([CO-23](#co-23)).

<a id="lt-17"></a>
## `LT-17` Two Empty Boxes
<!-- Litmus Tests |  | The result that release and acquire don't prevent, and that x86 shows as well -->
Ginny and her neighbor Thorolf share one honey press. Whoever wants it sends a note to the *other one's* box, "I'm taking it today", and then looks into their own. Neither walks over: each hands the note to a carrier, who keeps it in a pocket for a moment. No note from the other one: the press is free. That sounds safe. Whoever is later must find the note of the earlier one.

![Three pictures. Two carriers walk between Ginny and Thorolf, each with a note. Ginny and Thorolf each stand before their own empty box. Both stand at the same honey press](./figures/press.svg)
*Figure 10: Both notes are written, and both are still in a pocket. So both boxes are empty, and both neighbors go to the press.*

In a computer the pocket is the write buffer. A core writes its note, the note waits in the buffer, and the core already goes on to the next step: reading the other box. If both do that at the same time, both read 0. The test is called *store buffering*, and no order of the four steps one after the other can explain its result.

```text
$ python3 litmus.py ladder
both boxes empty: median (lowest to highest) of 5 runs of 1,000,000
no words              284,526 = 28.4526 %   (276,990 to 323,851)
release and acquire     4,113 =  0.4113 %   (1,568 to 19,714)
seq_cst                     0 =  0.0000 %   (0 to 0)
seq_cst fence               0 =  0.0000 %   (0 to 0)
seq_cst write only      3,230 =  0.3230 %   (2,963 to 14,334)
```

![Bars in percent. Box test: no words 33.0866, release only and acquire only marked "it comes", both zero. Press test: no words 28.4526, release and acquire 0.4113, seq_cst and a fence zero, seq_cst only on the write 0.3230](./figures/counts.svg)
*Figure 11: The same two words cure the box and not the press. Share of all rounds with the forbidden result, median of five runs, counted by litmus.py. For two rows the count is too unsteady for a number: it comes.*

**Release and acquire don't help here.** Nothing from above sinks below a release, and nothing from below rises above an acquire. But here a write stands above and a read below, and both words let that pair pass. What helps is the strongest order, `seq_cst`, on the write *and* on the read: all such operations have one common order for all threads, and then one of the two notes comes first. That's the rule, and the zeros in the table agree with it. The last row has it only on the write, with an acquire on the read, and that isn't enough. (Don't read the percentages as rates here either: in another measurement the second row stood at 14.5 % and the last one at 18.)

A **fence** between the two lines, an order to empty the pocket before going on, does the same, if it's in both threads and of the strongest kind: `atomic_thread_fence(memory_order_seq_cst)`. Weaker fences also let a write be passed by a later read.

This is the pattern behind every "I announce myself, then I check whether you're there": a thread that goes to sleep while another one brings work, a lock out of plain reads and writes, a "stop" flag with an answer. It's also the only swap that x86 processors make with ordinary reads and writes in ordinary memory [[13]](#r13), and in two of the three cases below it was the cause. (Special instructions that write past the cache, such as `MOVNTI`, are left out of that model [[13]](#r13). Intel's manual calls their order weak and names the fences for them, `SFENCE` and `MFENCE` [[26]](#r26).)

### How long does a write stay in the pocket?
The test can measure it. Let both cores rest between writing and looking, and see when the forbidden result disappears. A cycle is one beat of the core's clock.

```text
$ python3 litmus.py pause
cycles between writing and looking, both miss each other (median of 5 x 200,000 rounds)
   0    23.633 %
  10    16.444 %
  20    40.613 %
  30    37.821 %
  40     2.469 %
  50     0.161 %
  60     0.023 %
  80     0.000 %
 100     0.001 %
 150     0.000 %
 200     0.000 %
```

![A curve that stays large and uneven up to a pause of 30 cycles, falls steeply at 40, and is nearly zero from 50 cycles on](./figures/pause.svg)
*Figure 12: After a rest of about 50 cycles, 20 ns, nearly every note has reached its box. Counted by litmus.py, five runs of 200,000 rounds for each dot.*

Up to 30 cycles the share is large and moves up and down from run to run. Then it falls steeply: at 50 cycles it's 0.161 %. So the pocket is nearly always emptied within some 20 ns on this computer, and a write is private only for that long. That's why such bugs hide so well: a log line for finding the fault takes far longer than 20 ns, and the fault hides. It isn't cured. An interrupt or a busy cache line can stretch the 20 ns at any time.

Sources: [[13]](#r13)

<a id="lt-18"></a>
## `LT-18` Three Machines, Every Order
<!-- Litmus Tests |  | What one memory, a pocket and free order allow, and how six famous tests tell them apart -->
Counting shows what came. To know what *can* come, you need a model of the machine and all of its orders. Three models are enough for most conversations:

![Three machines side by side, each with the two writes jars and flag. One memory: the core writes directly into it. A pocket: jars is first out, flag second, and only one arrow leads to the memory. Any order: jars and flag each have an arrow of their own to the memory](./figures/machines.svg)
*Figure 13: Three carriers. The first delivers at once, the second collects in a pocket and empties it in order, the third does whatever lies on his way.*

| Model | Who works like this | What it can swap |
|---|---|---|
| One memory | no fast processor. It's the simple world of the deal in [LG-10](#lg-10) | nothing |
| A pocket, first in, first out | x86, as Sewell and others described it in 2010 under the name x86-TSO [[13]](#r13) | a write with a later read of another place |
| Any order | roughly ARM | everything that isn't tied together by the same place, a needed result or a word |

The program that you build in [BY-32](#by-32) tries all orders of all steps in each model. Here it runs the tests that the literature uses to tell processors apart:

```text
$ python3 step4.py
                 result in question    one_memory      pocket   any_order
message passing  r1=1 r2=0                     no          no         yes
store buffering  r1=0 r2=0                     no         yes         yes
load buffering   r1=1 r2=1                     no          no         yes
two observers    r1=1 r2=0 r3=1 r4=0           no          no         yes
own pocket (n6)  r1=1 r2=0 x=1                 no         yes         yes
one place        r1=1 r2=2 r3=2 r4=1           no          no          no
```

The program stops with an error if one of these eighteen answers differs from the published ones [[13]](#r13)[[14]](#r14). Read the rows like this:

- **Message passing** is the box. x86 forbids the bad result: writes leave the pocket in order, and reads aren't swapped with reads. Forgotten words can stay hidden there for years.
- **Store buffering** is the press.
- **Load buffering**: each of two threads reads what the other one writes *later*. Only the third machine can do it.
- **Two observers** watch two numbers change, and tell different stories about which came first. On ARM their reads are swapped. Older ARM rules even allowed a write to reach some cores earlier than others. Since a revision that Pulte and others describe in their paper of 2018, a write becomes visible to all other cores at once [[12]](#r12). So an acquire on each observer's first read ends it there. C++ promises that only if all six steps are `seq_cst`: between the two writers there's no chain.
- **Own pocket**: a core sees its own note before anybody else does.
- **One place**: nobody ever sees a single number change in two different orders. That's coherence, and it holds in all three machines and for atomics in every language of this page. Java's ordinary fields don't promise even that: the compiler may use an older read again [[1]](#r1).

**Where the model ends.** The third machine is a sketch: it knows no `if`, no addresses that were computed first, and no writes that a core reads out of its own pocket. For such questions there are the official models, in the next topic.

Sources: [[1]](#r1)[[12]](#r12)[[13]](#r13)[[14]](#r14)

<a id="lt-19"></a>
## `LT-19` Zero Times Is No Proof
<!-- Litmus Tests |  | What a test without a failure is worth, and what counts as proof instead -->
With both words the bad result came 0 times in 10 million looks. What do you know now? Less than it seems.

If the looks were independent, 0 of n would mean: with 95 % certainty the true share is below about 3/n. The sum: (1 − p)ⁿ = 0.05 gives p ≈ 3/n, here 3 in 10 million. A server that hands over 1,000 times a second does 86.4 million handovers a day. At 3 in 10 million that's up to 26 failures a day that this test wouldn't have ruled out. And the looks aren't independent, and they ran on one model of processor, with one compiler, in one mood of the caches.

| Question | What answers it | What it doesn't tell you |
|---|---|---|
| Is it allowed? | the rules: name the release, name the acquire that reads its value, and follow the chain | whether you've overlooked a pair |
| Can a small piece of it go wrong? | a tool that tries the orders of a model instead of waiting for them: herd7 for litmus tests [[27]](#r27), GenMC for C [[15]](#r15), Loom for Rust [[28]](#r28) | anything about code that's too large for it, or about orders that the tool leaves out |
| Is there a pair without a chain in my program? | ThreadSanitizer, Go's `-race` | code that didn't run |
| Does it happen on this processor? | counting, as above | that it *can't* happen |

Counting is worth most as a **control**: the test has to show the fault in the broken version. The authors of the [MariaDB](#rc-31) repair found that the project's own test ran too few rounds to do that.

GenMC is the tool with which the authors of that case confirmed their bug [[15]](#r15). None of the tools in the second row ran here.

Sources: [[15]](#r15)[[27]](#r27)[[28]](#r28)

<a id="co-20"></a>
## `CO-20` The Slip That Was Thrown Away
<!-- The Compiler | Amadou at his desk | How a compiler raises the flag first, on x86 as well -->
Ginny writes "42 jars", asks for the flag, and then corrects the slip to 43. Amadou is still at the kitchen table. Two slips for one box? He throws the first one away: it would be covered by the second anyway. What's left is "flag up, slip 43", in this order.

A compiler does exactly this. It's called *dead store elimination*, and it's one of the oldest ways to make a program faster. [lines.c](lines.c) has the function:

```c
void corrected(struct box *b, int n) { b->jars = n; b->flag = 1; b->jars = n + 1; }
```

[asm.py](asm.py) shows what clang makes of it and of three others. The first column is the address inside the function:

```text
$ python3 asm.py moved
Apple clang version 21.0.0 (clang-2100.1.1.101)

corrected, ARM                    corrected, x86-64
   0  mov w8, #0x1                   0  movl $0x1, 0x100(%rdi)
   4  str w8, [x0, #0x100]           a  incl %esi
   8  add w8, w1, #0x1               c  movl %esi, (%rdi)
   c  str w8, [x0]                   e  retq
  10  ret

wait_first, ARM                   wait_first, x86-64
   0  ldr w8, [x0, #0x100]           0  cmpl $0x0, 0x100(%rdi)
   4  cbz w8, to line 10             7  je to line 10
   8  ldr w0, [x0]                   9  movl (%rdi), %eax
   c  ret                            b  retq
  10  b to line 10                  10  jmp to line 10

wait_count, ARM                   wait_count, x86-64
   0  mov x0, #0x0                   0  xorl %eax, %eax
   4  ret                            2  retq

same_twice, ARM                   same_twice, x86-64
   0  ldr w8, [x0, #0x100]           0  xorl %eax, %eax
   4  cmp w8, #0x0                   2  cmpl $0x0, 0x100(%rdi)
   8  cset w0, ne                    9  setne %al
   c  ret                            c  retq
```

In `corrected`, `str w8, [x0, #0x100]` on ARM writes the flag, and `str w8, [x0]` writes the slip behind it. The write of `n` *before* the flag is gone. For x86-64 the same: `0x100(%rdi)` is the flag, `(%rdi)` the slip. So **the strict order of an x86 processor doesn't protect you**: by the time it gets the code, the flag already stands first.

`same_twice` compares two reads of the slip, one before looking at the flag and one after it. The compiler has removed both reads. Without other threads two reads always agree, so the answer is "yes" for free.

<a id="co-21"></a>
## `CO-21` Harmless Races
<!-- The Compiler |  | Why "it's only a counter" and "both write the same value" are no excuses in C -->
"Yes, it's a race, but a harmless one." In machine code that can be true. In C and C++ it isn't, because the compiler has worked on the lines before they become machine code, and it assumed that nobody else touches your ordinary numbers. Hans Boehm went through the kinds of "benign" races in the literature in 2011, and found for each a sensible compiler step that breaks it, even for two threads that write the *same* value [[16]](#r16).

| The excuse | What a compiler may do |
|---|---|
| "I copy it once and check the copy" | throw the copy away and read again when it needs the value, after somebody has changed it |
| "It's a single number, so it's written in one go" | write it in two pieces. The manual of the Linux kernel gives an example: 0x00010002 as two halves of 16 bits, and says that GCC really does it [[17]](#r17) |
| "Nobody ever sees a value in between" | turn `if (a) b = a; else b = 42;` into `b = 42; if (a) b = a;`. Then others see a 42 that was never meant [[17]](#r17) |
| "It's only a statistic" | keep it in the core for a whole loop, and write it once at the end |

The way out costs little: say that it's shared. `atomic_int` with `memory_order_relaxed` becomes an ordinary load or store on both processor families ([CO-23](#co-23)), and all four rows are forbidden or lose their sting. **`relaxed` is the word for "yes, others touch this, and I don't need an order".** For a counter that several threads raise it takes one more thing: `atomic_fetch_add_explicit(&c, 1, memory_order_relaxed)`, which reads and writes in one step. A load and a store of their own would lose counts, atomic or not.

Sources: [[16]](#r16)[[17]](#r17)

<a id="co-22"></a>
## `CO-22` The Loop That Reads Once
<!-- The Compiler |  | What becomes of `while (!flag)` with an ordinary flag, and why the compiler is right -->
A thread waits for an ordinary flag: `while (!b->flag) {}`. For the compiler this is a loop in which nothing changes the flag. So one look is enough. Go back to the output of [CO-20](#co-20):

- **`wait_first`** looks at the flag once. If it's up, it reads the slip. If it's down, it goes to line 10, and line 10 says: `b to line 10`, jump to line 10. For ever. Fernanda looks out of the window once, sees the flag down, and stares at a photo of it from then on.
- **`wait_count`** counts how often it has to look. The compiler has removed the whole loop, and the function returns 0 without ever looking at the flag.

How can the second one be right? The C standard lets a compiler assume that such a loop ends, if it does no input or output, touches nothing `volatile` or atomic, and its condition isn't a constant [[5]](#r5). If it must end and nothing in it changes the flag, then the flag was up from the start, and the count is 0. Every step of that is sound. What's wrong is the ordinary flag.

The rule is a permission, not a duty. For `wait_first` it would hold as well, but there this clang has kept the spinning. Both are legal for a program with a data race, and the next version may choose differently.

**The control run.** `wait_relaxed` is the same loop with an atomic flag and no order at all:

```text
$ python3 asm.py words
...
wait_relaxed, ARM                 wait_relaxed, x86-64
   0  ldr w8, [x0, #0x100]           0  movl 0x100(%rdi), %eax
   4  cbz w8, to line 0              6  testl %eax, %eax
   8  ldr w0, [x0]                   8  je to line 0
   c  ret                            a  movl (%rdi), %eax
                                     c  retq

wait_acquire, ARM                 wait_acquire, x86-64
   0  add x8, x0, #0x100             0  movl 0x100(%rdi), %eax
   4  ldapr w8, [x8]                 6  testl %eax, %eax
   8  cbz w8, to line 0              8  je to line 0
   c  ldr w0, [x0]                   a  movl (%rdi), %eax
  10  ret                            c  retq
```

Now `cbz w8, to line 0` goes back to the load, on both sides. So the endless loop is the compiler's work, and any atomic cures it. The overtaking in [LT-16](#lt-16) is the processor's work, and only the right order cures that. **Two causes, two cures, and you need both.**

Sources: [[5]](#r5)

<a id="co-23"></a>
## `CO-23` Right Order, Wrong Result
<!-- The Compiler |  | The machine code of the two words on ARM and x86, and what x86 gives you for free -->
What do the words leave behind in the machine code? Here is the sender without words and with `release`:

```text
$ python3 asm.py words
Apple clang version 21.0.0 (clang-2100.1.1.101)

put_relaxed, ARM                  put_relaxed, x86-64
   0  str w1, [x0]                   0  movl %esi, (%rdi)
   4  mov w8, #0x1                   2  movl $0x1, 0x100(%rdi)
   8  str w8, [x0, #0x100]           c  retq
   c  ret

put_release, ARM                  put_release, x86-64
   0  str w1, [x0]                   0  movl %esi, (%rdi)
   4  add x8, x0, #0x100             2  movl $0x1, 0x100(%rdi)
   8  mov w9, #0x1                   c  retq
   c  stlr w9, [x8]
  10  ret
...
```

- **`put_relaxed`** has both stores in the order of the program, `[x0]` first. This is the code that failed in [LT-16](#lt-16). Nobody moved a line here. The core let the second store land first.
- **`put_release`** has `stlr` instead of `str` for the flag: "store, release". One instruction, and the slip has to be visible before it.
- On the other side, `wait_acquire` has `ldapr` instead of `ldr`: "load, acquire". The names and their neighbors are explained in [Atomics & Memory Barriers](../../synchronization-primitives/atomics-memory-barriers/README.md).

**On x86-64 the two versions are the same**, byte for byte: `movl`, `movl`. An x86 core keeps ordinary writes in order among themselves, and reads among themselves [[13]](#r13). So release and acquire need no extra instruction there, and their absence can't be seen in the machine code. They still do half of their work, because they keep the *compiler* from swapping.

That's the trap of a move from x86 to ARM. The source was wrong all the time. The old processor was only too polite to show it.

Sources: [[13]](#r13)

<a id="co-24"></a>
## `CO-24` Java's Loop That Never Ends
<!-- The Compiler |  | How often a waiting thread misses a plain flag for good, in 20 starts of each version -->
Java's specification shows this loop itself: `while (!this.done) Thread.sleep(1000);`, with an ordinary field `done`. The compiler may read the field just once, it says, and then the loop never ends, even if another thread changes the field [[1]](#r1).

[Stop.java](Stop.java) tries it without the sleep. One thread waits for the flag, the main thread raises it after 200 ms. If the waiting thread hasn't noticed 500 ms later, it counts as hung, and the program ends all the same. Each row is 20 new starts:

```text
$ python3 stop.py
Java 26
plain                still waiting 0.5 s after the flag went up: 20 of 20
plain, not compiled  still waiting 0.5 s after the flag went up:  0 of 20
plain, with a hint   still waiting 0.5 s after the flag went up:  0 of 20
volatile             still waiting 0.5 s after the flag went up:  0 of 20
```

- **Plain** hangs in 20 of 20 starts. On this computer that's the normal case and not bad luck.
- **Not compiled** is the control run. With `-Xint`, Java works through the program without translating it into machine code. It reads the field in every round, and nothing hangs. So the cause is the compiler, not the processor.
- **With a hint** the loop calls `Thread.onSpinWait()`, which only tells the processor that somebody is waiting. The flag is as plain as before, and nothing hangs. Nothing promises that: another version of Java may read once again. A log line in the loop would "repair" it just as well, which is why such a fault disappears as soon as you look for it.
- **`volatile`** is the cure, and the only row with a promise.

Java translates a loop only when it has run often enough. In a short test, or in the first moment after the start, the plain flag works. Then the server gets busy, the loop is compiled, and "stop" doesn't stop it any more.

Sources: [[1]](#r1)

<a id="ed-25"></a>
## `ED-25` Torn Values
<!-- The Edges | Where contracts get thin | When a single number or reference can be seen half old and half new -->
Suppose the slip is so wide that Amadou has to put it in as two halves. Fernanda may come between them. This is called **tearing**, and the value that she reads was never written by anybody.

![Two halves of a 64-bit number. Old: 1 and FFFFFFFF. New: 2 and 00000000. Seen: 2 and FFFFFFFF](./figures/torn.svg)
*Figure 14: A counter goes up by one, from 8,589,934,591 to 8,589,934,592. Whoever reads the new upper half with the old lower half sees 12,884,901,887.*

The sum: 2 × 2³² + (2³² − 1) = 12,884,901,887. The other mixture, 1 × 2³² + 0, is 4,294,967,296.

- **Java** allows it for ordinary `long` and `double`, and only for them. `volatile` ones are always whole, and references too [[1]](#r1). It's a rule for small processors, and implementations are encouraged not to use it.
- **Go** promises whole values up to the size of a machine word. A string, a slice or an interface is larger than that: a mixture of two of them can have the length of one and the address of the other. Go's document names memory corruption as a possible result [[2]](#r2).
- **C, C++, Rust**: an ordinary number has no promise at all. An atomic one is always whole.
- **Two fields** that belong together are always "torn" without a lock, in every language. Put them into one object that doesn't change, and exchange the reference: [Immutable Objects, SH-08](../../building-blocks/immutable-objects/README.md#sh-08).

Sources: [[1]](#r1)[[2]](#r2)

<a id="ed-26"></a>
## `ED-26` volatile in C Is Another Word
<!-- The Edges |  | One word, two meanings: threads in Java, devices in C -->
Java's `volatile` is the note at the box. The same word in C and C++ was made for something else: a place in memory behind which a device sits, where each read may have an effect. It tells the *compiler* to do every access that's written, in that order.

| | Java `volatile` | C and C++ `volatile` |
|---|---|---|
| The compiler really reads and writes each time | yes | yes |
| Other lines may not move past it | yes, as with release and acquire | no: ordinary lines may |
| The processor keeps the order | yes | no |
| The value is always whole | yes | not promised |
| Two threads may use it | yes | no, it's still a data race |

One exception confuses people: Microsoft's compiler gives `volatile` the meaning of acquire and release when it builds for x86, and by default it doesn't when it builds for ARM [[25]](#r25). The same source then changes its meaning with the move.

So in C it cures the endless loop of [CO-22](#co-22) and not the empty box of [LT-16](#lt-16). That's a nasty combination: the fault that you see every time goes away, and the one that comes once a week stays. The Linux kernel has a page in its rules for programmers with the title "Why the 'volatile' type class should not be used" [[18]](#r18).

Sources: [[18]](#r18)[[25]](#r25)

<a id="ed-27"></a>
## `ED-27` Values Out of Nowhere
<!-- The Edges |  | The hole that the standards close with a sentence instead of a rule -->
Two threads copy from each other: one reads `x` and writes it into `y`, the other reads `y` and writes it into `x`. Both start at 0, and nobody ever writes anything else. Can both end up with 42?

By the pure rules of happens-before: yes. Each 42 would be justified by the other one, in a circle. No processor does it, and neither does the third machine from [LT-18](#lt-18), because a core can't write a result before it has it. But it's surprisingly hard to forbid it in a language without also forbidding good work of the compiler.

- **C++** has no exact rule. Its text says that implementations *should* ensure that no such "out-of-thin-air" values appear, and shows this very example with 42 [[19]](#r19).
- **Java** tried an exact rule, a whole section on causality [[1]](#r1). Boehm wrote in 2011 that it's widely seen as not reaching its goals [[16]](#r16).
- **Go** forbids it in one sentence [[2]](#r2).

For your work it changes nothing. It's good to know where the foundations of the house still have a gap: after more than twenty years of research, "a value has to come from somewhere" is an instruction in words.

Sources: [[1]](#r1)[[2]](#r2)[[16]](#r16)[[19]](#r19)

<a id="ed-28"></a>
## `ED-28` Pointers, the Alpha & the Linux Kernel
<!-- The Edges |  | An order that nearly every processor keeps, and a kernel with its own memory model -->
Suppose the flag isn't a 1 but the *address* of the box. Fernanda can't look into it before she knows where it stands. So reading a reference and then what it points to is in order by itself, without a word, on x86 and on ARM. It's called an *address dependency*, and the third machine of this page has the same rule for steps that need a result.

That's only Fernanda's half of the note. Ginny still has to store the reference with a release, or it becomes visible before the contents of the box. And it's a promise of the *processor*, not of C or C++: a compiler that can guess the address may break the dependency [[17]](#r17). So it's no reason to leave out a word from [LG-13](#lg-13).

One processor family broke even the processor's part. The manual of the Linux kernel calls the DEC Alpha one of the most relaxed there is: some versions had a cache in two halves that were updated at different moments, so that a new address could be read together with old contents behind it [[17]](#r17). For its sake the kernel had a special barrier for such reads. Since version 4.15 a barrier is part of `READ_ONCE()` on Alpha, and the rest of the kernel hardly has to think about it.

Linux doesn't use the words of C at all. It has a memory model of its own, written down and executable:

- `READ_ONCE()` and `WRITE_ONCE()` tell the compiler that a number is shared, much like `relaxed`.
- `smp_store_release()` and `smp_load_acquire()` are the two halves of the note, and `smp_mb()` is the fence that empties the pocket.
- It counts on dependencies like the one above. C++ once had a word for that too, `consume`. It has gone from the list of orders in the draft of the standard that was opened for this page [[19]](#r19), and Rust does without it [[8]](#r8).

Sources: [[8]](#r8)[[17]](#r17)[[19]](#r19)

<a id="rc-29"></a>
## `RC-29` Plan 9, 1997: Two Empty Boxes at Bell Labs
<!-- Real Cases | Three faults, one cause each | An impossible result on machines with several Pentium Pros -->
Plan 9, an operating system from Bell Labs, was one of the first that ran on several x86 processors at once without one big lock around the kernel. In 1997 it was carried over to machines with several Pentium Pros. Russ Cox tells the story in his articles on memory models [[14]](#r14).

![A circuit board with two large golden processors side by side, both labeled Intel Pentium Pro](./figures/pentium-pro.jpg)
*Figure 15: Two Pentium Pros on one board. Each has a write buffer of its own, and that's all it takes. Photo: Capitalistcakes, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Two_Intel_Pentium_Pro_256k.jpg). Scaled down.*

- **What people saw**: behavior that nobody expected. Which program it hit, and how, Cox's article doesn't say.
- **What happened inside**: a piece of synchronization code relied on the fact that `r1 = 0, r2 = 0` can't happen in the test of [LT-17](#lt-17). It happened.

```mermaid
sequenceDiagram
  participant A as processor 1
  participant M as memory
  participant B as processor 2
  Note over A: x = 1,<br/>into the buffer
  Note over B: y = 1,<br/>into the buffer
  A->>M: reads y: 0
  B->>M: reads x: 0
  A->>M: x = 1 lands
  B->>M: y = 1 lands
```

*Figure 16: The moment it broke. Each processor has announced itself, and neither has heard the other.*

- **The cause**: the write buffer. An architect at Intel explained in the discussion that in theory older machines with several 486 or Pentium processors could have shown it as well. The Pentium Pro had longer waiting lines, and so it came more often.
- **The larger fault**: the manuals said next to nothing about it. One of the developers wrote that they had "no way of knowing" whether their code was careful enough. In November 1999 the Linux developers had the same discussion, in more than a hundred messages.
- **What followed**: what Plan 9 changed, the article doesn't say. Ten years later, in August 2007, Intel published a paper on the memory order of its processors, and AMD followed in the same year. In the tests of the x86-TSO authors, both proved too vague or wrong in places [[13]](#r13). Their own model is the pocket of [LT-18](#lt-18).

In the language of the scene: both neighbors had written their notes, both notes were in a pocket, and there was no note at the box that said what a carrier may do.

Sources: [[13]](#r13)[[14]](#r14)

<a id="rc-30"></a>
## `RC-30` HotSpot's park(), 2009: The Zero That Came Too Late
<!-- Real Cases |  | How a write in the pocket put Java threads to sleep for good -->
Java's locks from `java.util.concurrent` put a waiting thread to sleep with `LockSupport.park()`, and whoever frees the lock wakes it with `unpark()`. Between them stands one number, `_counter`: 1 means "somebody has called you, don't sleep".

**What people saw.** Programs hung. Threads waited for a lock that nobody held. The report was opened for one server model, a Netra x4450, and more came from other Intel machines with four to eight processors. When an engineer built in code to look at the state of the lock, the hang no longer came. The option `-XX:+UseMembar` made it go away too [[20]](#r20).

**What happened inside**, as Dave Dice described it in November 2009 [[21]](#r21):

```mermaid
sequenceDiagram
  participant P as T1's pocket
  participant T1 as thread T1
  participant M as _counter<br/>in memory
  participant T2 as thread T2
  Note over M: 1, from an earlier call
  T1->>P: park(): it's 1, so write 0<br/>and return at once
  Note over P: the 0 waits
  T1->>T1: is it my turn? No.<br/>So park() again
  T2->>M: it's your turn:<br/>unpark() writes 1
  P->>M: the old 0 lands<br/>on top of the 1
  T1->>M: reads 0, goes to sleep
  Note over T1,M: nobody calls a second time
```

*Figure 17: The call was made and then covered by an older zero. T1 sleeps although it was woken.*

**The cause.** `park()` had a shortcut: if the counter is 1, set it to 0 and return, without a lock and without a fence. So the 0 could still be in the write buffer when T2 wrote its 1. On x86, where writes keep their order, one swap is left, a write with a later read, and this was it.

**How sure is it?** Dice thought through several orders of events and settled on this one as the most likely. He then wrote a small C model of it, which failed in a similar way. He calls the bug one from day one, present in all versions of HotSpot. The option `UseMembar` had only covered it up: it put a fence, for another reason, on the same way.

**What was changed.** `park()` got fences behind its writes of the 0. Dice's rule for it, in a comment below his post: whenever `park()` has stored a 0, a fence comes before it returns. The bug database shows the repair in Java 7 and in the updates 6u18 and 6u21 of Java 6 [[20]](#r20).

In the language of the scene: an old "flag down" was still in a carrier's pocket. It reached the box after the new "flag up", so the one who was waiting for the flag never saw it, and slept for good.

Sources: [[20]](#r20)[[21]](#r21)

<a id="rc-31"></a>
## `RC-31` MariaDB, 2021: The Key That Was Already Gone
<!-- Real Cases |  | A crash on ARM in a table that had long been carried over, and a test that ran too short -->
Researchers from industry and universities built AtoMig, a tool that carries large C programs from x86 to ARM and puts in the missing words by itself. Its paper starts with their reason: an industrial program had run on x86 for years. After the move to ARM several such faults came up, and after person-years of work on them it turned out that they had been repaired wrongly [[15]](#r15). While testing the tool on MariaDB, a database, they found a fault in code that had already been carried over by hand.

**What people saw.** The server had crashed on ARM before, during simple queries. That report was closed with a change that moved two fields of an entry next to each other and took the `volatile` off one of them. The crash went away, and the change was taken for the repair. The researchers saw it again in the project's own test, on an ARM server with 96 processors: `Signal 11`, in a function that compares keys, called with the address 0 [[22]](#r22).

**What happened inside.** MariaDB has a hash table that works without locks. A thread that searches reads the key of an entry, and then checks whether the entry is still in the list. A thread that deletes marks the entry, takes it out of the list, and only then overwrites the key with 0.

```mermaid
sequenceDiagram
  participant S as searching thread
  participant E as entry
  participant D as deleting thread
  Note over S: written: key first,<br/>then check
  S->>E: the check comes first: still valid
  D->>E: marks it as deleted
  D->>E: key = 0
  S->>E: reads the key: 0
  S->>S: compares with address 0: crash
```

*Figure 18: The two reads of the searching thread, swapped. The check is older than the key that it's supposed to vouch for.*

**The cause.** Two missing orders. The two reads could be swapped, that's the early look. And the deleting thread's 0 could become visible before its mark, that's the proud flag. Both are forbidden on x86, and allowed on ARM.

**Why the first repair seemed to work.** With the two fields side by side and without that `volatile`, the optimizing compiler read both with a single instruction, and nothing was left to swap. Built with `-O0` or `-O1`, the server's code had two reads again, and it still crashed [[22]](#r22). A fault that goes away isn't a fault that's repaired.

**What was changed.** Three accesses became atomic with an order: the read of the key, the read for the check, and the write of the 0 [[23]](#r23). The repair came out in versions 10.2.42 to 10.7.2 [[22]](#r22). A second change belongs to it: the project's own test had run 3,000 rounds. It was raised to 30,000, with the remark that the old number was "woefully insufficient to detect any implementation error" [[24]](#r24).

**What the tool costs.** AtoMig changes far more than would be needed, and still made MariaDB only 1 % slower in the authors' tests. Making every access strict cost 27 %. MariaDB takes twice as long to build with it, 40 minutes instead of 21 [[15]](#r15).

In the language of the scene: Fernanda was to take the slip first and then make sure that the flag was still up. She checked the flag first. By the time she reached into the box, somebody had cleared it out.

Sources: [[15]](#r15)[[22]](#r22)[[23]](#r23)[[24]](#r24)

# Build your own
A program that finds the forbidden result without luck, then the same box on real cores, in C and in Java. You need Python 3.9 or newer for steps 1 to 4, a C compiler for step 5, and Java 17 or newer for step 6. Save all files in one folder, under the names in their first lines: each step uses the ones before it. Four files are only shown in part and linked whole: `step4.py`, `step5.py`, `step6.py` and `Box.java`.

<a id="by-32"></a>
## `BY-32` The Box in Six Steps
<!-- Build Your Own | From every order to real cores | A checker for three machines in Python, then the box in C and Java -->
**Step 1: one memory.** Ginny's thread and Fernanda's thread have two steps each. The program tries every order in which the four can follow each other.

```python
# Every order of four steps, with one memory for all. Run: python3 step1.py
GINNY = [("write", "jars", 42), ("write", "flag", 1)]
FERNANDA = [("read", "flag"), ("read", "jars")]

def every_order(ginny, fernanda, memory, seen):
    if not ginny and not fernanda:
        yield dict(seen)
    for left, right, step in ((ginny[1:], fernanda, ginny[:1]), (ginny, fernanda[1:], fernanda[:1])):
        for kind, place, *value in step:         # the next step of one of the two, if there is one
            if kind == "write":
                yield from every_order(left, right, {**memory, place: value[0]}, seen)
            else:
                yield from every_order(left, right, memory, {**seen, place: memory[place]})

if __name__ == "__main__":
    ends = list(every_order(GINNY, FERNANDA, {"jars": 0, "flag": 0}, {}))
    print(len(ends), "orders")
    for flag, jars in ((0, 0), (0, 42), (1, 42), (1, 0)):
        print(f"she sees flag {flag}, jars {jars:2}:  {ends.count({'flag': flag, 'jars': jars})} of them")
```

```text
$ python3 step1.py
6 orders
she sees flag 0, jars  0:  1 of them
she sees flag 0, jars 42:  4 of them
she sees flag 1, jars 42:  1 of them
she sees flag 1, jars  0:  0 of them
```

Four steps, two of each: 4!/(2! · 2!) = 6 orders. In none of them does she see the flag up and no jars. In this simple world Amadou can be trusted, because he does what's written.

**Step 2: a pocket.** Now a write goes into a pocket first and lands some time later. The number of orders grows quickly, so from here on the program collects *states* instead of orders, and looks at each state once. A test is now a line of text.

The longest part, `parse`, only cuts that line up. Out of `flag = 1 release` it makes four things: write, `flag`, `1`, `release`. You can copy it without following it. What matters is `pocket`.

```python
# The same with a pocket (write buffer) for each core. Run: python3 step2.py
import re

def parse(text):                                 # "jars = 42; flag = 1 | r1 = flag; r2 = jars"
    programs = []
    for part in text.split("|"):
        steps = []
        for line in filter(None, (s.strip() for s in part.split(";"))):
            m = re.fullmatch(r"(fence)|([a-z]\w*) = (\w+)( acquire| release| seq_cst)?", line)
            if not m: raise ValueError(f"can't read the step '{line}'")
            fence, left, right, order = m.groups()
            note = lambda word: re.fullmatch(r"r[0-9]+", word)   # r1, r2 ... are private notes, other names are memory
            if fence: steps.append(("fence", "", "", ""))
            elif note(left) and not note(right) and not right[0].isdigit(): steps.append(("read", right, left, (order or "").strip()))
            elif not note(left) and (note(right) or re.fullmatch(r"[0-9]+", right)): steps.append(("write", left, right, (order or "").strip()))
            else: raise ValueError(f"'{line}' is neither a read into a note nor a write into memory")
            if (steps[-1][0], steps[-1][3]) in (("read", "release"), ("write", "acquire")):
                raise ValueError(f"'{line}': acquire belongs to reads, release to writes")
        programs.append(tuple(steps))
    if not 1 <= sum(map(len, programs)) <= 12: raise ValueError("a test has 1 to 12 steps")
    return tuple(programs)

def value(word, notes): return int(word) if word.isdigit() else dict(notes).get(word, 0)
def put(pairs, key, new): return tuple(sorted({**dict(pairs), key: new}.items()))

def one_memory(state):                           # each write lands at once
    programs, pockets, memory, notes = state
    for me, steps in enumerate(programs):
        if not steps: continue
        (kind, place, x, _), rest = steps[0], programs[:me] + (steps[1:],) + programs[me + 1:]
        if kind == "fence": yield rest, pockets, memory, notes
        if kind == "write": yield rest, pockets, put(memory, place, value(x, notes)), notes
        if kind == "read": yield rest, pockets, memory, put(notes, x, dict(memory).get(place, 0))

def pocket(state):                               # a write goes into the pocket first, and lands some time later
    programs, pockets, memory, notes = state
    swap = lambda all, me, new: all[:me] + (new,) + all[me + 1:]
    for me, steps in enumerate(programs):
        mine = pockets[me]
        if mine: yield programs, swap(pockets, me, mine[1:]), put(memory, *mine[0]), notes       # the oldest one lands
        if not steps: continue
        (kind, place, x, order), rest = steps[0], swap(programs, me, steps[1:])
        if kind == "fence" and not mine: yield rest, pockets, memory, notes                     # waits for an empty pocket
        if kind == "write" and (order != "seq_cst" or not mine):
            new = (place, value(x, notes))
            if order == "seq_cst": yield rest, pockets, put(memory, *new), notes
            else: yield rest, swap(pockets, me, mine + (new,)), memory, notes
        if kind == "read":                       # the own pocket first, then the memory
            yield rest, pockets, memory, put(notes, x, dict(memory + mine).get(place, 0))

def results(text, model):
    programs = parse(text)
    todo, met, ends = [(programs, ((),) * len(programs), (), ())], set(), set()
    while todo:
        state = todo.pop()
        if state in met: continue
        met.add(state)
        after = list(model(state))
        todo += after
        if not after: ends.add(tuple(sorted({**dict(state[2]), **dict(state[3])}.items())))
    return ends

def possible(text, wanted, model):               # wanted: {"r1": 1, "r2": 0}
    return any(wanted.items() <= dict(end).items() for end in results(text, model))

BOX = "jars = 42; flag = 1 | r1 = flag; r2 = jars"
LADDER = "a = 1; r1 = b | b = 1; r2 = a"
if __name__ == "__main__":
    for model in (one_memory, pocket):
        print(f"{model.__name__:11} flag up, no jars: {possible(BOX, {'r1': 1, 'r2': 0}, model)!s:6}"
              f" both boxes empty: {possible(LADDER, {'r1': 0, 'r2': 0}, model)}")
```

```text
$ python3 step2.py
one_memory  flag up, no jars: False  both boxes empty: False
pocket      flag up, no jars: False  both boxes empty: True
```

The pocket is emptied in order, so the flag never overtakes the slip. But the test with two boxes fails: both notes are in pockets, and both read 0. That's an x86 processor.

**Step 3: any order.** A core may take any of its steps, unless `must_wait` forbids it. This function is the whole difference between chaos and the note at the box.

```python
# A core that takes its steps in any order, unless a word forbids it. Run: python3 step3.py
from step2 import BOX, LADDER, one_memory, pocket, possible, put, value

def must_wait(early, late):                      # may `late` not overtake `early`?
    (kind1, place1, x1, order1), (kind2, place2, x2, order2) = early, late
    return ("fence" in (kind1, kind2)
            or place1 == place2                  # the same place: always in order
            or (x1 == x2 and "read" in (kind1, kind2))   # both use the same note
            or order1 == "acquire" or (kind1, order1) == ("read", "seq_cst")       # nothing passes an acquire upwards
            or order2 == "release" or (kind2, order2) == ("write", "seq_cst")      # nothing passes a release downwards
            or order1 == order2 == "seq_cst")

def any_order(state):
    programs, pockets, memory, notes = state
    for me, steps in enumerate(programs):
        for i, late in enumerate(steps):
            if any(must_wait(early, late) for early in steps[:i]): continue
            kind, place, x, _ = late
            rest = programs[:me] + (steps[:i] + steps[i + 1:],) + programs[me + 1:]
            if kind == "fence": yield rest, pockets, memory, notes
            if kind == "write": yield rest, pockets, put(memory, place, value(x, notes)), notes
            if kind == "read": yield rest, pockets, memory, put(notes, x, dict(memory).get(place, 0))

MODELS = (one_memory, pocket, any_order)
if __name__ == "__main__":
    tests = (("no words", BOX), ("release only", BOX.replace("flag = 1", "flag = 1 release")),
             ("acquire only", BOX.replace("r1 = flag", "r1 = flag acquire")),
             ("both", BOX.replace("flag = 1", "flag = 1 release").replace("r1 = flag", "r1 = flag acquire")))
    print("flag up, no jars?", *(f"{m.__name__:>11}" for m in MODELS))
    for name, text in tests:
        print(f"{name:17}", *(f"{'possible' if possible(text, {'r1': 1, 'r2': 0}, m) else '-':>11}" for m in MODELS))
```

```text
$ python3 step3.py
flag up, no jars?  one_memory      pocket   any_order
no words                    -           -    possible
release only                -           -    possible
acquire only                -           -    possible
both                        -           -           -
```

The four rows are the four rows that were measured in [LT-16](#lt-16), and they agree: one word alone isn't enough, both are.

**Step 4: ask your own questions.** [step4.py](build/step4.py) holds the six tests whose table stands in [LT-18](#lt-18), compares the answers with the published ones, and takes a test of yours. This is its core:

```python
    print(f"{'':16} {'result in question':20}", *(f"{m.__name__:>11}" for m in MODELS))
    for name, text, wanted, book in TESTS:
        ask = {k: int(v) for k, v in (pair.split("=") for pair in wanted.split())}
        got = ["yes" if any(ask.items() <= dict(end).items() for end in results(text, m)) else "no" for m in MODELS]
        assert got == book.split(), (name, got, book)
        print(f"{name:16} {wanted:20}", *(f"{g:>11}" for g in got))
```

Try `python3 step4.py "x = 1; r1 = y | y = 1; r2 = x"`: one line for each possible end, and one column for each machine. Threads are separated by `|`, steps by `;`, and names that start with `r` and a number are private notes.

**Step 5: real cores.** The same box in C, [box.c](build/box.c). One core writes without a rest, the other one looks two million times.

```c
// box.c: Ginny's core writes the slip and raises the flag, over and over. Fernanda's core looks at the flag, then into the box.
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#ifdef WORDS                       /* the two words of this page, or none */
#define RAISE memory_order_release
#define LOOK  memory_order_acquire
#else
#define RAISE memory_order_relaxed
#define LOOK  memory_order_relaxed
#endif
_Alignas(256) atomic_long jars;    /* 256 bytes apart, so that they don't travel together */
_Alignas(256) atomic_long flag;
_Alignas(256) atomic_int closed;
enum { LOOKS = 2000000 };

void put(long day) {
    atomic_store_explicit(&jars, day, memory_order_relaxed);
    atomic_store_explicit(&flag, day, RAISE);
}
int older(void) {                  /* 1 if the flag says "day n" and the slip is from before */
    long day = atomic_load_explicit(&flag, LOOK);
    return atomic_load_explicit(&jars, memory_order_relaxed) < day;
}
void *ginny(void *_) { for (long day = 1; !closed; day++) put(day); return 0; }

int main(void) {
    pthread_t core; long forbidden = 0;
    pthread_create(&core, 0, ginny, 0);
    while (!flag) ;                /* she has begun */
    for (int i = 0; i < LOOKS; i++) forbidden += older();
    closed = 1; pthread_join(core, 0);
    printf("%ld\n", forbidden);
}
```

[step5.py](build/step5.py) builds it without and with the two words, and runs each version five times. By hand it's `cc -O2 -pthread -o box box.c && ./box` (on a Mac `xcrun --sdk macosx cc` in the place of `cc`, after `xcode-select --install`), and then the same with `-DWORDS` behind `-O2`. The programs of steps 5 and 6 stop a run that takes longer than 30 seconds. The first line names your processor, `arm64` or `x86_64`:

```text
$ python3 step5.py
processor: arm64
no words             flag up, slip too old:     5,311 to   841,988 of 2,000,000 looks, 5 runs
release and acquire  flag up, slip too old:         0 to         0 of 2,000,000 looks, 5 runs
```

On an ARM computer the first row moves widely, so if it starts at 0, run it again. If your computer has an Intel or AMD processor, expect 0 in both rows. That's no mistake of the program: x86 keeps this order by itself. Your first row is then as wrong as mine, and nothing shows it.

**Step 6: Java.** [Box.java](build/Box.java) does the same with an ordinary flag and with a `volatile` one. The slip is an ordinary `long` both times. This is its core:

```java
    static void putPlain(long d) { slip.day = d; plain.day = d; }
    static void putVol(long d)   { slip.day = d; vol.day = d; }
    static boolean olderPlain()  { long d = plain.day; return slip.day < d; }
    static boolean olderVol()    { long d = vol.day;   return slip.day < d; }
```

```text
$ python3 step6.py
Java 26
plain flag     flag up, slip too old: 1,041,409 to 1,068,386 of 2,000,000 looks, 5 runs
volatile flag  flag up, slip too old:         0 to         0 of 2,000,000 looks, 5 runs
```

By hand: `javac Box.java`, then `java Box plain` and `java Box volatile`. One word at the flag, `volatile`, and the ordinary slip beside it is safe as well. That's the chain of [HB-08](#hb-08) at work.

<a id="by-33"></a>
## `BY-33` Break It: One Line Below the Flag
<!-- Build Your Own |  | The commonest way to lose the promise, found by the checker in every machine -->
A year later the slip gets a label with the kind of honey. Somebody adds the line where there's room: below the flag. Both words are still there. Ask the checker yourself, first with the new step at the end and then with it before `flag = 1 release`:

```bash
python3 step4.py "jars = 42; flag = 1 release; label = 7 | r1 = flag acquire; r2 = jars; r3 = label"
```

Among the possible ends stands one with `r1=1` and `r3=0`: flag up, no label. [break.py](build/break.py) looks for exactly that in both versions:

```text
$ python3 break.py
label above the flag
  flag up, no jars  one_memory -
  flag up, no jars  any_order  -
  flag up, no label one_memory -
  flag up, no label any_order  -
label below the flag
  flag up, no jars  one_memory -
  flag up, no jars  any_order  -
  flag up, no label one_memory possible
  flag up, no label any_order  possible
```

The jars are safe, the label isn't, and this time even the machine with *one* memory shows it. No processor is to blame. The promise covers what stands before the release, and the new line stands behind it. The cure is to move it up.

<a id="by-34"></a>
## `BY-34` Exercises
<!-- Build Your Own |  | Four questions from counting results to a counter without a lock -->
1. **Easy.** Which results can the box test have at all, as pairs of flag and jars? How many does each machine allow?
2. **Medium.** Which words keep two boxes from both being empty? Try release and acquire, `seq_cst` on every step, `seq_cst` only on the writes, a `seq_cst` fence in each thread, and a fence in only one.
3. **Medium.** Ginny raises her flag for Fernanda, and Fernanda rings a bell for Thorolf. He hears the bell and looks for Ginny's slip. Which of Fernanda's two words may be missing?
4. **Hard.** Two fields change together, and readers shall take no lock. The writer sets a counter to 1, changes both fields, and sets it to 2. A reader looks at the counter, reads both fields, and looks at the counter again. If both looks show the same even number, it trusts the fields. Which steps need a word?

<details><summary>Answer 1</summary>

```text
$ python3 ex1.py
one_memory  3 results (flag, jars): [(0, 0), (0, 42), (1, 42)]
pocket      3 results (flag, jars): [(0, 0), (0, 42), (1, 42)]
any_order   4 results (flag, jars): [(0, 0), (0, 42), (1, 0), (1, 42)]
```

Two numbers with two values each make four pairs. The first two machines allow three of them, and the third allows all four. The forbidden pair is `(1, 0)`. Note that `(0, 42)` is fine everywhere: she comes after the slip and before the flag, and goes away again. The program is [ex1.py](build/ex1.py).
</details>

<details><summary>Answer 2</summary>

```text
$ python3 ex2.py
both boxes empty?   one_memory      pocket   any_order
no words                     -    possible    possible
release, acquire             -    possible    possible
seq_cst                      -           -           -
seq_cst write only           -           -    possible
a fence each                 -           -           -
one fence only               -    possible    possible
```

`seq_cst` everywhere, or a `seq_cst` fence in *each* thread. (`seq_cst` on the writes alone is enough for the machine with a pocket, because there it empties the pocket. The third machine needs it on the reads as well.) Release and acquire don't forbid a write to be passed by a later read. One fence isn't enough: the other thread's note can still wait in its pocket while it reads. The program is [ex2.py](build/ex2.py).
</details>

<details><summary>Answer 3</summary>

```text
$ python3 ex3.py
both links have their words     he hears the bell and finds no slip: impossible
Fernanda looks without a word   he hears the bell and finds no slip: impossible
Fernanda rings without a word   he hears the bell and finds no slip: impossible
Fernanda uses neither word      he hears the bell and finds no slip: possible
```

On this machine one of the two is enough, because either of them keeps Fernanda's two steps in order, and a write that has landed is visible to everybody. **In C, C++ and Rust neither may be missing.** Their rules know no "landed". They know chains, and a chain needs a release and an acquire at each link. If `jars` is an ordinary number, one missing word makes it a data race. So the language asks for more than this processor does, and the compiler is allowed to use the difference. The program is [ex3.py](build/ex3.py).
</details>

<details><summary>Answer 4</summary>

This is a *seqlock*. The program [ex4.py](build/ex4.py) goes through the 256 ways to put words on the eight steps, beginning with the fewest, and stops at the first number of words that's enough:

```text
$ python3 ex4.py
fewest words: 6 of 8, in 1 way
  jars = 42 release
  label = 7 release
  v = 2 release
  r1 = v acquire
  r2 = jars acquire
  r3 = label acquire
```

Six words, and in unusual places. `release` belongs on `jars = 42`, `label = 7` and `v = 2`, and `acquire` on `r1 = v`, `r2 = jars` and `r3 = label`. The first write of the counter and the last look at it need none. The two fields are written with release so that nobody sees a new field together with the old counter. They are read with acquire so that the second look at the counter really comes last. In C the fields have to be atomics as well, or it's a data race. Most people put words only on the counter, and that isn't enough. Two writers at once would break it in any case: they need a lock among themselves.
</details>

The page's other programs: `python3 slow.py` prints the slow motion, `python3 asm.py moved` and `python3 asm.py words` the machine code, `python3 stop.py` the loops in Java, and `python3 litmus.py box`, `ladder` or `pause` the counts.

# Reference
What to look up, and what to unlearn.

<a id="rf-35"></a>
## `RF-35` Common Mistakes & Formulas
<!-- Reference |  | What people get wrong about order, and the few sums worth keeping -->
| Often said | Why it's wrong |
|---|---|
| "It was written first, so it's visible first" | only within one thread. Between two threads there's an order only where a chain leads ([HB-06](#hb-06)) |
| "The caches see to it that everybody sees the same" | for each single place, yes. Flag and slip are two places ([LG-14](#lg-14)) |
| "Release sends the data to the other cores at once" | it only fixes the order. When the write lands, nobody says ([HB-07](#hb-07)) |
| "The writer has the right order, that's enough" | the reader can look too early ([ID-02](#id-02), [LT-16](#lt-16)) |
| "I only read, so I don't need the lock" | without it there's no bridge from the last `unlock` ([HB-09](#hb-09)) |
| "`volatile` works in Java, so it works in C" | same word, other meaning ([ED-26](#ed-26)) |
| "It has run on our servers for years" | on x86, with this compiler ([CO-23](#co-23)) |
| "On x86 nothing is swapped" | a write with a later read is ([LT-17](#lt-17)), and the compiler doesn't care about the processor ([CO-20](#co-20)) |
| "A million rounds without a failure" | it only makes rates above about 3 in a million unlikely, on this computer. Rarer failures can still be there ([LT-19](#lt-19)) |
| "Add a `sleep` until it works" | time makes no chain ([HB-06](#hb-06)) |

| Quantity | Formula | With numbers |
|---|---|---|
| Orders of two threads with a and b steps | (a + b)! / (a! · b!) | 2 and 2: 6 |
| Largest failure rate that still fits 0 failures in n independent rounds, at 95 % | about 3/n | 10 million: 3 in 10 million |
| Failures a day that a test can miss | 3/n · handovers a second · 86,400 | 3/10⁷ · 1,000 · 86,400 = 26 |
| Mixture of two 64-bit values | upper half of one · 2³² + lower half of the other | 2 · 2³² + 4,294,967,295 = 12,884,901,887 |

<a id="rf-36"></a>
## `RF-36` Glossary
<!-- Reference |  | The terms of this page, each in one sentence -->
| Term | Meaning |
|---|---|
| Acquire | a read after which later steps really come later |
| As-if rule | a compiler may change everything that the thread itself can't notice |
| Atomic | an operation or number that several threads may use at once, always whole |
| Cache line | the block of 64 or 128 bytes in which caches move memory |
| Coherence | all cores agree on the order in which one single place changed |
| Data race | two threads touch an ordinary place, one of them writing, and no chain leads from one to the other |
| DRF-SC | the deal: no data races, and in return the simple world of one memory |
| Fence, barrier | a step of its own that keeps earlier and later steps apart. Only the `seq_cst` kind also keeps a write before a later read |
| Happens-before | the chain out of program order and bridges between threads |
| Litmus test | a tiny program that asks whether one certain result is possible |
| Memory model | the rules for which values a read may show, of a language or a processor |
| Publication | making a finished object visible to other threads |
| Release | a write before which all earlier steps are visible |
| Relaxed | atomic, but without any order towards other places |
| Seqlock | a counter around data, with which readers notice that somebody wrote in between |
| Sequential consistency | as if there were one memory and all steps came one after the other, those of each thread as written |
| Synchronizes-with | the bridge from a release to the acquire that reads its value |
| Tearing | seeing one half of a value old and the other half new |
| TSO | the order of x86: a pocket for each core, emptied in order |
| Write buffer, store buffer | the pocket: writes that the core has done and nobody else can see yet |

<a id="rf-37"></a>
## `RF-37` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | The Java Language Specification, Java SE 26, chapter 17 "Threads and Locks" [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-17.html) | `read` |
| <a id="r2"></a>2 | "The Go Memory Model", version of June 6, 2022, in the source of Go 1.22 [link](https://raw.githubusercontent.com/golang/go/go1.22.0/doc/go_mem.html) | `read` |
| <a id="r3"></a>3 | Working draft of the C++ standard, section "Data races", opened December 2026 [link](https://eel.is/c++draft/intro.races) | `read` |
| <a id="r4"></a>4 | ECMAScript 2027 draft, "Memory Model" [link](https://tc39.es/ecma262/multipage/memory-model.html) | `read` |
| <a id="r5"></a>5 | C11, committee draft N1570, sections 5.1.2.4 and 6.8.5 [link](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf) | `read` |
| <a id="r6"></a>6 | Leslie Lamport, "How to Make a Multiprocessor Computer That Correctly Executes Multiprocess Programs", IEEE Transactions on Computers, September 1979 [link](https://lamport.azurewebsites.net/pubs/multi.pdf) | `read` |
| <a id="r7"></a>7 | Sarita Adve, Mark Hill, "Weak Ordering: A New Definition", ISCA 1990 [link](https://pages.cs.wisc.edu/~markhill/papers/isca90_drf0.pdf) | `read` |
| <a id="r8"></a>8 | Rust, documentation of `std::sync::atomic` [link](https://doc.rust-lang.org/std/sync/atomic/index.html) | `read` |
| <a id="r9"></a>9 | The Rustonomicon, "Data Races and Race Conditions" [link](https://doc.rust-lang.org/nomicon/races.html) | `read` |
| <a id="r10"></a>10 | Python 3.15, "Thread Safety Guarantees" [link](https://docs.python.org/3/library/threadsafety.html) | `read` |
| <a id="r11"></a>11 | Python 3.15, "Python support for free threading" [link](https://docs.python.org/3/howto/free-threading-python.html) | `read` |
| <a id="r12"></a>12 | Christopher Pulte and others, "Simplifying ARM Concurrency: Multicopy-Atomic Axiomatic and Operational Models for ARMv8", POPL 2018, authors' copy [link](https://www.cl.cam.ac.uk/~pes20/armv8-mca/armv8-mca-draft.pdf) | `read` |
| <a id="r13"></a>13 | Peter Sewell and others, "x86-TSO: A Rigorous and Usable Programmer's Model for x86 Multiprocessors", Communications of the ACM 2010, authors' copy [link](https://www.cl.cam.ac.uk/~pes20/weakmemory/cacm.pdf) | `read` |
| <a id="r14"></a>14 | Russ Cox, "Hardware Memory Models", June 2021 [link](https://research.swtch.com/hwmm) | `read` |
| <a id="r15"></a>15 | Martin Beck and others, "AtoMig: Automatically Migrating Millions Lines of Code from TSO to WMM", ASPLOS 2023, authors' copy [link](https://www.mpi-sws.org/~viktor/papers/asplos2023-atomig.pdf) | `read` |
| <a id="r16"></a>16 | Hans-J. Boehm, "How to miscompile programs with 'benign' data races", HotPar 2011 [link](https://www.usenix.org/legacy/event/hotpar11/tech/final_files/Boehm.pdf) | `read` |
| <a id="r17"></a>17 | Linux kernel documentation, "Linux kernel memory barriers", opened December 2026 [link](https://docs.kernel.org/core-api/wrappers/memory-barriers.html) | `read` |
| <a id="r18"></a>18 | Linux kernel documentation, "Why the 'volatile' type class should not be used" [link](https://docs.kernel.org/process/volatile-considered-harmful.html) | `read` |
| <a id="r19"></a>19 | Working draft of the C++ standard, section "Order and consistency" [link](https://eel.is/c++draft/atomics.order) | `read` |
| <a id="r20"></a>20 | OpenJDK, bug JDK-6822370, "ReentrantReadWriteLock: threads hung when there are no threads holding onto the lock" [link](https://bugs.openjdk.org/browse/JDK-6822370) | `read` |
| <a id="r21"></a>21 | Dave Dice, "A race in LockSupport park() arising from weak memory models", November 30, 2009 [link](https://blogs.oracle.com/dave/a-race-in-locksupport-park-arising-from-weak-memory-models) | `read` |
| <a id="r22"></a>22 | MariaDB, bug MDEV-27088, "Server crash on ARM (WMM architecture) due to missing barriers in lf-hash" [link](https://jira.mariadb.org/browse/MDEV-27088) | `read` |
| <a id="r23"></a>23 | MariaDB, commit 4ebac0f, November 2021, the repair [link](https://github.com/MariaDB/server/commit/4ebac0fc8664708639babfc0e352f736fbf09451) | `read` |
| <a id="r24"></a>24 | MariaDB, commit 1780216, November 2021, more rounds for the test [link](https://github.com/MariaDB/server/commit/17802165a621e5c739e70d3eb427bd1cbaeaba8a) | `read` |
| <a id="r25"></a>25 | Microsoft, "/volatile (volatile Keyword Interpretation)" [link](https://learn.microsoft.com/en-us/cpp/build/reference/volatile-volatile-keyword-interpretation?view=msvc-170) | `read` |
| <a id="r26"></a>26 | Intel, Software Developer's Manual, instruction `MOVNTI`, in the copy by Félix Cloutier [link](https://www.felixcloutier.com/x86/movnti) | `read` |
| <a id="r27"></a>27 | herdtools7, README at commit e7dcf86 [link](https://raw.githubusercontent.com/herd/herdtools7/e7dcf86ddfb724aa3b4f9463c1e89e36648c9f73/README.md) | `read` |
| <a id="r28"></a>28 | Loom, documentation of the Rust library, opened December 2026 [link](https://docs.rs/loom/latest/loom/) | `read` |
