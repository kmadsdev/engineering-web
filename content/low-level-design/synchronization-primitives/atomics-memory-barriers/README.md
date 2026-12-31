<!-- HP-05.90 | deep | M -->
# Atomics & Memory Barriers
`HP-05.90` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Synchronization Primitives · about 54 minutes

An atomic number is one that several threads can change at the same time without losing a change. A memory barrier says what else has to be finished before that change, or may only begin after it. They sit in every lock, every shared pointer and every kernel. After this page you can explain at dinner why the last one out has to look round, choose the weakest order that's still right for a counter, a flag and a reference count, read the instructions that ARM and x86-64 make of it, and find a missing order by running a program.

**Needs**: [Race Conditions & Critical Sections](../../concurrency-basics/race-conditions-critical-sections/README.md), [Memory Models & Happens-Before](../../concurrency-basics/memory-models-happens-before/README.md). **Leads to**: [Mutex](../mutex/README.md), [Lock-Free Data Structures](../lock-free-data-structures/README.md), [Reference Counting](../../../languages-compilers/runtime-memory/reference-counting/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Three Boards at the Door</a></td><td>Why three boards with one number each need three different rules</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Iron on the Table</a></td><td>How a room is given away with a hot iron in it, although the number on the board was right</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Finish First, Look Afterwards</a></td><td>The two rules that make the third board safe, and why each of them fails alone</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Boards to the Computer</a></td><td>The words of the page, where the picture ends, and the whole idea in one breath</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- The Words -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Words</h3>
    <h8>What you can ask for</h8></td>
    <td nowrap><code>WO-05</code></td><td><a href="#wo-05">Five Words for the Order</a></td><td>How to say in C, C++, Rust, Java and Go which order an operation needs</td></tr>
    <tr><td nowrap><code>WO-06</code></td><td><a href="#wo-06">What a Barrier Holds Back</a></td><td>Which reads and writes may cross which word, and in which direction</td></tr>
    <!-- Patterns -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Patterns</h3>
    <h8>One board after the other</h8></td>
    <td nowrap><code>PA-07</code></td><td><a href="#pa-07">A Counter Nobody Waits For</a></td><td>When relaxed is enough for a counter, and at which moment it stops being enough</td></tr>
    <tr><td nowrap><code>PA-08</code></td><td><a href="#pa-08">The Sign and the Door</a></td><td>Why the same flag needs relaxed as a stop sign and release and acquire as a door</td></tr>
    <tr><td nowrap><code>PA-09</code></td><td><a href="#pa-09">The Last One Out</a></td><td>Up with relaxed, down with release, and one acquire at the end</td></tr>
    <tr><td nowrap><code>PA-10</code></td><td><a href="#pa-10">The Sequence Lock</a></td><td>How readers copy a whole board that somebody rewrites, without ever stopping the writer</td></tr>
    <tr><td nowrap><code>PA-11</code></td><td><a href="#pa-11">Which Word When</a></td><td>The weakest order that is right for each use, and when it pays to look for it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 23 minutes</td></tr>
    <!-- Machine Code -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Machine Code</h3>
    <h8>What each word becomes</h8></td>
    <td nowrap><code>MC-12</code></td><td><a href="#mc-12">One Word, Three Processors</a></td><td>Which instructions stand behind each word on old ARM, new ARM and x86-64</td></tr>
    <tr><td nowrap><code>MC-13</code></td><td><a href="#mc-13">Doors That Open One Way</a></td><td>What ldar, ldapr and stlr hold back, and the one pair in which they differ</td></tr>
    <tr><td nowrap><code>MC-14</code></td><td><a href="#mc-14">Barriers Without a Number</a></td><td>What dmb does, when a barrier needs no instruction, and why each one gets a comment</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>Friday again</h8></td>
    <td nowrap><code>SM-15</code></td><td><a href="#sm-15">The Last Two, Step by Step</a></td><td>How a write lands in memory that has just been given away, nanosecond by nanosecond</td></tr>
    <!-- Finding It -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Finding It</h3>
    <h8>Run it, then try all orders</h8></td>
    <td nowrap><code>FW-16</code></td><td><a href="#fw-16">Finding the Wrong Word</a></td><td>How often a real ARM processor shows the mistake, and what to do when it never does</td></tr>
    <tr><td nowrap><code>SQ-17</code></td><td><a href="#sq-17">The Four Barriers of a Sequence Lock</a></td><td>Where the barriers of a sequence lock stand, and how each missing one shows itself</td></tr>
    <!-- The Price -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>The Price</h3>
    <h8>Alone and in a crowd</h8></td>
    <td nowrap><code>CO-18</code></td><td><a href="#co-18">What Each Word Costs</a></td><td>What each word costs in nanoseconds, for one thread and for up to eight</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>One word missing</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Rust's Arc, 2018: Alone With an Old Look</a></td><td>How a proof found a relaxed read that no test had caught</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Linux, 2019: The Second Rule Comes Later</a></td><td>What the kernel's reference counts promised before and after one added barrier</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">memory_order_consume: The Word Nobody Built</a></td><td>Why C++ had a sixth word for fifteen years, and what it means since C++26</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Four small programs</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">The Boards in Four Steps</a></td><td>A counter, a sign, a reference count and a sequence lock that you can break</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Three tasks from choosing a word to a second writer</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">Common Mistakes</a></td><td>What people get wrong about atomics and barriers, and the reason</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Glossary</a></td><td>The terms that Level 1 doesn't explain</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A club workshop with three small boards at its door. No computer needed.

<a id="id-01"></a>
## `ID-01` Three Boards at the Door
<!-- The Idea | A scene | Why three boards with one number each need three different rules -->
Eight people share a workshop. At its door hang three small boards.

- **Visitors.** Whoever lets a visitor in makes a mark. On Friday the club counts the marks for the town hall. Nobody ever asks which mark came first.
- **Closing!** A sign that somebody turns over in the evening. Whoever sees it stops working, one a little earlier, one a little later.
- **Inside.** The number of members who are still there. Whoever leaves makes it smaller by one. **The one who makes it zero is the last**: they shut the windows, turn off the light, lock up and hand the key to the sewing group, which has the room next.

![A door with three boards beside it: Visitors with tally marks in blue, a red sign Closing, and a yellow board Inside with the number 2. Kerem and Dorota stand in front of it](./figures/boards.svg)
*Figure 1: Three boards, each with one number. The third one decides who may close the room, and so it needs more than a right number.*

The first two boards are easy. It's enough that no mark gets lost and that everybody sees the sign before long. The third looks just as easy. It isn't, because two other things depend on its number: the room, and everything that lies in it.

<a id="id-02"></a>
## `ID-02` The Iron on the Table
<!-- The Idea |  | How a room is given away with a hot iron in it, although the number on the board was right -->
Friday, ten to six. Kerem and Dorota are the last two. Kerem carries a box to his car and passes the board on his way. He makes his mark now, since he's standing there anyway. His hot soldering iron still lies on the table. He'll put it away when he comes back, "it's only a second".

![Four pictures: Kerem changes the board from 2 to 1 and says he'll put the iron away in a second. Dorota changes 1 to 0 and says she's the last. The workshop is dark, with one red glowing point on the table. The sewing group spreads its cloth, and there is a burn mark](./figures/friday.svg)
*Figure 2: The number was right at every moment. Kerem's work came after his mark, and by then the room belonged to somebody else.*

Nobody miscounted. The board said 2, then 1, then 0. But Kerem's mark means more than "one less". To Dorota it means "Kerem is done here", and that wasn't true yet.

![A clay stand with a wire coil that holds a hot soldering iron, and a yellow sponge in front](./figures/soldering-stand.jpg)
*Figure 3: The stand in which a hot iron belongs. On Friday, Kerem's isn't in it when he makes his mark. Photo: Suyash Dwivedi, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Soldering_Iron_Stand_made_with_China_clay_-2_%28cropped%29.jpg). Scaled down.*

<a id="id-03"></a>
## `ID-03` Finish First, Look Afterwards
<!-- The Idea |  | The two rules that make the third board safe, and why each of them fails alone -->
So there's a first rule, for everybody: **finish your work before you make your mark.**

On Monday Kerem keeps it. It goes wrong all the same.

![Three pictures: Dorota looks round and sees the window shut. Then Kerem opens the window because of the smoke, puts his iron away and changes 2 to 1. Then Dorota changes 1 to 0 and says that she has looked already, while the window stands open](./figures/monday.svg)
*Figure 4: Dorota did look round, but too early. Between her look and her mark, Kerem had changed the room.*

Kerem did everything in the right order: window, iron, mark. He relied on the last one to shut what's open. Dorota had looked round while he was still working, and went by that old picture. Hence the second rule, for the last one: **look round after the zero, with fresh eyes.**

![Four pictures: Kerem puts the iron into its stand. Kerem changes 2 to 1. Dorota changes 1 to 0. Dorota looks round now, shuts the window, turns off the light and gives the key away](./figures/rules.svg)
*Figure 5: Finish, mark, mark, look. Everything Kerem did lies before his mark, and everything Dorota does as the last one lies after hers.*

The two rules belong together. With the first alone you get Monday's open window. With the second alone Friday goes wrong as before: Dorota looks round and sees an iron on a table, as on any other day. That it's hot, and that Kerem is coming back for it, doesn't show. The other two boards need neither of them, and it would be a waste to look round the whole workshop for each visitor's mark.

<a id="id-04"></a>
## `ID-04` From the Boards to the Computer
<!-- The Idea |  | The words of the page, where the picture ends, and the whole idea in one breath -->
A computer has several workers inside, called **cores**. Each runs a piece of a program at the same moment as the others. They share one memory, and the boards are numbers in it. The room is a piece of memory too: two cores write into it, and the one who finishes last hands it back, so that somebody else can use it.

