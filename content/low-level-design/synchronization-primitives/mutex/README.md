<!-- HP-05.83 | deep | L -->
# Mutex (Mutual Exclusion)
`HP-05.83` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Synchronization Primitives · about 80 minutes

A mutex is a key that exists once: whoever has it may touch the shared thing, and everybody else waits. Nearly every program that does several things at a time has some, from the phone in your pocket to a database. After this page you can explain at dinner why a sign on the door isn't enough, choose and use a lock without the usual accidents, read its four bytes at every moment, and build one that you have proved for every order of steps.

**Needs**: [Race Conditions & Critical Sections](../../concurrency-basics/race-conditions-critical-sections/README.md), [Compare-and-Swap (CAS)](../compare-and-swap/README.md). **Leads to**: [Condition Variables](../condition-variables/README.md), [Deadlock](../../concurrency-challenges/deadlock/README.md), [Lock Contention](../../concurrency-challenges/lock-contention/README.md), [Distributed Locks](../../../distributed-systems/coordination-services/distributed-locks-fencing-tokens/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">One Hot Shower</a></td><td>Why a sign on the door lets two people in, and a key doesn't</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Night Porter</a></td><td>What you do when the hook is empty: stare at it, or sleep and be woken</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Two Accidents</a></td><td>How a guest sleeps for ever, and how one who was woken still comes too late</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Hook to a Number</a></td><td>The same hostel inside a computer, its nine words, and where you met it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Using a Mutex -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Using a Mutex</h3>
    <h8>Behind the door</h8></td>
    <td nowrap><code>US-05</code></td><td><a href="#us-05">lock & unlock</a></td><td>What a mutex promises, and what it doesn't</td></tr>
    <tr><td nowrap><code>US-06</code></td><td><a href="#us-06">What a Mutex Guards</a></td><td>Which data belongs to which key, and three ways in which it leaks</td></tr>
    <tr><td nowrap><code>US-07</code></td><td><a href="#us-07">Scoped Locks (with, RAII, finally)</a></td><td>How the key comes back when something goes wrong in the middle</td></tr>
    <tr><td nowrap><code>US-08</code></td><td><a href="#us-08">Fast Path & Slow Path</a></td><td>Why a free lock costs nanoseconds and a taken one microseconds</td></tr>
    <tr><td nowrap><code>US-09</code></td><td><a href="#us-09">Spin or Sleep</a></td><td>How long to stare at the hook before going down the stairs</td></tr>
    <tr><td nowrap><code>US-10</code></td><td><a href="#us-10">Slow Work Under a Lock</a></td><td>A fault that hides until another service has a bad day</td></tr>
    <tr><td nowrap><code>US-11</code></td><td><a href="#us-11">Which Lock, or None</a></td><td>When something else is better than a mutex, and where a mutex ends</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 39 minutes</td></tr>
    <!-- Lock Word -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lock Word</h3>
    <h8>Four bytes in slow motion</h8></td>
    <td nowrap><code>LW-12</code></td><td><a href="#lw-12">Atomic Exchange (swpa, xchg)</a></td><td>The one instruction in which looking and taking are the same</td></tr>
    <tr><td nowrap><code>LW-13</code></td><td><a href="#lw-13">Three-State Mutex</a></td><td>The four bytes at every moment, with all exchanges and one call for nothing</td></tr>
    <tr><td nowrap><code>LW-14</code></td><td><a href="#lw-14">Every Order of Steps</a></td><td>A proof by trying all of them, and three small changes that break the lock</td></tr>
    <!-- The Kernel's Part -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Kernel's Part</h3>
    <h8>Florentin's rules</h8></td>
    <td nowrap><code>KW-15</code></td><td><a href="#kw-15">Atomic Wait (futex, os_sync_wait_on_address)</a></td><td>How "look once more" and "fall asleep" become one step</td></tr>
    <tr><td nowrap><code>MO-16</code></td><td><a href="#mo-16">Acquire & Release</a></td><td>A correct exchange that still loses bookings, because memory has its own order</td></tr>
    <tr><td nowrap><code>KW-17</code></td><td><a href="#kw-17">The Last Touch</a></td><td>Why unlock may not look at the mutex again after it has written the 0</td></tr>
    <!-- Who Goes Next -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Who Goes Next</h3>
    <h8>Cosmin and the slippers</h8></td>
    <td nowrap><code>WG-18</code></td><td><a href="#wg-18">Barging vs Hand-Off</a></td><td>What fairness costs, with a control run for the reason</td></tr>
    <!-- Lock Cost -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lock Cost</h3>
    <h8>Alone and in a crowd</h8></td>
    <td nowrap><code>LC-19</code></td><td><a href="#lc-19">The Cost of a Free Lock</a></td><td>What lock and unlock take when nobody else is there, in cycles</td></tr>
    <tr><td nowrap><code>LC-20</code></td><td><a href="#lc-20">Ten Threads, One Lock</a></td><td>Why more threads can get less done</td></tr>
    <tr><td nowrap><code>LC-21</code></td><td><a href="#lc-21">Length of the Critical Section</a></td><td>A formula for the most that a lock lets through, and how to use it</td></tr>
    <!-- Mutex Bytes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Mutex Bytes</h3>
    <h8>What a lock looks like in memory</h8></td>
    <td nowrap><code>MB-22</code></td><td><a href="#mb-22">pthread_mutex_t in Bytes</a></td><td>64 bytes before, during and after a lock, and why others need only one</td></tr>
    <tr><td nowrap><code>MB-23</code></td><td><a href="#mb-23">Java Monitors</a></td><td>How every Java object can be a lock although none has room for one</td></tr>
    <!-- Large Codebases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Large Codebases</h3>
    <h8>A thousand engineers</h8></td>
    <td nowrap><code>LS-24</code></td><td><a href="#ls-24">GUARDED_BY Annotations</a></td><td>How a compiler checks who holds which key</td></tr>
    <tr><td nowrap><code>LS-25</code></td><td><a href="#ls-25">Dead Owners (Poisoned & Robust Locks)</a></td><td>What happens when a thread or a process ends with the key in its hand</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Four locks that made news</h8></td>
    <td nowrap><code>RC-26</code></td><td><a href="#rc-26">Linux futex Bug, 2014</a></td><td>How programs slept for ever because a comment was wrong</td></tr>
    <tr><td nowrap><code>RC-27</code></td><td><a href="#rc-27">Go Issue 13086, 2015</a></td><td>A thread that waited ten minutes for a lock that was free 10,000 times a second</td></tr>
    <tr><td nowrap><code>RC-28</code></td><td><a href="#rc-28">WebKit's One-Byte Lock, 2015</a></td><td>Why a browser engine built its own mutex, with two bits per lock</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">ClickHouse's Global Mutex, 2023</a></td><td>A database that got slow with 80 percent of its processor idle</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From the sign to the red tag</h8></td>
    <td nowrap><code>BY-30</code></td><td><a href="#by-30">A Mutex in Three Steps</a></td><td>A flag, an exchange, and a dozen lines with a porter</td></tr>
    <tr><td nowrap><code>BY-31</code></td><td><a href="#by-31">Break It: the Forgotten Sleeper</a></td><td>Take the second look away, and catch the thread that sleeps for ever</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Exercises</a></td><td>Four tasks, from a sum to a proof, with complete answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-33</code></td><td><a href="#rf-33">Common Mistakes & Formulas</a></td><td>What people believe about locks, what's true, and the four sums</td></tr>
    <tr><td nowrap><code>RF-34</code></td><td><a href="#rf-34">Glossary</a></td><td>Every term with its picture from the hostel</td></tr>
    <tr><td nowrap><code>RF-35</code></td><td><a href="#rf-35">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A youth hostel in winter, with forty beds and one hot shower. No computer needed.

<a id="id-01"></a>
## `ID-01` One Hot Shower
<!-- The Idea | A scene | Why a sign on the door lets two people in, and a key doesn't -->
Forty guests, one shower with hot water, and no lock on the door. How do you make sure that nobody ever walks in on somebody else?

![An old photo of a long white house with a slate roof. A small car stands in front, next to a wooden sign that says SYHA Ratagan](./figures/hostel.jpg)

*Figure 1: Ratagan Youth Hostel. Many guests under one roof share the few things that exist only once. Photo: Richard Sutcliffe, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Ratagan_Youth_Hostel_-_geograph.org.uk_-_5707217.jpg). Scaled down.*

**In the first week there's a sign** on the shower door. One side says FREE, the other OCCUPIED. The rule is simple: read it, and if it says FREE, turn it to OCCUPIED and go in. When you leave, turn it back to FREE.

![Three pictures. Timur reads FREE on the sign. Cosmin comes from the other side and reads FREE too. Then Cosmin whistles under the water, and Timur stands in the same room with one slipper](./figures/sign.svg)

*Figure 2: Nobody broke the rule. Between Timur's reading and his turning of the sign lay one second, and in that second Cosmin read the same word.*

When Timur's hand reaches the sign, it already says OCCUPIED. He doesn't read it again: that's the word he wants to see there, and in he goes. Both guests did exactly what the rule says. The rule itself is the problem, because it has two steps, **look** and **then act**, and somebody else fits in between. What Timur had read was true when he read it, and no longer true when he acted on it.

**In the second week there's a key.** The shower door is always locked, and its only key hangs on a hook in the corridor. Whoever wants to shower takes the key. Now looking and taking are **one movement**: two hands can reach for the hook at the same moment, but only one comes back with the key.

