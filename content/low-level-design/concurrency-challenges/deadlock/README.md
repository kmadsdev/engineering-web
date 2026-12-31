<!-- HP-05.94 | deep | L -->
# Deadlock
`HP-05.94` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Challenges · about 70 minutes

A deadlock is a circle of people, or of parts of a program, in which each one waits for the next. Nobody makes a mistake, nothing crashes, and nothing ever happens again. In 2024 one such circle took a hosting company's apps off the internet, all over the world. After this page you can explain at dinner why two polite children get no crown, find the circle in a real report, compute how often one will form, and write programs that make it impossible or break it.

**Needs**: [Mutex (Mutual Exclusion)](../../synchronization-primitives/mutex/README.md), [Race Conditions & Critical Sections](../../concurrency-basics/race-conditions-critical-sections/README.md). **Leads to**: [Dining Philosophers](../../concurrency-problems/dining-philosophers/README.md), [Livelock](../livelock/README.md), [Try-Lock & Timed Locking](../../synchronization-primitives/try-lock-timed-locking/README.md), [Design a Digital Wallet](../../medium-problems/design-a-digital-wallet/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Two Polite Children, No Crown</a></td><td>How two children who do everything right can sit still for ever</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Four Things That Came Together</a></td><td>Why it needed four conditions at once, and why one less would have been enough</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">One Week, Four Rules</a></td><td>One rule that only looks like a cure, and three that work, each at its own price</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Table to Two Locks</a></td><td>The same craft hour inside a computer, its nine words, and where you met it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Circular Wait -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Circular Wait</h3>
    <h8>How the circle forms</h8></td>
    <td nowrap><code>CW-05</code></td><td><a href="#cw-05">Opposite Lock Order</a></td><td>Why a correct transfer hangs as soon as a second one runs the other way</td></tr>
    <tr><td nowrap><code>CW-06</code></td><td><a href="#cw-06">Coffman Conditions</a></td><td>The four conditions by their names, and which cure removes which</td></tr>
    <tr><td nowrap><code>CW-07</code></td><td><a href="#cw-07">Wait-For Graph</a></td><td>How a list of locks and owners becomes arrows, and how you see the circle</td></tr>
    <tr><td nowrap><code>CW-08</code></td><td><a href="#cw-08">How Often It Happens</a></td><td>Circles per day for our bank, and what traffic and popular accounts do to it</td></tr>
    <!-- Cures -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Cures</h3>
    <h8>Which one when</h8></td>
    <td nowrap><code>PR-09</code></td><td><a href="#pr-09">Lock Ordering</a></td><td>Why "smaller number first" makes a circle impossible, and what counts as a number</td></tr>
    <tr><td nowrap><code>PR-10</code></td><td><a href="#pr-10">All at Once (std::scoped_lock)</a></td><td>Taking several locks in one call, and what that call really does</td></tr>
    <tr><td nowrap><code>PR-11</code></td><td><a href="#pr-11">Give Way, With a Die</a></td><td>Trying instead of waiting, why equal pauses never end, and how long a pause must be</td></tr>
    <tr><td nowrap><code>PR-12</code></td><td><a href="#pr-12">A Referee and a Victim</a></td><td>What databases do: let it happen, find the circle, send one transaction back</td></tr>
    <tr><td nowrap><code>PR-13</code></td><td><a href="#pr-13">Which Cure When</a></td><td>One table for the decision, with the case in which each cure loses</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 29 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>From the first lock to the victim</h8></td>
    <td nowrap><code>SM-14</code></td><td><a href="#sm-14">Two Transfers, Step by Step</a></td><td>What happens in each millisecond, and who is dragged along</td></tr>
    <tr><td nowrap><code>SM-15</code></td><td><a href="#sm-15">Measured: How Long Until It Hangs</a></td><td>8 threads, up to 10,000 accounts, 60 runs, and a formula of the right size</td></tr>
    <!-- Detection -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Detection</h3>
    <h8>Seeing it from outside</h8></td>
    <td nowrap><code>DR-16</code></td><td><a href="#dr-16">A Java Thread Dump, Line by Line</a></td><td>What the report says, and who's listed without being in the circle</td></tr>
    <tr><td nowrap><code>DR-17</code></td><td><a href="#dr-17">PostgreSQL's Error 40P01</a></td><td>The four lines that a database sends to its victim, and what they leave out</td></tr>
    <tr><td nowrap><code>DR-18</code></td><td><a href="#dr-18">When Does It Look?</a></td><td>Measured: why a deadlock lasts a second, and which of the two gets the error</td></tr>
    <tr><td nowrap><code>DR-19</code></td><td><a href="#dr-19">What Detectors Can't See</a></td><td>Five hangs in Java, of which its own detector finds one</td></tr>
    <!-- Hidden Circles -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Hidden Circles</h3>
    <h8>Where nobody sees two locks</h8></td>
    <td nowrap><code>HD-20</code></td><td><a href="#hd-20">The Pool That Waits for Itself</a></td><td>Why 8 threads need 9 connections, and tasks must not wait for tasks</td></tr>
    <tr><td nowrap><code>HD-21</code></td><td><a href="#hd-21">Pipes, Bells and Foreign Code</a></td><td>Three more places where one thread holds something without knowing it</td></tr>
    <tr><td nowrap><code>HD-22</code></td><td><a href="#hd-22">Healthy, and Stuck</a></td><td>Why the health check says fine, what a better one asks, and what to do at 3 a.m.</td></tr>
    <!-- Order in Large Programs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Order in Large Programs</h3>
    <h8>Rules that a tool keeps</h8></td>
    <td nowrap><code>LH-23</code></td><td><a href="#lh-23">Lockdep: Circles That Haven't Happened Yet</a></td><td>How Linux finds a deadlock without ever being in one</td></tr>
    <tr><td nowrap><code>LH-24</code></td><td><a href="#lh-24">Lock Levels & Written Orders</a></td><td>How a thousand people keep one order: levels, comments, and a compiler that reads them</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What really happened</h8></td>
    <td nowrap><code>RC-25</code></td><td><a href="#rc-25">Fly.io, September 1, 2024</a></td><td>How one line that kept a lock too long stopped a whole fleet</td></tr>
    <tr><td nowrap><code>RC-26</code></td><td><a href="#rc-26">Fly.io, 2025: Everybody Waits, Nobody Holds</a></td><td>A hang that looked like a deadlock, had no circle, and was made by a time limit</td></tr>
    <tr><td nowrap><code>RC-27</code></td><td><a href="#rc-27">incident.io: The Same Command Against Itself</a></td><td>How two equal commands deadlock, and the one word that repaired it</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>About 200 lines</h8></td>
    <td nowrap><code>BY-28</code></td><td><a href="#by-28">Hang It, and Search Every State</a></td><td>A deadlock on demand, and a proof for the order</td></tr>
    <tr><td nowrap><code>BY-29</code></td><td><a href="#by-29">Two Cures With Real Threads</a></td><td>An order, and giving way with a die, on a busy day with five accounts</td></tr>
    <tr><td nowrap><code>BY-30</code></td><td><a href="#by-30">A Detector in Seven Lines</a></td><td>It finds each circle at once, and shows why a victim has to rest</td></tr>
    <tr><td nowrap><code>BY-31</code></td><td><a href="#by-31">Break It: Who Doesn't Keep the Order?</a></td><td>One report, one transfer to itself, and a bell bring the circle back</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Exercises</a></td><td>Four exercises, from a ring of three to a watcher of your own</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-33</code></td><td><a href="#rf-33">Common Mistakes & Formulas</a></td><td>Twelve sentences that sound right, and six sums</td></tr>
    <tr><td nowrap><code>RF-34</code></td><td><a href="#rf-34">Glossary</a></td><td>The words that came after Level 1, in one line each</td></tr>
    <tr><td nowrap><code>RF-35</code></td><td><a href="#rf-35">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A craft table with one pair of scissors and one glue stick. No computer needed.

<a id="id-01"></a>
## `ID-01` Two Polite Children, No Crown
<!-- The Idea | A scene | How two children who do everything right can sit still for ever -->
It's craft hour, and today there are paper crowns. A crown is made point by point: cut one, stick it on, cut the next. So whoever makes a crown needs the scissors **and** the glue, both of them until it's finished. On the table lies one of each.

![A blue table with a pair of scissors with orange handles, one open glue stick, its red cap, and strips of folded paper](./figures/scissors-glue.jpg)

*Figure 1: One pair of scissors, one glue stick. That's enough for every child in the room, one after the other. Photo: Bill Abbott, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Glue-stick_glue_holds_the_doubled_thickness_%285702862600%29.jpg). Scaled down.*

At ten o'clock Yusra takes the scissors. A few seconds later Stellan takes the glue. Each has drawn the first point by one minute past ten, and now each needs the other thing.

![Four pictures. At ten Yusra holds the scissors and Stellan the glue. A minute later she asks for the glue. He says: sure, when I'm done, may I have the scissors? At ten past ten both still sit there, and there's no crown](./figures/craft.svg)

*Figure 2: Every sentence is friendly, and every answer is reasonable. Together they mean "never".*

"Sure, when I'm done", says Stellan. Yusra would say the same. But she's done when she gets the glue, and he's done when he gets the scissors. At three minutes past ten Wren comes and wants only the glue, to mend a paper star. She waits politely behind Stellan.

At ten past ten the headmaster looks through the glass door. Three children sit still, nobody shouts, nobody cries. "How well they behave", says the headmaster, and walks on. **From outside, a group that's stuck looks exactly like a group that's calm.** The teacher, Hanneke, knows better. Children who sit perfectly still have a problem.

<a id="id-02"></a>
## `ID-02` Four Things That Came Together
<!-- The Idea |  | Why it needed four conditions at once, and why one less would have been enough -->
Hanneke draws what she sees, an arrow from each child to the one that they wait for.

![Two boxes, Yusra with the scissors and Stellan with the glue. An arrow from Yusra to Stellan says: waits for the glue. An arrow back says: waits for the scissors](./figures/circle.svg)

*Figure 3: Follow the arrows, and you come back to where you started. That's the whole problem in one picture.*

Wren has an arrow to Stellan too, but none leads to her. She isn't part of the circle, and she's stuck all the same. If somebody breaks the circle, she's free as well.

Then Hanneke asks what had to be true for this to happen, and finds four things:

1. **Only one at a time.** Two children can't use the same scissors.
2. **Hold and reach.** Each keeps what they have while they wait for the next thing.
3. **Nobody takes anything away.** They're polite: a thing comes back only when its holder gives it back.
4. **A circle.** Yusra waits for Stellan, and Stellan waits for Yusra.

All four have to be there. Take away any one of them, and craft hour goes on. That's good news, because one is much easier than four.

<a id="id-03"></a>
## `ID-03` One Week, Four Rules
<!-- The Idea |  | One rule that only looks like a cure, and three that work, each at its own price -->
**Monday: give way.** "If you can't get the second thing, put the first one back and try again." That takes away "hold and reach". Yusra and Stellan both put theirs back. In the same second both see that everything is free. In the same second both reach again.

![Three pictures. Both find the other thing taken. Both put theirs back. Both take their first thing again, and all is as in the first picture](./figures/monday.svg)

*Figure 4: Nobody sits still any more, and there's still no crown. Being busy isn't the same as getting on.*

In the afternoon Hanneke adds a die: whoever puts something back rolls it and counts to that number before reaching again. The two numbers are rarely equal, one of them is first, and it works, after a few tries.

**Tuesday: both or none.** "You only take something if both things lie there. Then you take both at once." Nobody holds one and reaches for the other. The price: if Wren always has the glue when the scissors are free, Yusra can wait for a long time.

**Wednesday: look and break.** Everybody may take what they like. Hanneke walks round every few minutes and looks for circles. When she finds one, she takes something away from one child: "Yusra, start again." The price: a begun crown goes into the bin, and somebody has to walk round.

**Thursday: scissors first.** "Whoever needs both takes the scissors first. Always." Stellan reaches for the glue, remembers the rule, and waits for the scissors with empty hands. Whoever has the scissors may wait for the glue, but whoever has the glue never waits for the scissors. So no arrow ever leads back. The price: every child has to know the rule, and one that forgets it is enough.

![Three pictures. On Tuesday Yusra takes both things at once. On Wednesday Hanneke takes the scissors from Yusra and gives them to Stellan. On Thursday Stellan doesn't touch the glue, because he has no scissors yet](./figures/week.svg)

*Figure 5: On Tuesday nobody holds and reaches. On Wednesday something is taken away. On Thursday there can't be a circle.*

On Thursday nobody has to look for circles any more. **You can search for circles, or you can choose an order in which there are none.**

<a id="id-04"></a>
## `ID-04` From the Table to Two Locks
<!-- The Idea |  | The same craft hour inside a computer, its nine words, and where you met it -->
A bank's computer moves money between accounts. Many small workers inside the program, called **threads**, do this at the same time. So that two of them never write on the same account at once, each account has a **lock**: whoever has it may write, and all others wait. A transfer changes two accounts, so it needs two locks. One worker moves money from account 17 to account 42. Another one moves money from 42 to 17, in the same instant.

![Two threads, Yusra and Stellan, left and right. In the middle lie lock 17, held by Yusra, and lock 42, held by Stellan. Dashed arrows show that Yusra waits for 42 and Stellan for 17](./figures/computer.svg)

*Figure 6: Scissors and glue have become two locks. The circle runs through threads and locks in turn.*

| At the craft table | In the computer | In one sentence |
|---|---|---|
| A child | **Thread** | A worker inside a program. Many of them run at the same time. |
| Scissors, glue | **Lock** | Something that only one thread can have. All others wait until it's given back. |
| Sitting still for ever | **Deadlock** | Threads that wait for each other in a circle. |
| Hanneke's arrows | **Wait-for graph** | A drawing of who waits for whom. A circle in it is a deadlock. |
| Monday morning | **Livelock** | All are busy giving way, and nobody gets on. |
| "Both or none" | **All at once** | A thread takes all its locks in one go, or keeps none. |
| Hanneke on Wednesday | **Detector** | A part of the program that looks for circles. |
| Yusra, who starts again | **Victim** | The one that's sent back so that the others can go on. |
| "Scissors first" | **Lock order** | A rule that says which lock comes before which. |

- **Where the picture stops being true.** Children get bored. After a while one of them shouts, or simply grabs. Threads have all the time in the world: they'd wait for years. A thread also can't see what the others wait for, unless somebody writes it down. And a computer moves money thousands of times a second, so an accident that would hit a craft table once in a lifetime can come every hour.
- **Where you've met it.** Two people in a narrow corridor step aside, to the same side, and again, to the same side: that's Monday. Four cars arrive at a crossing at the same time, and each gives way to the one on its right. An app that hangs without an error and comes back when you restart it may have had a deadlock. It may also have waited for the network: from outside you can't tell.

**In one breath**: A deadlock is a circle of waiting, in which each one keeps what the next one needs. It takes four things at once, so removing one is enough. The cheapest way is mostly a fixed order, in which everybody takes things: then no circle can close.

What does the circle look like in a program, how often does it really happen, and which of the four rules do you take when?

# Level 2: How it works
The craft table becomes a bank: 10,000 accounts, 8 threads, and a lock for each account. The scissors are now lock 17, and the glue is lock 42.

**Words of this level.** **To lock** (or take) and **to unlock** (or give back) a lock: only one thread can have it, and `lock()` on a taken one puts the caller to sleep until it's free. **Memory**: where a running program keeps its data. **Java**, **Python** and **C++** are languages in which programs are written. **Database**: a program that keeps data on a drive and answers questions about it. **Row**: one line of a table in a database, here an account. **Transaction**: several changes in a database that count as one, all or none of them. **Server**: a program, or its computer, that answers requests over the network. **O(...)**: how the work grows, explained in [Big O, Omega & Theta](../../../data-structures-algorithms/asymptotic-analysis/big-o-omega-theta/README.md).

```mermaid
flowchart LR
  T1["thread Yusra<br/>17 to 42"] -->|"has"| L17["lock 17"]
  T1 -.->|"waits for"| L42["lock 42"]
  T2["thread Stellan<br/>42 to 17"] -->|"has"| L42
  T2 -.->|"waits for"| L17
  D["detector<br/>(optional)"] -->|"reads"| W["list: who has what,<br/>who waits for what"]
```

*Figure 7: The parts. Threads and locks are always there. Somebody who writes down who waits, and somebody who reads it, only if you build them.*

One transfer goes this way:

1. The thread takes the lock of the first account. If it's taken, it sleeps until it's free.
2. It checks something: is there enough, is this customer allowed to?
3. It takes the lock of the second account. **Here it holds one lock and may have to wait for another.**
4. It changes both balances.
5. It gives both locks back, and whoever waits for one of them is woken.

Nearly everything on this page happens in step 3.

## Reference bank
| Parameter | Value | Origin |
|---|---|---|
| Accounts | 10,000, a lock for each | set |
| Threads | 8 | set |
| Transfers | 5,000 a second, between two accounts chosen at random | set |
| Time from the first lock to the second | 1 ms if a question to a database lies between them, 1 µs in memory | set |
| Transfers with exactly one lock in hand | 5,000 × 0.001 s = 5 at any moment | calc |
| Yusra's transfer | 30 from account 17 to 42, starts at 0 ms | set |
| Stellan's transfer | 50 from account 42 to 17, starts at 0.2 ms | set |
| Wren's request | pays 10 into account 42, starts at 3 ms, needs only this one lock | set |
| Balances at the start | 100 on each account | set |
| Scene | 1 minute at the table is 1 ms here | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Measured values come from one Apple computer, described at the start of Level 3.

<a id="cw-05"></a>
## `CW-05` Opposite Lock Order
<!-- Circular Wait | How the circle forms | Why a correct transfer hangs as soon as a second one runs the other way -->
Every line of this function is right. `synchronized (x) { ... }` is Java's way to say: wait until the lock of `x` is free, take it, do what's in the braces, and give it back at the end. So the function locks each account before it touches it, and it gives everything back.

```java
void move(Account source, Account target, long amount) {
    synchronized (source) {            // step 1: lock the account that pays
        synchronized (target) {        // step 3: lock the account that gets
            source.balance -= amount;
            target.balance += amount;
        }                              // the end of a block gives its lock back
    }
}
```

The mistake isn't in the function. It's between two calls of it: `move(a17, a42, 30)` takes 17 and then 42, and `move(a42, a17, 50)` takes 42 and then 17.

```mermaid
sequenceDiagram
  autonumber
  participant Y as Yusra
  participant A as lock 17
  participant B as lock 42
  participant S as Stellan
  Y->>A: take (is free)
  S->>B: take (is free)
  Y->>B: take
  Note over Y,B: taken by Stellan,<br/>Yusra sleeps
  S->>A: take
  Note over A,S: taken by Yusra,<br/>Stellan sleeps
```

*Figure 8: Four steps. After the second one it's too late: whatever comes now, neither can finish.*

- **You can't see it in a review of the function.** You have to know in which order all callers pass their accounts, and here the customers decide that.
- **Holding only one lock at a time would avoid it**, and would be wrong: between the two steps the money would be nowhere. Why both belong inside is in [CS-06 of Race Conditions](../../concurrency-basics/race-conditions-critical-sections/README.md#cs-06).
- **One thread is enough.** `move(a17, a17, 30)` locks 17 and then waits for 17. Python's `threading.Lock` doesn't ask who wants it, so the thread waits for itself and hangs. Java's `synchronized` remembers the owner and lets it in a second time, which is called *reentrant*, so there it goes well. In a study of 105 bugs in MySQL, Apache, Mozilla and OpenOffice, 31 were deadlocks, and 22 % of these were a single thread that waited for itself [[3]](#r3).
- **Two threads and two locks are the usual case.** 30 of those 31 deadlocks involved at most two resources [[3]](#r3). Rings of five are rare. Look for pairs first.

Sources: [[3]](#r3)

<a id="cw-06"></a>
## `CW-06` Coffman Conditions
<!-- Circular Wait |  | The four conditions by their names, and which cure removes which -->
Hanneke's four things were written down in 1971 by Coffman, Elphick and Shoshani, and they carry the first one's name [[1]](#r1). They're a checklist: every cure on this page removes one of them, or gives up on preventing and cleans up afterwards.

| Condition | At the table | How to remove it | What that costs |
|---|---|---|---|
| **Mutual exclusion** | one child per scissors | don't share: a copy for each thread, one thread that owns the data, or a change so small that the processor does it in one step, without a lock ([Compare-and-Swap](../../synchronization-primitives/compare-and-swap/README.md)) | another design |
| **Hold and wait** | keep one, reach for the next | take all locks in one go ([PR-10](#pr-10)), or give back what you have ([PR-11](#pr-11)) | you must know in advance what you need, or do work twice |
| **No preemption** | nobody takes anything away | a detector sends one back ([PR-12](#pr-12)) | everything must be undoable |
| **Circular wait** | a circle of arrows | an order for all locks ([PR-09](#pr-09)) | everybody has to keep it |

The first three are properties of your design: they're true all day long, and nothing happens. The fourth is an event. It comes at a moment, by chance, and that's why a program can work for months and then stop.

Sources: [[1]](#r1)

<a id="cw-07"></a>
## `CW-07` Wait-For Graph
<!-- Circular Wait |  | How a list of locks and owners becomes arrows, and how you see the circle -->
To find a circle you need two lists: who owns which lock, and who waits for which lock. Join them, and you have an arrow from each waiting thread to the one it waits for.

| Thread | Waits for lock | Owner of that lock | Arrow |
|---|---|---|---|
| Yusra | 42 | Stellan | Yusra to Stellan |
| Stellan | 17 | Yusra | Stellan to Yusra |
| Wren | 42 | Stellan | Wren to Stellan |

![Three boxes. Wren has an arrow to Stellan labeled 42. Stellan has an arrow to Yusra labeled 17, and Yusra one to Stellan labeled 42](./figures/graph.svg)

*Figure 9: The tail and the circle. Wren waits for ever too, but sending her back would help nobody.*

A thread waits for at most one lock at a time, so **at most one arrow leaves each thread**. That makes the search simple: start somewhere, follow the arrows, and stop when you come to a thread without an arrow (no deadlock on this path) or to one that you've already seen (a circle). With *n* threads that's at most *n* steps.

It gets harder as soon as one thread can wait for several others, for example a writer who waits until five readers are gone. Then several arrows leave one thread, and you need a real search through a graph, such as [Depth-First Search](../../../data-structures-algorithms/graph-algorithms/depth-first-search/README.md). How a program reports a circle in a way that people understand is in [OR-07 of Directed Acyclic Graphs](../../../data-structures-algorithms/graphs/directed-acyclic-graphs/README.md#or-07).

<a id="cw-08"></a>
## `CW-08` How Often It Happens
<!-- Circular Wait |  | Circles per day for our bank, and what traffic and popular accounts do to it -->
Two transfers must hit the same two accounts, in opposite directions, within the same millisecond. Is that worth a thought? Let's compute it for the reference bank.

- 5,000 transfers start each second. At the moment when one of them takes its first lock, 5,000 × 0.001 = 5 others have one lock in their hand.
- Ours goes from 17 to 42. One of the others is its exact opposite if it starts at 42 (1 chance in 10,000) and ends at 17 (again 1 in about 10,000). Together that's 1 in 10,000 × 10,000 = 100 million.
- So 5,000 × 5 / 100,000,000 = 0.00025 circles a second, and times 86,400 seconds that's **21.6 a day**.

```text
$ python3 odds.py
5,000 transfers a second, 10,000 accounts
  gap 1 ms (a question to a database)      21.600 circles a day
  gap 1 µs (work in memory)                 0.022 circles a day
  gap 1 ms, 100 accounts get half of all    13,774 circles a day
  gap 1 ms, 10 times the traffic             2,160 circles a day
  Gray's formula for 2 locks and 1 ms          173 circles a day, 8 times as many
played with 100 accounts for 40 s: 2.85 a second, the formula says 2.50
```

![Three straight lines on two logarithmic axes. With a gap of one millisecond, 5,000 transfers a second give 21.6 circles a day. A gap of one microsecond gives a thousandth of that. If 100 accounts get half of the traffic, the line lies about 640 times higher](./figures/day.svg)

*Figure 10: All lines have the same slope: ten times the traffic, a hundred times the circles. The line for popular accounts lies far above the others. Computed with the formula of odds.py.*

- **What the sum assumes**: transfers start independently of each other, all accounts are equally popular, and the gap is always the same. The third point below shows what happens when the second one is wrong.
- **Traffic counts twice.** More transfers start, and each one meets more others. A design that had one deadlock in three months has one a day after its traffic has grown tenfold (90 / 100).
- **The gap between the two locks counts once.** In memory it's a microsecond, and the bank waits 46 days for its first circle (1 / 0.0216). A test at the bank's own pace won't find that. Eight threads at full speed do, in seconds ([SM-15](#sm-15)). A question to a database inside the gap makes it a thousand times as likely.
- **Popular accounts count most.** If 1 % of the accounts get half of the traffic, it's 13,774 circles a day instead of 21.6. A shop's own account is in every payment.
- **The well-known formula is meant for longer transactions.** Jim Gray, who shaped much of today's database technology, and three colleagues published one in 1996 that many texts quote. It computes the rate as transfers² × time per step × locks⁵ / (4 × accounts²) [[2]](#r2). The fifth power is its message: twice as many locks per transaction, 32 times as many deadlocks. For only two locks it gives eight times our number. It averages over all moments of a transaction, and with two locks only one moment is dangerous. And it assumes that all rows are equally popular, which is what real systems never are.

Sources: [[2]](#r2)

<a id="pr-09"></a>
## `PR-09` Lock Ordering
<!-- Cures | Which one when | Why "smaller number first" makes a circle impossible, and what counts as a number -->
"Scissors first" becomes "smaller account number first". Both transfers now take 17 and then 42, whatever direction the money goes.

```java
void move(Account source, Account target, long amount) {
    Account first  = source.id < target.id ? source : target;
    Account second = source.id < target.id ? target : source;
    synchronized (first) { synchronized (second) { source.balance -= amount; target.balance += amount; } }
}
```

**Why no circle can close**: look at the thread that holds the lock with the highest number of all that are held. Everything it could still want has a higher number, and nobody holds those. So it doesn't wait. It finishes, gives its locks back, and the next one is free. A circle would need somebody who holds a high lock and waits for a low one, and that's what the rule forbids.

![Four locks in a row with the numbers 17, 42, 58 and 99. Arrows lead from left to right. A dashed red arrow leads from 99 back to 17](./figures/order.svg)

*Figure 11: Along the numbers you only get further to the right. A circle needs at least one step back.*

- **Any order will do**, as long as it's the same for all and never changes while locks are held: the account number, a number given out when the object is made, in C and C++ also the place in memory where the lock lies. Balances or names are no good, because they change.
- **Ties need a rule.** If two accounts can have the same number, two threads can pick them in different orders. Give every lock a number of its own, or take a third lock first whenever two are equal.
- **Leaving out numbers is fine.** Wren wants only the glue, lock 42, and simply asks for it. The rule only speaks about whoever holds something and wants more.
- **Giving back can happen in any order.** Only taking can wait.
- **It applies to more than two.** In a database, a job that changes 500 accounts sorts them first. The formula above says why it should: 250 times the locks.

What breaks it is a thread that finds out only later what it needs: it holds 42, reads there "see also 17", and now needs a lower number. Then it has to give 42 back, take 17 and 42 in the right order, and **look again** whether what it had read is still true.

<a id="pr-10"></a>
## `PR-10` All at Once (std::scoped_lock)
<!-- Cures |  | Taking several locks in one call, and what that call really does -->
Tuesday's rule exists as a function. C++ has `std::scoped_lock both(source.lock, target.lock);`, which returns when it has both, in whatever order you name them. The standard promises that this doesn't deadlock, and leaves open how [[8]](#r8). A widely used library, LLVM's libc++, does it like this for two locks [[9]](#r9):

| Step | What it does | In its hand while it waits |
|---:|---|---|
| 1 | Waits for the first lock | nothing |
| 2 | *Tries* the second one: takes it if it's free, and doesn't wait if it isn't. If that works, it has both and is done | it doesn't wait |
| 3 | If not, gives the first one back and lets other threads run | nothing |
| 4 | Starts with the one that was missing: waits for *it*, tries the other one, and so on in turns | nothing |

So "at once" is an illusion made of waiting and trying. What matters is that the thread never sleeps with a lock in its hand.

- **It only knows its own list.** If you already hold lock 58 when you call it, it can wait while you hold 58, and you're back at hold and wait. All locks go into one call.
- **Who wants many can wait for long.** The more locks somebody needs, the rarer it is that all of them are free. Nobody guarantees them a turn. Waiting without end while others go on is called [starvation](../starvation/README.md).
- **Java and Python have no such call** in their standard libraries. There you sort.

Sources: [[8]](#r8)[[9]](#r9)

<a id="pr-11"></a>
## `PR-11` Give Way, With a Die
<!-- Cures |  | Trying instead of waiting, why equal pauses never end, and how long a pause must be -->
Monday's rule in code: take the first lock, and *try* the second one. `tryLock()` in Java and `acquire(blocking=False)` in Python come back at once with yes or no. After a no you give the first lock back, rest, and start again.

The rest decides everything. This program lets two threads take, reach, give back and rest in equal steps:

```text
$ python3 polite.py
rest between two tries   tries until one has both
always 3 steps           never (10,000 steps, 20 games)
1 to  2 steps, by chance   3.02   (by hand 3.00)
1 to  6 steps, by chance   2.19   (by hand 2.20)
1 to 16 steps, by chance   2.07   (by hand 2.07)
```

- **Equal pauses never end here.** This is a **livelock**: both are busy, and no transfer gets done. On real processors small differences often end it by luck, and nobody should count on that: [BY-30](#by-30) shows one with eight real threads.
- **By hand**: the first try always fails. After that both rest between 1 and 6 steps, and only if the two numbers are equal, 1 time in 6, does it fail again. On average that needs 6 / 5 = 1.2 more tries, 2.2 in all.
- **A longer range saves tries and costs time.** From 6 to 16 steps saves about an eighth of a try (2.20 against 2.07), and the mean rest grows from 3.5 to 8.5 steps. So start short and double the longest rest after each failure.
- **Everything done after the first lock is done again**, so check first and change nothing until you have both.
- **A time limit for waiting is something else.** `tryLock(2, SECONDS)` waits with the first lock in its hand. It ends a deadlock after two seconds, and it can't tell one from a slow colleague. More on that in [Try-Lock & Timed Locking](../../synchronization-primitives/try-lock-timed-locking/README.md).

<a id="pr-12"></a>
## `PR-12` A Referee and a Victim
<!-- Cures |  | What databases do: let it happen, find the circle, send one transaction back -->
A bank's program knows which two accounts it needs. A database doesn't know what its customers will ask next. It can't sort what it hasn't seen, so it does what Hanneke did on Wednesday: it keeps the list of who waits for whom, looks for circles, and ends one of the transactions in it.

That only works because a transaction can be undone completely. The victim's changes vanish, its locks become free, and its program gets an error. **Then it's the program's turn: it has to run the whole transaction again**, from its first question on, because what it read before may have changed.

| | PostgreSQL 17 | MySQL 8.4 with InnoDB, its usual storage |
|---|---|---|
| When does it look? | when somebody has waited for 1 s (a setting with the name `deadlock_timeout`) [[5]](#r5) | on by default, can be turned off for very busy systems [[7]](#r7) |
| Who's the victim? | usually the one whose look found the circle [[6]](#r6). "Difficult to predict and should not be relied upon" [[4]](#r4) | it tries to pick a small transaction, measured in rows inserted, updated or deleted [[7]](#r7) |
| Error | `40P01`, deadlock detected | `1213`, deadlock found |

- **The manual's first advice is still an order**: all programs that use a database should lock several objects in the same order, and repeat what fails nevertheless [[4]](#r4).
- **One row is enough for a circle, and no order helps.** Two transactions lock a row for reading, and then both want to change it. So the manual's second advice is to take the strongest lock that you'll need first [[4]](#r4). [DR-17](#dr-17) shows both.
- **Rest before you repeat**, for a random time, so that two programs that were in each other's way don't come back in step. incident.io, whose case stands [below](#rc-27), advises the same [[21]](#r21).
- **Limit the repeats.** A transaction that ends in a deadlock every time has a mistake in it, not bad luck.

Sources: [[4]](#r4)[[5]](#r5)[[6]](#r6)[[7]](#r7)[[21]](#r21)

<a id="pr-13"></a>
## `PR-13` Which Cure When
<!-- Cures |  | One table for the decision, with the case in which each cure loses -->
Go through the table from the top, and take the first row that fits.

| Cure | Take it when | It costs | It loses when |
|---|---|---|---|
| **One lock less** | two locks are always taken together, or nobody is slowed down by a single one | nothing, often it saves time | many threads want it: one lock for the whole bank, held for 1 ms, lets through 1,000 transfers a second, and we need 5,000 |
| **An order** | you know all locks before you take the first | a comparison | one caller doesn't keep it, or a lock is hidden in foreign code |
| **All in one call** | you know them, and there's no natural order | some tries in vain | you already hold another lock |
| **Give way** | the second lock comes from elsewhere, and work can be repeated | repeated work, random rests | many want the same lock: most of the time goes into trying |
| **A referee** | programs you don't control ask for locks as they like, and everything can be undone | a list, a search, lost work | something can't be undone, such as a letter that was sent |
| **A time limit** | as a last net below all others | errors that look like slowness | the limit is shorter than an honest wait |

- **Our bank takes the second row.** Both accounts are known when the transfer begins, and they have numbers.
- **Its single-lock row fails only because of the slow question.** With 1 µs of work in memory, one lock for everything would carry up to a million transfers a second in theory. How that choice goes is in [Coarse-Grained vs Fine-Grained Locking](../../synchronization-primitives/coarse-grained-vs-fine-grained-locking/README.md).
- **There's a textbook answer that this table leaves out.** Dijkstra's *banker's algorithm* [[25]](#r25) gives out a resource only if everybody could still finish afterwards [[27]](#r27). It needs to know in advance the most that each thread will ever want, and it checks that at every request. General programs don't know it.

Sources: [[25]](#r25)[[27]](#r27)

What do two sleeping threads look like from outside, who notices them, and which locks did nobody tell you about?

# Level 3: Under the hood
The same two transfers, with real times, real reports and real accidents.

## Reference machine
| Parameter | Value |
|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns |
| Java | OpenJDK 26, platform threads if nothing else is said |
| Python | 3.9.6 from Apple, and 3.15.3 |
| Database | PostgreSQL 17, a server of its own for each run |
| Linux, Go, Rust, MySQL | not run here: what's said about them comes from their sources and manuals |

<a id="sm-14"></a>
## `SM-14` Two Transfers, Step by Step
<!-- Slow Motion | From the first lock to the victim | What happens in each millisecond, and who is dragged along -->
This is the table at ten o'clock, with a millisecond for each minute. Yusra moves 30 from account 17 to 42, Stellan moves 50 from 42 to 17, and each asks a database for the customer's limit between the first lock and the second. That takes 1 ms.

**With locks in memory the story ends at step 5, for ever.** Java's `synchronized`, Python's `Lock` and C++'s `mutex` have nobody who looks. Steps 6 to 8 happen only if 17 and 42 are rows in a database such as PostgreSQL, or if you've built a detector yourself.

![Slow motion in eight steps. Yusra takes lock 17, Stellan lock 42. Yusra waits for Stellan, Stellan for Yusra, then Wren for Stellan. In a database, Yusra's alarm goes off after a second and she's sent back, Stellan finishes, and Wren goes on](./figures/two.svg)

*Figure 12: The circle is closed after 1.2 ms. In memory that's the end. In PostgreSQL it takes a second until somebody looks. Times from slow.py.*

```text
$ python3 slow.py
     0.0 ms  Yusra     takes 17
     0.2 ms  Stellan   takes 42
     1.0 ms  Yusra     wants 42, waits for Stellan
     1.2 ms  Stellan   wants 17, waits for Yusra, the circle is closed
     3.0 ms  Wren      wants 42, waits for Stellan
Locks in memory: this is the end. Rows in PostgreSQL: Yusra's alarm goes off, 1 s after she began to wait
  1001.0 ms  Yusra     looks: Yusra -> Stellan -> Yusra, a circle. She's sent back, 17 is free
  1001.0 ms  Stellan   takes 17, moves 50, gives both back
  1001.0 ms  Wren      takes 42, pays 10 in and is done
```

- **The dangerous time is short.** From 0.2 ms to 1.0 ms each of the two holds one lock and hasn't asked for the other yet. If Stellan had started 1 ms later, he would have found 42 taken, or everything already done.
- **Nothing happens at 1.2 ms.** No error, no line in a log. The kernel, the core of the operating system, has two more threads that sleep until a certain lock word changes ([KW-15 of Mutex](../../synchronization-primitives/mutex/README.md#kw-15)). It doesn't know what the locks mean to each other.
- **Wren is the first of many.** She only wanted to pay something in. Each new transfer touches 17 or 42 with a chance of about 4 in 10,000. At 5,000 a second the next one is caught after about half a second (2,500 / 5,000), and it may take another lock with it into its sleep. That's how two accounts bring down a whole bank.

<a id="sm-15"></a>
## `SM-15` Measured: How Long Until It Hangs
<!-- Slow Motion |  | 8 threads, up to 10,000 accounts, 60 runs, and a formula of the right size -->
Here is the bank in Java, without the question to the database: 8 threads move money between random accounts as fast as they can, and each run ends when nothing moves any more. The transfer is the function from [CW-05](#cw-05), and each thread also notes whether it has one lock in its hand ([Hang.java](Hang.java)).

```text
$ python3 hang.py
Java 26, 8 threads, 20 runs for each size, and every run hung
accounts   seconds until then: median (range)   million transfers: mean   formula   time with one lock
   1,000               0.009 (0.002 to 0.046)                  0.25          0.35          41%
   3,000               0.063 (0.003 to 0.456)                  2.14          3.95          33%
  10,000               1.039 (0.083 to 8.761)                 32.07         43.78          33%
exactly two threads in the circle: 58 of 60 runs. Standing still: all 8 in each run
```

![Three measured dots for 1,000, 3,000 and 10,000 accounts lie close to a rising straight line, the formula, on two logarithmic axes](./figures/hang.svg)

*Figure 13: Ten times as many accounts, about a hundred times as many transfers until the end. Dots: measured by hang.py. Line: accounts² / (7 × share), with the mean of the measured shares.*

- **By hand, for 10,000 accounts**: when a thread starts a transfer, each of the 7 others has exactly one lock in its hand for about a third of the time, and it's the exact opposite one time in 10,000 × 9,999. So the chance is 7 × 0.33 / 100 million, one in about 43 million transfers. The mean of only 20 runs scatters by about a fifth around the true value (1 / √20 = 22 %), so a dot can lie well beside the line. A longer measurement with Hang.java gave 1.21 times the formula for 1,000 accounts (300 runs) and 0.90 times for 3,000 (167 runs). So the formula gives the right size and the right growth, and what's left isn't explained.
- **What it assumes**: every account is equally popular, all eight threads run alike, and the circle has two members.
- **"It passed the test" means little.** Even at full speed, a test with a million transfers would find this mistake in roughly one of 40 runs.
- **The pace decides, not only the number of transfers.** Here about two other threads have one lock in hand at any moment (7 × 0.33). In our bank with 1 µs in memory it's 5,000 × 0.000001 = 0.005. So its chance is only 0.005 / 100 million, one in 20 billion transfers, and at 432 million a day that's the 46 days from [CW-08](#cw-08).
- **The range is part of the result.** The time until a rare event scatters enormously: between the shortest and the longest of 20 equal runs lies a factor of 20 or more. One run that hangs early or late proves nothing about a change.
- **In the end all eight stand still**, though the circle has two members in nearly every run. The other six ran into them.

<a id="dr-16"></a>
## `DR-16` A Java Thread Dump, Line by Line
<!-- Detection | Seeing it from outside | What the report says, and who's listed without being in the circle -->
A program that hangs can still be asked. For this, our three requests run inside a small web server with three worker threads, one each. It has two addresses. `/health` is the **health check**, the question "are you alive?", and answers by itself. `/work` hands a tiny job to a worker and waits 300 ms for the result.

`jcmd PID Thread.print` makes a running Java program print where each thread stands, and Java looks for circles while it's at it. This is the real output. Only the long addresses, new in each run, were replaced by names, and lines from Java's own library were left out:

```text
$ python3 dump.py
GET /health  200 ok
GET /work    503 TimeoutException
processor time in 2 s: 2 ms
Found one Java-level deadlock:
=============================
"Yusra":
  waiting to lock monitor 0x[monitor of 42] (object 0x[account 42], a Dump$Account),
  which is held by "Stellan"

"Stellan":
  waiting to lock monitor 0x[monitor of 17] (object 0x[account 17], a Dump$Account),
  which is held by "Yusra"

Java stack information for the threads listed above:
===================================================
"Yusra":
    at Dump.move(Dump.java:17)
    - waiting to lock <0x[account 42]> (a Dump$Account)
    - locked <0x[account 17]> (a Dump$Account)
    at Dump.lambda$main$1(Dump.java:44)
"Stellan":
    at Dump.move(Dump.java:17)
    - waiting to lock <0x[account 17]> (a Dump$Account)
    - locked <0x[account 42]> (a Dump$Account)
    at Dump.lambda$main$1(Dump.java:45)

Found 1 deadlock.
Wren started first: Wren, Stellan, Yusra, Wren, Stellan, Yusra
```

| Line | What it tells you |
|---|---|
| `GET /health 200 ok` | The health check has a thread of its own. It's as calm as the headmaster ([HD-22](#hd-22)) |
| `GET /work 503` | A question that needs one of the three workers gets no answer within 300 ms |
| `processor time in 2 s` | Nearly nothing. A deadlock doesn't work, it sleeps. A livelock would show full cores here |
| `"Yusra": waiting to lock ...` | One arrow of the wait-for graph: her, the lock, its owner |
| `object ..., a Dump$Account` | The type of the locked object, but not which account. That's why it pays to print account numbers in a log |
| `Dump.java:17` | The place where both wait: line 17 is the first one inside the second `synchronized`, and neither gets in. The same line twice means that the arguments came in opposite order. Two different lines mean two functions that lock in opposite order |
| `- locked <...>` | What she already holds. Here are both halves of the mistake together |

**The last line of the output is a trap.** When Wren was started first, the report listed her in the deadlock, although she only waits behind it. The reason stands in the source code: Java starts at one thread after the other, follows the arrows, and writes down everybody that it passes on the way, tail included [[10]](#r10). It's Hanneke, who writes down every child that she passed before she found the circle. So check each name: is somebody in the list waiting for *them*?

Other languages say it in their own way:

| | What you get |
|---|---|
| Python | no detector. `faulthandler` prints where each thread stands [[24]](#r24), and you draw the arrows yourself |
| Go | `fatal error: all goroutines are asleep - deadlock!`, but only when really *all* are asleep [[23]](#r23). One that serves a health check is enough, and nothing is said |

[stacks.py](build/stacks.py) does it for the Python program that you build below: it shows both threads in `take`, called from the line in `move` that asks for the second lock.

Sources: [[10]](#r10)[[23]](#r23)[[24]](#r24)

<a id="dr-17"></a>
## `DR-17` PostgreSQL's Error 40P01
<!-- Detection |  | The four lines that a database sends to its victim, and what they leave out -->
The same transfers as two sessions of a real database. How a program holds two sessions at once is shown in [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md). Here only the end counts:

```text
$ python3 pg.py
A is process 6508, B is process 6512. A gets:
ERROR:  40P01: deadlock detected
DETAIL:  Process 6508 waits for ShareLock on transaction 741; blocked by process 6512.
Process 6512 waits for ShareLock on transaction 740; blocked by process 6508.
HINT:  See server log for query details.
CONTEXT:  while updating tuple (0,42) in relation "account"
after 1.0 s, and the other one goes on
```

- **`waits for ShareLock on transaction 741`**: you'd expect "row 42". PostgreSQL keeps no list in memory of the rows that somebody has changed [[4]](#r4). The row itself says which transaction changed it last, and whoever wants it waits until *that transaction* ends. So the arrow in the wait-for graph leads to a transaction.
- **`blocked by process ...`**: the two lines are the two arrows, and together they're the circle.
- **`while updating tuple (0,42)`**: page 0 of the table's file, row 42 in it. That's a place, not the account number. Here they're equal only because the table is new. `SELECT * FROM account WHERE ctid = '(0,42)'` shows the row, as long as nobody has changed it since.
- **What's missing is the other one's command.** It stands in the server's log only, and that's what the `HINT` is for. The message to the client doesn't contain it.
- **`40P01` is what your program looks at**, never the text, which depends on the language. On this code it rolls back, rests, and repeats the whole transaction.

A single row can do it too. `FOR SHARE` locks a row for reading, and several transactions can have that at once. Then both want to change it, and each waits for the other one's read lock to end:

```text
$ python3 pg.py share
SELECT ... FOR SHARE, then UPDATE of the same row, in two sessions: 40P01 for one of them
SELECT ... FOR UPDATE, then UPDATE of the same row, in two sessions: one after the other, both done
```

`FOR UPDATE` is the lock for changing: with it the second one already waits at its first question, with empty hands.

<a id="dr-18"></a>
## `DR-18` When Does It Look?
<!-- Detection |  | Measured: why a deadlock lasts a second, and which of the two gets the error -->
Hanneke doesn't stand at the table all the time, and neither does PostgreSQL. A search for circles has to lock the whole list of locks for a moment, and nearly every wait ends by itself. So a process that has to wait first sleeps, and sets an alarm. Only when it has waited for `deadlock_timeout`, by default 1 second, does it look once. If there's no circle, it goes back to sleep [[5]](#r5)[[6]](#r6).

That can be measured. A waits first, and B closes the circle a certain time later:

```text
$ python3 pg.py when
deadlock_timeout   B closes the circle   sent back   s after the circle was closed (3 runs)
100ms              at once               A or B      0.10 to 0.10
1s                 at once               A or B      1.00 to 1.00
5s                 at once               A or B      5.00 to 5.00
1s                 0.5 s after A         A           0.49 to 0.50
1s                 1.5 s after A         B           1.00 to 1.00
```

![Two timelines. In the first, B closes the circle half a second after A began to wait, and A finds it when its second is over. In the second, B closes it after one and a half seconds. A looked too early and found nothing, and B finds it a second after it began to wait](./figures/when.svg)

*Figure 14: Dots are looks. Each process looks once, so it depends on the timing who gets the error. Drawn from the last two rows of the table.*

- **The last two rows** show the rule behind "difficult to predict". The alarm belongs to the one who waits. If the circle is closed before A's alarm, A finds it and is sent back. If it closes later, A has already looked in vain, and B finds it.
- **If both begin to wait at nearly the same time**, chance decides, even though A was always a little earlier.
- **A shorter time isn't simply better.** The manual calls one second "about the smallest value you would want in practice", and advises more on a busy server, ideally longer than a typical transaction [[5]](#r5). With 100 ms you're rid of a deadlock sooner, and each honest wait of more than 100 ms pays for a search.
- **While the circle lasts, both rows and all others of the two transactions stay locked.** At 21.6 circles a day that's 22 seconds a day. At 13,774 it would be nearly four hours.
- **Set `log_lock_waits = on`**, and the server writes a line for each wait that lasts longer than `deadlock_timeout` [[5]](#r5). Then you see the long waits before they become circles.

Sources: [[5]](#r5)[[6]](#r6)

<a id="dr-19"></a>
## `DR-19` What Detectors Can't See
<!-- Detection |  | Five hangs in Java, of which its own detector finds one -->
A detector needs an owner for each lock. Whatever has no owner has no arrow. Five programs, each of which hangs for good, and then the question to Java's own `findDeadlockedThreads()`:

```text
$ python3 hidden.py
Java 26                                threads that hang   the detector finds   state
two locks, two platform threads                          2                 both   BLOCKED
the same with virtual threads                            2              nothing   BLOCKED
two classes that need each other                         2              nothing   RUNNABLE
read lock, then write lock                               2              nothing   WAITING
a pool of 2 that waits for itself                        2              nothing   WAITING
```

- **[Virtual threads](../../execution-models/virtual-threads-coroutines/README.md)**, light threads that Java manages itself, are left out on purpose. The manual says so [[11]](#r11), and the search skips them in its first lines [[10]](#r10). The same code that was found yesterday is no longer found after a change to virtual threads. `jcmd PID Thread.print` leaves them out as well. `jcmd PID Thread.dump_to_file FILE` shows them, with "locked" and "waiting to lock" (tried with Java 26), and you draw the arrows yourself.
- **Two classes.** Java runs the start code of a class once, on first use, and other threads wait until it's done [[12]](#r12). If class `Euro` needs `Dollar` for its start and `Dollar` needs `Euro`, and two threads begin on different ends, they wait for each other. **There's no lock in the source code**, and Java even calls both threads `RUNNABLE`. Within one thread the same circle goes through without a word and leaves an empty value behind. The cure is to move the shared part into a third class.
- **Read lock, then write lock.** A lock for readers and writers lets many read at once, and a writer waits until no reader is left. Two threads read, both decide to write, and neither stops reading. Each waits for the other one's reading to end. A read lock doesn't remember who has it, so there's no arrow. Cure: let go of the read lock, take the write lock, **and look again**. Or ask for the write lock from the start.
- **A pool** has its own topic, [HD-20](#hd-20).

"No deadlock found" means that no circle of *known owners* was found.

Sources: [[10]](#r10)[[11]](#r11)[[12]](#r12)

<a id="hd-20"></a>
## `HD-20` The Pool That Waits for Itself
<!-- Hidden Circles | Where nobody sees two locks | Why 8 threads need 9 connections, and tasks must not wait for tasks -->
A pool is a box with a few things that many share: threads, or connections to a database. Taking one out is taking a lock, only that it doesn't matter which one you get. Transfer A has a connection for its transaction and wants a second one to write a line into a log. So does transfer B. The pool has two.

![A pool with two connections, one held by transfer A and one by transfer B. A and B each wait for one more, and dashed arrows lead back to the pool](./figures/pool.svg)

*Figure 15: Hold and wait with things that are all alike. The more traffic there is, the surer it happens.*

How large must a pool be so that this can't happen? In the worst case each of *T* threads has all but one of the *C* connections that it needs. One more connection, and somebody can finish: **T × (C − 1) + 1**. That's the formula on HikariCP's page about pool sizes, a well-known pool for Java [[13]](#r13). For our 8 threads that need 2 each it's 8 × 1 + 1 = 9.

- **It's a floor against deadlocks and says nothing about speed.** How many connections a service needs is another sum ([AP-07 of Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md#ap-07)). HikariCP's page itself advises to look at the program first [[13]](#r13).
- **The better cure is C = 1**: write the line for the log on the connection that you already have, or after giving it back. Then every size is enough.
- **Threads do the same.** A task in a pool starts another task *in the same pool* and waits for its result. If all threads do that at once, the new tasks lie in the line, and nobody is left to run them. That was the last row of the table in [DR-19](#dr-19). Don't wait for a task from within its own pool, or give the inner tasks a pool of their own.
- **It only happens at full load**, when all are taken at the same moment. So it's the kind of fault that comes on the best day of the year.

Sources: [[13]](#r13)

<a id="hd-21"></a>
## `HD-21` Pipes, Bells and Foreign Code
<!-- Hidden Circles |  | Three more places where one thread holds something without knowing it -->
**A full pipe.** A pipe carries bytes from one program to another, and it holds only so many. Who writes into a full one sleeps until somebody reads. Here a parent starts a child, waits until it's *done*, and only then wants to read what it wrote:

```text
$ python3 pipes.py
waits, then reads     65,536 bytes: fine
waits, then reads     65,537 bytes: hangs
reads at once      1,048,576 bytes: fine
```

One byte too many, and the child waits for room while the parent waits for the child's end. 65,536 bytes is also the usual size on Linux, 16 pages of 4,096 bytes, and it can be smaller [[14]](#r14). So the program runs for years until a message gets longer. Python's manual warns of exactly this, and `communicate()` reads all the time [[26]](#r26).

**A bell under a second lock.** Waiting on a [condition variable](../../synchronization-primitives/condition-variables/README.md) gives its lock back while you sleep, and *takes it again* when the bell rings. If you hold another lock at that moment, you may be breaking your own order without having written a line that says so. [break.py](#by-31) finds that circle.

**Foreign code under your lock.** You hold a lock and call a function that somebody else gave you. You don't know which locks it takes. The rule is to let go first and call then, and what that costs is in [CL-15 of Observer](../../behavioral-patterns/observer/README.md#cl-15).

**The same on rails.** On a single track, the driver needs the token for the next stretch before the train may enter it [[28]](#r28):

![A green steam locomotive with the number 92214 stands at a station under an iron footbridge. A person beside the track reaches up with a hoop, and somebody leans out of the cab](./figures/token.jpg)

*Figure 16: A locomotive draws to a halt at Highley on the Severn Valley Railway, and tokens are about to be exchanged. A train always stands on one stretch while it asks for the next: hold and wait can't be avoided here. Look at the second track beside it: in such places trains can pass each other. Photo: Tom Axford 1, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Token_exchange_at_Highley_Station.jpg). Scaled down.*

Sources: [[14]](#r14)[[26]](#r26)[[28]](#r28)

<a id="hd-22"></a>
## `HD-22` Healthy, and Stuck
<!-- Hidden Circles |  | Why the health check says fine, what a better one asks, and what to do at 3 a.m. -->
In [DR-16](#dr-16) the program answered `200 ok` while all of its workers slept. A health check that has a thread of its own and touches nothing only proves that this one thread is alive. So nobody restarts the server, and nobody is called.

**What to ask instead**: "has work been finished lately?" Count finished transfers, and give an alarm if there's work waiting and the counter stands still. Or send a small real job through the same workers, with a time limit, as `/work` did. The case against it: when a *database* is slow, the same check fails on all servers at once, and restarting them all makes it worse. So let it restart one program at a time, and only after it has been stuck for longer than your slowest honest job.

**If it hangs now**, in this order:

1. **Save the evidence first.** A restart destroys it. Take two or three thread dumps, some seconds apart, each into a file of its own. Java: `jcmd PID Thread.print`, and with virtual threads `jcmd PID Thread.dump_to_file FILE`. C and Rust on Linux: `gdb -p PID -batch -ex "thread apply all bt"`, which stops the program for a moment and often needs the rights of the administrator (not run here) [[29]](#r29)[[30]](#r30). In a database look at `pg_stat_activity` and `pg_blocking_pids()`.
2. **Compare the dumps** with the table below.
3. **Restart**, one server after the other. If it comes back at once, some input triggers it: find that before you go on restarting.
4. **Repair the order**, and don't lengthen a time limit.

| Two dumps, some seconds apart | Processor | It's probably |
|---|---|---|
| the same threads at the same locks, the arrows form a circle | idle | a deadlock |
| the same threads at the same locks, all arrows end at one thread that works or waits for the network | any | one slow holder |
| the same threads wait, and the arrows end nowhere | idle | something without an owner: a pool, a pipe, a reader, another server, a broken lock |
| other lines each time, the counter of finished work stands still | busy | a livelock |

Between two services the arrows run through the network, and no detector sees both ends: A calls B with all its threads waiting, and B needs A for its answer. There only time limits help, and calls that never go in circles. For locks across servers read [Distributed Locks](../../../distributed-systems/coordination-services/distributed-locks-fencing-tokens/README.md), [Leases](../../../distributed-systems/coordination-services/leases/README.md) and [Two-Phase Commit](../../../distributed-systems/transaction-protocols/two-phase-commit/README.md).

<a id="lh-23"></a>
## `LH-23` Lockdep: Circles That Haven't Happened Yet
<!-- Order in Large Programs | Rules that a tool keeps | How Linux finds a deadlock without ever being in one -->
Hanneke finds a circle when it's there. Linux has a watcher that does better: **lockdep** notes in which order locks are taken, and warns as soon as two notes contradict each other. One day somebody took the scissors and then the glue, another day somebody took the glue and then the scissors. Nobody ever waited. The watcher still says: one day these two will meet.

It works because of three ideas, all described in the kernel's own document [[15]](#r15):

- **It thinks in classes, not in single locks.** Linux has a lock in every file object, and there can be tens of thousands. For lockdep they're all one class, "the lock of a file object". So one observed pair counts for all of them.
- **It keeps arrows between classes**: "B was taken while A was held" is an arrow from A to B. A new arrow that closes a circle is a warning.
- **It looks at each kind of chain only once** and remembers a fingerprint of it. That's how it stays usable while it checks every lock that's taken.

If each simple sequence has occurred at least once, anywhere and at any time, the document claims a proof that no timing of these sequences can deadlock. Its own conditions: the checker must be free of mistakes, and nothing may damage its data [[15]](#r15). What it can't prove is code that never ran. And it costs time and memory, so it's meant for machines on which the kernel is tested.

The warning is made of sentences like these. They're put together from the source code [[16]](#r16). Two classes meet here, the accounts and the journal in which every transfer is written. Transfers lock an account and then the journal, and a report does it the other way round:

```text
WARNING: possible circular locking dependency detected
report/4242 is trying to acquire lock:   account
but task is already holding lock:        journal
which lock already depends on the new lock.

 Possible unsafe locking scenario:

       CPU0                    CPU1
       ----                    ----
  lock(journal);
                               lock(account);
                               lock(journal);
  lock(account);

 *** DEADLOCK ***
```

Read the lower half from top to bottom: it's [Figure 8](#cw-05) as text, with two classes in place of two accounts. It shows how it *could* end. Our own version of this watcher is [exercise 3](#by-32). Our transfer itself takes two locks of *one* class, and lockdep would complain the first time, right order or not: `possible recursive locking detected` [[16]](#r16). For that case the kernel has a note that a programmer writes at the second lock: "this nesting has an order, I've thought about it" [[15]](#r15). The note is believed, not checked.

Sources: [[15]](#r15)[[16]](#r16)

<a id="lh-24"></a>
## `LH-24` Lock Levels & Written Orders
<!-- Order in Large Programs |  | How a thousand people keep one order: levels, comments, and a compiler that reads them -->
Account numbers order locks of one kind. A real program has kinds: the bank's list of accounts, the accounts, the journal. So kinds get **levels**, and you may only go down: first the list, then accounts (among themselves by number), then the journal.

```mermaid
flowchart TB
  L["level 1: list of accounts<br/>one lock"] --> A["level 2: accounts<br/>10,000 locks, by number"]
  A --> J["level 3: journal<br/>one lock, never calls anybody"]
```

*Figure 17: Whoever has the journal may not ask for an account. A lock at the bottom that calls nothing else can never be part of a circle.*

- **Linux writes it down.** The kernel's document on directories gives each kind a rank, and two files are locked in the order of their addresses in memory. To rename across directories, the parents are locked first, ancestors before descendants. It even proves that no circle can arise [[17]](#r17).
- **A program can check it.** In a test build, each thread remembers its deepest level, and `lock()` stops the program if the new level isn't deeper. That finds the wrong nesting the first time it runs, without a second thread.
- **A compiler can check it.** Clang knows a note `ACQUIRED_BEFORE` [[18]](#r18). In [levels.cpp](levels.cpp) the function `report()` takes the journal and then the accounts:

```text
$ python3 levels.py
-Wthread-safety: no warning
-Wthread-safety -Wthread-safety-beta: line 13: mutex 'accounts' must be acquired before 'journal' [-Wthread-safety-analysis]
```

**The first line is the trap.** The note is accepted and ignored unless the second flag is there. Clang's manual describes that flag as "New features. Off by default" [[18]](#r18). A rule that nobody checks is a comment. Try each new check with a mistake on purpose, as here.

- **The fewer locks can meet, the less there is to order.** Most locks should protect a few lines that call nothing. Then the list of levels stays so short that a person can remember it.

Sources: [[17]](#r17)[[18]](#r18)

<a id="rc-25"></a>
## `RC-25` Fly.io, September 1, 2024
<!-- Real Cases | What really happened | How one line that kept a lock too long stopped a whole fleet -->
**What people saw.** Fly.io runs other companies' apps. On that Sunday apps all over its network could no longer be reached from the internet, for about 40 minutes acutely and for roughly another hour again and again. The company called it a near-total outage of request routing [[19]](#r19).

**What happened inside.** On each server a program, `fly-proxy`, passes requests on. It keeps a table of all apps, and a lock guards it: many may read at once, one alone may write. The code looked something up, and if it wasn't there, called a function to add it:

```rust
if let (Some(Load::Local(load))) = (&self.load.read().get(...)) {
    // do a bunch of stuff with `load`
} else {
    self.init_for(...);          // somewhere below, this takes the same lock for writing
}
```

**The cause.** It looks as if the read lock were gone when the `else` begins. In Rust at that time it was held until the end of the *whole* `if`. So the thread kept its read lock and waited for a write lock, which waits until all readers are gone. One thread, one lock, one circle. The code had been live since August 28 without harm, since nobody used the new feature. Then a customer added a configuration that led into the `else`, and within seconds it was copied to every server [[19]](#r19).

| Time (UTC) | What happened |
|---|---|
| Aug 28, 19:01 | The version with the mistake is rolled out everywhere. Nothing happens |
| Sep 1, 19:18 | The configuration arrives on all proxies within seconds |
| 19:25 | An artificial test request raises the alarm |
| 19:36 | Alarms about broken servers turn out to be false: they too go through the stuck proxies |
| 19:56 | Restarts begin. Each one helps for a short time |
| 20:10 | The tool for operators hangs as well: so it isn't slow, it's locked |
| 20:12 | After restarts everywhere the service runs again, nominally. The team goes on restarting and watching |
| 21:13 | Somebody finds the `if let` |
| 21:21 | The entrance for such configurations is closed, so nobody can trigger it again |

*Times from the company's report [[19]](#r19).*

**What was changed.** A tool that searches source code now looks for this pattern in all of the company's repositories [[19]](#r19). A watchdog was announced, and a later post describes it at work: it notices when the proxy's internal control channel no longer answers, and restarts it. A deadlock is then an interruption of "a second or two" [[20]](#r20). Rust itself has changed the rule: programs that choose its 2024 edition give the lock back before the `else` [[22]](#r22).

**What to take along.** Two experienced Rust programmers had reviewed the code. The second lock was hidden in a function further down and didn't appear in the change that they read [[19]](#r19). At the craft table: Yusra has the scissors in her left hand, and asks politely whether the scissors are free.

Sources: [[19]](#r19)[[20]](#r20)[[22]](#r22)

<a id="rc-26"></a>
## `RC-26` Fly.io, 2025: Everybody Waits, Nobody Holds
<!-- Real Cases |  | A hang that looked like a deadlock, had no circle, and was made by a time limit -->
**What people saw.** A new version of the proxy was rolled out, and proxies locked up again, but no longer all at once. The watchdog restarted them [[20]](#r20). (The report gives no dates. It calls the outage of 2024 "last year", so it tells of 2025.)

**What the team tried.** They took the new version back. They removed a suspicious `if let`, and gave the write locks a time limit, so that nobody would wait for ever. Rolled out again, it hung at once, now only in Europe and above all in Warsaw. They switched on the deadlock detector of the lock library, `parking_lot`: it said that all was well. Then they looked at dumps of the dead programs' memory: many threads waited for the lock, and **no thread had it** [[20]](#r20).

**The cause.** The whole state of such a lock is one word of 64 bits: four flags, and a counter for the readers. When a writer runs out of time, it has to clear its two flags. The library did it by adding a number that makes both vanish, which is right only if both are set. But if the last reader left at the same instant, it had already cleared one of them:

```text
$ python3 lockword.py
both bits set        1010  ->  0x0000000000000000   readers counted: 0
one already cleared  1000  ->  0xfffffffffffffffe   readers counted: 1,152,921,504,606,846,975
```

The library then set the last bit as well, and in the logs stood `0xffffffffffffffff`: a lock with every flag set and about a quintillion readers who don't exist. Nobody can ever give back what nobody has. With the time limit, the team had moved to exactly this path.

**What was changed.** The library now clears the flags separately, and with that version the lockups never came back. Why it hit Warsaw stayed open [[20]](#r20).

**What to take along.** Not every hang is a circle. The detector was right: there was none. "All wait and nobody holds" is a finding of its own, and it points to the lock, or to an owner who died with it ([LS-25 of Mutex](../../synchronization-primitives/mutex/README.md#ls-25)). At the craft table: the scissors lie on the table, with a sign "taken" that nobody put there.

Sources: [[20]](#r20)

<a id="rc-27"></a>
## `RC-27` incident.io: The Same Command Against Itself
<!-- Real Cases |  | How two equal commands deadlock, and the one word that repaired it -->
**What people saw.** Now and then a job that copies data into a catalog failed with `40P01`. It was repeated and then went through, so customers noticed little. The engineers got tired of the alarms [[21]](#r21).

**What happened inside.** The log named both processes, and both had run *the same* command, from the same line of code: one `INSERT` with many rows that changes a row if it exists already. How can a command deadlock with itself? It isn't one step. PostgreSQL locks the rows one after the other, in the order in which they're delivered. And that order was random: the program had put the rows into a map, and a map in Go gives them out in no fixed order [[21]](#r21).

![Two sessions write the same four rows. Session A writes 17, 58, 42, 99 and session B 42, 99, 17, 58. When A has 17 and 58 and B has 42 and 99, each waits for a row of the other](./figures/bulk.svg)

*Figure 18: Each has written its first two rows. A wants 42, which B has, and B wants 17, which A has. Example values.*

**What was changed.** The rows are sorted before they're written [[21]](#r21). Played with two sessions that write the same 200 rows, in 200 rounds:

```text
$ python3 pg.py bulk
random order: some of 200 rounds ended with 40P01 (167)
sorted by id: none of 200 rounds ended with 40P01 (0)
```

The time limit was set to 10 ms for this test. The number of errors changes from run to run, and with a sorted list it's always none.

**What to take along.** Any command that touches several rows is a transfer with many accounts. For an `UPDATE` with a condition, *the database* chooses the order: take the locks first, with `SELECT ... ORDER BY id FOR UPDATE`, and change the rows then. At the craft table: two children empty the same box of tools, each beginning with whatever is on top.

Sources: [[21]](#r21)

# Build your own
You write a bank that hangs, a program that finds every way into the circle, two cures, and a detector. Python 3.9 or newer is enough, and all files go into one folder. The lines that begin with `$` are typed into a terminal in that folder, without the `$`. A thread that hangs here is left behind when the program ends, so nothing stays running.

<a id="by-28"></a>
## `BY-28` Hang It, and Search Every State
<!-- Build Your Own | About 200 lines | A deadlock on demand, and a proof for the order -->
**Step 1: a deadlock that comes every time.** Save this as `step1.py`. Each thread writes down what it waits for, and each lock who has it:

```python
# Two transfers in opposite directions. Run: python3 step1.py        and then: python3 step1.py one
import sys, threading, time

class Account:
    def __init__(self, number, balance):
        self.number, self.balance = number, balance
        self.lock, self.owner = threading.Lock(), None

waits = {}                                   # name of a thread: the account that it waits for

def take(me, account):
    waits[me] = account
    account.lock.acquire()                   # sleeps here until the lock is free
    del waits[me]
    account.owner = me

def give(account):
    account.owner = None
    account.lock.release()

def move(me, source, target, amount, pause=lambda: None):
    take(me, source)
    pause()                                  # one lock in the hand, one still to come
    take(me, target)
    source.balance -= amount
    target.balance += amount
    give(target)
    give(source)

def run(jobs, limit=2):
    """Starts a thread for each job. Returns the names of those that aren't done after the limit."""
    crew = [threading.Thread(target=job, args=(name,), name=name, daemon=True) for name, job in jobs.items()]
    for thread in crew: thread.start()
    end = time.monotonic() + limit
    for thread in crew: thread.join(max(0, end - time.monotonic()))
    return [thread.name for thread in crew if thread.is_alive()]

if __name__ == "__main__":
    a17, a42 = Account(17, 100), Account(42, 100)
    met = threading.Barrier(2)               # lets nobody through until two are there
    if sys.argv[1:] == ["one"]:              # one after the other: the same code, no overlap
        for name, job in {"Yusra": lambda me: move(me, a17, a42, 30), "Stellan": lambda me: move(me, a42, a17, 50)}.items():
            assert run({name: job}) == []
        print("both done, balances", a17.balance, "and", a42.balance)
    else:
        stuck = run({"Yusra": lambda me: move(me, a17, a42, 30, met.wait),
                     "Stellan": lambda me: move(me, a42, a17, 50, met.wait)})
        print("after 2 s:", len(stuck), "threads aren't done, balances", a17.balance, "and", a42.balance)
        for me in stuck:
            print(f"  {me} waits for account {waits[me].number}, and that's held by {waits[me].owner}")
```

```text
$ python3 step1.py one
both done, balances 120 and 80
```

```text
$ python3 step1.py
after 2 s: 2 threads aren't done, balances 100 and 100
  Yusra waits for account 42, and that's held by Stellan
  Stellan waits for account 17, and that's held by Yusra
```

The same code twice. One after the other, all is well. The `Barrier` is a gate: whoever calls `wait` stands still until the second one has come, and then both go on. They meet there with one lock each in hand, so the circle is certain. No money is lost: both balances are untouched, and will be for ever.

**Step 2: every state.** Real threads can't be steered, so this program only thinks about them. A **state** is how many steps each thread has done. From each state it tries every thread that can take a step, and goes on in rings, so the first way that it finds is the shortest ([Breadth-First Search](../../../data-structures-algorithms/graph-algorithms/breadth-first-search/README.md)). A state in which nobody can go on is a deadlock.

```python
# Walks through every state that some transfers can reach. Run: python3 step2.py
from collections import deque
from itertools import permutations, product

NAMES = ["Yusra", "Stellan", "Wren"]

def as_written(source, target):
    return [("takes", source), ("takes", target), ("gives back", target), ("gives back", source)]

def by_number(source, target):
    return as_written(*sorted([source, target]))

def held(plan, done):                        # the locks in one hand after its first steps
    hand = set()
    for verb, lock in plan[:done]:
        hand.add(lock) if verb == "takes" else hand.remove(lock)
    return hand

def explore(plans):
    """Returns the shortest way into a state in which nobody can go on (or None), and the number of states."""
    start = (0,) * len(plans)                # a state: how many steps each thread has done
    came, line = {start: None}, deque([start])
    while line:
        state = line.popleft()
        taken = set().union(*(held(plan, done) for plan, done in zip(plans, state)))
        left = [who for who, plan in enumerate(plans) if state[who] < len(plan)]
        free = [who for who in left if plans[who][state[who]][0] != "takes" or plans[who][state[who]][1] not in taken]
        if left and not free:                # somebody isn't done, and nobody can take a step
            way = []
            while came[state]:
                state, who = came[state]
                way.append(f"{NAMES[who]} {' '.join(map(str, plans[who][state[who]]))}")
            return way[::-1], len(came)
        for who in free:
            after = state[:who] + (state[who] + 1,) + state[who + 1:]
            if after not in came:
                came[after] = (state, who)
                line.append(after)
    return None, len(came)

if __name__ == "__main__":
    way, _ = explore([as_written(17, 42), as_written(42, 17)])
    print("as written, the shortest way into the circle:", ", then ".join(way))
    transfers = list(permutations([17, 42, 58, 99], 2))         # all 12 transfers between four accounts
    for threads in (2, 3):
        for plan in (as_written, by_number):
            cases = list(product(transfers, repeat=threads))
            stuck = sum(explore([plan(*t) for t in case])[0] is not None for case in cases)
            print(f"{threads} threads, {plan.__name__:10} {len(cases):5} combinations, {stuck:4} can get stuck")
            assert plan is as_written or stuck == 0
```

```text
$ python3 step2.py
as written, the shortest way into the circle: Yusra takes 17, then Stellan takes 42
2 threads, as_written   144 combinations,   12 can get stuck
2 threads, by_number    144 combinations,    0 can get stuck
3 threads, as_written  1728 combinations,  444 can get stuck
3 threads, by_number   1728 combinations,    0 can get stuck
```

- **12 of 144, by hand**: whatever the first transfer is, only its exact opposite can hang it, and there are 12 transfers.
- **444 of 1,728**: 396 combinations contain an opposite pair, and 48 are rings of three without one, such as 17 to 42, 42 to 58, 58 to 17.
- **By number: none, in any combination.** That's a proof for two and three threads, four accounts and these four steps. For all others the argument of [PR-09](#pr-09) holds.

<a id="by-29"></a>
## `BY-29` Two Cures With Real Threads
<!-- Build Your Own |  | An order, and giving way with a die, on a busy day with five accounts -->
**Step 3.** Eight threads make 150 transfers each between only five accounts, so that they're constantly in each other's way. `move` is the function from step 1:

```python
# Two cures with real threads. Run: python3 step3.py
import random, time
from step1 import Account, give, move, run, take

def by_number(me, source, target, amount, pause):
    first, second = sorted((source, target), key=lambda account: account.number)
    take(me, first)
    pause()
    take(me, second)
    source.balance -= amount
    target.balance += amount
    give(second)
    give(first)

def give_way(me, source, target, amount, pause):
    longest = 0.0001
    while True:
        take(me, source)
        pause()
        if target.lock.acquire(blocking=False): break           # take it if it's free, never wait for it
        give(source)
        time.sleep(random.uniform(0, longest))                  # a pause of random length, and longer each time
        longest = min(2 * longest, 0.01)
    target.owner = me
    source.balance -= amount
    target.balance += amount
    give(target)
    give(source)

def busy_day(cure, threads=8, transfers=150, accounts=5):
    bank = [Account(number, 100) for number in range(accounts)]
    def work(me):
        for _ in range(transfers):
            source, target = random.sample(bank, 2)
            cure(me, source, target, 1, lambda: time.sleep(0.00001))
    stuck = run({f"thread {n}": work for n in range(threads)}, limit=2 if cure is move else 30)
    return len(stuck), sum(account.balance for account in bank)

if __name__ == "__main__":
    for cure in (move, by_number, give_way):
        stuck, total = busy_day(cure)
        print(f"{cure.__name__:10} {stuck} of 8 threads hang, {total} in the bank")
```

```text
$ python3 step3.py
move       8 of 8 threads hang, 500 in the bank
by_number  0 of 8 threads hang, 500 in the bank
give_way   0 of 8 threads hang, 500 in the bank
```

In the first row nothing works any more, and still all 500 are there: a deadlock costs time, and no money. `by_number` differs from `move` in a single line, the one with `sorted`. `give_way` needs a loop, a random pause and a limit for that pause.

<a id="by-30"></a>
## `BY-30` A Detector in Seven Lines
<!-- Build Your Own |  | It finds each circle at once, and shows why a victim has to rest -->
**Step 4: Hanneke's round.** The desk keeps both lists itself. It looks for a circle whenever somebody has to wait. Since every circle is closed by the last one who begins to wait, a search from that thread is enough, and nobody needs an alarm clock:

```python
# A desk that finds circles and sends one thread back. Run: python3 step4.py, then with the word hurry, then with hand
import random, sys, threading, time
from itertools import permutations, product
from step1 import run

def circle(waits, owner, me):
    """waits: thread -> lock, owner: lock -> thread. The threads of the circle through me, or []."""
    seen, who = [], me
    while who is not None and who not in seen:
        seen.append(who)
        who = owner.get(waits.get(who))      # whom does this one wait for?
    return seen if who == me else []

class Deadlock(Exception): pass

class Desk:
    def __init__(self, hand=False):
        self.owner, self.waits, self.found, self.hand = {}, {}, 0, hand
        self.bell = threading.Condition()    # one lock for the two lists, and a bell for "something is free"
    def take(self, me, lock):
        with self.bell:
            while self.owner.get(lock, me) != me:
                self.waits[me] = lock
                if circle(self.waits, self.owner, me):
                    del self.waits[me]
                    self.found += 1
                    raise Deadlock(me)       # whoever closes the circle has to start again
                self.bell.wait()
                self.waits.pop(me, None)
            self.owner[lock] = me
    def give_all(self, me):
        with self.bell:
            for lock in [lock for lock, who in self.owner.items() if who == me]:
                del self.owner[lock]
                heir = next((who for who, want in self.waits.items() if want == lock), None)
                if self.hand and heir:       # straight into the hand of somebody who waits
                    self.owner[lock] = heir
                    del self.waits[heir]
            self.bell.notify_all()

def move(desk, balance, me, source, target, amount, rest):
    while True:
        try:
            desk.take(me, source)
            time.sleep(0.00001)
            desk.take(me, target)
            balance[source] -= amount
            balance[target] += amount
            return
        except Deadlock: pass                # nothing has been changed yet, so nothing has to be undone
        finally: desk.give_all(me)
        if rest: time.sleep(random.uniform(0, rest))           # only after a circle: let the others go first

if __name__ == "__main__":
    graphs = 0
    for n in range(1, 6):                    # each of n threads waits for one of the n locks or for none, thread i holds lock i
        for goal in product([None, *range(n)], repeat=n):
            waits, owner = {i: g for i, g in enumerate(goal) if g is not None}, {i: i for i in range(n)}
            slow = any(all(goal[a] == b for a, b in zip((0, *rest), (*rest, 0)))           # plain search: try every circle through 0
                       for size in range(n) for rest in permutations(range(1, n), size))
            assert bool(circle(waits, owner, 0)) == slow
            graphs += 1
    word = "".join(sys.argv[1:2])            # with hurry or hand, whoever is sent back comes again at once
    if not word: print(f"{graphs} graphs of up to 5 threads: the detector and the plain search agree")
    desk, balance = Desk(word == "hand"), dict.fromkeys(range(5), 100)
    def work(me):
        for _ in range(150): move(desk, balance, me, *random.sample(range(5), 2), 1, 0 if word else 0.001)
    stuck = run({f"thread {n}": work for n in range(8)}, limit=2 if word == "hurry" else 30)
    assert desk.found > 0
    print(f"{len(stuck)} of 8 threads aren't done, {sum(balance.values())} in the bank, circles found and broken: {desk.found}")
```

```text
$ python3 step4.py
8476 graphs of up to 5 threads: the detector and the plain search agree
0 of 8 threads aren't done, 500 in the bank, circles found and broken: 228
```

The first line of the first run is the test: for each way in which up to five threads can wait, the function `circle` agrees with a slow search that tries every possible ring. Then the busy day: a couple of hundred circles, all broken, and the sum is right.

The line `if rest: time.sleep(...)` looks harmless. Without it the victim comes back at once, and the program is stopped after two seconds:

```text
$ python3 step4.py hurry
8 of 8 threads aren't done, 500 in the bank, circles found and broken: 6187
```

Thousands of circles in two seconds, and most of the threads aren't done. The victim gives its lock back, takes it again before the others have woken up, and closes the same circle. **Here a detector without a rest turns a deadlock into a livelock.**

The reason is that a free lock goes to whoever grabs first, and a victim that's awake is quicker than a waiter who has to wake up. If the desk puts the lock straight into the hand of somebody who waits, nobody has to rest:

```text
$ python3 step4.py hand
0 of 8 threads aren't done, 500 in the bank, circles found and broken: 754
```

It has one more limit: `move` tries for ever. A real program counts its tries and gives up with an error.

The page's other programs are `odds.py`, `polite.py`, `slow.py`, `hang.py`, `dump.py`, `hidden.py`, `pipes.py`, `pg.py`, `levels.py`, `lockword.py` and `build/stacks.py`. They print the tables of Levels 2 and 3. `hang.py`, `dump.py` and `hidden.py` need Java 21 or newer (here 26, found by `java.py`), `pg.py` PostgreSQL 17, and `levels.py` the compiler clang.

<a id="by-31"></a>
## `BY-31` Break It: Who Doesn't Keep the Order?
<!-- Build Your Own |  | One report, one transfer to itself, and a bell bring the circle back -->
"Smaller number first" was proved in step 2. Now three visitors come who don't quite keep to it:

```python
# Ways to break the rule "smaller number first". Run: python3 break.py
from step2 import as_written, by_number, explore

def rings(first, second):                    # waits for a bell in the middle: gives the first lock back, and takes it again
    return [("takes", first), ("takes", second), ("gives back", first), ("takes", first), ("gives back", first), ("gives back", second)]

cases = {"two transfers by number": [by_number(17, 42), by_number(42, 17)],
         "a report takes 42 before 17": [by_number(17, 42), as_written(42, 17)],
         "a transfer from 17 to 17": [by_number(17, 17)],
         "gives 17 back and takes it again, with 42 in hand": [by_number(17, 42), rings(17, 42)]}
for name, plans in cases.items():
    way, _ = explore(plans)
    print(f"{name}: {'never stuck' if way is None else ', '.join(way)}")
```

```text
$ python3 break.py
two transfers by number: never stuck
a report takes 42 before 17: Yusra takes 17, Stellan takes 42
a transfer from 17 to 17: Yusra takes 17
gives 17 back and takes it again, with 42 in hand: Stellan takes 17, Stellan takes 42, Stellan gives back 17, Yusra takes 17
```

- **The report** only reads, and nobody thought of the rule. It's enough to bring the whole bank to a stop.
- **17 to 17** needs no second thread. Refuse such a transfer, or let a thread take its own lock twice.
- **The last one took 17 and 42 in the right order.** Then it gave 17 back to wait for a bell, and took it again with 42 in its hand. That's what waiting on a condition variable, a bell for threads, does if you hold a second lock ([HD-21](#hd-21)).

<a id="by-32"></a>
## `BY-32` Exercises
<!-- Build Your Own |  | Four exercises, from a ring of three to a watcher of your own -->
1. **A ring of three.** Transfers 17 to 42, 42 to 99 and 99 to 17 run at once. Can they get stuck? You may turn the order of locks in *one* of them. Which one helps?
2. **The pool.** Eight threads need two connections each. Show with a program that 9 is the smallest safe pool, and that the formula also holds for other numbers.
3. **A watcher.** Write a lock that never waits, and only notes which lock was taken while another one was held. Let it warn when a circle becomes possible, although the transfers run one after the other.
4. **Your bank grows.** It now has 20,000 transfers a second on 40,000 accounts, still 1 ms between the locks. How many circles a day? What if a clever colleague gets the gap down to 0.1 ms?

<details><summary>Answer 1: any of the three</summary>

[ex1.py](build/ex1.py) gives the search from step 2 three transfers, and then turns one after the other:

```text
$ python3 ex1.py
as written: Yusra takes 17, Stellan takes 42, Wren takes 99
transfer 1 takes its locks the other way round: stuck None
transfer 2 takes its locks the other way round: stuck None
transfer 3 takes its locks the other way round: stuck None
```

One transfer that takes its locks the other way round is enough, and it doesn't matter which one. Sorting by number does just that: only the third one, 99 to 17, is turned.

</details>

<details><summary>Answer 2: every way to hand them out</summary>

```python
from itertools import product

def can_stick(threads, need, pool):          # every way to hand out connections: does one leave nobody able to go on?
    for hand in product(range(need), repeat=threads):          # nobody has all they need yet
        if sum(hand) == pool and any(hand): return True        # none left, and everybody still wants one
    return False
```

```text
$ python3 ex2.py
smallest safe pool = threads x (need - 1) + 1, for 1 to 8 threads that need 2 to 4 connections
8 threads that need 2: 9
```

A pool can get stuck if there's a way to hand out *all* connections so that nobody has enough yet. `product` tries every way. The rest of [ex2.py](build/ex2.py) calls the function with growing pools until one is safe.

</details>

<details><summary>Answer 3: the watcher</summary>

The core of [ex3.py](build/ex3.py). `after` holds the arrows, and `reaches` asks whether one leads back:

```python
class Watched:
    after = {}                               # lock: the locks that somebody took while holding it
    hand = {}                                # thread: the locks in its hand
    def __init__(self, number, me): self.number, self.me = number, me
    @classmethod
    def reaches(cls, start, goal, seen=()):
        return start == goal or any(cls.reaches(n, goal, (*seen, start)) for n in cls.after.get(start, ()) if n not in seen)
    def acquire(self):
        for before in self.hand.setdefault(self.me, []):
            if self.reaches(self.number, before):
                print(f"{self.me} holds {before} and wants {self.number}, but {self.number} before {before} has been seen: a circle is possible")
            self.after.setdefault(before, set()).add(self.number)
        self.hand[self.me].append(self.number)
    def release(self): self.hand[self.me].remove(self.number)

```

```text
$ python3 ex3.py
Stellan holds 99 and wants 17, but 17 before 99 has been seen: a circle is possible
nobody has waited, all three are done
```

Yusra took 17 and then 42, Wren 42 and then 99. When Stellan wants 17 with 99 in his hand, there's a way from 17 to 99 already. All three ran alone, and nobody ever waited. That's the idea of lockdep, the watcher in Linux from [LH-23](#lh-23), without its classes.

</details>

<details><summary>Answer 4: as many as before</summary>

Four times the transfers count 4 × 4 = 16 times, four times the accounts divide by 4 × 4 = 16. So it stays at 21.6 a day. In numbers: 20,000 × 20,000 × 0.001 / 40,000² = 0.00025 a second. With a tenth of the gap it's 2.16 a day. The clever colleague has made the problem rarer and harder to find. "Smaller number first" makes it zero.

</details>

# Reference
What people get wrong, the sums of the page, its words and its sources.

<a id="rf-33"></a>
## `RF-33` Common Mistakes & Formulas
<!-- Reference | To look things up | Twelve sentences that sound right, and six sums -->
| What people say | What's true |
|---|---|
| "It has run for months, so there's no deadlock in it." | In memory our bank waits 46 days for its first one. The chance grows with the square of the traffic |
| "The health check is green." | It has a thread of its own. Ask whether work gets finished |
| "A deadlock takes a lot of processor time." | It takes none. A livelock does |
| "Both functions lock correctly." | Each one alone does. The circle lies between them |
| "A time limit prevents deadlocks." | It ends them, later, together with some honest waits, and it's code that can be wrong too |
| "The detector found nothing, so it isn't one." | It only knows locks with an owner: no pools, no read locks, no virtual threads in Java |
| "Everybody in the report is part of the circle." | Java also lists those who only wait behind it |
| "The database handles that for me." | It ends one transaction with an error. Repeating it is your work |
| "The transaction that came last is sent back." | In PostgreSQL usually the one whose look finds the circle. That can be either |
| "With an order for all locks nothing can happen." | Two who read the same row and both want to change it make a circle with a single lock |
| "One single command can't deadlock." | It locks its rows one after the other |
| "Everybody waits for the lock, so somebody has it." | Not in Warsaw |

| Question | Formula | Reference bank |
|---|---|---|
| Circles per second, two locks, all accounts equally popular | transfers² × gap / accounts² | 5,000² × 0.001 / 10,000² = 0.00025 |
| The same, in transfers until the first circle, with *T* threads at full speed | accounts² / (share of time with one lock × (T − 1)) | about 43 million for 8 threads |
| Factor for popular accounts | (accounts × sum of the squared shares of all accounts)² | 638, if 1 % get half |
| Gray, for longer transactions | transfers² × time per step × locks⁵ / (4 × accounts²) [[2]](#r2) | 173 a day, too high for two locks |
| Smallest pool that can't wait for itself | T × (C − 1) + 1 [[13]](#r13) | 8 × 1 + 1 = 9 |
| Tries until one gets through, rests from 1 to *m* steps | 1 + m / (m − 1) | 2.2 with a die |

<a id="rf-34"></a>
## `RF-34` Glossary
<!-- Reference |  | The words that came after Level 1, in one line each -->
Thread, lock, deadlock, wait-for graph, livelock, all at once, detector, victim and lock order stand in the table of [ID-04](#id-04). These came later:

| Term | Meaning | At the craft table |
|---|---|---|
| Hold and wait | keeping one lock while waiting for another | scissors in the hand, eyes on the glue |
| No preemption | a lock comes back only when its owner gives it back | nobody grabs |
| Reentrant | the owner may take the same lock again | asking for what's in your own hand is allowed |
| Try-lock | a call that takes a lock or says no at once | reaching only if it lies there |
| Read-write lock | many readers at once, or one writer | many may look at the pattern, one may draw on it |
| `deadlock_timeout` | how long a process of PostgreSQL waits before it looks for a circle | how often Hanneke looks up |
| Lock class | all locks of the same kind, taken as one | "scissors", not this pair |
| Lock level | a rank for a kind of lock, you may only go down | tools before paper, paper before glitter |
| Thread dump | a list of where each thread stands at this moment | a photo of the table |
| Watchdog | a program that restarts another one when it no longer answers | somebody who rings a bell every minute and looks who turns round |

<a id="rf-35"></a>
## `RF-35` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Coffman, Elphick, Shoshani, "System Deadlocks", *ACM Computing Surveys* 3(2), June 1971 [link](https://doi.org/10.1145/356586.356588) | `lit` |
| <a id="r2"></a>2 | Gray, Helland, O'Neil, Shasha, "The Dangers of Replication and a Solution", SIGMOD 1996, equations (2) to (5) [link](https://dsf.berkeley.edu/cs286/papers/dangers-sigmod1996.pdf) | `read` |
| <a id="r3"></a>3 | Lu, Park, Seo, Zhou, "Learning from Mistakes: A Comprehensive Study on Real World Concurrency Bug Characteristics", ASPLOS 2008, findings 4 and 7 [link](https://people.cs.uchicago.edu/~shanlu/paper/asplos122-lu.pdf) | `read` |
| <a id="r4"></a>4 | PostgreSQL 17 documentation, section 13.3.4 "Deadlocks" [link](https://www.postgresql.org/docs/17/explicit-locking.html) | `read` |
| <a id="r5"></a>5 | PostgreSQL 17 documentation, section 19.12 "Lock Management" [link](https://www.postgresql.org/docs/17/runtime-config-locks.html) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17.5, src/backend/storage/lmgr/README, "The Deadlock Detection Algorithm" [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_5/src/backend/storage/lmgr/README) | `read` |
| <a id="r7"></a>7 | MySQL 8.4 Reference Manual, section 17.7.5.2 "Deadlock Detection" [link](https://dev.mysql.com/doc/refman/8.4/en/innodb-deadlock-detection.html) | `read` |
| <a id="r8"></a>8 | C++ working draft, [thread.lock.algorithm], opened 2026-12-31 [link](https://eel.is/c++draft/thread.lock.algorithm) | `read` |
| <a id="r9"></a>9 | LLVM 21.1.0, libcxx/include/mutex, `lock(_L0&, _L1&)` [link](https://raw.githubusercontent.com/llvm/llvm-project/llvmorg-21.1.0/libcxx/include/mutex) | `read` |
| <a id="r10"></a>10 | OpenJDK 26, threadService.cpp, `find_deadlocks_at_safepoint` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/hotspot/share/services/threadService.cpp) | `read` |
| <a id="r11"></a>11 | Java SE 26 API, interface ThreadMXBean [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.management/java/lang/management/ThreadMXBean.html) | `read` |
| <a id="r12"></a>12 | Java Language Specification, SE 26, section 12.4.2 "Detailed Initialization Procedure" [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-12.html) | `read` |
| <a id="r13"></a>13 | HikariCP wiki, "About Pool Sizing", opened 2026-12-31 [link](https://github.com/brettwooldridge/HikariCP/wiki/About-Pool-Sizing) | `read` |
| <a id="r14"></a>14 | Linux manual pages, pipe(7), "Pipe capacity" [link](https://man7.org/linux/man-pages/man7/pipe.7.html) | `read` |
| <a id="r15"></a>15 | Linux 6.18, Documentation/locking/lockdep-design.rst [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/Documentation/locking/lockdep-design.rst) | `read` |
| <a id="r16"></a>16 | Linux 6.18, kernel/locking/lockdep.c, `print_circular_bug_header` and `print_circular_lock_scenario` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/kernel/locking/lockdep.c) | `read` |
| <a id="r17"></a>17 | Linux 6.18, Documentation/filesystems/directory-locking.rst [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/Documentation/filesystems/directory-locking.rst) | `read` |
| <a id="r18"></a>18 | Clang documentation, "Thread Safety Analysis", opened 2026-12-31 [link](https://clang.llvm.org/docs/ThreadSafetyAnalysis.html) | `read` |
| <a id="r19"></a>19 | Fly.io, "Infra Log 2024-09-07", with the report on September 1 [link](https://fly.io/infra-log/2024-09-07/) | `read` |
| <a id="r20"></a>20 | Fly.io, "parking_lot: ffffffffffffffff...", 2025 [link](https://fly.io/blog/parking-lot-ffffffffffffffff/) | `read` |
| <a id="r21"></a>21 | Heath, "Debugging deadlocks in Postgres", incident.io, February 4, 2025 [link](https://incident.io/blog/debugging-deadlocks-in-postgres) | `read` |
| <a id="r22"></a>22 | The Rust Edition Guide, "if let temporary scope" [link](https://doc.rust-lang.org/edition-guide/rust-2024/temporary-if-let-scope.html) | `read` |
| <a id="r23"></a>23 | Go 1.25.0, src/runtime/proc.go, `checkdead` [link](https://raw.githubusercontent.com/golang/go/go1.25.0/src/runtime/proc.go) | `read` |
| <a id="r24"></a>24 | Python 3.14 documentation, faulthandler [link](https://docs.python.org/3.14/library/faulthandler.html) | `read` |
| <a id="r25"></a>25 | Dijkstra, "Cooperating sequential processes" (EWD 123), 1965, section 6.1 "The Banker's Algorithm" [link](https://www.cs.utexas.edu/~EWD/transcriptions/EWD01xx/EWD123.html) | `seen` |
| <a id="r26"></a>26 | Python 3.14 documentation, subprocess, `Popen.wait` and `Popen.communicate` [link](https://docs.python.org/3.14/library/subprocess.html) | `read` |
| <a id="r27"></a>27 | Wikipedia, "Banker's algorithm", opened 2026-12-31 [link](https://en.wikipedia.org/wiki/Banker%27s_algorithm) | `read` |
| <a id="r28"></a>28 | Wikipedia, "Token (railway signalling)", opened 2026-12-31 [link](https://en.wikipedia.org/wiki/Token_%28railway_signalling%29) | `read` |
| <a id="r29"></a>29 | Debugging with GDB, sections 2.1.2 "Choosing Modes" (`-batch`) and "Threads" (`thread apply all`) [link](https://sourceware.org/gdb/current/onlinedocs/gdb.html/Threads.html) | `read` |
| <a id="r30"></a>30 | Linux manual pages, ptrace(2), error EPERM [link](https://man7.org/linux/man-pages/man2/ptrace.2.html) | `read` |