![Two cores, Kerem's and Dorota's, both connected to the memory. In the memory: the yellow number Inside, 2, and below it the room, a piece of memory in orange. The next owner of the room waits on the right](./figures/computer.svg)
*Figure 6: The number and the room are two different places in memory. A change of the first says nothing about the second, unless the program asks for it.*

Why would a core make its mark before its work is finished? Because it's fast. A write into memory can take a hundred times as long as an addition, so the core sends it off and goes on with the next line. And it reads things early that it will probably need. That's Kerem on Friday and Dorota on Monday.

| Word | In the workshop | In plain words |
|---|---|---|
| **atomic** | a mark is made or not made, never half | a change that nobody can interrupt or lose |
| **relaxed** | the visitors' board | the number is right, and nothing is said about anything else |
| **release** | finish first, then make your mark | whoever sees this change *and then looks with acquire* also sees what I did before |
| **acquire** | make your mark, then look round | what I read from here on is fresh, at least as fresh as the change I just saw |
| **memory barrier** | "nothing of mine slips past my mark" | a rule that keeps work from being moved to the other side of this point |
| **reference count** | the board "Inside" | how many still use a piece of memory |
| **free** | give the key away | hand memory back, so that somebody else gets it |

**Where the picture stops being true.** Kerem remembers his iron. A core has no second thoughts: it has told everybody that it's gone, and its write still arrives, wherever that place belongs by now. And a person sees that a room is dark. A program that reads old memory gets a number that looks like any other.

**Where you've met it.** Your phone's apps count references all day: each picture on the screen knows how many parts of the app still use it. The visitors' board is a "views" counter. The sign is the *Cancel* button of a long download. And nearly every phone has a processor of the kind on which a forgotten rule can really show.

**In one breath.** Every shared number answers "how many?" correctly if it's atomic. Whether the work around it is finished is a second question, and you have to ask it: finish before you mark, look after you've marked. If nobody needs the answer, don't pay for it.

What are the words for these rules in a program, and which one does each board need?

# Level 2: How it works
The workshop becomes a program: eight threads instead of eight members, and a door that's passed millions of times a second. The rules stay the same.

- A **thread** is one of several workers of a program. Each runs its own lines, and all share the same memory.
- An **operation** here is one read (*load*), one write (*store*), or one change such as "add 1", which reads and writes in a single step.
- A **buffer** is a piece of memory that collects data before it goes somewhere else.
- The **compiler** turns the program into machine code, the simple instructions that a processor runs. It may move lines as well, as long as a single thread can't tell. For customers it's told to make the code fast (a *release build*), while somebody hunts for a bug it's told to leave everything in place.
- **Fence** is another word for a memory barrier that stands on a line of its own, without a number.
- The **kernel** is the inner part of an operating system, such as Linux. It uses everything on this page.

The example of the page is a log. Two threads, Kerem's and Dorota's, write lines of text into one buffer. The last one out saves the buffer to disk, if there's something new in it, and frees it:

```c
struct log {
    atomic_int inside;      /* how many threads still use it: starts at 2 */
    char       text[4096];
    atomic_int dirty;       /* 1: there's text that isn't saved yet */
};
```

![Two threads on the left, the three fields of struct log in the middle, the disk and the next owner on the right. Arrows with the numbers 1 to 5 show writing, setting dirty, leaving, saving and freeing](./figures/log.svg)
*Figure 7: The way of the log. Steps 1 to 3 are done by both threads, steps 4 and 5 only by the last one. Each arrow is drawn once.*

1. **Write.** Each thread fills its own half of `text`. The count doesn't keep two writers apart, so they mustn't share a line.
2. **Set `dirty` to 1.** Both may do it at the same time, so it's atomic too. Relaxed is enough, because the mark comes behind it.
3. **Leave**: make the mark on `inside`.
4. **The last one looks** at `dirty`, and saves the text if it's 1.
5. **The last one frees** the memory, and the next owner gets it.

## Reference buffer
| Parameter | Value | Origin |
|---|---|---|
| Members | 8 threads, 100,000 marks each on the visitors' board | set |
| Buffer | 4 KB of text = 32 lines of 128 bytes, and `dirty` behind it | set |
| Inside | 2 at the start: Kerem and Dorota | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. A nanosecond (ns), the unit of the later measurements, is a billionth of a second.

<a id="wo-05"></a>
## `WO-05` Five Words for the Order
<!-- The Words | What you can ask for | How to say in C, C++, Rust, Java and Go which order an operation needs -->
Every atomic operation answers "is this number right?". The second question, "and what about my other reads and writes?", is answered by a word that you add to it.

| Word in C and C++ | It promises | On which operations |
|---|---|---|
| `memory_order_relaxed` | this number only: no "add 1" is lost, and nobody sees the number jump back | all |
| `memory_order_release` | everything I did before is visible to whoever reads this value with acquire | stores and changes |
| `memory_order_acquire` | if I read what a release wrote, everything I do afterwards sees what that thread did before | loads and changes |
| `memory_order_acq_rel` | both, for one operation that reads and writes | changes |
| `memory_order_seq_cst` | a load is also an acquire, a store a release, a change both. And all operations with this word stand in one single order that every thread agrees on | all |

If you write no word, C and C++ take the last one. `atomic_fetch_add(&marks, 1)` is `seq_cst`, and only the longer form takes a word:

```c
atomic_fetch_add_explicit(&marks, 1, memory_order_relaxed);
```