![Two pictures. Cosmin takes the key from the hook. Timur's hand arrives a moment later and finds the hook empty, so he stays outside](./figures/key.svg)

*Figure 3: Timur is just as close as before, but this time he learns the truth in the same movement in which he acts. The hook is empty, so he isn't in.*

Look at what the key costs when nobody else is there: two seconds, no form, no question. That's how it is most of the day, and a good key system keeps it that way. All the trouble is in the rare case. What do you do when the hook is empty?

<a id="id-02"></a>
## `ID-02` The Night Porter
<!-- The Idea |  | What you do when the hook is empty: stare at it, or sleep and be woken -->
You can stand in front of the empty hook and **stare** at it. If somebody only washes their hands, that's the best you can do: it takes 20 seconds. But a shower takes ten minutes, and it's cold in the corridor.

Or you go down to Florentin, the night porter. He sits two flights of stairs below, next to a stove with a warm bench. "Wake me when the key is back," you say, and lie down. **Sleeping** costs you a minute on the stairs, and another one when you're woken. In return you don't stand around, and nobody has to look after you.

There's one difficulty. Florentin orders bread, answers the telephone and does the books. He doesn't watch the hook. So whoever brings the key back would have to go down and tell him, after each of forty showers a day, and nearly always for nothing. The hostel solves this with a small tag at the hook. It's white on one side and red on the other. **Red means: somebody may be asleep because of this key.** So there are three rules:

1. The key hangs there: take it and go.
2. The hook is empty: turn the tag to red, go down, and let Florentin wake you. Then try again, and leave the tag red when you take the key.
3. You bring the key back: hang it up and turn the tag to white in the same movement. If the tag was red, go down and say "wake one". If it was white, go to bed.

![Four pictures of one evening. At 21:00 Rahel takes the key, the tag is white. At 21:02 Timur finds the hook empty and turns the tag to red. At 21:10 Rahel hangs the key back and sees the red tag. At 21:13 Timur has the key, and the tag is red again](./figures/evening.svg)

*Figure 4: The tag carries one message from Timur to Rahel, although the two never meet: this time the walk down is worth it.*

| Time | Who | What | Key | Tag |
|---:|---|---|---|---|
| 21:00 | Rahel | takes the key, no word with anybody | gone | white |
| 21:02 | Timur | finds the hook empty, turns the tag, goes down | gone | red |
| 21:03 | Timur | falls asleep on the bench | gone | red |
| 21:10 | Rahel | hangs the key back, sees red, goes down to Florentin | there | white |
| 21:11 | Florentin | wakes Timur, who looks for his slippers | there | white |
| 21:13 | Timur | takes the key and leaves the tag red | gone | red |
| 21:23 | Timur | hangs the key back, sees red, goes down | there | white |
| 21:24 | Florentin | "Nobody sleeps here." | there | white |

Why did Timur leave the tag red at 21:13? Because he can't know whether somebody else lies on the bench as well. If he's wrong, he walks down once for nothing, as he did at 21:24. If he took the key with a white tag and somebody else was asleep, that person would never be woken. **A trip for nothing is cheap. A guest who's forgotten is not.**

<a id="id-03"></a>
## `ID-03` Two Accidents
<!-- The Idea |  | How a guest sleeps for ever, and how one who was woken still comes too late -->
The three rules look complete. On the next evening Timur turns the tag to red as he should, at 21:09. On his way down he stops in the kitchen and makes himself a tea.

![Three pictures. At 21:09 Timur turns the tag to red and goes for a tea. At 21:11 Rahel tells Florentin that the key is back, but nobody lies on the bench. At 21:13 Timur lies down with his tea, and the key has been hanging there for three minutes](./figures/lost.svg)

*Figure 5: Everybody kept to the rules. The message came two minutes before the sleeper, and a message to nobody is gone.*

At 21:10 Rahel hangs the key back, sees red, and goes down by the back stairs. "Wake one," she says. Florentin looks at the bench. It's empty, so there's nobody to wake, and she goes to bed. At 21:13 Timur arrives with his tea and lies down. The shower is free, the key hangs there, and he sleeps until somebody closes the hostel.

The cure is one look. Florentin can see the hook from his chair if he leans over. So before he lets anybody lie down, **he looks at the hook once more himself**. Is the key still gone? Then sleep. Does it hang there? "Up you go, it's back." He looks and writes the sleeper into his book before he listens to anybody else, so no message can slip in between.

![Two pictures. Timur wants to lie down, and Florentin leans over and sees the key on the hook. Then Timur stands at the hook and takes the key](./figures/look.svg)

*Figure 6: The second look closes the gap. Whatever happened on the stairs, the porter sees the hook as it is now.*

The other accident is a matter of taste. Florentin wakes Timur at 21:11, and Timur looks for his slippers. At 21:12 Cosmin steps out of his room, sees the key and takes it. Rule 1 allows it. When Timur arrives, the hook is empty again, and he goes back down.

That's not fair. But think of the shower: with Cosmin it's in use at 21:12. If the key were kept for whoever was woken, the shower would stand empty after every change, for as long as somebody needs to wake up, find his slippers and climb the stairs. So most systems allow it, and the careful ones add a limit: **whoever has lost too often gets the key into his hand.**

<a id="id-04"></a>
## `ID-04` From the Hook to a Number
<!-- The Idea |  | The same hostel inside a computer, its nine words, and where you met it today -->
The hostel also has a website where people book beds. The computer behind it serves many visitors at a time, and each of them gets a worker inside the program who follows its instructions step by step. Such a worker is called a **thread**. All of them write into the same two numbers: 40 beds free, 0 booked. Together they must always make 40.

If two workers change the numbers at the same moment, one of the changes can get lost, and then a bed is sold twice. So the program has a hook too. It's one more number in memory, and it's **0** when the key hangs there, **1** when it's gone, and **2** when it's gone and the tag is red.

![On the left are the threads of Rahel, who has the key, and of Cosmin, who just comes by. In the middle is the number 2 as the hook, and next to it the two numbers 40 free and 0 booked. On the right Timur's thread sleeps in the kernel, our porter](./figures/computer.svg)

*Figure 7: The same evening inside a computer. Rahel has the key, so only she touches the two numbers. The hook says 2, because Timur sleeps at the porter's.*

| In the hostel | In the computer | In one sentence |
|---|---|---|
| A guest | **Thread** | A worker inside a program. Several of them run at the same time. |
| The shower | **Critical section** | The few steps in which only one thread may be. |
| The key and its rules | **Mutex**, or **lock** | It lets one in and makes the others wait. The name is short for *mutual exclusion*. |
| Hook and tag | **Lock word** | A small number in memory: 0, 1 or 2. |
| Looking and taking in one movement | **Atomic** | A step that nobody can get in between. |
| Florentin | **Kernel** | The innermost part of the operating system. It puts threads to sleep and wakes them. |
| The stairs | **System call** | A question to the kernel. It takes much longer than a look at the word. |
| Staring at the hook | **Spinning** | Looking again and again without going to sleep. |
| Cosmin takes the key first | **Barging** | A thread that just came by overtakes one that was woken. |

- **Where the picture stops being true.** The shower has a door, the two numbers have none: a thread that forgets the key can simply write into them, and nothing stops it. A mutex is an agreement that everybody has to keep. The proportions are turned around as well: in the hostel a shower takes ten times as long as the way down, and in a computer the way down and back often takes longer than the whole stay. And a guest who faints in the shower is found by somebody. A thread that ends with the key in its hand leaves the hook empty, with most locks for ever.
- **Where you've met it.** When two people buy the last seat of a train at the same second and only one gets it, something like this key decided. When an app freezes and never comes back, one common reason is that a worker waits for a key that nobody will return.

**In one breath**: A mutex is a key that exists once, and taking it is a single movement, so two can never both have it. If it's there, you take it and lose no time, and if it isn't, you sleep and somebody wakes you. The art lies in the rare case: whoever brings the key back must know that somebody sleeps, and nobody may fall asleep after the message has gone out.

How does a program ask for the key, what belongs behind the door, and what does it all cost?

# Level 2: How it works
The hostel's website gets popular. Soon other hostels sell their beds there too. A computer answers the visitors with 200 threads, and all of them want to change the same lists.

**Words of this level.** **Shared**: something that several threads can read and write. **Core**: the part of a processor that runs one thread at a time. This page's computer has ten. **To lock** and **to unlock**: to take the key and to hang it back. **Owner**: the thread that has the key. **Blocked**: asleep in the kernel until somebody wakes it. **Request**: one question of a visitor to the server, such as "book a bed". A **byte** is the smallest piece of memory with an address, and our lock word has four, because the kernel wants a number of that size when it lets a thread sleep. A **microsecond** (µs) is a millionth of a second, a **nanosecond** (ns) a thousandth of that. In one nanosecond light travels 30 cm.

```mermaid
flowchart LR
  R["Rahel's thread<br/>(owner)"] -->|"1 for 0"| W["lock word<br/>0, 1 or 2"]
  R -->|"changes"| D["free = 40<br/>booked = 0"]
  T["Timur's thread"] -->|"2 for 1"| W
  T -->|"let me sleep while<br/>the word is 2"| K["kernel:<br/>list of sleepers"]
  K -->|"wakes him"| T
```

*Figure 8: The parts. The lock word and the two numbers lie in the program's own memory, the list of sleepers lies in the kernel. The kernel wakes threads, and it never changes the word.*

One booking goes this way:

1. If the word is 0, the thread writes a 1, in one step. It's the owner now and goes on with 3.
2. If not, it exchanges the word: 2 goes in, and what was there comes out. Was that a 0 after all? Then it's the owner. If not, it asks the kernel to let it sleep as long as the word is 2, and when it's woken, it does this step again.
3. It checks `free > 0`, takes 1 from `free` and adds 1 to `booked`. In between the sum is 39 for a moment, and nobody who has asked for the key can see it.
4. It exchanges the word again: 0 goes in. If a 2 comes out, it asks the kernel to wake one sleeper.

## Reference hostel
| Parameter | Value | Origin |
|---|---|---|
| Shared data | `free` = 40, `booked` = 0. Rule: `free + booked` = 40 | set |
| Lock word | 4 bytes: 0 free, 1 taken, 2 taken and somebody may sleep | set |
| Threads of the story | Rahel, Timur, Cosmin | set |
| A short stay with the key | 100 ns | set |
| Time that a thread works between two stays | 400 ns | set |
| Lock and unlock when nobody else wants it | 10.5 ns | measured here |
| The trip: from the wake-up call until the sleeper runs | 5,000 ns = 5 µs | set. Measured here: fastest 3,416 ns, with a median of 13,500 ns. Both change from run to run |
| Website | 200 threads, 50 bookings a second. It sells many nights of many hostels, and in its first version one mutex guards them all | set |
| Payment service, called over the network | answers after 5 ms, on a bad day after 500 ms | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. "Measured here" means one Apple computer, described at the start of Level 3.

<a id="us-05"></a>
## `US-05` lock & unlock
<!-- Using a Mutex | Behind the door | What a mutex promises, and what it doesn't -->
You put `lock` before the first step that touches shared data and `unlock` behind the last one. What stands between them is the **critical section**, and for all threads that use the same mutex it's one single step.

| Language | One booking |
|---|---|
| Python | `with night.mu:` and below it, indented, `if night.free > 0: night.free -= 1; night.booked += 1` |
| Java | `synchronized (night) { if (night.free > 0) { night.free--; night.booked++; } }` |
| C++ | `{ std::lock_guard key(night.mu); if (night.free > 0) { night.free--; night.booked++; } }` |
| Go | `night.mu.Lock(); if night.free > 0 { night.free--; night.booked++ }; night.mu.Unlock()` |
| Rust | `let mut n = night.lock().unwrap(); if n.free > 0 { n.free -= 1; n.booked += 1; }` |

The Java and C++ lines have run here with four threads each, and the Python form runs in [US-07](#us-07). **The Go and Rust lines haven't run here**: they follow the manuals.

- **It promises** that two threads are never in sections of the same mutex at the same time, and that whoever comes in finds every change that the one before made. That's less natural than it sounds: [MO-16](#mo-16) shows a lock without it.
- **It doesn't promise an order.** If Timur came before Cosmin, Cosmin may still go first. Python's manual says that it isn't defined which of the waiting threads goes on [[1]](#r1).
- **It doesn't protect against yourself.** If the owner locks the same mutex a second time, it waits for its own key, for ever. That's how the kind behaves that POSIX, the common standard of Linux, macOS and other systems, calls *normal* [[2]](#r2). A [reentrant lock](../reentrant-locks/README.md) recognizes its owner and lets it in again.
- **Only the owner may unlock.** For the normal kind POSIX leaves open what happens otherwise [[2]](#r2). Python's `Lock` may be released by any thread [[1]](#r1), and the lock that we build here doesn't check either: an `unlock` too many lets a second guest in.
- **Reading needs the key too.** Whoever reads `free` and `booked` without it can see 39 beds in all.

Sources: [[1]](#r1)[[2]](#r2)

<a id="us-06"></a>
## `US-06` What a Mutex Guards
<!-- Using a Mutex |  | Which data belongs to which key, and three ways in which it leaks -->
The key in the hostel opens one shower, and everybody knows which one. A mutex in a program doesn't know what it guards. So **write it down next to the mutex**: which fields, and which rule is true whenever the key hangs on the hook.

```c
static struct { mutex m; long free, booked; } night;   // m guards free and booked: free + booked == 40
```

- **One rule, one mutex.** `free` and `booked` stand in one rule, so they need the same key. With a mutex for each, somebody could hold neither and see 39. Two nights have nothing to do with each other, so each can have its own.
- **Two keys, always in the same order.** Whoever moves a guest from night 7 to night 8 needs both. If Rahel takes 7 and then 8, and Timur 8 and then 7, each can end up with one key and wait for the other for ever. That's a [deadlock](../../concurrency-challenges/deadlock/README.md). Agree on an order, for example the earlier night first.
- **The key must be the same object for everybody.** A mutex that's made inside the function `book()` is a new hook for each guest: everybody finds a key, and all of them go in.
- **Don't hand the shared thing out.** A method that locks, returns the list of guests itself and unlocks has given away the shower without the key. Return a copy.
- **Rust turns the note into a rule.** In that language the data lies inside the mutex, `Mutex<Night>`. `lock()` returns a small object, the **guard**, and only through it can you reach the data [[3]](#r3). What's a comment in C is there a mistake that stops the translation of the program.

How much one mutex should guard is a question of its own: [Coarse-Grained vs Fine-Grained Locking](../coarse-grained-vs-fine-grained-locking/README.md).

Sources: [[3]](#r3)

<a id="us-07"></a>
## `US-07` Scoped Locks (with, RAII, finally)
<!-- Using a Mutex |  | How the key comes back when something goes wrong in the middle -->
A guest who leaves by the window takes the key along. In a program the window is an error, or a `return` in the middle: the thread is out, and the `unlock` at the end was never reached.

In Python `lock` is called `acquire()` and `unlock` is called `release()`. Here are three ways to book for the first guest of a list, and somebody sends an empty list. `guests[0]` is then an error.

```python
    def by_hand(self, guests):
        self.mu.acquire()                          # Python's word for lock
        self.free -= 1
        first = guests[0]                          # an empty list: error, and release() is never reached
        self.booked += 1
        self.mu.release()                          # Python's word for unlock

    def using_with(self, guests):
        with self.mu:                              # released on every way out: return, break, error
            self.free -= 1
            first = guests[0]                      # the same error, between the two changes
            self.booked += 1

    def check_first(self, guests):
        with self.mu:
            first = guests[0]                      # whatever can fail comes before the first change
            self.free -= 1
            self.booked += 1
```

```text
$ python3 forgot.py
by_hand      next guest: waited 2 seconds, it hangs, free + booked = 39
using_with   next guest: gets the key, free + booked = 39
check_first  next guest: gets the key, free + booked = 40
```

With `by_hand` the next guest would wait for ever, and only the program's limit of 2 seconds ends it. With `using_with` the key is back before the error leaves the method.

| Language | The form that always gives the key back |
|---|---|
| Python | `with mu:` |
| Java | `synchronized (x) { }`, or `lock.lock(); try { ... } finally { lock.unlock(); }` |
| C++ | `std::lock_guard key(mu);`, released at the closing brace. An object that takes something when it's made and gives it back when it ends: this pattern is called RAII |
| Go | `mu.Lock(); defer mu.Unlock()`. `defer` means "do this when the function ends", so not at the end of the block |
| C | nothing. One `unlock` at the end, and every error jumps there |

**A free key isn't a clean shower.** Look at the second line again: 39 instead of 40. The error came after `free` was lowered and before `booked` was raised. `with` has given the key back and left the 39 behind, now visible to everybody. Only `check_first` ends with 40, because it touches the list *before* it changes anything. Do everything that can fail first, and then change the shared data in steps that can't.

<a id="us-08"></a>
## `US-08` Fast Path & Slow Path
<!-- Using a Mutex |  | Why a free lock costs nanoseconds and a taken one microseconds -->
Most of the time the key hangs there. Then a mutex is two atomic steps in the program's own memory, without a [system call](../../../operating-systems-virtualization/processes-scheduling/system-calls/README.md), and the kernel hears nothing of it. That's the **fast path**. The kernel is needed only when somebody has to sleep or to be woken, on the **slow path**.

```mermaid
stateDiagram-v2
  direction LR
  s0: 0  the key hangs there
  s1: 1  gone, tag white
  s2: 2  gone, tag red
  [*] --> s0
  s0 --> s1: lock, 5 ns
  s1 --> s0: unlock, 5 ns
  s1 --> s2: somebody finds it empty
  s2 --> s0: unlock, and call the kernel
  s0 --> s2: a woken thread takes it
```

*Figure 9: The three states of the lock word. The circle between 0 and 1 on the left is the fast path, and everything that touches 2 may include a trip to the kernel.*

| What happens | Time | Against the fast path |
|---|---:|---:|
| Lock and unlock, nobody else there | 10.5 ns | 1 |
| A call to the kernel that finds nobody to wake | 183.5 ns | about 17 times |
| Wake a sleeper, until it runs | 5,000 ns (**set**), and often more | about 500 times |

So the question isn't "are locks slow?" but "**how often does somebody find the hook empty?**" A program that locks a million times a second and never meets anybody spends a hundredth of a second on it: 1,000,000 × 10 ns = 10 ms (**calc**). A lock that's always wanted turns nanoseconds into microseconds.

<a id="us-09"></a>
## `US-09` Spin or Sleep
<!-- Using a Mutex |  | How long to stare at the hook before going down the stairs -->
Staring costs as much as you wait. Sleeping costs a fixed trip, however long the wait is. Here it's **set** to 5,000 ns, and with another value the rule below stays the same. So stare if it's short and sleep if it's long. But the one who waits doesn't know how long it will be.

The answer is a mixture: **stare for as long as the trip would cost, and then go to sleep.**

![A graph with both axes in unequal steps. The cost of only staring rises with the wait, the cost of only sleeping is flat at 5,000 ns. The mixture follows the first line up to 5,000 ns and then lies at 10,000 ns](./figures/spinwait.svg)

*Figure 10: Stare first and sleep then: it's never more than twice as bad as the better choice, although nobody knew the wait in advance. Computed by spinwait.py with a trip set to 5,000 ns, both axes grow by factors of ten.*

By hand, for a lock that's free after 20,000 ns: only staring costs 20,000, only sleeping 5,000. The mixture stares for 5,000 and then pays 5,000 for the trip, so it costs 10,000, twice the better choice. For a wait of 100 ns it costs 100, the best there is (**calc**).

- **What real locks do.** The mutex that comes with the language Rust looks up to 100 times before it sleeps [[4]](#r4). The one in WebKit, the engine of Apple's browser, tries 40 times and gives its core away in between [[5]](#r5). Both are short stares: they bet on sections of nanoseconds.
- **When staring loses.** With one core the owner can't run while you stare. Nothing changes until the system takes the core away from you, and all the staring was for nothing. With more threads than cores it's similar: the owner may be off its core, and the others stare at a hook that nobody can fill right now. Then it costs power and time, and [spinlocks](../spinlocks/README.md) in ordinary programs are nearly always a mistake.

Sources: [[4]](#r4)[[5]](#r5)

<a id="us-10"></a>
## `US-10` Slow Work Under a Lock
<!-- Using a Mutex |  | A fault that hides until another service has a bad day -->
If you make phone calls in the shower, everybody waits for the end of your call. A lock lets through at most one stay after the other, so for a stay of length S the limit is `1 / S` per second, with any number of cores.

The website asks a payment service before it books. The first version has one mutex for all hostels and nights, and it asks while it holds it. On normal days the service answers after 5 ms, so 200 bookings a second fit through (1 / 0.005 s). There are 50. Nobody notices anything. Then the payment service has a bad day and needs 500 ms.

```text
$ python3 slowday.py
threads in use after            1 s   2 s   3 s   4 s   5 s  60 s   refused in 10 minutes
call   5 ms, inside  the lock:      1     1     1     1     1     1        0 of 30,000 = 0%
call   5 ms, outside the lock:      1     1     1     1     1     1        0 of 30,000 = 0%
call 500 ms, inside  the lock:     49    97   145   193   200   200   28,601 of 30,000 = 95%
call 500 ms, outside the lock:     25    25    25    25    25    25        0 of 30,000 = 0%
by hand: 50 - 2 = 48 more every second, 200 / 48 = 4.2 s until no thread is left, then 96% are refused
```

![A graph over 12 seconds. With the call inside the lock the number of threads in use climbs in a straight line to 200 after 4.2 seconds and stays there. With the call outside it stays at 25](./figures/slowday.svg)

*Figure 11: Threads of the server that are in use when the payment service slows down from 5 to 500 ms. Inside the lock they pile up until none is left after 4.2 s. Outside it 25 are enough. Computed by slowday.py.*

By hand: with 500 ms inside the lock, 2 bookings a second get through and 50 arrive. Each second leaves 48 more threads standing at the hook, and 200 / 48 = 4.2 s later the server has none left, not even for a page that needs no lock. From then on it refuses 48 of 50, or 96 %. With the call outside, each booking just needs its own half second: 50 × 0.5 = 25 threads (**calc**). The 95 % in the output are the average with the first four seconds.

- **The cure**: put a bed aside with the lock held, unlock, pay, then lock again and book it or give it back. The rule becomes `free + held + booked = 40`. [Exercise 3](#by-32) is the whole program.
- **What it costs**: if the numbers lie in a database, a program that crashes between the two locks leaves a bed on `held`. So each held bed needs a time at which it's given back, and an answer that comes later than that must check whether its bed is still held. And "no answer from the payment service" isn't "not paid": keep the bed and ask what happened.
- **It's not only the network.** Writing a file, printing a log line, or calling a function that somebody else wrote: whatever has no known length doesn't belong behind the door. A foreign function may even ask for the same lock, and then it waits for you, and you for it.

<a id="us-11"></a>
## `US-11` Which Lock, or None
<!-- Using a Mutex |  | When something else is better than a mutex, and where a mutex ends -->
The best key is the one that nobody needs. Before you take a mutex, ask whether the thing has to be shared, and whether it has to change.

| Situation | Take | When it's the wrong choice |
|---|---|---|
| Only one thread needs the data | no lock: keep it in that thread, or send it by message | when others need the newest value at once |
| The data never changes after it's made | no lock: [immutable objects](../../building-blocks/immutable-objects/README.md) | when changes are frequent and the object is large |
| One single number, such as a counter | an [atomic](../atomics-memory-barriers/README.md) add | as soon as a second field belongs to the same rule, like `free` and `booked` |
| Several fields with one rule, short sections | **a mutex** | when the stay is long or waits for something |
| Many threads only read, few write, and reading takes long | a read-write lock: any number of readers at once, or one writer alone | for short reads. Its two atomic steps cost 15.1 ns here, more than the mutex, and every reader writes to the same word |
| Wait until something is true ("a bed is free again") | a mutex with a [condition variable](../condition-variables/README.md), on which a thread sleeps until another one says that something has changed | for plain exclusion |
| At most 5 at the same time | a [semaphore](../semaphores/README.md), a hook with 5 keys | it doesn't know who has them, so nobody can say who forgot to give one back |
| Two servers | one command to the database that looks and changes in one step: "take 1 from `free` of night 7, if `free` is above 0". In SQL: `UPDATE night SET free = free - 1, booked = booked + 1 WHERE id = 7 AND free > 0`. Then look whether 1 row was changed. If it was 0, the night is full | when the work isn't in the database |

**A mutex ends at the edge of its memory.** Usually the word lies in one process, a running program. Programs on the same computer can share one if they put it into memory that both can see ([LS-25](#ls-25)). But if the website runs on two computers, there are two hooks with one key each, and two guests in one shower. Then the database has to decide, which is what [conditional updates](../../concurrency-basics/race-conditions-critical-sections/README.md#el-09) are for, or a [distributed lock](../../../distributed-systems/coordination-services/distributed-locks-fencing-tokens/README.md), whose key can expire while you still hold it.

How can taking a key be one step, if a program always reads first and writes then? And how can the porter's look and the falling asleep be one step?

# Level 3: Under the hood
One exchange, instruction by instruction. Then the four bytes of the word in slow motion, a proof by trying every order, the porter in two kernels, what it all costs with one thread and with ten, and four days on which a lock was the reason.

**Words of this level.** **Instruction**: the smallest order that a processor carries out. **Register**: one of the few places inside the processor that hold a number while it's in use. **Cycle**: the beat of the processor. **Cache line**: the packet in which memory moves between cores, 128 bytes here. **Compare-and-swap**: "if the word is still 0, write 1", in one step ([its own page](../compare-and-swap/README.md)). **Exchange**: write a new value and get the old one, in one step. **Futex**: Linux's name for the porter's service, short for *fast userspace mutex*.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | the computer used |
| Cores | 8 fast and 2 slow ones. So "10 threads" here means that two of them get a slow core, if nothing else runs | the computer used |
| Software | macOS 27.3, Apple clang 21 with `-O2`, Java 26, Python 3.15 | the computer used |
| Times with one thread | the fastest of 200 short rounds | measured |
| Times with several threads | the best of 16 rounds of 12 ms each, while other programs also ran. Only differences of more than a factor of two mean something | measured |

<a id="lw-12"></a>
## `LW-12` Atomic Exchange (swpa, xchg)
<!-- Lock Word | Four bytes in slow motion | The one instruction in which looking and taking are the same -->
The sign on the door failed because reading and turning were two steps. In the processor they are two instructions, `ldr` (load) and `str` (store). The key on the hook is one instruction, `swpa` (swap).

```text
$ python3 asm.py
ARM64, Apple M1
  sign:
      ldr w8, [x0]
      cbz w8, LBB0_2
      ret
  LBB0_2:
      mov w8, #1
      str w8, [x0]
      ret
  take:
      mov w8, #2
      swpa w8, w0, [x0]
      ret
  give:
      swpl wzr, w0, [x0]
      ret
x86-64
  sign:
      movl (%rdi), %eax
      testl %eax, %eax
      je LBB0_1
      retq
  LBB0_1:
      movl $1, (%rdi)
      retq
  take:
      movl $2, %eax
      xchgl %eax, (%rdi)
      retq
  give:
      xorl %eax, %eax
      xchgl %eax, (%rdi)
      retq
```

In `sign` another core can write between `ldr` and `str`. With `take` there's no "between": the core gets the cache line for itself, writes the 2 and keeps the old value, and no other core can touch the line in that time. x86-64 does the same with `xchg`. The letter behind `swp` is about order: `a` for *acquire* in `take`, `l` for *release* in `give`. What they do is in [MO-16](#mo-16).

How bad is the sign? Two guests with the steps look, turn and leave. The search of [LW-14](#lw-14) needs four steps to find the accident:

```text
$ python3 orders.py sign
sign, 2 guests, 1 shower  each: two inside, after
   1  Rahel reads 0
   2  Timur reads 0
   3  Rahel writes 1, goes in
   4  Timur writes 1, goes in
```

- **Can it be done without such an instruction?** Yes. The Dutch mathematician Dekker found the first correct solution with nothing but reading and writing, and Dijkstra wrote it down in the 1960s in "Cooperating Sequential Processes", together with several attempts that fail [[25]](#r25). Today nobody builds locks that way: each solution needs a variable per thread, and real processors reorder reads and writes unless they're told not to.
- **One warning about C.** If `hook` is an ordinary `int`, the compiler may assume that no other thread touches it. It can read it once and spin on the old value for ever. The type `_Atomic` forbids that.

Sources: [[25]](#r25)

<a id="lw-13"></a>
## `LW-13` Three-State Mutex
<!-- Lock Word |  | The four bytes at every moment, with all exchanges and one call for nothing -->
Here is the whole mutex. It's the hostel's three rules in about a dozen lines, after Ulrich Drepper's paper "Futexes Are Tricky" [[6]](#r6). `sleep_if` and `wake_one` are the two calls to the porter.

```c
// The three-state mutex: 0 the key hangs there, 1 gone, 2 gone and the tag is red.
#include "porter.h"

typedef struct { _Atomic uint32_t word; } mutex;
static _Atomic long trips;                     // walks down to the porter, for the statistics

static void lock(mutex *m) {
    uint32_t seen = 0;
    if (atomic_compare_exchange_strong_explicit(&m->word, &seen, 1, memory_order_acquire, memory_order_relaxed))
        return;                                // the key hung there: no trip
    while (atomic_exchange_explicit(&m->word, 2, memory_order_acquire) != 0) {   // tag red
        trips++;
        sleep_if(&m->word, 2, 0);              // the porter looks at the hook once more
    }                                          // 0 seen: I have the key, and the tag stays red
}

static void unlock(mutex *m) {
    if (atomic_exchange_explicit(&m->word, 0, memory_order_release) == 2) {      // red?
        trips++;
        wake_one(&m->word);
    }
}
```

Rahel arrives at 0 ns, Timur 100 ns later. She stays for 1,000 ns this time, longer than the usual 100, so that he really has to sleep. Watch the word:

![Slow motion in eleven steps. The lock word goes from 0 to 1 when Rahel comes, to 2 when Timur finds it taken, to 0 when Rahel leaves, to 2 when Timur has woken up and takes it, and to 0 at the end](./figures/evening-ns.svg)

*Figure 12: The word goes 0, 1, 2, 0, 2, 0. Three calls went to the kernel: Timur's sleep and Rahel's wake-up were needed, and Timur's own wake-up was for nothing. Computed by timeline.py from set values: 5 ns for an exchange, 200 for a call that has nothing to do, 5,000 for a trip.*

| Time | Word | Bytes in memory | Who | What | In the hostel |
|---:|---:|---|---|---|---|
| 0 ns | 0 | `00 00 00 00` | Rahel | arrives | the key hangs there |
| 5 ns | 1 | `01 00 00 00` | Rahel | compare-and-swap, 1 for 0: she's in | takes the key, tag white |
| 105 ns | 1 | `01 00 00 00` | Timur | his compare-and-swap fails | the hook is empty |
| 110 ns | 2 | `02 00 00 00` | Timur | exchange, 2 for 1 | turns the tag to red |
| 310 ns | 2 | `02 00 00 00` | kernel | the word is still 2, Timur sleeps | Florentin has looked |
| 1,010 ns | 0 | `00 00 00 00` | Rahel | exchange, 0 for 2: it was red | hangs the key back, tag white |
| 1,210 ns | 0 | `00 00 00 00` | Rahel | has called the kernel, goes on | "wake one" |
| 6,010 ns | 0 | `00 00 00 00` | Timur | runs again | has found his slippers |
| 6,015 ns | 2 | `02 00 00 00` | Timur | exchange, 2 for 0: he's in | takes the key, leaves the tag red |
| 7,020 ns | 0 | `00 00 00 00` | Timur | exchange, 0 for 2: it was red | hangs it back |
| 7,220 ns | 0 | `00 00 00 00` | kernel | nobody sleeps | a trip for nothing |

From 1,010 to 6,015 ns the lock was free although somebody wanted it: 5,005 ns, five times as long as her whole stay. That's the price of sleeping, and [WG-18](#wg-18) shows who can use this gap.

**Why the loop exchanges 2 and not 1.** When Timur gets the key in the `while` loop, the word becomes 2, although perhaps nobody else sleeps. He can't know. The word has room for "somebody", but not for "how many". Drepper gives the same reason: it's better to call once too often than to be wrong and leave somebody asleep [[6]](#r6). glibc, the C library of most Linux systems, and Rust's standard library on Linux use the same three values [[9]](#r9)[[4]](#r4).

Sources: [[4]](#r4)[[6]](#r6)[[9]](#r9)

<a id="lw-14"></a>
## `LW-14` Every Order of Steps
<!-- Lock Word |  | A proof by trying all of them, and three small changes that break the lock -->
A test that runs a million times proves little about a lock, because the bad order may need a pause in exactly one place. With so few steps there's a better way: let a program walk through **all** orders.

**First by hand**, for two guests with one shower each. By symmetry Rahel comes first, and in the end we double.

| Then | Orders |
|---|---:|
| Rahel leaves before Timur looks | 1 |
| Timur saw 1, but she leaves before he turns the tag. He gets 0 for his 2, and is in | 1 |
| Timur turned the tag and fell asleep. Rahel leaves, calls, he wakes up | 1 |
| Timur turned the tag, and she leaves while he's on the stairs. The kernel sends him up, and he takes, leaves and calls: 4 steps. Her call fits before, between or after them | 5 |
| Together, times 2 because Timur can also be the first | **16** |

**Then by program.** [build/orders.py](./build/orders.py) keeps the word and the place of each guest, tries every guest who can take a step, and never visits a state twice.

```text
$ python3 orders.py mutex
mutex, 2 guests, 1 shower  each: 16 orders, 31 states, never two inside, nobody sleeps for ever
mutex, 2 guests, 2 showers each: 1,924 orders, 125 states, never two inside, nobody sleeps for ever
mutex, 3 guests, 1 shower  each: 22,536 orders, 288 states, never two inside, nobody sleeps for ever
mutex, 3 guests, 2 showers each: 185,849,002,848 orders, 2,075 states, never two inside, nobody sleeps for ever
```

The 16 is the one from above. With three guests and two showers each there are 185,849,002,848 orders, but only 2,075 different states, so the program is done in less than a second. In none of them are two inside, and in none does somebody sleep with nobody left to wake them.

**Now three changes that look harmless.** `nolook` takes the porter's second look away. `one` lets a woken guest start again at the top of `lock`, so that he takes the key with 1 instead of 2. `peek` reads the word first and writes the 0 in a second step.

```text
$ python3 orders.py nolook one peek
nolook, 2 guests, 1 shower  each: sleeps for ever, after
   1  Rahel: 0 -> 1, has the key
   2  Timur sees 1, not free
   3  Timur: 1 -> 2, goes down
   4  Rahel: 2 -> 0
   5  Rahel calls, nobody sleeps
   6  Timur falls asleep, the word is 0
one, 2 guests, 1 shower  each: 16 orders, 31 states, never two inside, nobody sleeps for ever
one, 2 guests, 2 showers each: 1,826 orders, 125 states, never two inside, nobody sleeps for ever
one, 3 guests, 1 shower  each: sleeps for ever, after
   1  Rahel: 0 -> 1, has the key
   2  Timur sees 1, not free
   3  Timur: 1 -> 2, goes down
   4  Timur falls asleep, the word is 2
   5  Cosmin sees 2, not free
   6  Cosmin: 2 -> 2, goes down
   7  Cosmin falls asleep, the word is 2
   8  Rahel: 2 -> 0
   9  Rahel calls, Timur wakes up
  10  Timur: 0 -> 1, has the key
  11  Timur: 1 -> 0
peek, 2 guests, 1 shower  each: sleeps for ever, after
   1  Rahel: 0 -> 1, has the key
   2  Rahel reads 1
   3  Timur sees 1, not free
   4  Timur: 1 -> 2, goes down
   5  Timur falls asleep, the word is 2
   6  Rahel: 2 -> 0
```

- **`nolook`** is Timur's tea of Level 1. Rahel's call comes in step 5, his sleep in step 6.
- **`one`** passes every test with two threads. It needs a third: Timur takes the key with a white tag, so on his way out he sees 1 and calls nobody, and Cosmin sleeps on. The red tag was the only trace of him.
- **`peek`** is the sign on the door once more, this time on the way out. Rahel read 1, Timur turned the tag, and she wiped it off without having seen it.

**What the search doesn't cover**: it assumes that every step is visible to everybody at once, and that the porter never wakes anybody without a reason. The second is harmless, because the loop looks again. The first is what [MO-16](#mo-16) is about, and what broke Linux in [RC-26](#rc-26).

<a id="kw-15"></a>
## `KW-15` Atomic Wait (futex, os_sync_wait_on_address)
<!-- The Kernel's Part | Florentin's rules | How "look once more" and "fall asleep" become one step -->
The call says two things: an address and the value that I saw there. "Let me sleep, **if** the word at this address is still 2." The kernel compares and puts the thread on its list as one step for everybody who uses the same address. If the value has changed, the call returns at once. That's Florentin's second look.

```c
// The night porter: sleep while the word still says what I saw, and wake one sleeper.
#include <errno.h>
#include <stdatomic.h>
#include <stdint.h>
#ifdef __APPLE__                               // macOS 14.4 or newer
#include <os/os_sync_wait_on_address.h>
static int sleep_if(_Atomic uint32_t *word, uint32_t seen, uint64_t ns) {   // ns 0: no limit
    return ns ? os_sync_wait_on_address_with_timeout((void *)word, seen, 4, OS_SYNC_WAIT_ON_ADDRESS_NONE,
                                                     OS_CLOCK_MACH_ABSOLUTE_TIME, ns)
              : os_sync_wait_on_address((void *)word, seen, 4, OS_SYNC_WAIT_ON_ADDRESS_NONE);
}
static void wake_one(_Atomic uint32_t *word) {
    os_sync_wake_by_address_any((void *)word, 4, OS_SYNC_WAKE_BY_ADDRESS_NONE);
}
#else                                          // Linux
#include <linux/futex.h>
#include <sys/syscall.h>
#include <time.h>
#include <unistd.h>
static int sleep_if(_Atomic uint32_t *word, uint32_t seen, uint64_t ns) {
    struct timespec limit = {ns / 1000000000, ns % 1000000000};
    return (int)syscall(SYS_futex, word, FUTEX_WAIT_PRIVATE, seen, ns ? &limit : NULL);
}
static void wake_one(_Atomic uint32_t *word) { syscall(SYS_futex, word, FUTEX_WAKE_PRIVATE, 1); }
#endif
```

The upper half has run on this Mac. **The Linux half has not.** It follows the manual.

| | macOS 14.4 and newer [[8]](#r8) | Linux [[7]](#r7) |
|---|---|---|
| Sleep | `os_sync_wait_on_address(address, value, size, flags)` | `futex(address, FUTEX_WAIT, value, limit)` |
| Size of the word | 4 or 8 bytes, aligned | 4 bytes, aligned |
| Value has changed | returns at once, as a success | returns at once with the error `EAGAIN` |
| Returns without a wake-up | `EINTR` ("spurious wake up"), and `EFAULT` or `ENOMEM` when memory is short | possible. The manual says: always look at the word again |
| Wake one | `os_sync_wake_by_address_any`. Which one isn't promised | `FUTEX_WAKE` with the number 1 |
| Nobody sleeps | the error `ENOENT` | returns 0 |
| Between two processes | the flag `SHARED` on both calls | leave out `FUTEX_PRIVATE_FLAG` on both |

- **Why the loop is needed.** A return from `sleep_if` never means "you have the key". It means "look again". The table has four reasons for a return, and only one of them is that somebody called.
- **Where the list lives.** The word itself has no room for names. The kernel finds the sleepers by the address, so a mutex that nobody waits for costs the kernel nothing, not even an entry. That's why a program can have millions of them.
- **Apple advises against building your own.** The header says that this call doesn't help against priority inversion, and recommends `os_unfair_lock` or a pthread mutex for locks [[8]](#r8). The reason: the kernel sees *that* Timur sleeps, but not *whom* he waits for. If Rahel is an unimportant thread that rarely gets a core, an important Timur waits just as long ([Priority Inversion](../../concurrency-challenges/priority-inversion/README.md)). `os_unfair_lock` writes the owner into its word, so the system knows it.

Sources: [[7]](#r7)[[8]](#r8)

<a id="mo-16"></a>
## `MO-16` Acquire & Release
<!-- The Kernel's Part |  | A correct exchange that still loses bookings, because memory has its own order -->
A guest who hangs the key back while the towels are still flying through the room has kept to the rules and still made a mess. A processor does this all the time: it may make its writes visible to other cores in another order than the program has them. For one thread alone that's never noticeable. For a lock it's deadly.

This program uses the exchange of [LW-12](#lw-12), so there are never two holders of the key. The only difference is the order of memory: once it's left open (`relaxed`), once asked for (`acquire` when taking, `release` when giving back).

```text
$ python3 relaxed.py
relaxed            : wrong in 15 of 20 runs, between 0 and 1822 of 400,000 bookings lost
acquire and release: wrong in  0 of 20 runs, between 0 and 0 of 400,000 bookings lost
```

With `relaxed` Rahel's 0 on the hook can become visible *before* her new number of bookings. Timur takes the key, reads the old number, adds 1 and writes it back. One booking is gone, although both had the key one after the other.

- **Acquire** (`swpa`): nothing that comes after taking the key may happen before it.
- **Release** (`swpl`): everything that was done before hanging it back is visible to whoever takes the key next.
- Together they are a **handshake**. The C standard gives this promise only to a pair: a release, and an acquire that reads the value which the release has written [[29]](#r29). In our mutex that value is the 0, and whoever gets in has read it. A thread that uses another mutex, or none, is promised nothing.
- **On x86-64** the processor can't lose a booking this way. Its cores hand their writes on in the order of the program, and an `xchg` waits until all of them are out [[28]](#r28). So a lock that was tested only there can break on a phone or an ARM server. (Not run here, it follows from the published model of these processors.)
- **The compiler may move things as well**, on every processor. `relaxed.c` forbids it with a special line, so that the output shows the processor alone. In ordinary code `relaxed` allows it, and then the lock can fail on x86-64 too.
- **What it means for you**: inside a mutex you never have to think about it, `lock` and `unlock` bring both along. It starts to matter as soon as you read a shared field *without* the lock.

Sources: [[28]](#r28)[[29]](#r29)

<a id="kw-17"></a>
## `KW-17` The Last Touch
<!-- The Kernel's Part |  | Why unlock may not look at the mutex again after it has written the 0 -->
The moment the key hangs on the hook again, the shower belongs to somebody else. They may even tear it down. Imagine that the mutex lies in an object that's thrown away by its last user: Timur takes the key, sees that he's the last one, unlocks, and gives the memory back. And Rahel? She has written her 0, but her call to the porter is still on its way.

| Step | Rahel | Timur | Memory of the mutex |
|---:|---|---|---|
| 1 | exchange, 0 for 2 | | free |
| 2 | (is off her core for a moment) | takes the key, unlocks, frees the memory | belongs to nobody |
| 3 | | another part of the program gets the same memory | something else |
| 4 | `wake_one(address)` | | a foreign word |

So the unlock must be finished with the mutex once the 0 is out. POSIX says that a mutex can be destroyed immediately after it's unlocked, if nobody will use it any more [[10]](#r10). The unlock of glibc therefore reads everything it needs *before* it writes the 0, and its comment gives this reason [[9]](#r9). Our `unlock` passes: after the exchange it uses only the address, as a number for the kernel, and reads nothing there.

Step 4 still wakes somebody if a thread happens to sleep on a new mutex at the same address. That thread is woken without a reason, looks at its word, and goes back to sleep. It's one more reason for the loop, and the Linux manual names it [[7]](#r7).

Sources: [[7]](#r7)[[9]](#r9)[[10]](#r10)

<a id="wg-18"></a>
## `WG-18` Barging vs Hand-Off
<!-- Who Goes Next | Cosmin and the slippers | What fairness costs, with a control run for the reason -->
Cosmin takes the key while Timur looks for his slippers. Should the lock allow that? The other way is a **hand-off**: Rahel doesn't hang the key on the hook but gives it to the one who has waited longest.

Here are both, with 8 threads that all stay 100 ns and work 400 ns in between, from the table in [LC-20](#lc-20):

| Lock with 8 threads | Stays per second |
|---|---:|
| Three-state mutex, barging allowed | 1,879 thousand |
| Queue in order of arrival, waiting threads sleep | 342 thousand |
| The same queue, waiting threads stare | 1,929 thousand |

The fair queue is several times slower than the mutex. The third row is the control run for the reason: it's just as fair, and fast. So it isn't the order that costs, it's that **the next in line is nearly always asleep**. With a hand-off each stay waits for one waking-up. With barging a thread that's awake uses the gap.

- **The price of barging** is that somebody can lose again and again. How long that can last was seen in Go: minutes ([RC-27](#rc-27)).
- **What real locks do**: they let the others overtake, and set a limit. Go switches to a hand-off when somebody has waited for more than 1 ms [[16]](#r16). WebKit's lock does one hand-off per millisecond at most [[17]](#r17).
- **No order is promised by most of them.** Apple's fast lock has it in its name, `os_unfair_lock`.

Sources: [[16]](#r16)[[17]](#r17)

<a id="lc-19"></a>
## `LC-19` The Cost of a Free Lock
<!-- Lock Cost | Alone and in a crowd | What lock and unlock take when nobody else is there, in cycles -->
A free lock costs about as much as 26 additions. Here is one thread that adds 1 to a balance, with different keys around it:

```text
$ python3 alone.py
one thread, nobody else                 ns   cycles
balance++ without a lock               0.4        1
+ one atomic exchange                  5.3       13
+ spin lock                            6.7       16
+ three-state mutex                   10.5       26
+ os_unfair_lock                      10.2       25
+ pthread_mutex_t                     11.1       27
+ pthread_rwlock_t, for reading       15.1       37
wake when nobody sleeps              183.5      448
sleep when the word has changed      242.1      590
Python 3.15.3: x += 1 takes 21 ns, and 67 ns inside `with lock:`
```

![Bars for one thread. Without a lock 0.4 ns, with one atomic exchange about 5, with the three-state mutex, os_unfair_lock and pthread_mutex about 10 to 11, with a read-write lock about 15](./figures/alone.svg)

*Figure 13: All good mutexes cost the same when nobody else is there: two atomic steps. Measured by alone.py on an Apple M1 Max.*

- **Two atomic steps, two times 5 ns.** The lock is one, the unlock is the other. That's nearly the whole price, and Apple's own locks can't be faster either.
- **The addition alone** takes one cycle. So a lock around a single `x += 1` makes it about 25 times slower, and a lock around 1,000 ns of work can't be noticed.
- **The last two rows** of the C part are calls to the kernel that have nothing to do. They cost about as much as 20 free locks, and that's why `unlock` looks at the tag first.
- **In Python** the difference between the two loops is the price of `with lock:`. Most of it is Python's own work around the lock.

<a id="lc-20"></a>
## `LC-20` Ten Threads, One Lock
<!-- Lock Cost |  | Why more threads can get less done -->
Each thread stays 100 ns and then works 400 ns outside. So one thread makes 2 million stays a second, and five threads could make 10 million. More isn't possible, because the shower itself is then always in use (1 / 100 ns). The column `limit` shows this.

```text
$ python3 crowd.py threads
100 ns inside, 400 ns between two turns. Thousand locks a second, in brackets: turns in a row of one thread, at most 999
  threads  limit            spin     three-state         pthread           queue    queue, awake
        1   2000     1813  (999)     1809  (999)     1785  (999)     1811  (999)     1814  (999)
        2   4000     3542    (1)     3516    (1)     3480    (1)     2572    (1)     3473    (1)
        4   8000     4739    (1)     1959    (1)     2202    (1)      358    (1)     4796    (1)
        6  10000     3057    (1)     1680    (1)     1997    (1)      359    (1)     2842    (1)
        8  10000     2590    (1)     1879    (1)     1435    (2)      342    (1)     1929    (1)
       10  10000     1815    (1)     1586    (1)     1549    (1)      369    (1)      660    (1)
```

![A graph with 1 to 10 threads. The limit rises to 10 million stays a second. With two threads most locks come close to it. From four threads on the spin lock, the three-state mutex and pthread lie between 1 and 5 million, and the fair queue below half a million](./figures/crowd.svg)

*Figure 14: Two threads get almost twice as much done as one, except in the queue that sleeps. With eight, most of that gain is gone. Measured by crowd.py on an Apple M1 Max.*

- **One and two threads** are mostly near the limit. They rarely meet: each needs the lock for a fifth of its time.
- **From four on they all fall behind the limit**, and from six on far behind. More threads then get less done, not more. Now somebody nearly always stands at the hook, and each change of the owner costs extra: the line with the word moves from core to core (about 50 ns each time, measured in [Compare-and-Swap](../compare-and-swap/README.md#cc-14)), all who try pull at it, and some go to sleep and have to be woken.
- **With 8 threads the three-state mutex** gets through 1,879 thousand stays, and one thread alone 1,809 thousand. Seven more cores brought next to nothing.
- **Don't choose a lock by this table.** The differences between the first three columns are within a factor of two to three, other programs were running, and it's one processor. What it shows is the shape: past a point, more threads make a busy lock slower.

And this is what one trip takes, when the other thread has slept for 50 µs:

```text
$ python3 crowd.py handover
the other thread is awake         : fastest   167 ns, median   250 ns, 9 of 10 within   250 ns
the other thread slept for 50 us  : fastest  3416 ns, median 13500 ns, 9 of 10 within 14709 ns
```

The first line is a thread that stares. The second is why sleeping is only worth it for long waits. The clock ticks every 41 ns, so the first line is rough.

On big servers it can go below the value of a single core. Researchers at MIT ran Linux on 48 cores with its simple spin locks of that time. In one of their tests, processes that map memory, the throughput peaked at nine cores with 4.7 times that of one core. At 48 cores it was about 35 % of what one core does alone [[19]](#r19). Their cure was a lock in which each waiting core looks at its own word, like our staring queue.

Sources: [[19]](#r19)

<a id="lc-21"></a>
## `LC-21` Length of the Critical Section
<!-- Lock Cost |  | A formula for the most that a lock lets through, and how to use it -->
For a lock that's always wanted, one number decides nearly everything: how long each stay lasts.

`stays per second = 1 / (S + H)`

`S` is the time inside, `H` the time from one owner to the next. Here 8 threads want nothing but the lock:

```text
$ python3 crowd.py length
8 threads, nothing between two turns. Thousand locks a second, in brackets: turns in a row of one thread, at most 999
ns inside  limit            spin     three-state         pthread           queue    queue, awake
      100  10000     4474  (999)     4217    (6)     4465   (11)      519    (1)     2193    (1)
      300   3333     2348  (999)     1447    (2)     1889    (5)      479    (1)     1362    (1)
     1000   1000      888  (999)      568    (2)      693    (2)      366    (1)      601    (1)
     3000    333      320  (999)      254   (23)      235    (7)      211    (1)      279    (1)
    10000    100       99  (326)       95   (27)       89   (52)       85    (1)       90    (1)
    30000     33       33   (94)       32   (53)       32   (73)       31    (1)       30    (1)
queue, ns per turn beyond the time inside: 1829 1790 1735 1737 1811 2410
```

![A graph with both axes in unequal steps. The limit falls in a straight line from 10 million a second at 100 ns to 33 thousand at 30,000 ns. The fair queue lies far below it on the left and touches it on the right](./figures/length.svg)

*Figure 15: On the left the time between two owners decides, on the right only the length of the stay. Measured by crowd.py, both axes grow by factors of ten.*

By hand, for the fair queue with 1,000 ns inside: it makes 366 thousand stays a second. The last line of the output turns this around, 1 / rate − S, for each row. For the short stays it's a few µs each time: that's `H`, the time to wake the next one. In the last rows it's the small rest between two large numbers, so other programs on the computer weigh more in it than the lock does.

- **The other locks have a smaller `H`** because the same thread often comes back before anybody else is awake. The numbers in brackets say how many turns in a row it gets.
- **From about 10,000 ns on all locks are the same.** If your section takes that long, a faster lock won't help. Make the section shorter, or have more than one lock.
- **Use it before you build.** If each booking holds the lock for 2 µs, and a hand-over takes another 2 µs: 1 / 4 µs = 250,000 a second at most, with any number of cores (**calc**). Stay well below, because the waiting line grows long before the limit ([Lock Contention](../../concurrency-challenges/lock-contention/README.md)).
- **Look at the longest stay, not the average one.** At Sentry many tasks shared one open zip file behind a mutex, and each held it while it read a file out of the archive. Feeding more work to a server made it worse. The cure was a separate reader, with its own lock, for each task [[26]](#r26).

Sources: [[26]](#r26)

<a id="mb-22"></a>
## `MB-22` pthread_mutex_t in Bytes
<!-- Mutex Bytes | What a lock looks like in memory | 64 bytes before, during and after a lock, and why others need only one -->
Before computers people built this key out of iron. Two stations at the ends of a single track each have a machine like this one, and the machines are connected by a wire. Only one ball comes out of the pair at a time, and without the ball no driver may enter the track.

![A gray metal machine with a round window in the middle, a black handle below it and an opening at the bottom left. Two plates say TRAIN GOING TO and TRAIN COMING FROM](./figures/token-instrument.jpg)

*Figure 16: Neale's ball token instrument in the Railway Museum of Mysore. The lower opening gives out the token, and the plates name the two directions. Photo: Rohini, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Neale%27s_ball_token_instrument_used_by_Indian_Railways.jpg). Scaled down.*

The mutex of macOS is a machine with more parts than ours as well. `bytes.py` prints its first 40 of 64 bytes. `TT` stands for the bytes of the owner's thread number, which is different in each run.

```text
$ python3 bytes.py
sizeof(pthread_mutex_t) = 64
byte                               0        8        16       24       32
never used                         a7abaa3200000000 0000000000000000 0000000000000000 0000000000000000 0000000000000000
locked                             5a54554d00000000 00000000a0200000 000000005a54554d TTTTTTTTTTTTTTTT 0200000000000000
locked, somebody waits             5a54554d00000000 00000000a0200000 000000005a54554d TTTTTTTTTTTTTTTT 0201000000000000
free again                         5a54554d00000000 00000000a0200000 000000005a54554d 0000000000000000 0001000000010000
```

![The first 40 bytes of a locked pthread_mutex_t as fields: signature, a small lock, options, priorities, a copy of the signature, the thread number of the owner and the sequence numbers](./figures/pthread-bytes.svg)

*Figure 17: The same bytes with the names from Apple's source. The owner has eight bytes of its own, and that's how the system knows whom a sleeper waits for.*

| Bytes | Name in Apple's source [[20]](#r20) | What the output shows |
|---:|---|---|
| 0 to 7 | `sig` | `a7abaa32`, read from the right `32aaaba7`: "set by the initializer, never used". From the first lock on `5a54554d`, the letters `MUTZ` from the right |
| 8 to 11 | `lock` | a small lock for the other fields, free at each of our four moments |
| 12 to 15 | options | the kind of mutex |
| 16 to 19 | priorities | 0 |
| 24 to 31 | `m_tid` | the owner. 0 again after the unlock |
| 32 to 39 | `m_seq` | two running numbers. The lowest byte is `02` while it's locked, and the second one grows when somebody waits. The header doesn't explain the single bits |
| 40 to 63 | | reserved |

| Mutex | Size | From |
|---|---:|---|
| `pthread_mutex_t`, macOS | 64 bytes | the output above |
| `pthread_mutex_t`, Linux on x86-64 (glibc 2.42) | 40 bytes: word 4, depth 4, owner 4, users 4, kind 4, spins 2, elision 2, list 16 | its source [[21]](#r21), not run here |
| Go 1.27, `sync.Mutex` | 8 bytes: state 4, semaphore 4 | its source [[16]](#r16), not run here |
| `os_unfair_lock`, macOS | 4 bytes, with the owner inside | its source [[27]](#r27) |
| Our three-state mutex | 4 bytes | [LW-13](#lw-13) |
| WebKit's `Lock` | 1 byte, of which 2 bits are used | [RC-28](#rc-28) |

- **What the additional bytes are for**: the owner (to find mistakes and to lend priority), a depth for reentrant locks, a kind, a list for locks that survive their owner. A pthread mutex decides at run time which kind it is, so it carries room for all.
- **`os_unfair_lock` turns the tag around.** Its word holds the owner's number, and the lowest bit is 1 as long as *nobody* waits. A waiting thread clears it. The unlock exchanges the word for 0, and if its own number comes back unchanged, it's done [[27]](#r27). If the owner locks it twice, the program is ended at once rather than left hanging.

Sources: [[16]](#r16)[[20]](#r20)[[21]](#r21)[[27]](#r27)

<a id="mb-23"></a>
## `MB-23` Java Monitors
<!-- Mutex Bytes |  | How every Java object can be a lock although none has room for one -->
In Java you can write `synchronized (x)` for any object. If each object carried even our 4 bytes for it, ten million of them would cost 40 MB for nothing. Java uses two bits that are there anyway, in the first 8 bytes of each object, the **mark word** ([Object Header](../../building-blocks/classes-objects/README.md#ml-15)).

```text
$ python3 mark.py
free                     last two bits 01, the other 62: 0
locked                   last two bits 00, the other 62: 0
locked, somebody waits   last two bits 10, the other 62: an address
free again               last two bits 10, the other 62: an address
```

| Last two bits | Means [[22]](#r22) | In the hostel |
|---|---|---|
| `01` | free | the key hangs there |
| `00` | locked, and nobody else has asked | gone, tag white |
| `10` | there's a **monitor**: a larger object with the owner and a list of those who wait. The other bits say where | gone, and Florentin has opened a book for this key |

- **Locking without a rival** changes only these bits. Which thread it is, the thread itself remembers.
- **With the first rival** the lock is **inflated**: Java makes the monitor and writes its address into the header. The output shows it as soon as the second thread waits. (That's the default. With an option the address goes into a table instead [[22]](#r22).)
- **"Free again" still says `10`.** The monitor stays for a while. A thread in the background removes idle ones, with the default settings in a round every 60 seconds, and sooner when there are many [[31]](#r31).

This is Java 26. Older versions had more kinds of locks in these bits, and what they did there is a common source of outdated advice.

Sources: [[22]](#r22)[[31]](#r31)

<a id="ls-24"></a>
## `LS-24` GUARDED_BY Annotations
<!-- Large Codebases | A thousand engineers | How a compiler checks who holds which key -->
The comment "m guards free and booked" works as long as everybody reads it. In a large code base somebody doesn't. The compiler clang can read it instead, if it's written as an annotation.

```cpp
class Night {
    Mutex mu;
    int free GUARDED_BY(mu) = 40, booked GUARDED_BY(mu) = 0;
    void move_one() REQUIRES(mu) { free--; booked++; }
public:
    bool book() { mu.lock(); bool ok = free > 0; if (ok) move_one(); mu.unlock(); return ok; }
    int beds_left() { return free; }                    // forgot the lock
    bool try_book() { mu.lock(); if (free == 0) return false; move_one(); mu.unlock(); return true; }   // early return
};
```

```text
$ python3 guarded.py
guarded.cpp:22:30: warning: reading variable 'free' requires holding mutex 'mu' [-Wthread-safety-analysis]
guarded.cpp:23:101: warning: mutex 'mu' is not held on every path through here [-Wthread-safety-analysis]
guarded.cpp:23:26: note: mutex acquired here
```

Two mistakes, two warnings, and the program never ran. `beds_left` reads `free` without the key. `try_book` returns with the key in its hand when the night is full. The good method `book` gets no warning. (The first 14 lines of [guarded.cpp](./guarded.cpp) give the short names to clang's attributes.)

- **It costs nothing at run time.** Clang's documentation calls it completely static, and says that it's developed by Google and used extensively in its internal code [[23]](#r23).
- **It sees one function at a time.** That's why `move_one` needs `REQUIRES(mu)`: "call me only with the key". The annotations spread through the code, from the fields to the functions that touch them, and that's the work.
- **It doesn't see everything**: a pointer to `free` that's handed out, or data that nobody has annotated. Tools that watch the running program find other mistakes, such as [ThreadSanitizer](../../concurrency-basics/race-conditions-critical-sections/README.md#fr-17).

Sources: [[23]](#r23)

<a id="ls-25"></a>
## `LS-25` Dead Owners (Poisoned & Robust Locks)
<!-- Large Codebases |  | What happens when a thread or a process ends with the key in its hand -->
A guest who faints in the shower is found. For a thread that ends inside a section there are three answers, and each system has chosen one.

| Answer | Who does it | What the next one sees |
|---|---|---|
| **Nothing.** The lock stays taken for ever | POSIX by default (the manual calls it "stalled") [[24]](#r24), and our mutex | waits for ever |
| **Poison.** The lock opens, with a warning | Rust: if a thread panics while it holds the guard, each later `lock()` returns an error [[3]](#r3) | can decide: use the data anyway, or give up |
| **Robust.** The next one gets the lock and is told that the owner died | POSIX, if asked for with `PTHREAD_MUTEX_ROBUST`: the error `EOWNERDEAD` [[24]](#r24) | must repair the data and call `pthread_mutex_consistent` |

- **A lock that simply opened would be worse.** The owner died in the middle, so `free + booked` may be 39. Waiting for ever is bad, but it's visible. Going on with wrong numbers isn't.
- **Within one program** the honest answer to a dead thread is often to end the whole program and start it again: its memory is gone with it, and so is every lock. That works if the truth lies in a database.
- **Between programs** that share memory, robust locks are what you need, because there one can crash and the other lives on. They exist on Linux. The C library of this Mac (macOS 27.3) doesn't have the function that asks for one.

Sources: [[3]](#r3)[[24]](#r24)

<a id="rc-26"></a>
## `RC-26` Linux futex Bug, 2014
<!-- Real Cases | Four locks that made news | How programs slept for ever because a comment was wrong -->
Florentin says that nobody lies on the bench, and he's wrong: he looked before Timur's name had arrived in his book.

**What people saw.** Programs stood still "in seemingly impossible situations", wrote Gil Tene of the Java company Azul on May 13, 2015: a thread stayed asleep although somebody had properly woken it. The company had spent "a couple of months of someone's time" looking for the mistake in its own code. All machines on which it had turned up, at customers and in the lab, had Intel's then new Haswell processors [[13]](#r13).

**What happened inside.** In January 2014 a change for Linux 3.14 made `FUTEX_WAKE` faster: if nobody waits, it no longer takes the lock of the list, it just looks at a counter of waiters. So there are now two notes that cross each other:

```mermaid
sequenceDiagram
  participant T as Timur's core
  participant M as memory
  participant R as Rahel's core
  R->>R: writes word = 0<br/>(still on its way)
  T->>M: waiters = 1
  M-->>R: reads waiters:<br/>an old 0
  M-->>T: reads word:<br/>an old 2
  Note over T: still taken, so sleep
  Note over R: nobody waits, so no call
  R->>M: word = 0 arrives
```

*Figure 18: Each one writes first and then looks at the other's note. If Rahel's writing is still on its way while she already reads, both see the old state, and Timur sleeps for ever.*

It's safe only if each side makes sure that its own write is out before it reads: with a **memory barrier**, an instruction that says "first everything before, then everything after". The change knew this. Its comment explained that a function called `get_futex_key_refs()` takes care of it, "through either ihold or atomic_inc" [[11]](#r11).

**The cause.** The function had a `switch` with two cases, and both did contain a barrier. But for the most common kind, the *private* futex that's used within one program, neither case applied. The function ran through without any barrier.

**What was changed.** Catalin Marinas of ARM repaired it on October 17, 2014, with two lines [[12]](#r12):

```diff
 	case FUT_OFF_MMSHARED:
 		futex_get_mm(key); /* implies MB (B) */
 		break;
+	default:
+		smp_mb(); /* explicit MB (B) */
 	}
```

The commit says that the hanging can be seen with the mutex of Android on ARM computers with several groups of cores. The repair went into Linux 3.18. But the change with the mistake had also been copied into older systems such as Red Hat 6.6, and that's what Tene warned of, seven months after the repair [[13]](#r13).

**The lesson**: whoever makes "nobody waits" cheaper has to prove that nobody can be missed. And a comment that says "this implies a barrier" isn't one. The search of [LW-14](#lw-14) wouldn't have found it, because it assumes that all writes are visible at once. **In the language of the hostel**: Rahel asked "does anybody sleep?" while her own note about the key was still in her pocket.

Sources: [[11]](#r11)[[12]](#r12)[[13]](#r13)

<a id="rc-27"></a>
## `RC-27` Go Issue 13086, 2015
<!-- Real Cases |  | A thread that waited ten minutes for a lock that was free 10,000 times a second -->
Cosmin showers, hangs the key back, and takes it again before Timur has even found his slippers. For ten minutes.

**What people saw.** Russ Cox of the Go team had two reports from different programs and made a small one of 20 lines from them. One goroutine (Go's light thread) holds the lock for 100 µs, releases it, and locks it again at once. The other wants it only briefly, every 100 µs. On Cox's Linux computer the second one waited for 180 s, then 484 s, and once 600 s, to get the lock a single time [[14]](#r14).

![Two rows over time. The first goroutine holds the lock nearly all the time, with tiny gaps. The second is woken in each gap, arrives a few microseconds later, and finds the lock taken again](./figures/golang.svg)

*Figure 19: The lock is free once in every round, but only for a moment. Whoever has to wake up first always comes too late. Drawn after the description in the issue, the gaps are enlarged.*

**What happened inside.** The unlock marks the lock as free and wakes the second goroutine. Until that one runs, the first has gone around its loop and has the lock again. The woken one finds it taken and goes back to sleep. A round takes a little more than 100 µs, so 600 s are up to 600 / 0.0001 = 6 million defeats in a row (**calc**).

**The cause** was a decision and not a slip: barging without a limit. It made the lock fast, and in this pattern it starves whoever sleeps.

**What was changed.** Since December 2016 the source has a **starvation mode**, written by Dmitry Vyukov [[15]](#r15). It came out with Go 1.9 in 2017, whose notes give it one line: `Mutex` "is now more fair" [[30]](#r30). It's still there in Go 1.27 [[16]](#r16):

- A goroutine that has waited for more than 1 ms switches the mutex over.
- From then on the unlock gives the lock directly to the first in the queue. New ones don't try, they line up at the end.
- When the last one in the queue gets it, or one that has waited for less than 1 ms, the mutex goes back to the fast mode.

The test program that had taken minutes was then done in about 1.2 ms. In the ordinary benchmarks of the change most values moved by a few percent, some up and some down [[15]](#r15).

**The lesson**: "usually fair enough" has no upper limit. If somebody can overtake, build in the point at which it ends. **In the hostel**: after a while Rahel no longer hangs the key on the hook, she puts it into Timur's hand.

Sources: [[14]](#r14)[[15]](#r15)[[16]](#r16)[[30]](#r30)

<a id="rc-28"></a>
## `RC-28` WebKit's One-Byte Lock, 2015
<!-- Real Cases |  | Why a browser engine built its own mutex, with two bits per lock -->
Millions of showers, but only ten guests. It makes no sense to put a bench next to each door.

**What people saw.** WebKit, the engine of Apple's browser, had two kinds of locks, and had to guess each time which one would fit: a spin lock, small and quick, or the mutex of the operating system, large and good at waiting. Some guesses were wrong. A spin lock guarded long sections. A system mutex in the garbage collector, the part that cleans up memory, took 3 % of the time of one benchmark, only for locks that were free [[5]](#r5).

**The cause.** The system's mutex took 64 bytes on their computers and needed a function call even when nobody was there. In the extreme case WebKit needs a lock per JavaScript object, and there are millions of them.

**What was changed.** In August 2015 all of them were replaced by `WTF::Lock`, with one byte. Two bits are used: "taken" and "somebody waits". Everything else lies in one common place, the **parking lot**: a table that finds the list of sleepers by the address of the lock.

![On the left ten bytes in a row, one per lock. Lock 4 has the bits taken and somebody waits. Its address leads into the parking lot in the middle, a table with a list. There Timur and Cosmin wait for lock 4](./figures/parking.svg)

*Figure 20: A sleeping thread can wait for only one lock. So there are never more entries in the parking lot than threads, however many locks exist.*

| | System mutex | `WTF::Lock` |
|---|---:|---:|
| Size | 64 bytes | 1 byte |
| 1 million locks (**calc**) | 64 MB | 1 MB |
| 10 sleeping threads | in the kernel | 10 entries in the table |

WebKit reported 10 % more speed in the benchmark JetStream and 5 % in Speedometer and in its own test of loading pages, compared with the system's mutex [[5]](#r5).

**What came later.** The post of 2016 defended barging without a limit. Today's source promises more: about once per millisecond an unlock hands the lock over directly. The file also has a second class now, `UnfairLock`, that wraps Apple's `os_unfair_lock` with its 4 bytes and is compiled in where that lock exists [[17]](#r17). The reason isn't in the file.

**The lesson**: the bytes in the lock are for the case that nobody waits. Whatever only a waiting thread needs can lie with the thread. It's the idea of the futex, inside a program. **In the hostel**: one bench for the whole house, and a book in which each sleeper's door is noted.

Sources: [[5]](#r5)[[17]](#r17)

<a id="rc-29"></a>
## `RC-29` ClickHouse's Global Mutex, 2023
<!-- Real Cases |  | A database that got slow with 80 percent of its processor idle -->
Forty guests stand in the corridor, thirty-nine showers are empty, and all doors have the same key.

**What people saw.** Tinybird runs the database ClickHouse for its customers. From a certain number of queries a second on, one cluster got slow, and the processor was at less than 20 %. Memory and disks looked fine too. It took them about a year, with several quick fixes in between [[18]](#r18). (The post is dated April 2025, but it calls ClickHouse 23.10 "slated for November 2nd", so its story ends in the autumn of 2023.)

**What happened inside.** ClickHouse keeps settings in an object called `Context`. A query has one, and each part of a query with settings of its own gets another one. All of these objects, and the global one behind them, used **the same mutex**, even for things that belonged to a single query. Many short queries with many parts meant many more visits to one lock.

**How they found it.** There was a counter of how often somebody waited for this lock, but none for how long. In the end they printed what every thread was doing at that moment, and many stood at the same place. Then they added a measurement of the waiting time and built a small test that showed the problem.

![Before, on the left, three queries and the global object all point to one hook, and the processor is at 20 percent. After, on the right, each query has a hook of its own and the global object has one, and the processor is at 60 percent](./figures/clickhouse.svg)

*Figure 21: Before the change a thread that only touched its own query stood in line with all others. The values are those of the test with 500 queries at the same time.*

**What was changed.** One read-write lock for the global object, one for each `Context`, and no lock where a value is set only once. They also added clang's annotations of [LS-24](#ls-24), so that the compiler checks the new rules.

| Test with 1,000 example queries | One mutex | A lock per `Context` | A lock per `Context` |
|---|---:|---:|---:|
| Queries at the same time | 500 | 500 | 1,000 |
| Queries a second | about 200 | about 600 | about 1,000 |
| Processor in use | about 20 % | about 60 % | about 100 % |
| Half of the queries took | at least 1 s | about 0.6 s | 0.033 s |
| Slowest query | about 75 s | about 6 s | about 4 s |

The post doesn't say why half of the queries got so much faster when twice as many ran at once. It also says that these are only tests, and that nobody there expects five times the speed in production.

**The lesson**: a processor at 20 % and slow answers at the same time are the picture of a queue at a lock. Waiting threads use no processor, so the usual graphs show an idle machine. Measure how long threads wait for each lock before you need it. **In the hostel**: the water was never short. Everybody was waiting for the same key.

Sources: [[18]](#r18)

# Build your own
You build the hostel's lock in C, from the sign on the door to the three-state mutex, and then you break it. You need Python 3.9 or newer and a C compiler, the program that turns C into machine code. It's called `cc`. On a Mac `xcode-select --install` brings it, on Debian or Ubuntu the package `build-essential`. Put all files of this part into one folder and call the commands there. Steps 1 and 2 run on every Mac and Linux computer. Steps 3 and 4 need macOS 14.4 or newer, or Linux, whose half hasn't been tried here.

<a id="by-30"></a>
## `BY-30` A Mutex in Three Steps
<!-- Build Your Own | From the sign to the red tag | A flag, an exchange, and a dozen lines with a porter -->
All programs are started the same way: `run.py` compiles the file and runs it. The line with `SDK` helps on a Mac on which macOS was updated and the compiler wasn't. If the folder doesn't exist on your computer, it does nothing.

```python
"""Compiles a C program and runs it. Run: python3 run.py step1.c [arguments]"""
import os, pathlib, subprocess, sys, tempfile

SDK = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"      # only for Macs whose compiler is older than macOS
if os.path.isdir(SDK): os.environ["SDKROOT"] = SDK

def run(source, *arguments, options=("-O2",), seconds=60):
    with tempfile.TemporaryDirectory() as folder:
        program = os.path.join(folder, "program")
        if subprocess.run(["cc", *options, "-pthread", "-o", program, str(source)]).returncode:
            sys.exit("The compiler refused it.")
        return subprocess.run([program, *arguments], timeout=seconds).returncode

if __name__ == "__main__":
    here = pathlib.Path(__file__).resolve().parent
    if len(sys.argv) < 2 or sys.argv[1] not in ("step1.c", "step2.c", "step3.c", "step4.c", "exercise2.c"):
        sys.exit("Name a program: step1.c, step2.c, step3.c, step4.c or exercise2.c")
    sys.exit(run(here / sys.argv[1], *sys.argv[2:]))
```

**Step 1: a sign.** Two threads, a flag, and a counter of how many are inside. `_Atomic` in C marks a variable whose single reads and writes can't be interrupted, and `pthread_create` starts a thread. The program stops when it has seen two at once, or after 2 seconds.

```c
// Step 1: a sign on the door. Rahel and Timur both write bookings.
#include <pthread.h>
#include <stdatomic.h>
#include <stdint.h>
#include <stdio.h>
#include <time.h>

static _Atomic uint32_t sign;                  // 0 free, 1 occupied
static atomic_int inside, most;                // how many are in the section
static long booked;                            // what the lock has to guard

static void enter(void) {
    while (atomic_load(&sign) == 1) { }        // read: is it free?
    atomic_store(&sign, 1);                    // write: now it's occupied
}
static void leave(void) { atomic_store(&sign, 0); }

static void *guest(void *unused) {
    time_t end = time(NULL) + 2;               // gives up after 2 seconds
    while (atomic_load(&most) < 2 && time(NULL) < end)
        for (int i = 0; i < 100000; i++) {
            enter();
            int now = atomic_fetch_add(&inside, 1) + 1;
            if (now > atomic_load(&most)) atomic_store(&most, now);
            booked = booked + 1;
            atomic_fetch_sub(&inside, 1);
            leave();
        }
    return unused;
}

int main(void) {
    pthread_t rahel, timur;
    pthread_create(&rahel, NULL, guest, NULL);
    pthread_create(&timur, NULL, guest, NULL);
    pthread_join(rahel, NULL);
    pthread_join(timur, NULL);
    printf("most guests in the shower at once: %d\n", atomic_load(&most));
}
```

```text
$ python3 run.py step1.c
most guests in the shower at once: 2
```

Every single access here is atomic, and it still doesn't help. The loop reads in one step and `atomic_store` writes in another one.

**Step 2: a key.** The loop now *takes* the key, with an exchange. If a 1 comes back, somebody else has it, and writing a 1 over a 1 has changed nothing.

```c
// Step 2: a key on a hook. Looking and taking are one movement.
#include <pthread.h>
#include <stdatomic.h>
#include <stdint.h>
#include <stdio.h>

static _Atomic uint32_t hook;                  // 0 the key hangs there, 1 it's gone
static long booked;

static void lock(void)   { while (atomic_exchange(&hook, 1) == 1) { } }
static void unlock(void) { atomic_store(&hook, 0); }

static void *guest(void *unused) {
    for (int i = 0; i < 200000; i++) {
        lock();
        booked = booked + 1;                   // read, add, write: safe now
        unlock();
    }
    return unused;
}

int main(void) {
    pthread_t rahel, timur;
    pthread_create(&rahel, NULL, guest, NULL);
    pthread_create(&timur, NULL, guest, NULL);
    pthread_join(rahel, NULL);
    pthread_join(timur, NULL);
    printf("booked %ld of 400000\n", booked);
}
```

```text
$ python3 run.py step2.c
booked 400000 of 400000
```

`booked = booked + 1` is an ordinary variable without any protection of its own, and not one of 400,000 is lost. This is a complete **spin lock**. Its weakness is the empty pair of braces: that's a core at full power, staring at a hook.

**Step 3: a porter and a red tag.** Now you need two files that you've seen already: `porter.h` from [KW-15](#kw-15) and `mutex.h` from [LW-13](#lw-13). The program uses them for the real example, two numbers with one rule.

```c
// Step 3: the three-state mutex guards two numbers that belong together.
#include <pthread.h>
#include <stdio.h>
#include "mutex.h"

static struct { mutex m; long free, booked; } night = {.free = 400000};   // m guards free and booked

static void *guest(void *rounds) {
    for (long i = 0; i < (long)rounds; i++) {
        lock(&night.m);
        if (night.free > 0) { night.free--; night.booked++; }
        unlock(&night.m);
    }
    return NULL;
}

int main(void) {
    for (long n = 1; n <= 4; n *= 4) {         // 1 thread, then 4
        night.free = 400000; night.booked = 0; trips = 0;
        pthread_t t[4];
        for (long i = 0; i < n; i++) pthread_create(&t[i], NULL, guest, (void *)(400000 / n));
        for (long i = 0; i < n; i++) pthread_join(t[i], NULL);
        printf("%ld thread%s free %ld, booked %ld, word %u, trips to the porter: %s\n", n, n > 1 ? "s:" : ": ",
               night.free, night.booked, night.m.word, trips ? "some" : "none");
    }
}
```

```text
$ python3 run.py step3.c
1 thread:  free 0, booked 400000, word 0, trips to the porter: none
4 threads: free 0, booked 400000, word 0, trips to the porter: some
```

One thread alone never went down the stairs, in 400,000 bookings. Four threads did, and how often is different each time, so the program only says "some". The word is 0 at the end: whoever was last has hung the key back with a white tag. Clang's search for races (`cc -fsanitize=thread`) names `booked` in step 1 and finds nothing in steps 2 and 3.

<a id="by-31"></a>
## `BY-31` Break It: the Forgotten Sleeper
<!-- Build Your Own |  | Take the second look away, and catch the thread that sleeps for ever -->
Now play Timur's tea. This program doesn't hope for the bad moment, it waits for it: Rahel hangs the key back exactly while Timur is on the stairs. From `mutex.h` and `porter.h` it uses `lock`, `unlock` and `sleep_if`. When `sleep_if` gives up after its time limit, it returns a number below 0, and the C library's variable `errno` says why: `ETIMEDOUT`.

```c
// Step 4: take the porter's second look away, and let Timur fetch a tea on his way down.
#include <pthread.h>
#include <stdio.h>
#include <string.h>
#include "mutex.h"

static mutex m;
static atomic_int stage;                       // 1 Rahel is in, 2 Timur has turned the tag, 3 Rahel is gone
static int second_look;
static void wait_for(int s) { while (atomic_load(&stage) < s) { } }

static void *timur(void *unused) {
    wait_for(1);
    while (atomic_exchange(&m.word, 2) != 0) {
        atomic_store(&stage, 2);               // on the stairs, and there's tea in the kitchen
        wait_for(3);
        uint32_t expected = second_look ? 2 : atomic_load(&m.word);   // the bug: it agrees with whatever is there
        if (sleep_if(&m.word, expected, 2000000000) < 0 && errno == ETIMEDOUT) {
            printf("Timur slept for 2 seconds, and the word is %u. It hangs.\n", atomic_load(&m.word));
            return unused;
        }
        puts("The porter looks at the hook and sends Timur up again.");
    }
    puts("Timur has the key.");
    unlock(&m);
    return unused;
}

int main(int argc, char **argv) {
    second_look = !(argc > 1 && !strcmp(argv[1], "nolook"));
    pthread_t t;
    pthread_create(&t, NULL, timur, NULL);
    lock(&m);
    atomic_store(&stage, 1);
    wait_for(2);
    unlock(&m);                                // sees the red tag, wakes: nobody sleeps yet
    puts("Rahel hung the key back and called the porter.");
    fflush(stdout);
    atomic_store(&stage, 3);
    pthread_join(t, NULL);
}
```

First with the second look, then without it:

```text
$ python3 run.py step4.c
Rahel hung the key back and called the porter.
The porter looks at the hook and sends Timur up again.
Timur has the key.
```

```text
$ python3 run.py step4.c nolook
Rahel hung the key back and called the porter.
Timur slept for 2 seconds, and the word is 0. It hangs.
```

The mistake is one line: instead of the value that Timur **saw**, he passes the value that's there **now**. The kernel compares it with the word, finds that they agree, and lets him sleep. It looks like more care, and it switches the protection off. The time limit of 2 seconds is only there so that the program ends. With `lock()` it would hang until you stop it.

**The same with a proof.** `orders.py` finds this accident without any luck, and two others. Its heart is the function that lists what can happen next:

```python
def moves(kind, state):
    """All next states: what one guest does in one step that nobody can interrupt."""
    word, guests = state
    for i, (at, left) in enumerate(guests):
        def go(new_word, new_at, left=left, others=guests):
            after = list(others); after[i] = (new_at, left)
            return new_word, tuple(after)
        who = NAMES[i]
        if at == "outside" and left:
            if kind == "sign": yield f"{who} reads {word}", go(word, "saw free") if word == 0 else state
            elif word == 0:    yield f"{who}: 0 -> 1, has the key", go(1, "inside")
            else:              yield f"{who} sees {word}, not free", go(word, "marks")
        elif at == "saw free": yield f"{who} writes 1, goes in", go(1, "inside")
        elif at == "marks":
            if word == 0:      yield f"{who}: 0 -> 2, has the key", go(2, "inside")
            else:              yield f"{who}: {word} -> 2, goes down", go(2, "stairs")
        elif at == "stairs":
            if word == 2 or kind == "nolook": yield f"{who} falls asleep, the word is {word}", go(word, "asleep")
            else:              yield f"{who} is sent up again, the word is {word}", go(word, "marks")
        elif at == "inside" and kind == "sign": yield f"{who} writes 0, goes home", go(0, "outside", left - 1)
        elif at == "inside" and kind == "peek": yield f"{who} reads {word}", go(word, f"read {word}")
        elif at in ("inside", "read 1", "read 2"):
            seen = word if at == "inside" else int(at[-1])
            yield f"{who}: {word} -> 0", go(0, "calls" if seen == 2 else "outside", left - (seen != 2))
        elif at == "calls":
            home = go(word, "outside", left - 1)[1]
            sleepers = [j for j, (other, _) in enumerate(home) if other == "asleep"]
            if not sleepers: yield f"{who} calls, nobody sleeps", (word, home)
            for j in sleepers:                               # the porter may wake any of them
                woken = list(home); woken[j] = ("outside" if kind == "one" else "marks", home[j][1])
                yield f"{who} calls, {NAMES[j]} wakes up", (word, tuple(woken))

def verdict(state):
    inside = sum(at in ("inside", "read 1", "read 2") for at, _ in state[1])
    return "two inside" if inside > 1 else None
```

The search around it takes 30 more lines. Take the whole file from the folder: [build/orders.py](./build/orders.py). Its commands and outputs are in [LW-14](#lw-14).

<a id="by-32"></a>
## `BY-32` Exercises
<!-- Build Your Own |  | Four tasks, from a sum to a proof, with complete answers -->
**1. Does one lock carry it?** (easy) A lock is held for 20 µs, and 30,000 requests a second need it, on a computer with 8 cores. Does it work? And with twice as many requests?

<details><summary>Answer</summary>

```python
"""Exercise 1: does one lock carry the load? Run: python3 exercise1.py"""
def share(per_second, section_us): return per_second * section_us / 1_000_000
for rate in (30_000, 60_000):
    busy = share(rate, 20)
    print(f"{rate:,} a second, 20 us each: the lock is wanted {busy:.0%} of the time" + (": it can't keep up" if busy >= 1 else ""))
print(f"the most it can carry: {1_000_000 // 20:,} a second, however many cores there are")
```

```text
$ python3 exercise1.py
30,000 a second, 20 us each: the lock is wanted 60% of the time
60,000 a second, 20 us each: the lock is wanted 120% of the time: it can't keep up
the most it can carry: 50,000 a second, however many cores there are
```

At 60 % the lock carries it, but there's a queue already, because requests don't come evenly. At 120 % no number of cores helps: each second brings 0.2 seconds of work that nobody can do. Shorten the stay, or split the data over several locks.

</details>

**2. A lock with a time limit** (medium). Write `lock_within(mutex, ns)`, which gives up after a while. Watch out for two things: a thread can be woken several times, and it mustn't lose a wake-up that was meant for it.

<details><summary>Answer</summary>

```c
// Exercise 2: a lock with a time limit. Returns 1 with the key, 0 if it took too long.
#include <pthread.h>
#include <stdio.h>
#include <time.h>
#include "mutex.h"

static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }

static int lock_within(mutex *m, double ns) {
    uint32_t seen = 0;
    if (atomic_compare_exchange_strong(&m->word, &seen, 1)) return 1;
    for (double end = now() + ns; atomic_exchange(&m->word, 2) != 0; ) {
        double left = end - now();                 // what's left, not the whole time again
        if (left < 1) return 0;                    // the tag stays red: at worst one call for nothing
        sleep_if(&m->word, 2, (uint64_t)left);
    }
    return 1;
}

int main(void) {
    static mutex m;
    printf("free: %d\n", lock_within(&m, 5e7));
    double start = now();
    int got_it = lock_within(&m, 5e7);
    printf("taken: %d, waited at least 50 ms: %s\n", got_it, now() - start >= 5e7 ? "yes" : "no");
    unlock(&m);
    printf("free again: %d\n", lock_within(&m, 5e7));
}
```

```text
$ python3 run.py exercise2.c
free: 1
taken: 0, waited at least 50 ms: yes
free again: 1
```

The order in the loop matters. After each return it first tries to take the key and only then looks at the clock. If it gave up without trying, the call that woke it would be lost, and another sleeper might never be woken.

</details>

**3. Pay outside the lock** (medium). Repair the website of [US-10](#us-10): 60 guests want 40 beds, a payment takes 50 ms, and every tenth guest can't pay.

<details><summary>Answer</summary>

```python
"""Exercise 3: the payment happens outside the lock, and no bed is sold twice. Run: python3 exercise3.py"""
import threading, time

class Night:
    def __init__(self, beds): self.mu, self.beds, self.free, self.held, self.booked = threading.Lock(), beds, beds, 0, 0

    def check(self): assert self.free + self.held + self.booked == self.beds and self.free >= 0

    def book(self, pay):
        with self.mu:
            if self.free == 0: return "full"
            self.free -= 1; self.held += 1; self.check()     # put a bed aside
        paid = False
        try: paid = pay()                                    # slow, and nobody waits for it
        finally:
            with self.mu:                                    # also if pay() raises an error
                self.held -= 1
                if paid: self.booked += 1
                else: self.free += 1
                self.check()
        return "booked" if paid else "not paid"

if __name__ == "__main__":
    def pay(works): time.sleep(0.05); return works
    night, answers = Night(40), []
    guests = [threading.Thread(target=lambda n=n: answers.append(night.book(lambda: pay(n % 10 != 0)))) for n in range(60)]
    start = time.perf_counter()
    for guest in guests: guest.start()
    for guest in guests: guest.join()
    seconds = time.perf_counter() - start
    assert len(answers) == 60 and night.held == 0 and night.booked == answers.count("booked") <= 40
    print("60 guests, 40 beds, held at the end:", night.held)
    print("faster than one payment after the other (at least 40 x 0.05 = 2 s):", seconds < 2)
```

```text
$ python3 exercise3.py
60 guests, 40 beds, held at the end: 0
faster than one payment after the other (at least 40 x 0.05 = 2 s): True
```

The rule now has three parts, `free + held + booked`, and `check` tests it every time the key is about to be hung back. How many are booked in the end differs from run to run: a bed that's given back only helps guests who come after that. Here an error in `pay` counts as "not paid", which is only right if the payment service surely took no money. A real system keeps the bed held in that case and asks, and since its numbers lie in a database, it adds a time limit to each held bed for the case of a crash.

</details>

**4. Call first, then hang it back** (hard). Somebody turns the two steps of `unlock` around: first wake a sleeper, always, and then write the 0. Nobody is forgotten that way, they say, because the porter is called every time. Is that true? Prove it, or find the order that breaks it.

<details><summary>Answer</summary>

```python
"""Exercise 4: always call the porter, and hang the key back afterwards. Run: python3 exercise4.py"""
import orders

normal = orders.moves
def moves(kind, state):
    word, guests = state
    def after(i, new_word, at, left, woken=None):
        line = list(guests); line[i] = (at, left)
        if woken is not None: line[woken] = ("marks", guests[woken][1])
        return new_word, tuple(line)
    for i, (at, left) in enumerate(guests):
        if at == "inside":                                  # still has the key, and calls already
            sleepers = [j for j, (where, _) in enumerate(guests) if where == "asleep"]
            if not sleepers: yield f"{orders.NAMES[i]} calls, nobody sleeps", after(i, word, "calls", left)
            for j in sleepers: yield f"{orders.NAMES[i]} calls, {orders.NAMES[j]} wakes up", after(i, word, "calls", left, j)
        elif at == "calls": yield f"{orders.NAMES[i]}: {word} -> 0", after(i, 0, "outside", left - 1)
        else:
            alone = (word, tuple(g if j == i else ("outside", 0) if g[0] != "asleep" else g for j, g in enumerate(guests)))
            for what, new in normal(kind, alone): yield what, after(i, new[0], *new[1][i])

orders.moves = moves
problem, story = orders.search("mutex", 2, 1)[2:]
print("call first, then hang it back:", problem)
for number, what in enumerate(story, 1): print(f"  {number:2}  {what}")
```

```text
$ python3 exercise4.py
call first, then hang it back: sleeps for ever
   1  Rahel: 0 -> 1, has the key
   2  Rahel calls, nobody sleeps
   3  Timur sees 1, not free
   4  Timur: 1 -> 2, goes down
   5  Timur falls asleep, the word is 2
   6  Rahel: 2 -> 0
```

It breaks with two guests. Rahel's call comes while she still has the key. Timur turns the tag and goes to sleep after it, and the porter's second look says 2, quite rightly. Then she hangs the key back and tells nobody. So the order in `unlock` isn't a matter of taste: **first the word, then the call.** Then everybody who comes too late for the call finds the key on the hook.

</details>

The programs beside this page print the other tables and measurements: `forgot.py`, `slowday.py`, `spinwait.py`, `timeline.py`, `asm.py`, `relaxed.py`, `alone.py`, `crowd.py`, `bytes.py`, `mark.py` and `guarded.py`.

# Reference
What people get wrong, the four sums, every word with its picture, and the sources.

<a id="rf-33"></a>
## `RF-33` Common Mistakes & Formulas
<!-- Reference | Look it up | What people believe about locks, what's true, and the four sums -->
| People say | What's true |
|---|---|
| "Locks are slow." | A free one costs 10.5 ns here. Waiting is slow, and long sections make waiting ([LC-19](#lc-19), [LC-21](#lc-21)) |
| "The mutex protects the data." | It protects nothing by itself. It works if everybody who touches the data takes the same key ([US-06](#us-06)) |
| "Reading doesn't need the lock." | It does if others write. You can see half of a change, or a value that's out of date ([MO-16](#mo-16)) |
| "My flag is atomic, so it's a lock." | Reading and writing it are two steps. Taking must be one ([LW-12](#lw-12)) |
| "I tested it with two threads for an hour." | One of the three broken locks here can't fail with two threads at all ([LW-14](#lw-14)) |
| "Who waits longest gets it next." | Most locks promise no order ([WG-18](#wg-18)) |
| "More locks are safer." | Two locks taken in different orders can wait for each other for ever ([US-06](#us-06)) |
| "I was woken, so I have the lock." | It means "look again" ([KW-15](#kw-15)) |
| "More threads get more done." | Not at a busy lock. Eight did about as much as one here ([LC-20](#lc-20)) |
| "The processor is idle, so it isn't the program." | Threads that wait for a lock use no processor ([RC-29](#rc-29)) |

| Question | Formula | Example |
|---|---|---|
| The most that one lock carries | `1 / (S + H)`, S inside, H from owner to owner | 1 / (2 µs + 2 µs) = 250,000 a second |
| How busy is it? | rate × S | 30,000/s × 20 µs = 60 % |
| Threads that a call keeps busy | rate × its time | 50/s × 0.5 s = 25 |
| Until all threads are stuck | threads / (arrivals − 1/S) | 200 / (50 − 2) = 4.2 s |

<a id="rf-34"></a>
## `RF-34` Glossary
<!-- Reference |  | Every term with its picture from the hostel -->
| Term | Meaning | In the hostel |
|---|---|---|
| **Acquire, release** | the order of memory at taking and giving back | come in after the key, clean up before you hang it back |
| **Atomic** | can't be interrupted by another thread | one movement of the hand |
| **Barging** | overtaking a woken thread | Cosmin and the slippers |
| **Compare-and-swap** | write only if the old value is still there | take the key only if it hangs there |
| **Contention** | several threads want one lock | a queue in the corridor |
| **Critical section** | the steps between lock and unlock | the shower |
| **Fast path, slow path** | without and with the kernel | the hook, the stairs |
| **Futex** | the kernel's "sleep if the word is still this" | Florentin's second look |
| **Hand-off** | the lock goes directly to the next one | the key goes into Timur's hand |
| **Lost wake-up** | the call comes before the sleep | Timur's tea |
| **Mark word** | the first 8 bytes of a Java object | a hook on every thing in the house |
| **Monitor** | Java's lock with owner and list | Florentin's book for one key |
| **Parking lot** | one table of sleepers for all locks | one bench for the whole house |
| **Poisoned** | a lock whose owner failed inside | a note on the door: "something happened here" |
| **Spinning** | looking again and again | staring at the hook |
| **Starvation** | somebody never gets their turn | always too late with the slippers |

<a id="rf-35"></a>
## `RF-35` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Python 3.14, `threading`, "Lock Objects" [link](https://docs.python.org/3.14/library/threading.html) | `read` |
| <a id="r2"></a>2 | POSIX.1-2024, `pthread_mutex_lock` [link](https://pubs.opengroup.org/onlinepubs/9799919799/functions/pthread_mutex_lock.html) | `read` |
| <a id="r3"></a>3 | Rust 1.101, `std::sync::Mutex` [link](https://doc.rust-lang.org/1.101.0/std/sync/struct.Mutex.html) | `read` |
| <a id="r4"></a>4 | Rust 1.101, source of the futex mutex [link](https://raw.githubusercontent.com/rust-lang/rust/1.101.0/library/std/src/sys/sync/mutex/futex.rs) | `read` |
| <a id="r5"></a>5 | Filip Pizlo, "Locking in WebKit", May 6, 2016 [link](https://webkit.org/blog/6161/locking-in-webkit/) | `read` |
| <a id="r6"></a>6 | Ulrich Drepper, "Futexes Are Tricky", version of November 5, 2011 [link](https://www.akkadia.org/drepper/futex.pdf) | `read` |
| <a id="r7"></a>7 | Linux manual, `FUTEX_WAIT` [link](https://man7.org/linux/man-pages/man2/FUTEX_WAIT.2const.html) | `read` |
| <a id="r8"></a>8 | Apple, `os_sync_wait_on_address.h` with its documentation, also in the SDK of macOS 27.3 [link](https://raw.githubusercontent.com/apple-oss-distributions/libplatform/2512ffd8bb5c6caff3c8ea83331ab8a0adc820c3/include/os/os_sync_wait_on_address.h) | `read` |
| <a id="r9"></a>9 | glibc 2.42, `lowlevellock.h` [link](https://raw.githubusercontent.com/bminor/glibc/glibc-2.42/sysdeps/nptl/lowlevellock.h) | `read` |
| <a id="r10"></a>10 | POSIX.1-2024, `pthread_mutex_destroy`, "Destroying Mutexes" [link](https://pubs.opengroup.org/onlinepubs/9799919799/functions/pthread_mutex_destroy.html) | `read` |
| <a id="r11"></a>11 | Linux 3.14, `kernel/futex.c`, with the comment about the barriers [link](https://raw.githubusercontent.com/torvalds/linux/v3.14/kernel/futex.c) | `read` |
| <a id="r12"></a>12 | Catalin Marinas, "futex: Ensure get_futex_key_refs() always implies a barrier", Linux commit 76835b0ebf8, October 17, 2014 [link](https://github.com/torvalds/linux/commit/76835b0ebf8a7fe85beb03c75121419a7dec52f0.patch) | `read` |
| <a id="r13"></a>13 | Gil Tene, "Linux futex_wait() bug", mailing list mechanical-sympathy, May 13, 2015 [link](https://groups.google.com/g/mechanical-sympathy/c/QbmpZxp6C64) | `read` |
| <a id="r14"></a>14 | Russ Cox, Go issue 13086, October 28, 2015 [link](https://github.com/golang/go/issues/13086) | `read` |
| <a id="r15"></a>15 | Dmitry Vyukov, "sync: make Mutex more fair", Go commit 0556e26273f, December 13, 2016 [link](https://github.com/golang/go/commit/0556e26273f704db73df9e7c4c3d2e8434dec7be.patch) | `read` |
| <a id="r16"></a>16 | Go 1.27.5, `internal/sync/mutex.go` [link](https://raw.githubusercontent.com/golang/go/go1.27.5/src/internal/sync/mutex.go) | `read` |
| <a id="r17"></a>17 | WebKit, `wtf/Lock.h`, as of December 2026 [link](https://raw.githubusercontent.com/WebKit/WebKit/4e15301f78c2e0947a6e19bd9b3bff766647e537/Source/WTF/wtf/Lock.h) | `read` |
| <a id="r18"></a>18 | Jordi Villar, "Resolving a year-long ClickHouse lock contention", Tinybird, April 24, 2025 [link](https://www.tinybird.co/blog/clickhouse-lock-contention) | `read` |
| <a id="r19"></a>19 | Boyd-Wickizer, Kaashoek, Morris, Zeldovich, "Non-scalable locks are dangerous", Linux Symposium 2012 [link](https://pdos.csail.mit.edu/papers/linux:lock.pdf) | `read` |
| <a id="r20"></a>20 | Apple, libpthread, `types_internal.h` [link](https://raw.githubusercontent.com/apple-oss-distributions/libpthread/42d026df5b07825070f60134b980a1ec2552dfee/src/types_internal.h) | `read` |
| <a id="r21"></a>21 | glibc 2.42, `struct_mutex.h` for x86 [link](https://raw.githubusercontent.com/bminor/glibc/glibc-2.42/sysdeps/x86/nptl/bits/struct_mutex.h) | `read` |
| <a id="r22"></a>22 | OpenJDK 26, `markWord.hpp` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/hotspot/share/oops/markWord.hpp) | `read` |
| <a id="r23"></a>23 | Clang, "Thread Safety Analysis" [link](https://clang.llvm.org/docs/ThreadSafetyAnalysis.html) | `read` |
| <a id="r24"></a>24 | Linux manual, `pthread_mutexattr_setrobust` [link](https://man7.org/linux/man-pages/man3/pthread_mutexattr_setrobust.3.html) | `read` |
| <a id="r25"></a>25 | Edsger W. Dijkstra, "Cooperating Sequential Processes", EWD 123 [link](https://www.cs.utexas.edu/~EWD/transcriptions/EWD01xx/EWD123.html) | `read` |
| <a id="r26"></a>26 | Arpad Borsos, "A locking war story", Sentry, May 16, 2023 [link](https://blog.sentry.io/locking-war-story/) | `read` |
| <a id="r27"></a>27 | Apple, libplatform, `lock.c` with `os_unfair_lock` [link](https://raw.githubusercontent.com/apple-oss-distributions/libplatform/2512ffd8bb5c6caff3c8ea83331ab8a0adc820c3/src/os/lock.c) | `read` |
| <a id="r28"></a>28 | Sewell, Sarkar, Owens, Zappa Nardelli, Myreen, "x86-TSO: A Rigorous and Usable Programmer's Model for x86 Multiprocessors", Communications of the ACM, 2010 [link](https://www.cl.cam.ac.uk/~pes20/weakmemory/cacm.pdf) | `read` |
| <a id="r29"></a>29 | C23, working draft N3220, 5.1.2.5 and 7.17.3 [link](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf) | `read` |
| <a id="r30"></a>30 | Go 1.9 release notes, part "sync" [link](https://raw.githubusercontent.com/golang/go/go1.9/doc/go1.9.html) | `read` |
| <a id="r31"></a>31 | OpenJDK 26, `globals.hpp`, `GuaranteedAsyncDeflationInterval` and `AsyncDeflationInterval` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/hotspot/share/runtime/globals.hpp) | `read` |