**Release and acquire are a pair.** A release promises nothing to a thread that reads with `relaxed`, and an acquire gains nothing from a relaxed store. The pair works only on the *same* number, and only if the reader really sees the writer's value. Further "add" and "subtract" steps on the number don't break the pair: if ten threads make their marks with release, one after the other, whoever then reads the last value with acquire has the work of all ten behind them [[1]](#r1). A [mutex](../mutex/README.md#mo-16) is built from this pair: unlocking releases, locking acquires. Why that's enough for a whole program is told in [Memory Models & Happens-Before](../../concurrency-basics/memory-models-happens-before/README.md#hb-06).

Other languages offer the same choice, or none:

| Language | How you ask |
|---|---|
| Rust | `Ordering::Relaxed`, `Release`, `Acquire`, `AcqRel`, `SeqCst`. There's no default: you always have to write one [[3]](#r3) |
| Java | a field with the word `volatile` behaves like `seq_cst`. The class `VarHandle` offers weaker ways: `getOpaque` (roughly relaxed), `getAcquire`, `setRelease` [[4]](#r4) |
| Go | `sync/atomic` has a single order, that of `seq_cst` [[25]](#r25) |
| Python | the standard library has no atomic numbers and no words for the order. `n += 1` from several threads [can lose changes](../../concurrency-basics/race-conditions-critical-sections/README.md#sm-13): take a `threading.Lock` |

<a id="wo-06"></a>
## `WO-06` What a Barrier Holds Back
<!-- The Words |  | Which reads and writes may cross which word, and in which direction -->
Think of the operation as a doorstep. Work lies in front of it and behind it. Without a word, both kinds may cross in both directions, as long as they touch other numbers. Each word closes one direction.

![Four columns with a line across the middle, the atomic operation. Relaxed: arrows cross downwards and upwards. Release: work from above can't cross down, work from below may move up. Acquire: work from below can't move up, work from above may move down. Acquire and release: nothing crosses](./figures/doorstep.svg)
*Figure 8: Release keeps earlier work above the line. Acquire keeps later work below it. The other direction stays open for each of them.*

The open direction is intended. A release lets *later* work move up in front of it: if Kerem writes his shopping list before he makes his mark and not after, nobody is harmed. That's what makes the pair cheaper than a wall.

"Swap" means that another core sees the second operation happen before the first. A *load* is a read and a *store* is a write, so there are four pairs. The table says which word keeps each pair in order:

| First, then second | relaxed | first is an acquire | second is a release | both `seq_cst` |
|---|---|---|---|---|
| load, then load | may swap | **held** | (a load can't release) | held |
| load, then store | may swap | **held** | **held** | held |
| store, then store | may swap | (a store can't acquire) | **held** | held |
| store, then load | may swap | (a store can't acquire) | (a load can't release) | **held** |

A change such as "add 1" counts in both roles: its load can acquire, and its store can release.

The last row is the expensive one. "I've written, and only *then* do I look" is what no pair of release and acquire gives you. You need it when two threads each hang up their own sign and then look at the other's: "I'm using the drill. Is anybody else?" With release and acquire alone, both can miss each other's sign. [Memory Models](../../concurrency-basics/memory-models-happens-before/README.md#lt-17) counts how often that happens.

**A barrier can also stand alone.** `atomic_thread_fence(memory_order_acquire)` is such a fence. It works together with the relaxed load in front of it: load and fence are then as good as a load with acquire. A release fence works together with the relaxed store behind it. And a fence can do more than a word: it holds for *all* relaxed loads in front of it, or all relaxed stores behind it, whichever numbers they touch. That's useful if only one of a thousand passes needs the order, as with the last one out, or if many loads need it at once, as in the [sequence lock](#sq-17).

A barrier doesn't push anything out, and it doesn't make a value arrive sooner. It only decides what comes first.

Sources: [[1]](#r1)

<a id="pa-07"></a>
## `PA-07` A Counter Nobody Waits For
<!-- Patterns | One board after the other | When relaxed is enough for a counter, and at which moment it stops being enough -->
The visitors' board: page views, bytes sent, errors per minute. Many threads add, and now and then somebody reads the sum. **Relaxed is right**, because no mark gets lost and nobody concludes anything from it about other memory.

```c
atomic_fetch_add_explicit(&marks, 1, memory_order_relaxed);
```

How do you get the exact sum on Friday? By waiting until all threads have ended. The call for that is `pthread_join`. It also works like an acquire of everything the thread did, so a relaxed read behind it finds all 800,000 marks.

Three things that a relaxed counter doesn't give you:

- **Two counters don't fit together.** With `started` and `finished` you can read more finished requests than started ones, because the two marks can become visible in the other order. Even with `seq_cst` it only fits if you read `finished` first.
- **It's no signal.** "When the counter reaches 100, the table is ready" makes a door out of a counter. Then it's the next topic's case.
- **It isn't free.** Relaxed drops the order and not the traffic: if eight cores add to one number, its place in memory still travels from core to core. [Compare-and-Swap](../compare-and-swap/README.md#us-08) has the cure: one counter for each thread, added up at the end.

<a id="pa-08"></a>
## `PA-08` The Sign and the Door
<!-- Patterns |  | Why the same flag needs relaxed as a stop sign and release and acquire as a door -->
A flag is one number that says yes or no. Which word it needs depends on what the reader does after seeing it.

**A stop sign** says "do less". Whoever sees it ends its loop, and touches nothing that the other side has prepared:

```c
while (!atomic_load_explicit(&closing, memory_order_relaxed)) work();
```

Relaxed is right. Is it also fast enough? The standard sets no time limit, it only says that a value *should* become visible to all others "in a finite period of time" [[2]](#r2). Measured on the computer of this page, a flag that one core sets has been read by another core after 46 ns with relaxed and 50 ns with `seq_cst`: a tie. **A stronger word doesn't make a value arrive sooner.**

What it can't be is an ordinary `int`. Then the compiler may read it once and never again. While you hunt for the bug, the loop ends as it should, and in the release build it runs forever. [Memory Models](../../concurrency-basics/memory-models-happens-before/README.md#co-22) shows the machine code.

**A door** says "come in, it's ready". The reader goes on to something that the writer has prepared:

```c
table = laid;                                                       /* the writer */
atomic_store_explicit(&open, 1, memory_order_release);

if (atomic_load_explicit(&open, memory_order_acquire)) use(table);  /* the reader */
```

Here relaxed is wrong on both sides, and one-sided is wrong too.

**A sign can turn into a door without anybody noticing.** Somebody adds one line behind the loop: "when stopped, print the reason". Now the reader uses something that the writer wrote before the sign, and relaxed has become a bug, in a line that nobody touched.

<a id="pa-09"></a>
## `PA-09` The Last One Out
<!-- Patterns |  | Up with relaxed, down with release, and one acquire at the end -->
Now the board "Inside", with both rules in it:

```c
void join(struct log *l) {                      /* one more: I got l from somebody who is inside */
    atomic_fetch_add_explicit(&l->inside, 1, memory_order_relaxed);
}
void leave(struct log *l) {
    if (atomic_fetch_sub_explicit(&l->inside, 1, memory_order_release) == 1) {  /* finish, then mark */
        atomic_thread_fence(memory_order_acquire);                              /* I'm the last: look */
        if (atomic_load_explicit(&l->dirty, memory_order_relaxed)) save(l->text);
        free(l);
    }
}
```

`atomic_fetch_sub` returns the number from before the change. So `== 1` means that it's zero now, and exactly one thread gets this answer.

1. **Going up is relaxed**, if somebody who's still inside hands you the log. Then the count can't be zero in the meantime. And a new member promises nothing about finished work.
2. **Going down is a release**, for everybody. Nobody knows beforehand who will be the last, so each has to finish first.
3. **The last one needs an acquire.** Its fence pairs with the releases of *all* who left before. Now `dirty` and the text are fresh.

Without the release, Kerem's last write can land in memory that already belongs to somebody else. Without the acquire, Dorota can read `dirty == 0` from her early look, and throw away a text that was never saved.

**If nobody hands it to you**, because you found the log in a table, a plain `join` is wrong: it can lift 0 back to 1 while the last one is freeing it. Then you need "add one unless it's zero", a compare-and-swap, and memory that stays valid while you try. Linux calls it `refcount_inc_not_zero` [[19]](#r19), and Rust's `Weak::upgrade` does the same [[14]](#r14). Real counts also stop before they overflow.

Writing `memory_order_acq_rel` on the subtraction is right as well, and shorter. It makes everybody look round, not only the last. What that costs is in [CO-18](#co-18).

<a id="pa-10"></a>
## `PA-10` The Sequence Lock
<!-- Patterns |  | How readers copy a whole board that somebody rewrites, without ever stopping the writer -->
A fourth board: the opening hours, seven lines. One member rewrites it now and then, and visitors copy it all the time. A copy with four old lines and three new ones would be bad. Locking the board for each visitor would be slow, and every visitor would have to write on the lock.

The way out is a number above the board, the **sequence number**. Before writing, the member adds 1, and it's odd. After writing, they add 1 again, and it's even.

![A time line. The number above the board is 6, then 7 while the board is being rewritten, then 8. A first reader sees 6 and 6: good copy. A second one sees 6 and then 7: throws the copy away. A third arrives at 7 and waits for 8](./figures/sequence.svg)
*Figure 9: An odd number means "somebody is writing". Two different numbers mean "somebody has written while you were copying".*

A reader works in four steps: read the number and wait if it's odd, copy the board, read the number again, and start over if it has changed.

- **What it's good for**: small data that's read far more often than it's written. The Linux kernel names the system time as its example [[5]](#r5).
- **What it's bad for**: data with *pointers*, that is, places of other data. A reader may go to such a place before it finds out that the copy is worthless, and by then something else can lie there. The kernel's manual rules it out for data with pointers [[5]](#r5).
- **Where it loses**: if the writer hardly rests, readers start over again and again. And if the system pauses the writer in the middle, to let another program run, the number stays odd. All readers then ask again and again (they *spin*) until the writer goes on. The kernel therefore forbids interrupting its writers [[5]](#r5). An ordinary program can't forbid that.

The readers write nothing at all, so a hundred of them don't disturb each other. It needs its barriers in four places, and [SQ-17](#sq-17) shows them.

Sources: [[5]](#r5)

<a id="pa-11"></a>
## `PA-11` Which Word When
<!-- Patterns |  | The weakest order that is right for each use, and when it pays to look for it -->
```mermaid
flowchart TB
    A["Does anybody conclude something<br/>about OTHER memory from this number?"]
    A -->|"no"| R["relaxed<br/>counter, stop sign"]
    A -->|"yes"| B["Do I write my own number<br/>and then look at another one?"]
    B -->|"yes"| S["seq_cst<br/>on all four places"]
    B -->|"no"| C["release where I say 'done'<br/>acquire where I say 'I see'"]
    C --> D["Does only one in many<br/>need the acquire?"]
    D -->|"yes"| F["release, and a fence<br/>for the last one:<br/>reference count"]
    D -->|"no"| G["acquire on the load:<br/>door"]
```
*Figure 10: Three questions lead to the weakest word that's right.*

| Use | Weakest right word | What a weaker one breaks |
|---|---|---|
| counter, read when all have ended | relaxed | nothing is weaker: an ordinary `int` loses marks |
| stop sign | relaxed | with an ordinary `int` the loop may never end |
| door | release and acquire | the reader goes in, and the table isn't laid |
| reference count, up | relaxed | an ordinary `int` loses a member, and the room is given away too early |
| reference count, down | release, and acquire for the last | late write, or old look |
| sequence lock | [SQ-17](#sq-17) | a mixed copy |
| my sign, then yours | `seq_cst` | both think that they're alone |

**Begin with `seq_cst`, and leave it there until a measurement complains.** A weaker word is a claim about all other code that reads this number, today and in two years. The claim needs a comment: who's on the other side, and why it's enough. Better still, take a finished thing: `std::shared_ptr`, `Arc`, a queue, a mutex. Their authors have done this work, and [RC-19](#rc-19) shows that even they missed one word.

Which instructions stand behind the five words, what do they cost, and can you see a missing one?

# Level 3: Under the hood
Kerem and Dorota are two cores now, and a minute is a nanosecond.

| The machine of the measurements | |
|---|---|
| Processor | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns |
| Its rules | ARMv8, free order: reads and writes of different places may swap |
| Lines | memory travels between cores in pieces of 128 bytes |
| Compiler | Apple clang 21, `-O2` |
| x86-64 | only compiled here, never run. What such a processor does is taken from sources |

<a id="mc-12"></a>
## `MC-12` One Word, Three Processors
<!-- Machine Code | What each word becomes | Which instructions stand behind each word on old ARM, new ARM and x86-64 -->
A word in the source is an instruction in the end, or none at all. [words.c](words.c) has one function for each word, and [asm.py](asm.py) prints what clang makes of it:

```text
$ python3 asm.py
Apple clang version 21.0.0 (clang-2100.1.1.101)
ARMv8.0: -target aarch64-linux-gnu -march=armv8-a -mno-outline-atomics
ARMv8.3: -target aarch64-linux-gnu -march=armv8.3-a
x86-64: -target x86_64-linux-gnu

                ARMv8.0                     ARMv8.3                     x86-64
load_relaxed    ldr x0, [x0]                ldr x0, [x0]                movq (%rdi), %rax
load_acquire    ldar x0, [x0]               ldapr x0, [x0]              movq (%rdi), %rax
load_seq_cst    ldar x0, [x0]               ldar x0, [x0]               movq (%rdi), %rax
store_relaxed   str x1, [x0]                str x1, [x0]                movq %rsi, (%rdi)
store_release   stlr x1, [x0]               stlr x1, [x0]               movq %rsi, (%rdi)
store_seq_cst   stlr x1, [x0]               stlr x1, [x0]               xchgq %rsi, (%rdi)
add_relaxed     mov x8, x0                  ldadd x8, x0, [x0]          lock  xaddq %rax, (%rdi)
                ldxr x0, [x8]
                add x9, x0, #1
                stxr w10, x9, [x8]
                cbnz w10, again
add_seq_cst     mov x8, x0                  ldaddal x8, x0, [x0]        lock  xaddq %rax, (%rdi)
                ldaxr x0, [x8]
                add x9, x0, #1
                stlxr w10, x9, [x8]
                cbnz w10, again
fence_compiler  (nothing)                   (nothing)                   (nothing)
fence_acquire   dmb ishld                   dmb ishld                   (nothing)
fence_release   dmb ish                     dmb ish                     (nothing)
fence_seq_cst   dmb ish                     dmb ish                     lock  orl $0, -64(%rsp)
```

How to read it: `[x0]` and `(%rdi)` are the place of the number. The extra letters are the words of Level 2: **`a`** for acquire, **`l`** for release. `ldadd` is a relaxed "load and add", `ldaddal` has both.

**Old and new ARM.** ARMv8.0 can't add to a number in memory with one instruction. The compiler builds a loop: `ldxr` reads and watches the place, `stxr` writes only if nobody else has touched it. Since ARMv8.1 one instruction does it, and since ARMv8.3 there's `ldapr` [[12]](#r12). Which one you get is decided by the `-march` in the command, not by the processor on which the program runs. (GCC and clang for Linux can also ask the processor at run time, which the option `-mno-outline-atomics` switches off here.) The [loop has its own page](../compare-and-swap/README.md#ci-11).

**x86-64 has nearly nothing to add.** Loads and stores are the plain `movq` for every word but one, and adding is the same instruction for all. Its processors keep nearly all orders by themselves, so relaxed, release and acquire cost the same at run time. One pair is missing: a store may still wait inside the core while a later load goes ahead [[7]](#r7)[[26]](#r26). That's the last row of the table in [WO-06](#wo-06), so only `seq_cst` needs something stronger:

- **`xchgq`** swaps a register with memory. With memory it's always a locked instruction, and those wait until the core's earlier stores have arrived [[26]](#r26).
- **`lock orl $0, -64(%rsp)`** is the full fence: it changes nothing, at a place that nobody else uses. The textbook instruction is `mfence`. The Linux kernel dropped it for this purpose, because it "appears to be way slower than a locked instruction": one of its test programs went from 0.92 to 0.58 seconds [[10]](#r10).

**So a missing word can be invisible on x86-64.** The processor adds the order that you forgot, your tests are green, and the program can fail on the first ARM server. The other way round isn't safe either: the compiler may move relaxed lines on every target.

Sources: [[7]](#r7)[[8]](#r8)[[9]](#r9)[[10]](#r10)[[12]](#r12)[[26]](#r26)

<a id="mc-13"></a>
## `MC-13` Doors That Open One Way
<!-- Machine Code |  | What ldar, ldapr and stlr hold back, and the one pair in which they differ -->
`stlr` is Kerem's rule in one instruction: everything before it is done, then the store. `ldar` is Dorota's: the load, then everything after it. Both leave the other direction open, as in Figure 8.

What happens if a thread first releases one number and then acquires another?

| First | Then | May the load go first? |
|---|---|---|
| `stlr` A | `ldar` B | no: `ldar` waits for every earlier `stlr` of this core |
| `stlr` A | `ldapr` B | yes |
| `str` A | `ldar` B | yes: only the released store counts |

The first row is stronger than release and acquire ask for. It's exactly what `seq_cst` needs, and so ARM gets along without a full fence for "my sign, then yours". But a program that only wants acquire paid for it as well. ARMv8.3 therefore added `ldapr` [[12]](#r12): one letter more, one promise less. In the table above, `load_acquire` changes from `ldar` to `ldapr` between the two ARM columns, and `load_seq_cst` keeps `ldar`.

A rule for reading machine code follows from it: **on ARM the price of `seq_cst` sits in the pair.** You don't see it in the store alone, since `store_release` and `store_seq_cst` are the same `stlr`.

Sources: [[8]](#r8)[[12]](#r12)

<a id="mc-14"></a>
## `MC-14` Barriers Without a Number
<!-- Machine Code |  | What dmb does, when a barrier needs no instruction, and why each one gets a comment -->
A fence is a line across the whole room, not a rule about one board. On ARM it's `dmb` (*data memory barrier*), with a word for what it holds:

| Instruction | It holds | Used for |
|---|---|---|
| `dmb ishld` | earlier loads before all later loads and stores | acquire fence |
| `dmb ishst` | earlier stores before later stores | "first the data, then the flag" |
| `dmb ish` | everything before everything | release fence and `seq_cst` fence |

`ish` means that all cores of the same system take part. The release fence gets the strongest form, because it has to hold back earlier *loads* as well, and `ishst` doesn't.

**A barrier for the compiler alone** makes no instruction: `__asm__ volatile("" : : : "memory")`, in the kernel `barrier()`. The compiler may not move memory accesses across it, the processor still may. It's right where both sides run on the *same* core: a program and its own signal handler, or the kernel and an interrupt. For another core it's never enough on ARM.

**Every barrier has a partner.** One that stands alone protects nothing: Kerem's finishing helps only if somebody looks afterwards. The kernel's manual says that certain barriers should always be paired, and that a missing partner is "almost certainly an error" [[11]](#r11). Its list for patches asks for a comment at each barrier that explains what it does and why [[28]](#r28). A good one names the partner:

```c
atomic_thread_fence(memory_order_acquire);      /* pairs with the release in leave(): all writes to text are visible */
```

If you can't write this line, you don't know yet whether the barrier is needed.

Sources: [[11]](#r11)[[28]](#r28)

<a id="sm-15"></a>
## `SM-15` The Last Two, Step by Step
<!-- Slow Motion | Friday again | How a write lands in memory that has just been given away, nanosecond by nanosecond -->
Friday once more, now in nanoseconds. Kerem has added his text, writes `dirty = 1` as the last thing, makes his mark and is gone. His mark is **relaxed**, and Dorota uses no fence.

| Time | Value | Origin |
|---|---|---|
| Kerem's last write, until it lies in the buffer: his text stands in the queue before it | 100 ns | set |
| A number comes over from the other core | 46 ns | set, close to the measurement in [PA-08](#pa-08) |
| Adding to a number that this core already holds | 2.5 ns | measured in [CO-18](#co-18) |
| Small steps in between, and giving the buffer away | 0.5 to 3 ns | set |

![Slow motion in six steps: Kerem's write leaves his core, his mark makes 2 into 1, Dorota's mark makes 1 into 0, she reads the old value, she gives the buffer to the next owner, and then the write lands there](./figures/last-two.svg)
*Figure 11: The mark overtakes the write. Times from slow.py, with the values of the table above.*

```text
$ python3 slow.py
relaxed marks, and no fence
   0.0 ns  Kerem   writes dirty = 1 behind his text, and the write is on its way
   3.5 ns  Kerem   his mark is on the board: 2 becomes 1
  52.5 ns  Dorota  her mark is on the board: 1 becomes 0, she's the last
  53.0 ns  Dorota  reads dirty: still 0, so there's nothing to save
  56.0 ns  Dorota  gives the buffer away, and the next owner writes into it
 100.0 ns  Kerem   his write lands in the buffer
           WRONG: the write lands in a buffer that belongs to somebody else
marks with release, and a fence for the last one
   0.0 ns  Kerem   writes dirty = 1 behind his text, and the write is on its way
 100.0 ns  Kerem   his write lands in the buffer
 102.5 ns  Kerem   his mark is on the board: 2 becomes 1
 151.5 ns  Dorota  her mark is on the board: 1 becomes 0, she's the last
 197.5 ns  Dorota  her fence makes her read dirty again: 1, there's text to save
 200.5 ns  Dorota  gives the buffer away, and the next owner writes into it
           the write is in the buffer before it's given away
```

- **0.0 ns.** The write leaves Kerem's program and waits in his core.
- **3.5 ns.** The mark overtakes it. The two are different places in memory, and relaxed allows that.
- **52.5 ns.** Dorota fetches the board: 3.5 + 0.5 + 46 for the way + 2.5 for the subtraction. She reads 1, makes it 0, and she's the last.
- **56.0 ns.** She has read `dirty` as 0, so there was nothing to save, and has given the buffer away. Kerem's text is lost. The next owner writes.
- **100.0 ns.** Kerem's write lands in somebody else's data. That's the burn mark on the cloth.

**The second run has both words.** The release makes Kerem's mark wait for his write: 102.5 ns instead of 3.5. Dorota's fence makes her read `dirty` afresh after the zero, and she finds the 1. (Saving takes far longer than anything here and is left out.) With Kerem's release alone she could still go by an old 0 that her core had read early. That's Monday.

So the release costs Kerem 99 ns here, and that isn't a fixed price of the instruction. **A release has to wait for the earlier writes that are still on their way.** If there are none, a store with release costs little more than a plain one, and an addition with release still a few nanoseconds ([CO-18](#co-18)).

Real cores have more tricks than this drawing. They may ask for the line early, for instance, so that the write is ready when the mark is. That doesn't change what's allowed, only how often it happens.

<a id="fw-16"></a>
## `FW-16` Finding the Wrong Word
<!-- Finding It | Run it, then try all orders | How often a real ARM processor shows the mistake, and what to do when it never does -->
![An opened processor on a gray table: the metal lid lies on the left, the bare dark chip sits on its black board on the right, with two memory chips beside it](./figures/apple-m1.jpg)
*Figure 12: An Apple M1 with its metal lid taken off, a small relative of the M1 Max on which this page was measured. The dark rectangle holds the cores that overtake each other. Photo: Sonic8400, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Apple_M1_-_APL1102_-_IHS_removed.jpg). Scaled down.*

Can you see it happen? [boards.py](boards.py) lets two threads leave the same buffer again and again, with five choices of words. It looks for two things: did the last one see an old table, and did a write land after the handover? It builds the program twice, with one instruction for the mark and with the older loop of two:

```text
$ python3 boards.py last
5 runs of 300,000 rounds      old looks, sum (one run)      late writes, sum (one run)
one instruction   release, then a fence        0  (0 to 0)                  0  (0 to 0)
one instruction   acq_rel                      0  (0 to 0)                  0  (0 to 0)
one instruction   release alone            8,279  (173 to 4,899)            0  (0 to 0)
one instruction   acquire alone                0  (0 to 0)                  0  (0 to 0)
one instruction   relaxed                  8,921  (55 to 4,000)             0  (0 to 0)
two instructions  release, then a fence        0  (0 to 0)                  0  (0 to 0)
two instructions  acq_rel                      0  (0 to 0)                  0  (0 to 0)
two instructions  release alone            5,882  (592 to 2,522)            0  (0 to 0)
two instructions  acquire alone               73  (0 to 62)                 0  (0 to 0)
two instructions  relaxed                 20,848  (47 to 7,195)             0  (0 to 0)
```

The first number in each column is the sum of the five runs, the brackets hold the lowest and the highest single run.

- **The first two rows of each half are the right ones**: a release with a fence for the last, or `acq_rel`. Not one old look in 1.5 million rounds each.
- **"Release alone" is Monday.** Dorota's core reads the table before her mark is made. It shows in both halves. Over several measurements it was one round in a few hundred to one in a few thousand, and a single run of 300,000 rounds can also find nothing.
- **"Acquire alone" is Friday.** With one instruction it never showed on this processor. With the loop it's rare: from none to a few dozen cases in 1.5 million rounds, over several measurements. What Dorota sees then is an old table too, because Kerem's write is still on its way.
- **"Relaxed" has both mistakes.** It failed more often with the loop in every measurement. Why isn't explained here.
- **A late write after the handover never showed.** The processor's rules allow it. Zero in the 6 million rounds of the four rows without a release doesn't prove that it can't happen.

All three are real. What helps is a program that doesn't wait for luck. [orders.py](orders.py) plays every order that the words allow, on three imagined machines: one step at a time, x86-64's rules, and ARM's free order.

```text
$ python3 orders.py last
                              one by one              x86-64                  free (ARM)
release, then a fence         always fine             always fine             always fine
acq_rel                       always fine             always fine             always fine
release alone                 always fine             always fine             old look
acquire alone                 always fine             always fine             late write, old look
relaxed                       always fine             always fine             late write, old look
```

The column in the middle is the trap: **on x86-64 all five rows are fine**, as far as the processor is concerned. Whoever tests only there never sees a difference between the first row and the last.

Three tools for real code. **ThreadSanitizer** reports two accesses to *ordinary* data that nothing puts in order, even if the run went well. About a word that's too weak between atomics it says nothing: on steps 3 and 4 below it stays silent, mistakes and all. It also knows no fences, so the Rust library replaces its fence with a load if it's built for this tool [[14]](#r14). **Loom** for Rust runs a small test again and again, each time in another order that the rules allow. Its manual names the ones that it leaves out [[30]](#r30). **GenMC** is a tool of the same kind for C, C++ and Rust [[31]](#r31). Neither was run for this page. And the cheapest one: run your tests on an ARM computer as well.

Sources: [[14]](#r14)[[30]](#r30)[[31]](#r31)

<a id="sq-17"></a>
## `SQ-17` The Four Barriers of a Sequence Lock
<!-- Finding It |  | Where the barriers of a sequence lock stand, and how each missing one shows itself -->
The board with the opening hours needs an order in four places, two for the writer and two for the reader. [step4.c](build/step4.c) has all four, and a number switches one of them off.

| Who | The order | The line | Without it |
|---|---|---|---|
| writer | odd number, then the words | release fence behind the odd number | new words stand below an even number |
| writer | the words, then the even number | store with release | the number says "ready" too early |
| reader | first look, then the words | load with acquire | words from before the first look |
| reader | the words, then the second look | **acquire fence before the second look** | the second look comes too early and misses the change |

The last row is the one that people forget. An acquire on the second load wouldn't help: it holds back what comes *after* it, and here the words come *before*. Hence a fence: it turns the relaxed loads of the words into acquires, and the second look has to wait for them. Hans Boehm's paper about this lock and the memory rules of C++ has the same reader with the same fence [[27]](#r27).

The words themselves are atomic too, with relaxed. The reader copies them while somebody writes. With ordinary numbers that's a data race, and C promises nothing at all then.

Three readers make 10 million copies in each run, while one writer rewrites 32 words with rests of many lengths:

```text
$ python3 boards.py board
mixed copies in 5 runs of 10 million: sum (lowest to highest run)
as in step4.c                   0     (0 to 0)
1 no second look            5,776     (29 to 3,054)
2 no fence before it       32,292     (0 to 11,762)
3 no fence behind odd      64,259     (6,417 to 21,596)
4 even number relaxed          83     (8 to 30)
```

```text
$ python3 orders.py board
                              one by one              x86-64                  free (ARM)
as in step4.c                 always fine             always fine             always fine
1 no second look              mixed copy              mixed copy              mixed copy
2 no fence before it          always fine             always fine             mixed copy
3 no fence behind odd         always fine             always fine             mixed copy
4 even number relaxed         always fine             always fine             mixed copy
```

All four mistakes were found, and the right version made no mixed copy in 50 million. (How many there are jumps by a factor of ten between runs. Only zero or not zero counts here.) The first row of mistakes is wrong on every machine, since there the reader doesn't look a second time at all. The other three are hidden on x86-64. The missing acquire of the *first* look isn't in the table: it's the same mistake as an open door without acquire.

The Linux kernel writes the same thing with its own words: `smp_wmb()` behind the odd number and `smp_rmb()` before the second look [[6]](#r6).

Sources: [[6]](#r6)[[27]](#r27)

<a id="co-18"></a>
## `CO-18` What Each Word Costs
<!-- The Price | Alone and in a crowd | What each word costs in nanoseconds, for one thread and for up to eight -->
[cost.py](cost.py) runs each instruction 200,000 times in a row and keeps the fastest of 1,500 rounds. One thread, and the number lies in its own core:

```text
$ python3 cost.py alone
add x9, x9, #1        (the clock)                    0.41
ldr                   load relaxed                   0.14
ldapr                 load acquire                   0.75
ldar                  load seq_cst                   0.75
str                   store relaxed                  0.20
stlr                  store release, seq_cst         0.41
dmb ishld             fence acquire                  0.91
dmb ish               fence release, seq_cst         0.91
ldadd                 add relaxed                    2.45
ldaddl                add release                    6.74
ldaddal               add seq_cst                    8.99
swpal                 swap seq_cst                   7.35
str a, ldr b          nothing asked                  0.20
stlr a, ldapr b       release, acquire               0.94
stlr a, ldar b        seq_cst, seq_cst               1.00
str a, dmb ishst      fence between two stores       0.82
str a, dmb ish, ldr b full fence                     0.82
```

![Bars for the time of each operation when one thread is alone. A relaxed load is shortest, an addition with seq_cst longest](./figures/alone.svg)
*Figure 13: Alone, a word costs from nothing to a few nanoseconds. Measured by cost.py.*

- **The first row is the clock**: one addition per cycle, 0.41 ns.
- **Loads.** The core does up to three relaxed loads in one cycle, so one takes 0.14 ns. With acquire it's 0.75 ns, about two cycles. `ldapr` and `ldar` are a tie, also behind a `stlr`: the advantage of the weaker one didn't show in this test.
- **Adding.** Here the word is worth something: 2.45 ns with relaxed against 8.99 with `seq_cst`. The release alone moved between 6 and 9 ns from one measurement to another, so it has no place of its own in this ranking.
- **Release and a fence, or `acq_rel`?** For the board "Inside" the first form saves at most 3 ns for each one who isn't the last, and in some measurements nothing. On x86-64 both forms subtract with the same instruction, and the acquire fence is none at all.
- **Against the neighbors.** [Mutex](../mutex/README.md#lc-19) measured 5.3 ns for an exchange that only acquires. The one here also releases and takes 7.35.
- **Fences.** A `dmb` takes about two cycles if nothing is outstanding. That's its lowest price and not its usual one: behind a write that's still on its way, it waits for it, like the release in [SM-15](#sm-15).

Now 1 to 8 threads on the *same* number. The value is the time from one operation of a thread to its next:

```text
$ python3 cost.py crowd
threads                           1        2        4        8
store relaxed                   0.2      0.7      1.1      1.2
store seq_cst                   0.4      1.5      3.7     11.4
add relaxed                     2.6     13.2     42.9    214.5
add seq_cst                     9.0     39.8    107.2    417.8
load relaxed, one writes          -      0.7      0.6      0.8
load seq_cst, one writes          -      1.6      1.1      1.4
```

![Four lines over 1, 2, 4 and 8 threads, with a logarithmic time axis. The two lines for adding rise steeply, relaxed below seq_cst. Relaxed stores stay near one nanosecond, seq_cst stores rise](./figures/crowd.svg)
*Figure 14: In a crowd, the way of the line between the cores costs more than any word. The time axis is logarithmic. Measured by cost.py.*

- **Adding** with relaxed goes from 2.6 to 214.5 ns. No word helps against that, only fewer cores on one number. `seq_cst` is slower at every size, but it's the crowd that makes the big step. Together the eight finish one in an eighth of that time, about 50 ns with `seq_cst`. That's as long as one try takes in the crowd of [Compare-and-Swap](../compare-and-swap/README.md#cc-14).
- **Storing** with relaxed stays cheap even with eight threads. A core is allowed to collect many stores to one place and send only the last. With `seq_cst` eight threads need 11.4 ns instead of 1.2.
- **Loading** while one other thread writes: the word makes a small difference, and both stay below a few nanoseconds.

Two measurements on a quiet computer agreed within a seventh. Beside other busy programs the times for four and eight threads fell to as little as a third: 67 ns for eight threads that add with relaxed, and 136 with `seq_cst`. So take them as a range. In every run adding and storing with `seq_cst` took about twice as long as with relaxed, or longer.

On x86-64 the table would look different. There, relaxed and `seq_cst` are the same instruction for adding and for loading, so the only word that can cost something is `seq_cst` on a store or a fence.

**What to conclude:** first ask whether so many cores have to touch this number. Then ask for the word. Each nanosecond saved on a number that's touched 1,000 times a second is 1 µs per second, or 86 ms a day: nothing. At a million times a second it's a thousandth of a core.

<a id="rc-19"></a>
## `RC-19` Rust's Arc, 2018: Alone With an Old Look
<!-- Real Cases | One word missing | How a proof found a relaxed read that no test had caught -->
**The thing.** `Arc` is Rust's shared pointer with an atomic reference count. Its `drop` is our `leave`, word for word: a subtraction with `Release`, and an acquire fence for the last one. The comment above it quotes the documentation of Boost, a C++ library, for the reason: any access to the object in one thread has to *happen before* deleting it in another [[13]](#r13)[[14]](#r14).

**The mistake sat next door.** `Arc::get_mut` asks "am I the only one?". If the count is 1, it hands out the object for changing, without a lock. Kerem's mark was a proper release. But the question read the count with **relaxed**. So Dorota could see "1" and still have an old picture of the room.

**How it was found.** Not by a crash. Researchers were proving Rust's libraries correct under weak memory orders, and the proof of `Arc` didn't go through [[17]](#r17). Jacques-Henri Jourdan reported it on June 25, 2018, with a small program in which two threads change the same number without any order between them [[15]](#r15).

**The repair** was merged on July 6, 2018. The source of version 1.99.1 says it like this [[14]](#r14)[[16]](#r16):

```rust
let unique = this.inner().strong.load(Acquire) == 1;
```

The author of the change wrote: "Unfortunately I have no idea how to add a test for this" [[16]](#r16). [Exercise 2](#by-23) shows what one could look like. It rebuilds the question in C, with the reader's core kept busy at the right moment. On the ARM processor of this page the relaxed question then fails often, in 5 to 23 of 100 rounds over several measurements:

```text
$ python3 boards.py alone
old looks at the table in 5 runs of 1,000,000 rounds (lowest to highest run)
asked with relaxed     123,028 to 178,409
asked with acquire           0 to 0
```

That's the pattern of the mistake, not Rust's own code: `Arc` first does a compare-and-swap on a second counter, so it would be hit far less easily.

```mermaid
sequenceDiagram
    participant K as Kerem's thread
    participant C as strong count
    participant D as Dorota's thread
    D->>D: her core reads the object early: old
    K->>K: changes the object
    K->>C: 2 becomes 1, release
    D->>C: am I alone? relaxed
    C-->>D: 1, so yes
    D->>D: keeps the early look and changes the object
```
*Figure 15: The release was in place, the look was not. An acquire in the question makes the early look worthless.*

**In the workshop:** Dorota sees "Inside: 1" from afar, thinks "that's me alone", and goes by the picture of the room that she had before.

Sources: [[13]](#r13)[[14]](#r14)[[15]](#r15)[[16]](#r16)[[17]](#r17)

<a id="rc-20"></a>
## `RC-20` Linux, 2019: The Second Rule Comes Later
<!-- Real Cases |  | What the kernel's reference counts promised before and after one added barrier -->
**The thing.** The Linux kernel counts the users of many of its objects with `refcount_t`, for example those of a task (a thread, in the kernel's words) and of a network packet [[32]](#r32)[[33]](#r33). Its function `refcount_dec_and_test` takes one off and says whether that was the last.

**What it promised.** Finish first, for everybody: a release. For the last one it relied on something else, a *control dependency*: "if zero, then free" is a condition, and a processor doesn't make a *write* visible before the condition is decided. So the memory couldn't be given away too early. But a control dependency says nothing about **reads**. The last one could still look at the object with old eyes.

**What was changed.** A commit by Elena Reshetova, dated January 30, 2019 and also signed by Peter Zijlstra, added the acquire on success. It calls that a stronger guarantee than before [[18]](#r18). It names no crash and no bug. In Linux 7.4 the two rules stand a few lines apart [[19]](#r19):

```c
int old = atomic_fetch_sub_release(i, &r->refs);
...
if (old > 0 && old == i) {
        smp_acquire__after_ctrl_dep();
        return true;
}
```

The name of the barrier tells the story: the condition already gives half of an acquire, and this adds the other half, the reads. The kernel's guide for changing from plain atomics to `refcount_t` lists both words: release, and acquire on success [[20]](#r20).

**In the workshop:** the club always had the rule "nobody gives the key away before the board says zero". In 2019 it added "and then look round".

Sources: [[18]](#r18)[[19]](#r19)[[20]](#r20)[[32]](#r32)[[33]](#r33)

<a id="rc-21"></a>
## `RC-21` memory_order_consume: The Word Nobody Built
<!-- Real Cases |  | Why C++ had a sixth word for fifteen years, and what it means since C++26 -->
**The idea** was good. Often a reader gets a *pointer* and follows it. Apart from the old DEC Alpha, processors keep the order between a pointer and the thing behind it [by themselves](../../concurrency-basics/memory-models-happens-before/README.md#ed-28). So on ARM a plain `ldr` would do, where acquire takes an `ldar`. C++11 got a sixth word for this case: `memory_order_consume`, "only what *depends* on this value has to be fresh". The Linux kernel lives on this trick in its RCU, a way to read without locks.

**What happened inside the compilers.** To keep the promise, a compiler has to follow each value from the load to its last use, and it may never optimize a dependency away. `p[x - x]` depends on `x` on paper, and every compiler turns it into `p[0]`. The way out that the standard offered was marking functions and values by hand. So compilers took the simple road: GCC's manual says that it uses the stronger acquire, "because of a deficiency in C++11's semantics" [[23]](#r23). All current compilers do essentially the same, according to the paper that ended it [[21]](#r21).

**What was changed.** In 2016 Hans Boehm proposed to deprecate the word. The committee's group for threads didn't want that, and accepted a softer version: to discourage it for the time being [[21]](#r21)[[29]](#r29). In 2025 the committee accepted Boehm's proposal for C++26 to "defang and deprecate" it [[21]](#r21)[[24]](#r24). The draft now says that `consume` is allowed wherever acquire is, "and it has the same meaning" [[22]](#r22).

**What to do today:** write `acquire`. On x86-64 it costs nothing extra. On ARM the paper found the loads with acquire close to relaxed ones in common use, and names Power and graphics processors as the main ones that could still gain [[21]](#r21). ([CO-18](#co-18) shows a wider gap, but there a core does nothing except load.) The use itself hasn't gone away: the kernel and parts of Android rely on such dependencies, without this word.

**In the workshop:** "you only have to look afresh at things that Kerem's note mentions" sounds like less work. But somebody has to keep a list of what each note mentions, and nobody wanted to.

Sources: [[21]](#r21)[[22]](#r22)[[23]](#r23)[[24]](#r24)

# Build your own
The boards of the workshop in C, each with the weakest word that's right, and then with a wrong one. You need a C compiler and Python 3.9 or later. [run.py](build/run.py) compiles a step and starts it. On a computer with an ARM processor (a Mac since 2020, a Raspberry Pi, many cloud servers) the wrong words really fail. On Intel and AMD the processor hides them, and [orders.py](orders.py) shows them all the same.

<a id="by-22"></a>
## `BY-22` The Boards in Four Steps
<!-- Build Your Own | Four small programs | A counter, a sign, a reference count and a sequence lock that you can break -->
**Step 1: the visitors' board.** Eight threads, 100,000 marks each, and the weakest word.

```c
// Board 1: a mark for each visitor. Only the sum counts.
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>

static atomic_long marks;

static void *member(void *unused) {
    for (int i = 0; i < 100000; i++)
        atomic_fetch_add_explicit(&marks, 1, memory_order_relaxed);
    return 0;
}

int main(void) {
    pthread_t t[8];
    for (int i = 0; i < 8; i++) pthread_create(&t[i], 0, member, 0);
    for (int i = 0; i < 8; i++) pthread_join(t[i], 0);
    printf("%ld marks from 8 members\n", atomic_load_explicit(&marks, memory_order_relaxed));
}
```

```text
$ python3 run.py step1.c
800000 marks from 8 members
```

No mark is lost. The read in `main` is exact, because `pthread_join` has waited for all eight.

**Step 2: the sign.** The members now work until somebody turns the sign over. New are `closing`, the loop, and a `main` that waits for 50 ms. The first lines are those of step 1, with `#include <time.h>`:

```c
static atomic_int closing;

static void *member(void *mine) {
    long n = 0;
    while (!atomic_load_explicit(&closing, memory_order_relaxed)) {
        atomic_fetch_add_explicit(&marks, 1, memory_order_relaxed);
        n++;
    }
    *(long *)mine = n;
    return 0;
}

int main(void) {
    pthread_t t[8]; long mine[8], sum = 0;
    for (int i = 0; i < 8; i++) pthread_create(&t[i], 0, member, &mine[i]);
    nanosleep(&(struct timespec){ 0, 50000000 }, 0);                    /* the workshop is open for 50 ms */
    atomic_store_explicit(&closing, 1, memory_order_relaxed);
    for (int i = 0; i < 8; i++) { pthread_join(t[i], 0); sum += mine[i]; }
    puts("all 8 members have stopped");
    puts(sum == marks ? "the marks on the board are the marks they made" : "marks are missing");
}
```

```text
$ python3 run.py step2.c
all 8 members have stopped
the marks on the board are the marks they made
```

**Step 3: the board "Inside".** Two threads share a table of 32 lines and leave it a million times. From here on, copy the file instead of typing: [step3.c](build/step3.c). These are the parts that matter:

```c
#ifndef WORD
#define WORD release                                            /* finish your work BEFORE your mark */
#define LOOK_ROUND atomic_thread_fence(memory_order_acquire)    /* and the last one looks AFTER the zero */
#else
#define LOOK_ROUND (void)0                                      /* a word of your choice, and nothing else */
#endif
#define JOIN(a, b) a##b
#define ORDER(word) JOIN(memory_order_, word)
#define RELAXED memory_order_relaxed
#ifndef ROUNDS
#define ROUNDS 1000000
#endif
enum { LINES = 32 };                            /* 32 lines of 128 bytes: a buffer of 4 KB */

static _Alignas(128) atomic_int inside;
static struct { _Alignas(128) atomic_long v; } table[LINES], gate[2];
static long given_away, old_look, burn_mark, miscount;      /* touched by one thread at a time, between two meetings */

static void meet(int me, long n) {              /* both go on when both are here */
    atomic_store(&gate[me].v, n);
    while (atomic_load(&gate[!me].v) < n) ;
}
static void put(long value) {
    for (int i = 0; i < LINES; i++) atomic_store_explicit(&table[i].v, value, RELAXED);
}
static int all(long value) {
    int same = 1;
    for (int i = LINES - 1; i >= 0; i--) same &= atomic_load_explicit(&table[i].v, RELAXED) == value;
    return same;
}
static int leave(int one, long clean, long next) {     /* 1 if I was the last */
    if (atomic_fetch_sub_explicit(&inside, one, ORDER(WORD)) != 1) return 0;
    LOOK_ROUND;
    if (!all(clean)) old_look++;                /* I see a table that isn't cleared */
    put(next);                                  /* the table belongs to somebody else now */
    given_away++;
    return 1;
}
```

`WORD` can be set from outside: then the program uses only that word, without the fence. `all` compares the table with the value that Kerem wrote last. Both threads play this a million times. Before each round Dorota puts the "hot" value on the table, so that an old look can be recognized. Both meet, then Kerem clears the table and leaves, and Dorota leaves at nearly the same time. The pauses in between only make the mistake likelier:

```c
static void *member(void *arg) {
    int me = (int)(long)arg;                    /* 0 is Kerem, 1 is Dorota */
    for (long n = 1; n <= ROUNDS; n++) {
        long hot = 3 * n, clean = 3 * n + 1, next = 3 * n + 2;
        if (me == 1) { atomic_store(&inside, 2); put(hot); }
        meet(me, 4 * n);
        if (me == 0) atomic_fetch_add_explicit(&inside, 0, RELAXED);                     /* Kerem's core holds the board */
        meet(me, 4 * n + 1);
        int one = 1, yes = 1;                                           /* nobody comes on the dot */
        for (int i = 0; i < n * (me ? 7919 : 7901) % 800; i++) __asm__ volatile("nop");
        __asm__ volatile("" : "+r"(one), "+r"(yes));                    /* the compiler doesn't know that both are 1 */
        for (int i = 0; i < me * 100; i++) one /= yes;                  /* Dorota's mark is slow, her eyes aren't */
        if (me == 0) put(clean);                                        /* the iron goes off the table */
        leave(one, clean, next);
        meet(me, 4 * n + 2);
        if (me == 1 && !all(next)) burn_mark++;                         /* somebody wrote after the handover */
        if (me == 1 && atomic_load(&inside)) miscount++;                /* the board doesn't end at zero */
        meet(me, 4 * n + 3);
    }
    return 0;
}
```

The check at the end of a round finds somebody who marks twice. `main`, which isn't printed here, starts the two threads and prints three lines:

```text
$ python3 run.py step3.c
table given away exactly once in each round, and the board ends at 0
the last one always saw a cleared table
nobody wrote after the handover
```

**Break it.** A release alone, so nobody looks round after the zero. That's Monday:

```text
$ python3 run.py step3.c WORD=release
table given away exactly once in each round, and the board ends at 0
WRONG: the last one saw an old table
nobody wrote after the handover
```

On Intel or AMD you'll read "the last one always saw a cleared table" here as well. Then you've met the trap of this page: the program is wrong, and your computer hides it. On ARM, start it a second time if you read that.

**Step 4: the sequence lock.** One writer, three readers, nobody waits for a lock. The heart of [step4.c](build/step4.c), again a file to copy, with its two loops for the threads and `main`:

```c
#define RELAXED memory_order_relaxed
#ifndef MISTAKE
#define MISTAKE 0       /* 1: no second look  2: no fence before it  3: no fence behind the odd number  4: even number relaxed */
#endif
enum { WORDS = 32, READS = 10000000 / 3 + 1 };

static _Alignas(128) atomic_uint number;        /* odd: somebody is writing */
static _Alignas(128) atomic_long board[WORDS];
static _Alignas(128) atomic_int closing;

static void write_board(long value) {
    unsigned n = atomic_load_explicit(&number, RELAXED);                /* only one writer: nobody else changes it */
    atomic_store_explicit(&number, n + 1, RELAXED);
    if (MISTAKE != 3) atomic_thread_fence(memory_order_release);        /* first odd, then the words */
    for (int i = 0; i < WORDS; i++) atomic_store_explicit(&board[i], value, RELAXED);
    atomic_store_explicit(&number, n + 2, MISTAKE == 4 ? RELAXED : memory_order_release);
}
static void read_board(long copy[WORDS]) {
    unsigned before, after;
    do {
        while ((before = atomic_load_explicit(&number, memory_order_acquire)) & 1) ;
        for (int i = 0; i < WORDS; i++) copy[i] = atomic_load_explicit(&board[i], RELAXED);
        if (MISTAKE != 2) atomic_thread_fence(memory_order_acquire);    /* first the words, then the second look */
        after = atomic_load_explicit(&number, RELAXED);
    } while (after != before && MISTAKE != 1);
}
```

```text
$ python3 run.py step4.c
10 million copies, none of them mixed
```

**Break it.** Take out the second look (`MISTAKE=1`), and this one is wrong on every computer:

```text
$ python3 run.py step4.c MISTAKE=1
WRONG: old and new words mixed in one copy
```

Then take out only the fence before the second look. The line that looks superfluous is the one that ARM needs:

```text
$ python3 run.py step4.c MISTAKE=2
WRONG: old and new words mixed in one copy
```

The page's other programs: `python3 asm.py` prints the machine code, `python3 slow.py` the slow motion, `python3 orders.py last` and `python3 orders.py board` all orders, `python3 boards.py last`, `board` or `alone` count on your own computer, and `python3 cost.py alone`, `crowd` or `sign` measure the price.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Three tasks from choosing a word to a second writer -->
**1. Which word?** (a) A counter of failed logins, shown on a wall display. (b) A flag "settings are loaded", and behind it other threads read the settings. (c) The same counter as in (a), but at 100 the thread that makes the hundredth mark reads the list of addresses that the others have filled in, and sends it off. (d) A "please stop" flag, after which the worker frees memory that only it has used.

<details><summary>Answer</summary>

(a) Relaxed: only the number counts. (b) Release and acquire, it's a door: the thread that has read in the settings sets the flag with a release store, and every other thread reads the flag with an acquire load before it uses them. (c) It's the reference count in disguise. Each thread enters its address *before* its mark: release. The hundredth reads the list *after* its mark: acquire, by a fence or with `acq_rel` for all. Relaxed was right in (a), and one new line of code has made it wrong. (d) Relaxed: the worker touches nothing that anybody else has prepared.

</details>

**2. Am I alone?** Rebuild the mistake in Rust's shared pointer ([RC-19](#rc-19)): Kerem clears the table and leaves with release. Dorota doesn't leave. She reads the board, and if it says 1, she uses the table. Which word does her read need? Show it by running.

<details><summary>Answer</summary>

Acquire. The question is one line in [ex2.c](build/ex2.c):

```c
static int alone(atomic_int *board) { return atomic_load_explicit(board, ORDER(LOOK)) == 1; }
```

```text
$ python3 run.py ex2.c
alone, and the table is always cleared
```

With relaxed, on the ARM processor of this page:

```text
$ python3 run.py ex2.c LOOK=relaxed
WRONG: alone, but with an old look at the table
```

Dorota's core bets that the answer will be "1", as nearly always, and reads the table before the board's number has arrived. If the bet comes true, relaxed lets it keep what it read. With acquire it has to throw the early look away or prove that it's still right.

</details>

**3. A second writer.** Two members want to rewrite the opening hours. With the writer of step 4 both would read 6, both would write 7, and readers would believe an even number while somebody still writes. Change `write_board` so that two writers get along, without a separate lock.

<details><summary>Answer</summary>

The one who makes the number odd may write. That has to be a [compare-and-swap](../compare-and-swap/README.md), "make it 7 if it's still 6", in one step. It gets an acquire, so that this writer comes after the one before. The whole program is [ex3.c](build/ex3.c):

```c
static void write_board(long value) {
    unsigned n = atomic_load_explicit(&number, RELAXED);
    while ((n & 1) || !atomic_compare_exchange_weak_explicit(&number, &n, n + 1, memory_order_acquire, RELAXED))
        n = atomic_load_explicit(&number, RELAXED);                     /* odd: the other one is writing */
    atomic_thread_fence(memory_order_release);
    for (int i = 0; i < WORDS; i++) atomic_store_explicit(&board[i], value, RELAXED);
    atomic_store_explicit(&number, n + 2, memory_order_release);
    atomic_fetch_add_explicit(&written, 1, RELAXED);
}
```

```text
$ python3 run.py ex3.c
10 million copies, none of them mixed
two steps of the number for each writing
```

The second line checks the writers: each writing adds exactly 2. The odd number has become a lock between writers, with all that belongs to it. If one is put to sleep in the middle, the other writer waits as well as all readers.

</details>

# Reference
What people get wrong, the terms, and where the facts come from.

<a id="rf-24"></a>
## `RF-24` Common Mistakes
<!-- Reference | Look it up | What people get wrong about atomics and barriers, and the reason -->
| What people think | What's true |
|---|---|
| "It's atomic, so it's safe" | The number is safe. What it stands for needs an order as well |
| "A barrier flushes the cache" | It orders this core's own reads and writes. Caches agree on each single place without it |
| "Relaxed means that it may arrive late, `seq_cst` arrives at once" | Both took the same time here: 46 and 50 ns |
| "`volatile` in C is an atomic" | It's a word for device registers. It gives no order between threads and no undivided "add 1" |
| "My tests pass, so the order is right" | On x86-64 the processor hides most missing words. On ARM one of them showed in fewer than one round of a hundred, and a late write never |
| "Release makes the others see it" | Only those who read the value with acquire |
| "An acquire on the second look closes the sequence lock" | It holds back what comes later. The words come earlier: it takes a fence |
| "Relaxed makes a crowded counter fast" | The line still travels between the cores. Fewer cores per number help |
| "x86 needs no barriers" | It needs one between "I wrote" and "now I look", and the compiler needs the words everywhere |

<a id="rf-25"></a>
## `RF-25` Glossary
<!-- Reference |  | The terms that Level 1 doesn't explain -->
Atomic, relaxed, release, acquire and reference count stand in the table of [ID-04](#id-04).

| Term | Meaning |
|---|---|
| Buffer | a piece of memory that collects data. The room with its table |
| Control dependency | a write that happens only if a value was read, and so can't come before it |
| `dmb` | ARM's barrier without a number |
| Fence | another name for a memory barrier that stands alone |
| `ldar`, `ldapr`, `stlr` | ARM's load with acquire (strong and weaker), and store with release |
| `lock`, `xchg` | x86 instructions that change memory in one step and wait for earlier stores |
| `seq_cst` | release, acquire, and one common order of all such operations |
| Sequence lock | a number that's odd while somebody writes, so that readers notice it |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Working draft of the C++ standard, "Order and consistency", opened December 2026 [link](https://eel.is/c++draft/atomics.order) | `read` |
| <a id="r2"></a>2 | Working draft of the C++ standard, "Forward progress", opened December 2026 [link](https://eel.is/c++draft/intro.progress) | `read` |
| <a id="r3"></a>3 | Rust standard library, enum `Ordering` [link](https://doc.rust-lang.org/std/sync/atomic/enum.Ordering.html) | `read` |
| <a id="r4"></a>4 | Java SE 25, class `VarHandle` [link](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/invoke/VarHandle.html) | `read` |
| <a id="r5"></a>5 | Linux 7.4, "Sequence counters and sequential locks" [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/Documentation/locking/seqlock.rst) | `read` |
| <a id="r6"></a>6 | Linux 7.4, `include/linux/seqlock.h` [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/include/linux/seqlock.h) | `read` |
| <a id="r7"></a>7 | Peter Sewell and others, "C/C++11 mappings to processors" [link](https://www.cl.cam.ac.uk/~pes20/cpp/cpp0xmappings.html) | `read` |
| <a id="r8"></a>8 | Arm, "C/C++ Atomics Application Binary Interface Standard for the Arm 64-bit Architecture", at commit 47ff1c9 [link](https://github.com/ARM-software/abi-aa/blob/47ff1c95a125e34ada367b497684e5b3fd4670a9/atomicsabi64/atomicsabi64.rst) | `read` |
| <a id="r9"></a>9 | Linux 7.4, `arch/x86/include/asm/barrier.h` [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/arch/x86/include/asm/barrier.h) | `read` |
| <a id="r10"></a>10 | Linux, commit 450cbdd by Michael S. Tsirkin, "Use LOCK ADD for smp_mb() instead of MFENCE" [link](https://github.com/torvalds/linux/commit/450cbdd0125c) | `read` |
| <a id="r11"></a>11 | Linux 7.4, "Linux kernel memory barriers" [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/Documentation/memory-barriers.txt) | `read` |
| <a id="r12"></a>12 | Christopher Pulte and others, "Simplifying ARM Concurrency: Multicopy-Atomic Axiomatic and Operational Models for ARMv8", POPL 2018, authors' copy [link](https://www.cl.cam.ac.uk/~pes20/armv8-mca/armv8-mca-draft.pdf) | `read` |
| <a id="r13"></a>13 | Boost 1.90, Boost.Atomic, "Usage examples" [link](https://www.boost.org/doc/libs/1_90_0/libs/atomic/doc/html/atomic/usage_examples.html) | `read` |
| <a id="r14"></a>14 | Rust 1.99.1, `library/alloc/src/sync.rs` [link](https://raw.githubusercontent.com/rust-lang/rust/1.99.1/library/alloc/src/sync.rs) | `read` |
| <a id="r15"></a>15 | Rust, issue 51780, "Insufficient synchronization in `Arc::get_mut`", June 25, 2018 [link](https://github.com/rust-lang/rust/issues/51780) | `read` |
| <a id="r16"></a>16 | Rust, pull request 52031, merged July 6, 2018 [link](https://github.com/rust-lang/rust/pull/52031) | `read` |
| <a id="r17"></a>17 | Hoang-Hai Dang and others, "RustBelt Meets Relaxed Memory", POPL 2020 [link](https://plv.mpi-sws.org/rustbelt/rbrlx/paper.pdf) | `read` |
| <a id="r18"></a>18 | Linux, commit 47b8f3a, "refcount_t: Add ACQUIRE ordering on success for dec(sub)_and_test() variants", January 30, 2019 [link](https://github.com/torvalds/linux/commit/47b8f3ab9c49), with its date as a [patch](https://github.com/torvalds/linux/commit/47b8f3ab9c49.patch) | `read` |
| <a id="r19"></a>19 | Linux 7.4, `include/linux/refcount.h` [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/include/linux/refcount.h) | `read` |
| <a id="r20"></a>20 | Linux 7.4, "refcount_t API compared to atomic_t" [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/Documentation/core-api/refcount-vs-atomic.rst) | `read` |
| <a id="r21"></a>21 | Hans Boehm, P3475R2, "Defang and deprecate memory_order::consume", February 14, 2025 [link](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2025/p3475r2.pdf) | `read` |
| <a id="r22"></a>22 | Working draft of the C++ standard, Annex D, `memory_order::consume`, opened December 2026 [link](https://eel.is/c++draft/depr.atomics.order) | `read` |
| <a id="r23"></a>23 | GCC manual, "`__atomic` Builtins" [link](https://gcc.gnu.org/onlinedocs/gcc/_005f_005fatomic-Builtins.html) | `read` |
| <a id="r24"></a>24 | Jonathan Wakely, patch "libstdc++: Deprecate std::memory_order::consume", May 2026 [link](https://gcc.gnu.org/pipermail/gcc-patches/2026-May/717634.html) | `read` |
| <a id="r25"></a>25 | Go, package `sync/atomic` [link](https://pkg.go.dev/sync/atomic) | `read` |
| <a id="r26"></a>26 | Peter Sewell and others, "x86-TSO: A Rigorous and Usable Programmer's Model for x86 Multiprocessors", Communications of the ACM 2010, authors' copy [link](https://www.cl.cam.ac.uk/~pes20/weakmemory/cacm.pdf) | `read` |
| <a id="r27"></a>27 | Hans-J. Boehm, "Can Seqlocks Get Along With Programming Language Memory Models?", HP Laboratories, HPL-2012-68, 2012 [link](https://www.hpl.hp.com/techreports/2012/HPL-2012-68.pdf) | `read` |
| <a id="r28"></a>28 | Linux 7.4, checklist for submitting patches [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/Documentation/process/submit-checklist.rst) | `read` |
| <a id="r29"></a>29 | Hans Boehm, P0371R1, "Temporarily discourage memory_order_consume", June 23, 2016 [link](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2016/p0371r1.html) | `read` |
| <a id="r30"></a>30 | Loom, "Concurrency permutation testing tool for Rust", opened December 2026 [link](https://github.com/tokio-rs/loom) | `read` |
| <a id="r31"></a>31 | GenMC, "Generic model checker for concurrent C programs", opened December 2026 [link](https://github.com/MPI-SWS/genmc) | `read` |
| <a id="r32"></a>32 | Linux 7.4, `include/linux/sched.h`, field `usage` of a task [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/include/linux/sched.h) | `read` |
| <a id="r33"></a>33 | Linux 7.4, `include/linux/skbuff.h`, field `users` of a packet [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/include/linux/skbuff.h) | `read` |
