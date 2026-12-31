<!-- HP-05.89 | deep | M -->
# Compare-and-Swap (CAS)
`HP-05.89` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Synchronization Primitives · about 67 minutes

Compare-and-swap changes a value only if it's still the one you saw, and tells you the truth if it isn't. Processors have it built in, databases have it as a condition on a change, and the tool with which most programmers share their code uses it whenever somebody sends something. After this page you can explain at dinner how two people update one number without losing anything and without a lock, write such a loop, say what it costs when eight threads want it at once, and choose something better when it doesn't fit.

**Needs**: [Race Conditions & Critical Sections](../../concurrency-basics/race-conditions-critical-sections/README.md). **Leads to**: [Mutex](../mutex/README.md), [Atomics & Memory Barriers](../atomics-memory-barriers/README.md), [ABA Problem](../../concurrency-challenges/aba-problem/README.md), [Lock-Free Data Structures](../lock-free-data-structures/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">The Record on the Chalkboard</a></td><td>How the best game of the year disappears, and nobody notices</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Say What You See</a></td><td>One sentence instead of a guard, and why a "no" is worth something</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Eight People at One Board</a></td><td>A shout for nothing, a crowd at ten o'clock, and three ways out</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Board to a Number in Memory</a></td><td>The same arcade inside a computer, its nine words, and where you met it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Using CAS -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Using CAS</h3>
    <h8>One sentence, many uses</h8></td>
    <td nowrap><code>US-05</code></td><td><a href="#us-05">The CAS Loop</a></td><td>The four lines to know by heart, and how six languages say them</td></tr>
    <tr><td nowrap><code>US-06</code></td><td><a href="#us-06">Early Exit & Side Effects</a></td><td>Why a record is hardly ever written, and what must not stand inside the loop</td></tr>
    <tr><td nowrap><code>US-07</code></td><td><a href="#us-07">Fetch-and-Add & Its Limit</a></td><td>The button on the wall, what it can do, and why it can't stop at 100</td></tr>
    <tr><td nowrap><code>US-08</code></td><td><a href="#us-08">Striped Counters (LongAdder)</a></td><td>One counter becomes many cells, and what the sum then means</td></tr>
    <tr><td nowrap><code>US-09</code></td><td><a href="#us-09">Version Columns & ETags</a></td><td>The same sentence when the board stands in a database or behind a network</td></tr>
    <tr><td nowrap><code>US-10</code></td><td><a href="#us-10">Loop, Button, Pads or Mutex</a></td><td>Four questions that decide, and what each choice costs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 30 minutes</td></tr>
    <!-- The Instruction -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Instruction</h3>
    <h8>One word, one step</h8></td>
    <td nowrap><code>CI-11</code></td><td><a href="#ci-11">cmpxchg, casal & LL/SC</a></td><td>Three machine codes for the same loop, and why a try may fail for no reason</td></tr>
    <tr><td nowrap><code>CI-12</code></td><td><a href="#ci-12">One Line, Two Cores</a></td><td>Where the cache line lies at every moment, in 165 nanoseconds</td></tr>
    <tr><td nowrap><code>CI-13</code></td><td><a href="#ci-13">Every Order of Steps</a></td><td>A proof by trying them all, for two and three players</td></tr>
    <!-- A Crowd -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>A Crowd</h3>
    <h8>One word for eight cores</h8></td>
    <td nowrap><code>CC-14</code></td><td><a href="#cc-14">CAS Contention & Retry Waste</a></td><td>What 1 to 10 threads get done, and why the mutex wins the race of madmen</td></tr>
    <tr><td nowrap><code>CC-15</code></td><td><a href="#cc-15">Exponential Backoff</a></td><td>What stepping back brings, whom it hurts, and when it's wrong</td></tr>
    <!-- Designs & Traps -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Designs & Traps</h3>
    <h8>What one word can stand for</h8></td>
    <td nowrap><code>CD-16</code></td><td><a href="#cd-16">One Word for a Whole Structure</a></td><td>8 bytes, 16 bytes, a pointer, and the trap called ABA</td></tr>
    <tr><td nowrap><code>CD-17</code></td><td><a href="#cd-17">The Loop That Stops at 128</a></td><td>Why a Java counter runs well up to 128 and then never again</td></tr>
    <tr><td nowrap><code>CD-18</code></td><td><a href="#cd-18">Consensus Number</a></td><td>Why processors have CAS and not only a button</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Where it went wrong, and what replaced it</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Jenkins, 2013: Pushed Without a Belief</a></td><td>How a forced push sent projects two months back in time</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Linux lockref, 2013 to 2023</a></td><td>A lock and a counter in one word, and a polite pause that cost a factor of five</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">PostgreSQL 19: From the Loop to the Button</a></td><td>One word with three meanings, and what had to change before a subtraction was allowed</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>In five steps</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">The Board in Five Steps</a></td><td>From a lost record to two programs that share a database</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Four tasks, from a sum to a record in one statement, with answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">Common Mistakes & Formulas</a></td><td>What people believe about CAS, what's true, and the five sums</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Glossary</a></td><td>The terms of Levels 2 and 3 with their pictures from the arcade</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
An arcade at the end of a pier, with eight pinball machines and one chalkboard. No computer needed.

<a id="id-01"></a>
## `ID-01` The Record on the Chalkboard
<!-- The Idea | A scene | How the best game of the year disappears, and nobody notices -->
Eight pinball machines stand in a row, all of the same kind, and next to the door hangs a chalkboard: **RECORD 70**. That's in thousands of points. Haruto, who owns the place, has one rule: whoever beats the record may write it up.

![A pinball machine from the front. Under its glass lie bumpers, targets and two flippers. Above it stands a painted picture with four little number wheels that show the score 460](./figures/pinball.jpg)

*Figure 1: A pinball machine called Olympics. The little wheels in the picture show the score, and they turn back to zero for the next game. What stays is only what somebody writes down. Photo: Rhododendrites, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Olympics_pinball_2.jpg). Scaled down.*

On a busy Saturday two games end in the same minute. Baran has 75, Jovan has 90. Both look over to the board from their machines and read 70. Both know: mine is higher.

![Three pictures. Baran with 75 and Jovan with 90 both read 70 on the board. Jovan wipes the 70 and writes 90. Then Baran, his eyes on the wet sponge, wipes again and writes 75](./figures/lost.svg)

*Figure 2: Both kept to the rule. Baran compared his 75 with a number that was no longer there.*

Jovan gets there first, wipes away the 70 and writes 90. Then Baran comes, still telling a friend about his last ball. One stroke with the wet sponge, and the board is black. What did it say? He could have told you at once: 70, he had just looked. He writes 75 and is happy.

The best game of the year is gone, and nobody will notice. 75 is more than 70, so the board looks right.

What went wrong? Baran **looked**, then he **thought**, then he **wrote**. In the time between looking and writing the world changed, and nothing told him. If he had come first, all would have been well: Jovan's 90 would have replaced his 75. So on most evenings the rule works, and that's the worst kind of mistake.

<a id="id-02"></a>
## `ID-02` Say What You See
<!-- The Idea |  | One sentence instead of a guard, and why a "no" is worth something -->
Haruto could put a guard in front of the board who lets one person in at a time. But then everybody waits when somebody stands there and dreams. He does something smaller. He paints a sentence on the wall:

> Hand on the board. Say what you see and what you want to make of it, in one breath: **"If it says 70, make it 75."**

If the board does say 70, you wipe and write, and only then does your hand come off. If it says anything else, you change nothing. But now you've read what it really says. Nobody else writes while a hand lies on the board, and it lies there for a second or two, because all the thinking was done before.

![Two pictures. Jovan says: if it says 70, make it 90, and the board changes from 70 to 90. Baran says: if it says 70, make it 75, but the board says 90, and nothing is changed](./figures/cure.svg)

*Figure 3: The same Saturday with the new rule. Baran is just as late as before, but this time his sentence doesn't fit the board, so it does nothing.*

Baran reads 90. His 75 isn't a record any more, so he goes back to his machine. He has lost two seconds, and the 90 stays.

What if Baran is the faster one? That's the more interesting evening:

![Three pictures. Baran makes 75 out of 70. Jovan says: if it says 70, make it 90, and reads 75 instead. He thinks again and says: if it says 75, make it 90. The board says 90](./figures/again.svg)

*Figure 4: Jovan's first sentence fails and brings him the 75. He compares again, and his second sentence fits.*

| Step | Who | Says | Board before | What happens | Board after |
|---:|---|---|---:|---|---:|
| 1 | Baran and Jovan | nothing, they look from their machines | 70 | both know 70 | 70 |
| 2 | Baran | "If it says 70, make it 75" | 70 | done | 75 |
| 3 | Jovan | "If it says 70, make it 90" | 75 | nothing, but now he knows 75 | 75 |
| 4 | Jovan | "If it says 75, make it 90" | 75 | done, because 90 is more than 75 too | **90** |

In both evenings the board ends at 90. Nobody asked for permission, and nobody had to wait while somebody else was thinking. **You say what you believe. If you were wrong, the answer already contains the truth, and you decide again.**

<a id="id-03"></a>
## `ID-03` Eight People at One Board
<!-- The Idea |  | A shout for nothing, a crowd at ten o'clock, and three ways out -->
Two more things happen on that Saturday.

**The shout.** On his way to the board Baran called "NEW RECORD!", and everybody turned round. A few seconds later he read 90, and the record was Jovan's. What you do on the way to the board happens once for each try, also for the tries that fail. So first the sentence, then the shout.

**The crowd.** Under the record hangs a second board: **GAMES TODAY 412**. After each game the player makes it one more. At ten o'clock Haruto turns the machines off, eight games end in the same moment, and eight people stand in front of one small board. All of them have read 412. The first one says "If it says 412, make it 413", and it's done. The seven others say the same sentence and hear: it says 413. The next one wins with 413, and six are wrong again.

![Eight people crowd round a small board that says GAMES TODAY 412. All of them say: if it says 412, make it 413](./figures/crowd.svg)

*Figure 5: Eight people, and eight times the same sentence. Only the first one is right.*

In the worst case that's 8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 = 36 sentences for eight games. 28 of them were for nothing, and each one kept the board busy.

Haruto sees three ways out.

![Three pictures. Nahia and Baran at the board, and one lets the other go first. Nahia presses the button of a counter, and it goes from 412 to 413. Nahia makes a stroke on the pad of her own machine, number 7](./figures/ways.svg)

*Figure 6: Fewer hands at the same time, a board that adds by itself, or no common board at all.*

1. **Step back.** Whoever was wrong waits a moment before trying again, and not everybody equally long. Then fewer hands reach for the board at the same time.
2. **A counter with a button.** He screws one on the wall: press it, and it shows one more. Nobody has to say what they see, because the counter adds to whatever is there. So nobody can be wrong. But it can only add one. It doesn't know what a record is.
3. **Eight pads.** Each machine gets a pad of its own, and everybody makes their strokes there. After closing time Haruto adds up eight numbers. Nobody ever stands in anybody's way. The price: during the evening nobody can read the total anywhere.

<a id="id-04"></a>
## `ID-04` From the Board to a Number in Memory
<!-- The Idea |  | The same arcade inside a computer, its nine words, and where you met it today -->
The game now also runs on phones, and a computer keeps the record of all players. It serves many of them at the same time. For each one a small worker inside the program follows its instructions, and such a worker is called a **thread**. The record is one number in **memory**, the place where a computer keeps what it's working on, and all threads can read and write it.

A thread that ends a game does what Baran did: it reads the number, compares it with its own, and writes. If another thread writes in between, a record is lost, without any message. So the computer has Haruto's sentence too. The processor, the part that does the computing, knows it as one single order: "If there's a 70, write 75, and tell me what you found."

![On the left Baran's thread with 75, on the right Jovan's thread with 90. Between them lies the number 70. Baran's arrow says: if 70, then 75. Jovan's arrow says: if 70, then 90](./figures/computer.svg)

*Figure 7: The same moment in a computer. Both threads believe 70. The number itself accepts only one of the two sentences.*

| In the arcade | In the computer | In one sentence |
|---|---|---|
| A player | **Thread** | A worker inside a program. Several of them run at the same time. |
| The number on the board | **Shared number** | A number in memory that several threads read and change. |
| A look from the machine | **Load** | Reading the number. It can be out of date a moment later. |
| "If it says 70, make it 75" | **Compare-and-swap**, or **CAS** | Writes the new value only if the expected one is still there, and says what it found. |
| Thinking and trying again | **Retry loop** | Read, compute, try, and again with what the failed try has brought. |
| Leaving because 90 is more | **Early exit** | Nothing to write, so no try. |
| The shout on the way | **Side effect** | Something that happens inside the loop and can't be taken back. |
| The counter with the button | **Fetch-and-add** | The processor adds in one step. There's nothing to believe, so nothing fails. |
| Eight pads | **Striped counter** | One number, split into one per thread and added up when somebody asks. |

- **Where the picture stops being true.** At the board you see the others coming, and you can let them go first. A thread sees nobody: it learns that it was too late only after its try. A person can also faint with the hand on the board, and then nobody gets on. A thread can't be stopped halfway through its sentence: either it has happened or it hasn't. And the sentence itself takes a few billionths of a second. The slow part is fetching the number from the part of the processor that changed it last.
- **Where you've met it.** You wanted to save a page that several people edit, and the program said "somebody has changed this page in the meantime". You had picked a seat on a plan, and at the last click it was gone. Both times somebody compared what you believed with what was there.

**In one breath**: Compare-and-swap means that you say what you believe and what you want to make of it, in one step. If you're right, it's done, and if you're wrong, nothing is changed and you learn the truth and decide again. So nobody's work gets lost and nobody waits for a daydreamer, but when a crowd wants the same number at once, most of the tries are for nothing.

How do you write that sentence in a program, when is the button better, and what replaces it when the board stands in another city?

# Level 2: How it works
The game has a million players now. One server keeps their record, and eight of its threads want to change it in the same moment. A second server is about to come.

**Words of this level.** A **server** is a computer that answers the questions of many others. A **database** is a program that keeps data safely on disk, in tables, and a **row** is one line of a table. A **word** is a piece of memory that the processor handles in one go, 8 bytes here. A **byte** is the smallest piece of memory with an address, and it has eight **bits**, each 0 or 1. **Atomic**: a step that nobody can get in between. **Core**: the part of a processor that runs one thread at a time. A **microsecond** (µs) is a millionth of a second and a **nanosecond** (ns) a thousandth of that. **Mutex**, or lock: a key that exists once. Whoever has it may touch the data, the others wait ([Mutex](../mutex/README.md)). **Lock-free**: whoever is stopped in the middle, some other thread still gets on. **Contention**: several threads want the same word at the same time. **Transaction**: a change in a database that happens completely or not at all.

```mermaid
flowchart LR
  L["1 look<br/>seen = board"] --> T{"2 think<br/>mine > seen?"}
  T -->|"no"| E["leave,<br/>nothing written"]
  T -->|"yes"| C{"3 try: if board<br/>is still seen,<br/>write mine"}
  C -->|"done"| R["4 shout<br/>NEW RECORD"]
  C -->|"failed: seen is now<br/>what was found"| T
```

*Figure 8: The loop. A failed try leads back to thinking and not to looking, because it has brought the new number with it.*

One score goes this way:

1. **Look.** The thread reads the board: 70. That's an ordinary read, and other threads can read at the same time.
2. **Think.** Is mine more than what I saw? If not, leave.
3. **Try.** Write mine if the board still holds what I saw. If it doesn't, take what was found as the new "seen" and go back to 2.
4. **Act.** Only now, behind the loop, send the message that there's a new record.

## Reference arcade
| Parameter | Value | Origin |
|---|---|---|
| Record at the start | 70 (thousand points), an 8-byte number | set |
| Players of the story | Baran brings 75, Jovan 90. With three players Nahia brings 80 | set |
| What must never happen | the board ends below 90 | |
| Games today | 412 at ten o'clock, and 8 players add 1 each | set |
| Tickets for Sunday's final | 100, never one more | set |
| Threads under load | 8 | set |
| One update, nobody else there | 8.6 ns | measured here |
| One try when 8 threads want the same number | 50.3 ns | measured here |
| Lock and unlock a free mutex | 10.5 ns | measured in [Mutex](../mutex/README.md#lc-19) |
| A question to the database and back | 1 ms = 1,000,000 ns | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. "Measured here" means one Apple computer, described at the start of Level 3.

<a id="us-05"></a>
## `US-05` The CAS Loop
<!-- Using CAS | One sentence, many uses | The four lines to know by heart, and how six languages say them -->
A CAS alone is a question with yes or no. What makes it useful is the loop around it. In C it looks like this, and `seen` is the clever part: if the try fails, the function puts what it found into `seen`.

```c
static int write_up(long mine) {                    // 1: I wrote it. 0: somebody was better
    long seen = atomic_load(&board);                // look
    while (mine > seen) {                           // think
        atomic_fetch_add(&tries, 1);
        if (atomic_compare_exchange_strong(&board, &seen, mine)) return 1;     // try
    }                                               // it failed, and `seen` holds what's really there
    return 0;
}
```

- **Weak or strong?** C has the function in two forms. `strong` fails only if the value is another one. `weak` may now and then fail without a reason, and in a loop that does no harm. More in [CI-11](#ci-11).
- **You don't look again after a failure.** The failed try was a look. A loop that reads once more isn't wrong, only slower.
- **`mine` must be computed from `seen`**, or compared with it, inside the loop. Whoever computes the new value once and then repeats only the try writes a result from an old world.
- **It never blocks anybody.** A thread that's stopped between look and try holds nothing. The others go on, and later its try simply fails. With a lock, everybody would wait for it.
- **One thread can still be unlucky.** Each failure means that somebody else has succeeded in the meantime. So the whole gets on, but nobody promises you when it's your turn.

| Language | The try | What it answers |
|---|---|---|
| C, C++ | `atomic_compare_exchange_weak(&board, &seen, mine)` | true or false, and `seen` holds what was found |
| Java | `board.compareAndSet(seen, mine)` | true or false. `compareAndExchange` answers with the value found [[1]](#r1) |
| Go | `atomic.CompareAndSwapInt64(&board, seen, mine)` | only true or false, so look again after a failure [[2]](#r2) |
| Rust | `board.compare_exchange(seen, mine, ...)` | `Ok(found)` or `Err(found)` [[3]](#r3) |
| JavaScript | `Atomics.compareExchange(cells, 0, seen, mine)` | the value found: it worked if that's `seen` [[4]](#r4) |
| Python | nothing in its standard library for memory. For a database it's in [US-09](#us-09) | |

Go, Rust and JavaScript are quoted from their manuals and weren't run here.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)

<a id="us-06"></a>
## `US-06` Early Exit & Side Effects
<!-- Using CAS |  | Why a record is hardly ever written, and what must not stand inside the loop -->
What stands between the look and the try has two duties: leave early if there's nothing to do, and do nothing that can't be repeated.

**Early exit.** How often does a record fall? The second score of the day beats the first with chance 1/2, the third is the best of three with chance 1/3, the millionth with 1/1,000,000. So among a million scores in random order the record is written 1 + 1/2 + 1/3 + ... + 1/1,000,000 = 14.4 times on average (**calc**, tries.py). All the other threads only read, and reading doesn't disturb anybody: 8 threads together look 4,839 million times a second here, and one thread 609 million times.

- **The trap**: a loop that also writes 90 over 90 takes the number away from all the others, for nothing.
- **The case in which it doesn't help**: scores that only ever rise, such as a clock or a serial number. There each one is a new record.

**Side effects.** The loop's body runs once per try. With 8 threads that all want to write, one update needed 4.49 tries here, so a message sent inside the loop would go out four to five times. Java's own documentation asks that the function given to `updateAndGet` be "side-effect-free, since it may be re-applied" [[1]](#r1).

```java
record.updateAndGet(old -> { mail.send("NEW RECORD " + mine); return Math.max(old, mine); });   // wrong: runs per try
long before = record.getAndAccumulate(mine, Math::max);                                         // right
if (before < mine) mail.send("NEW RECORD " + mine);                                             // once, by the winner
```

The second form has a price: `getAndAccumulate` writes on every call, also 90 over 90. Put `if (mine > record.get())` in front of it, and a score that's no record only reads.

Two winners can still send their messages in the wrong order: Baran's 75 first on the board, but second in the mail. If that matters, put the number into the message and let the reader keep the higher one.

Sources: [[1]](#r1)

<a id="us-07"></a>
## `US-07` Fetch-and-Add & Its Limit
<!-- Using CAS |  | The button on the wall, what it can do, and why it can't stop at 100 -->
If the new value is a simple function of the old one, the processor can compute it itself. It takes the number, adds, writes, and tells you what was there before. There's no gap in between, so there's nothing to believe, and no try fails.

| You want | Ask for | Does the processor have a button for it? |
|---|---|---|
| add n | `fetch_add` | yes |
| set one bit | `fetch_or` | yes |
| raise a maximum | `fetch_max` | in newer phones and Macs yes (Arm), in most PCs and servers no (x86-64). There the compiler writes a CAS loop |
| add only if the result stays at most 100 | nothing | no, write the loop yourself |

C++ gets `fetch_max` for its atomic numbers with C++26, after the paper P0493 [[5]](#r5). How the instructions are called is in [CI-11](#ci-11).

**The last row is the interesting one.** Sunday's final has 100 seats. The button can count buyers, but it can't stop at 100. There are two ways to do it:

```c
static int take(int n) {                                    // 1: they're yours. 0: not enough left
    if (n < 1 || n > TICKETS) return 0;                     // 0, a negative and a huge number
    int seen = atomic_load(&sold);
    while (seen <= TICKETS - n)
        if (atomic_compare_exchange_weak(&sold, &seen, seen + n)) return 1;
    return 0;
}
static int take_blind(int n) {                              // add first, and take it back if it was too much
    if (n < 1 || n > TICKETS) return 0;
    if (atomic_fetch_add(&sold, n) + n <= TICKETS) return 1;
    atomic_fetch_sub(&sold, n);
    return 0;
}
```

`take` believes a number and makes sure of the limit before it writes. `take_blind` presses the button first and takes it back if that was too much. Both never hand out a 101st ticket. The difference is what the others see in between. 98 tickets are sold. A family asks for 3, which is too many, and Jovan asks for 1, which is fine. A program that tries all orders of steps ([CI-13](#ci-13)) finds this:

```text
$ python3 orders.py blind
98 sold, wishes for 1 and 1 and 1: 6 orders. The word ends at 100 (6)
   highest number on the way: 101
98 sold, wishes for 3 and 1: 4 orders. The word ends at 98 (2), 99 (2)
   highest number on the way: 102
```

- **Three people who want 1 each** are treated right in all 6 orders: two get the last tickets, one is refused. But the word shows 101 for a moment.
- **The family and Jovan** aren't. In 2 of the 4 orders both are refused, and the word ends at 98 with two tickets left. For a moment the family's 3 lay on top, 101 in all, and Jovan was told "sold out".
- **With the loop** he gets his ticket in every order, and the number never passes 100 (`python3 orders.py tickets` shows it).
- **Is the second way wrong, then?** Not always. The Linux kernel counts the memory of a group of processes like this, "to avoid an expensive CAS", as the comment says. It accepts that a large request that fails may lock out a small one at the same moment, because the error is limited to the difference between the two sizes [[6]](#r6). For seats that you sell, take the loop.

Sources: [[5]](#r5)[[6]](#r6)

<a id="us-08"></a>
## `US-08` Striped Counters (LongAdder)
<!-- Using CAS |  | One counter becomes many cells, and what the sum then means -->
If a number is written often and read rarely, the crowd itself is unnecessary. Give each thread a pad, and add up when somebody asks.

![Above, eight threads point at one number. Below, each of the eight threads has a cell of its own with 52 or 51 strokes, and a bracket adds them up to 412](./figures/pads.svg)

*Figure 9: Above, eight threads want one number. Below, nobody meets anybody, and only the reader has work to do.*

With a cell per thread, 8 threads made 888 million updates a second here, against 4.43 million with the loop. `LongAdder`, a ready-made counter in Java, does it for you. It calls the pads *cells*, and it decides by itself how many it needs [[7]](#r7):

1. As long as nobody gets in the way, all updates go to one number, with a CAS. It needs no pads yet.
2. The first failed try creates 2 cells. Each thread picks one by a number of its own.
3. If a thread still collides with another one, the number of cells doubles, up to the power of two at or above the number of processors. With 10 cores that's 16 cells.

- **Price in memory**: memory moves between cores in packets of 64 or 128 bytes. Two pads in one packet would be one board again. So Java leaves 128 bytes empty before and behind each cell [[8]](#r8), and 16 cells take 16 × 256 = 4,096 bytes and a bit more (**calc**), instead of 8 for the bare number. More about these packets is in [Cache Lines & False Sharing](../../../hardware-silicon/memory-hierarchy/cache-lines-false-sharing/README.md).
- **Price in meaning**: `sum()` reads one cell after the other while the others go on writing. It's good for "games today". It's wrong for "is one of the 100 tickets left", because two threads can both read 99.
- **It works for the record too**: the largest of eight largest numbers is the largest of all. `LongAccumulator(Long::max, ...)` does that. The order must not matter for the function, as with adding or with the maximum.

Sources: [[7]](#r7)[[8]](#r8)

<a id="us-09"></a>
## `US-09` Version Columns & ETags
<!-- Using CAS |  | The same sentence when the board stands in a database or behind a network -->
Now the second server comes, and the record moves into a database. (The table below also names HTTP, the language in which browsers and servers talk. `PUT` is its word for "store this", `If-Match` a line that you add with your condition, and 412 the number for "the condition isn't true". An *object store* keeps whole files under a name and is reached over HTTP.) No instruction reaches across a network, but the sentence does: "Write this, if it's still the version that I read."

```sql
SELECT value, version FROM board WHERE id = 1;                                    -- 70, version 6
UPDATE board SET value = 90, version = version + 1 WHERE id = 1 AND version = 6;  -- Jovan: 1 row
UPDATE board SET value = 75, version = version + 1 WHERE id = 1 AND version = 6;  -- Baran: 0 rows, so read again
```

The number of changed rows is the answer. Zero rows means: your belief was old. And if both statements arrive in the same moment? The database lets one change the row and makes the other one wait, and then it checks the condition again on the new row ([State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md#uh-13) shows PostgreSQL doing it). The program that does this with two real processes is step 5 of [BY-22](#by-22).

```mermaid
sequenceDiagram
  participant J as Jovan's server
  participant D as Row in the database
  participant B as Baran's server
  J->>D: read
  B->>D: read
  Note over D: value 70, version 6<br/>both have seen it
  J->>D: if version 6: write 90
  D-->>J: 1 row, version is 7
  B->>D: if version 6: write 75
  D-->>B: 0 rows
  B->>D: read
  D-->>B: value 90, version 7
  Note over B: 75 is less: leave
```

*Figure 10: The first evening once more, with two servers and a row for a board. The "no" doesn't bring the truth here, so Baran's server has to ask for it.*

| Where | What you believe | The try | The "no" | Does the "no" bring the truth? |
|---|---|---|---|---|
| Memory | the old value | the CAS instruction | the value found | yes |
| Database | a version column | `UPDATE ... WHERE version = 6` | 0 rows | no, read again |
| HTTP | the `ETag` of the last answer | `PUT` with `If-Match` | status 412 | no, read again |
| Object store, such as Amazon S3 | an `ETag`, or "doesn't exist yet" | `If-Match`, `If-None-Match` [[9]](#r9) | 412 Precondition Failed. Also 409 if a delete came in between, and then the upload may be tried again | no |
| Git | the commit that the branch pointed to when you last looked | `git push --force-with-lease`, see [RC-19](#rc-19) | rejected, "stale info" | no, fetch first |

An `ETag` is a short text by which a server names one version of a document ([HTTP Caching](../../../apis-backend/http-messages/http-caching/README.md)), and a request with such a condition is a [conditional request](../../../apis-backend/correctness-patterns/conditional-requests/README.md). Git and a small database, SQLite, ran for this page. HTTP, S3, PostgreSQL and MySQL are told from their manuals.

- **A version is better than the value.** If the record goes 70, 90 and back to 70, the value looks as if nothing had happened. The versions are 6, 7 and 8. This trap has a name, ABA, and it returns in [CD-16](#cd-16).
- **A try is expensive here.** It takes a trip of 1 ms and not 50 ns, and between look and try there may be a person who fills in a form for minutes. When a lock on the row is better is the question of [Optimistic vs Pessimistic Locking](../../../data-storage/isolation-locking/optimistic-vs-pessimistic-locking/README.md).
- **0 rows can also mean that your own first try worked** and only its answer got lost on the way. Before you try again after a broken connection, look whether the change is already there.
- **Read again in a new transaction.** Databases keep transactions apart more or less strictly, in several levels. PostgreSQL checks the condition again on the new row at its default level, READ COMMITTED. At the stricter levels it answers with an error, and the whole transaction has to be repeated [[30]](#r30). In MySQL's default level a second `SELECT` in the same transaction shows the old version once more [[31]](#r31), so a loop inside one transaction would go round for ever.
- **There's a button here too**: `UPDATE board SET value = value + 1 WHERE id = 2` needs no version. The database adds to whatever is there.

Sources: [[9]](#r9)[[30]](#r30)[[31]](#r31)

<a id="us-10"></a>
## `US-10` Loop, Button, Pads or Mutex
<!-- Using CAS |  | Four questions that decide, and what each choice costs -->
Choose by what you change and by how crowded it is, in this order.

```mermaid
flowchart TB
  A{"Does the change fit<br/>into one word?"} -->|"no"| M["Mutex, or a new copy<br/>for each change (CD-16)"]
  A -->|"yes"| B{"Can the processor<br/>compute it itself?"}
  B -->|"yes, and it's written<br/>often, read rarely"| P["Pads"]
  B -->|"yes"| F["fetch_add,<br/>fetch_or, fetch_max"]
  B -->|"no"| C{"Do many threads want it<br/>all the time?"}
  C -->|"no"| L["CAS loop"]
  C -->|"yes"| S["Measure: mutex, pads<br/>or fewer writes"]
```

*Figure 11: The loop is the answer when the button can't do it and the crowd is small.*

What the choices bring with 8 threads, in million updates a second, measured in [CC-14](#cc-14):

| Rest between two updates of a thread | CAS loop | `fetch_add` | Mutex |
|---|---:|---:|---:|
| none, all of them always want it | 4.44 | 19.8 | 43.4 |
| 0.3 µs of other work | 3.08 | 12.8 | 2.15 |
| 1 µs of other work | 6.24 | 6.81 | 1.33 |
| 10 µs of other work | 0.79 | 0.79 | 0.72 |

- **Look at how much else your threads do.** From about 1 µs of other work on, loop and button are equally good. Below that the button does about three times as much or more.
- **In the first row the mutex wins by far**, which surprises most people. The reason is in [CC-14](#cc-14), and it isn't that locks are cheap.
- **Two words that belong together are a case for the mutex**, unless you can pack them into one. Two single CAS aren't one: between them everybody can see the new record with the old name.

What does the processor do in that one step, what does a failed try cost, and how can a mutex be faster than something without a lock?

# Level 3: Under the hood
One instruction with its registers, and one cache line on its way between two cores. A proof by trying every order. What a crowd costs, measured with 1 to 10 threads. Then the traps: the same value that isn't the same state, a Java loop that stops at 128, and three cases from Jenkins, Linux and PostgreSQL.

**Words of this level.** **Instruction**: the smallest order that a processor carries out. **Register**: one of the few places inside the processor that hold a number while it's in use, such as `x8` or `rax`. **Cache line**: the packet in which memory moves between the cores, 128 bytes on this computer and 64 on most others. **Cycle**: the beat of the processor. **Median**: the middle one of all results. **Kernel**: the innermost part of the operating system. **Commit**: in Git, one saved state of a project; also the message that explains it. **Pointer**: a number that says where in memory something lies.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | the computer used |
| Cores | 8 fast and 2 slow ones. A program can't choose, so "10 threads" means that two of them get a slow core | the computer used |
| Software | macOS 27.3, Apple clang 21 with `-O2`, Java 26, Python 3.9 and 3.15, Git 2.50.1 | the computer used |
| Each measured value | median of 11 rounds of 12 ms, with the smallest and the largest | measured |
| What counts as a difference | more than a third. Less is a tie | set |
| A cache line comes from another core | 50 ns | set, near the 50.3 ns per try with 8 threads |
| A compare-and-swap on a line that's already there | 5 ns | set. One atomic exchange took 5.3 ns in [Mutex](../mutex/README.md#lc-19) |

<a id="ci-11"></a>
## `CI-11` cmpxchg, casal & LL/SC
<!-- The Instruction | One word, one step | Three machine codes for the same loop, and why a try may fail for no reason -->
Haruto's sentence has three parts: where, what you believe, what you want. The instruction has the same three. Here is a loop that raises the record, compiled by Apple's clang 21 for three kinds of processors. Only the first one ran here. Of the third the program prints the look and the pair, `python3 asm.py all` prints the rest.

```text
$ python3 asm.py
arm64, Apple M1 (Armv8.1 and later)
      ldr x8, [x0]
  LBB0_1:
      cmp x1, x8
      b.le LBB0_3
      mov x9, x8
      casal x9, x1, [x0]
      cmp x9, x8
      mov x8, x9
      b.ne LBB0_1
  LBB0_3:
      ret
x86-64, compiled only
      movq (%rdi), %rax
  LBB0_1:
      cmpq %rax, %rsi
      jle LBB0_3
      lock  cmpxchgq %rsi, (%rdi)
      jne LBB0_1
  LBB0_3:
      retq
arm64 before Armv8.1
      ldr x9, [x0]
      ...
      ldaxr x8, [x0]
      cmp x8, x9
      b.ne LBB0_1
      stlxr w9, x1, [x0]
      ...
```

Read the first one like this: `x0` is the place of the board, `x1` is mine, `x8` is what I saw. `casal x9, x1, [x0]` says "if [x0] holds x9, write x1", and leaves in `x9` what it found. On x86-64 `lock cmpxchg` always takes the belief from `rax` and puts the found value there.

**The registers, before and after.** Baran's try succeeds. Jovan's first one fails and brings the 75, so his second one fits:

```text
$ python3 registers.py
casal x9, x1, [x0]
                  x9   x1   board
Baran  before     70   75      70
       after      70   75      75   x9 is what he believed: done
Jovan  before     70   90      75
       after      75   90      75   x9 is something else: failed
Jovan  before     75   90      75
       after      75   90      90   x9 is what he believed: done
```

- **The answer is the old value, not a yes.** The program compares `x9`, what was found, with `x8`, what it believed. x86-64 also sets a flag, which `jne` reads.
- **The letters** `a` and `l` in `casal` are about the order in which other reads and writes become visible. [Mutex](../mutex/README.md#mo-16) shows why it matters, and [Atomics & Memory Barriers](../atomics-memory-barriers/README.md) is the page for it.
- **What a failure costs depends on the processor.** Intel's manual says that a locked compare-and-exchange always writes, on failure the old value once more: "The processor never produces a locked read without also producing a locked write" [[10]](#r10). So there a failed try takes the line away from all others. On the M1 it doesn't, as long as nobody writes: 8 threads whose tries can only fail did 321 million a second, and one thread 48.8 million. They don't get in each other's way. But a failed try isn't cheap there either: alone it takes 20 to 25 ns, longer than a look and a good try together (8.6 ns). Why isn't explained here.

**The third code is Arm's older way**, called *load-linked/store-conditional* (LL/SC). `ldaxr` reads and begins to watch the line. `stlxr` writes only if nobody has touched the line since. That can also fail when the value never changed: an interrupt came, or somebody wrote another number on the same line. C++ hands this down to you with two functions:

| | `compare_exchange_weak` | `compare_exchange_strong` |
|---|---|---|
| May fail although the value fits | yes, "may fail spuriously" [[11]](#r11) | no |
| Before Armv8.1 | one pair | a loop around the pair |
| With `casal` or `cmpxchg` | one instruction | the same instruction |
| Take it | when you loop anyway | when a single "no" has a meaning, such as "somebody else has this job" |

![The control panel of a big computer from the 1970s, black, with hundreds of small lamps in rows, switches and round knobs, and the words System 370. Two hands turn the knobs](./figures/system-370.jpg)

*Figure 12: The control panel of an IBM System/370. Mark Smotherman's history of such instructions says that this family got COMPARE AND SWAP in February 1973, together with a double one [[12]](#r12). Photo: Yves Tessier, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Ordinateurs_centraux_348-3-001-2_%28edit%29.jpg). Scaled down.*

**The buttons of [US-07](#us-07) are instructions too.** From Armv8.1 on, Arm has them all:

| Operation | Arm, Armv8.1 and later | x86-64 |
|---|---|---|
| `fetch_add` | `ldaddal` | `lock xadd` |
| `fetch_or` | `ldsetal` | `lock or`, or `lock bts` if you need the old bit |
| `fetch_max` | `ldsmaxal` | none, a CAS loop |

Sources: [[10]](#r10)[[11]](#r11)[[12]](#r12)

<a id="ci-12"></a>
## `CI-12` One Line, Two Cores
<!-- The Instruction |  | Where the cache line lies at every moment, in 165 nanoseconds -->
"Hand on the board" is something real. Before a core writes, it needs the cache line for itself alone. All copies in other cores are struck out, and requests of others wait until the instruction is done. Which core may do what with a line is the subject of [Cache Coherence (MESI)](../../../hardware-silicon/memory-hierarchy/cache-coherence/README.md).

Here is the second evening of Level 1 with Baran and Jovan on two cores. The times are the two set values, 50 ns for a trip of the line and 5 ns for a step on a line that's there. A failed try takes the line for itself here, as on x86-64.

![An animation with two cores and the line between them. Both get a copy with 70. Then the line belongs to Baran's core alone and becomes 75. It moves to Jovan's core, his first try fails, his second one makes it 90](./figures/line.svg)

*Figure 13: Three trips of 50 ns and three steps of 5 ns. Nearly all the time goes to the way, not to the work. Computed by line.py.*

```text
$ python3 line.py
 t (ns)  who    what                                            board  line
      0  both   ask for the line, to read                          70  in memory
     50  both   each core has a copy and reads 70                  70  both cores
    100  Baran  has the line alone, Jovan's copy is struck out     70  Baran's core alone
    105  Baran  swap 70 for 75: done                               75  Baran's core alone
    155  Jovan  has the line alone, Baran's copy is struck out     75  Jovan's core alone
    160  Jovan  swap 70 for 90: failed, there is a 75              75  Jovan's core alone
    165  Jovan  swap 75 for 90: done, the line was still here      90  Jovan's core alone
```

- **Jovan's second try is cheap**, because the line is still there. It costs 5 ns and not 55. On a busy line somebody else may have taken it by then, and that's when the trouble starts.
- **At 105 ns** Baran is done, and Jovan still believes in 70. He can't know better: his copy has been struck out, but his `seen` lies in a register, and nobody strikes that out.

<a id="ci-13"></a>
## `CI-13` Every Order of Steps
<!-- The Instruction |  | A proof by trying them all, for two and three players -->
"It worked a million times" proves little about a race. With so few steps a program can try **all** orders. First by hand, for look and write with two players, B for Baran and J for Jovan:

| Order | Board at the end |
|---|---:|
| B looks, B writes, J looks, J writes | 90 |
| J looks, J writes, B looks and leaves | 90 |
| B looks, J looks, B writes, J writes | 90 |
| J looks, B looks, B writes, J writes | 90 |
| B looks, J looks, J writes, B writes | **75** |
| J looks, B looks, J writes, B writes | **75** |

Two of six lose the 90. In both, both have looked before anybody writes, and Baran writes last. The program [build/orders.py](./build/orders.py) finds the same six, and then does it for three players and for the loop:

```text
$ python3 orders.py store
look, then write, 2 players: 6 orders. The word ends at 75 (2), 90 (4)
look, then write, 3 players: 77 orders. The word ends at 75 (16), 80 (24), 90 (37)
```

```text
$ python3 orders.py loop
the loop, 2 players: 6 orders. The word ends at 90 (6)
the loop, 3 players: 121 orders. The word ends at 90 (121)
```

With three players look-then-write ends at 90 in only 37 of 77 orders. The loop ends at 90 in all 121. And this is the crowd at the board, where everybody adds 1:

```text
$ python3 orders.py count
adding 1 with the loop, 1 players: 1 orders. The word ends at 413 (1)
   at most 1 tries together
adding 1 with the loop, 2 players: 6 orders. The word ends at 414 (6)
   at most 3 tries together
adding 1 with the loop, 3 players: 198 orders. The word ends at 415 (198)
   at most 6 tries together
adding 1 with the loop, 4 players: 38,808 orders. The word ends at 416 (38,808)
   at most 10 tries together
```

- **At most n × (n + 1) / 2 tries for n players**: 3, 6, 10, and 36 for the eight at ten o'clock. The reason: each failed try needs somebody else's success since your last look. The last one can fail at most n − 1 times, the one before n − 2 times.
- **The orders aren't equally likely.** 2 of 6 doesn't mean that a third of all evenings go wrong. In a real program the bad ones are rare, and that's why they get into production.
- **What the search doesn't cover**: it assumes that every step is visible to everybody at once, and that no try fails without a reason. The second is harmless, since the loop tries again.

The guarantee that the word goes through one single order of changes that everybody agrees on is called [Linearizability](../../../distributed-systems/consistency-models/linearizability/README.md).

<a id="cc-14"></a>
## `CC-14` CAS Contention & Retry Waste
<!-- A Crowd | One word for eight cores | What 1 to 10 threads get done, and why the mutex wins the race of madmen -->
What if all threads want nothing but to add 1, as fast as they can? Each number here comes from [speed.c](./speed.c):

```text
$ python3 speed.py ways
million updates a second, all threads together: median of 11 runs (smallest-largest)
threads loop                fetch_add           mutex               pads                only look           only failed tries
      1   116 (115-117)       111 (110-111)      89.6 (88.5-90.6)     111 (110-111)       609 (607-612)      48.8 (47.1-48.9)
      2  30.7 (29.7-33.9)    46.2 (36.9-49.2)    55.4 (53.9-56.6)     222 (221-222)      1221 (1220-1224)    80.1 (79.8-80.2)
      4  12.4 (7.7-15.0)     37.5 (18.2-37.6)    25.5 (23.0-32.2)     444 (435-445)      2443 (2439-2447)     160 (160-160)
      6  6.64 (5.47-6.70)    17.6 (17.3-19.0)    34.0 (31.4-35.5)     667 (663-667)      3665 (3659-3670)     240 (240-241)
      8  4.43 (4.40-4.50)    19.4 (12.7-19.8)    43.8 (37.5-46.8)     888 (806-890)      4839 (4545-4893)     321 (272-336)
     10  3.49 (3.08-4.12)    12.5 (12.4-13.2)    46.6 (38.9-49.7)    1027 (911-1044)     5456 (4809-5662)     404 (295-421)

         ------------- loop -------------   turns in a row of one thread
threads  ns/update  tries/update   ns/try    loop  fetch_add  mutex
      1        8.6          1.00      8.6   999.0      999.0    999
      2       32.6          1.51     21.6     2.4        3.0    817
      4       80.9          2.46     32.8     1.9        1.7     86
      6      150.5          3.38     44.5     2.0        1.3     89
      8      225.7          4.49     50.3     2.1        1.3    104
     10      286.4          5.47     52.4     2.4        1.1    120
mutex, 8 threads: 9.9 times the loop. 22.8 ns an update, 11.2 alone, so one change of the owner costs (22.8 - 11.2) x 104 = 1207 ns
```

![A graph with an axis in steps of ten for the updates per second, for 1 to 10 threads. The pads rise to about a thousand million. The mutex stays between 25 and 90 million, fetch_add falls to about 12 million, the loop falls to about 3.5 million](./figures/speed.svg)

*Figure 14: On one shared number several threads get less done than one thread alone, with the loop, the button or the mutex. Only the pads rise, because there each thread has a number of its own. Measured by speed.py on an Apple M1 Max, the axis on the left grows by factors of ten.*

**The loop loses twice.** The time for one update is `tries per update × time per try`, and both grow. A single thread needs one try, and its line never leaves. With 8 threads it's 4.49 tries of 50.3 ns.

How many tries should one expect? If all took strict turns, one of n would win in each round: n tries. If each try comes from a random thread, it's fewer, because a loser holds the fresh value and may be next. By hand for 4 threads: after a success only the winner knows the new number. The next try fails with chance 3/4, the one after that with 2/4, then with 1/4. So it's 1 + 3/4 + 3/4 × 2/4 + 3/4 × 2/4 × 1/4 = 2.22 tries.

```text
$ python3 tries.py
threads  by chance  simulated  strict turns
      1       1.00       1.00             1
      2       1.50       1.50             2
      4       2.22       2.22             4
      6       2.77       2.77             6
      8       3.25       3.24             8
     10       3.66       3.66            10
records among 10,000 scores in random order: 9.8 by the formula, 9.8 played
records among 1,000,000 scores: 14.4 by the formula
```

![A graph with the number of threads and the tries per update. Strict turns rise in a straight line to 10, pure chance rises slowly to 3.7. The measured dots lie close to pure chance with 1, 2 and 4 threads and above it with more, at a little more than half of strict turns with 10](./figures/tries.svg)

*Figure 15: The measured tries lie near pure chance with up to 4 threads and above it with more, and always far below strict turns. Models by tries.py, dots by speed.py.*

**`fetch_add` never retries**, so it only pays for the way of the line. With 8 threads it does 19.4 million a second, and the loop 4.43 million.

**And why is the mutex faster?** Look at the last columns. With 8 threads the same thread gets the mutex about 104 times in a row. A `pthread` mutex sends the others to sleep in the kernel, and a sleeper doesn't pull at the line. So most updates cost what they cost one thread alone. If all the rest of the time goes to the changes of the owner, each one costs 1,207 ns, as the last line of the output works out, shared by about a hundred updates. That's an estimate and not a measurement, but it has the size of a wake-up call. In the loop the thread changes after about two updates. So the mutex wins **because it lets one work and the others wait**. The control is in [CC-15](#cc-15): a loop without any lock also gets fast, as soon as its losers stay away long enough. The mutex pays with fairness, and its speed here isn't a sign that locks are cheap.

**A real program does something between two updates.** Here each of the 8 threads rests for a random time in between:

```text
$ python3 speed.py between
8 threads, a random rest between two updates. million updates a second: median (smallest-largest)
 mean rest, ns   limit loop                fetch_add           mutex               tries in the loop
             0    none  4.44 (4.33-5.23)    19.8 (13.5-19.9)    43.4 (39.5-45.2)     4.48
           100   80.00  3.02 (2.78-3.16)    12.7 (11.8-12.8)    3.90 (3.68-3.99)     7.04
           300   26.67  3.08 (3.06-3.23)    12.8 (11.3-12.8)    2.15 (1.97-2.21)     6.36
          1000    8.00  6.24 (5.80-6.25)    6.81 (6.35-6.83)    1.33 (1.25-1.37)     1.82
          3000    2.67  2.55 (2.45-2.55)    2.56 (2.46-2.56)    1.20 (1.07-1.20)     1.18
         10000    0.80  0.79 (0.74-0.79)    0.79 (0.75-0.79)    0.72 (0.64-0.72)     1.05
```

![A graph with the rest between two updates and the updates per second, the axis on the left in steps of ten. Without a rest the mutex is far above the others, with 100 ns fetch_add is. At 1,000 and 3,000 ns the loop and fetch_add lie together, and the mutex below them. At 10,000 ns all three are close together](./figures/between.svg)

*Figure 16: The picture turns around. Once the threads have 1,000 ns of other work, the loop is as good as the button, and both beat the mutex. Measured by speed.py, the axis on the left grows by factors of ten.*

- **The limit** in the output is 8 threads / rest. With 1,000 ns that's 8 million a second, and from 3,000 ns on the loop comes close to it.
- **With 100 ns** a try fails more often than without a rest (7.04 tries): now hardly any thread gets two updates in a row.
- **The mutex falls behind the button from 100 ns on**, and behind the loop from 300 ns on. That fits with the cost of its hand-over: a thread that finds it taken goes to sleep, and waking one took microseconds in [Mutex](../mutex/README.md#lc-20). At 10,000 ns the number is free nearly always, and the choice hardly matters.
- **Don't size a system by these tables.** It's one processor, and nobody else had work for it. What travels to other machines is the shape, not the number.

<a id="cc-15"></a>
## `CC-15` Exponential Backoff
<!-- A Crowd |  | What stepping back brings, whom it hurts, and when it's wrong -->
Haruto's first way out was: whoever was wrong steps back for a moment. In the loop that's a random pause after each failed try, whose upper limit doubles with each failure up to a longest one.

```text
$ python3 speed.py pause
million updates a second: median (smallest-largest), and how many in a row come from one thread
longest pause 2 threads      in a row        4 threads      in a row        8 threads      in a row
         none  30.5 (26.2-33.0)        2.7  13.6 (11.8-15.0)        1.9  4.42 (4.27-4.43)        2.0
        52 ns  34.6 (21.8-34.9)       61.2  14.1 (10.1-14.1)        3.5  3.29 (3.21-4.37)      101.8
       210 ns  61.1 (34.5-62.9)      517.9  14.6 (7.8-16.9)         4.7  3.80 (3.80-4.78)        2.0
       840 ns  50.9 (50.1-95.6)       19.1  35.8 (13.0-36.3)       18.2  4.82 (4.80-5.37)        2.2
      3359 ns   110 (57-111)       90529.4  92.3 (58.9-92.9)      585.7  6.75 (6.71-6.83)        3.5
     13435 ns   115 (54-115)      343990.0   111 (106-111)      12093.7  21.4 (19.7-24.2)       12.0
```

![A graph with the longest pause and the updates per second for 4 and 8 threads. Both are flat for short pauses. 4 threads rise clearly from about 800 ns on, to around 110 million, and 8 threads only at 13,000 ns, to about 20 million](./figures/pause.svg)

*Figure 17: A short pause brings nothing, a long one a lot. Without a pause it's 13.6 million with 4 threads and 4.42 million with 8. Measured by speed.py, the axis at the bottom grows by factors of ten.*

- **Look at the columns "in a row"** before you copy it. With 4 threads and the longest pause, one thread did 12,093 updates in a row in this run while the others waited, and beside other busy programs still 150 to 820. The sum is about that of one thread alone. So it isn't a crowd that works well together: one works, and the others nap. It's the trade of the mutex once more.
- **It has to be random.** With equal pauses all come back at the same moment. Between computers the same idea is called [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md).
- **It has to be tuned.** A longest pause of 3,359 ns took 4 threads from 13.6 to 92.3 million, and 8 threads only from 4.42 to 6.75. Those needed 13,435 ns. Dice, Hendler and Mirsky tried several such schemes for Java in 2013, with settings for each platform. Their throughput grew "by a factor of up to 12" under medium and high contention [[13]](#r13).
- **It can hurt.** The Linux kernel took a pause out of such a loop, and one test became 5.2 times as fast ([RC-20](#rc-20)).

So first ask whether the crowd is necessary at all. An early exit, a button or pads remove it. A pause only organizes it.

Sources: [[13]](#r13)

<a id="cd-16"></a>
## `CD-16` One Word for a Whole Structure
<!-- Designs & Traps | What one word can stand for | 8 bytes, 16 bytes, a pointer, and the trap called ABA -->
One CAS changes one word. If the record needs a name as well, there are three ways to make one word of it.

| What you have | How | Limit |
|---|---|---|
| up to 8 bytes | pack it: the score in the upper 32 bits, the player's number in the lower | each part must fit into its bits. A time in milliseconds in 32 bits starts again at zero after 2³² / 86,400,000 = 49.7 days. [BY-23](#by-23), exercise 2 builds it |
| 16 bytes next to each other | `lock cmpxchg16b` on x86-64 [[14]](#r14), `caspal` on Armv8.1. Neither was run here | aligned to 16 bytes |
| more | copy it, change the copy, swap the pointer | every try copies everything |

The third way in Java:

```java
record Stats(long record, String player, long games) {}                       // never changed after its creation
AtomicReference<Stats> board = new AtomicReference<>(new Stats(70, "Nobody", 412));

void finished(long score, String player) {
    Stats old, next;
    do {
        old = board.get();
        next = score > old.record() ? new Stats(score, player, old.games() + 1)
                                    : new Stats(old.record(), old.player(), old.games() + 1);
    } while (!board.compareAndSet(old, next));                                // still the same object?
}
```

Whoever reads gets the old board or the new one, never the new record with the old name, and needs no lock.

- **It's good for rare changes**, such as a configuration that changes once an hour. In a crowd with 4.49 tries per update, nearly four of five copies go straight to the garbage.
- **When may the old version be freed?** In Java when nobody has it any more, and the garbage collector knows that. In C somebody may still be reading it. [Read-Copy-Update](../../../operating-systems-virtualization/kernel-internals/read-copy-update/README.md) is one answer.

**ABA.** CAS compares a value, not a history. If the word went from A to B and back to A, the try succeeds although the world has changed. For a record that's harmless: 70 is 70. For a pointer it isn't. You read "the top of the pile is block A, and under it lies C". Before your try, others take A away, put D on the pile, and put A back on top. Your try finds A, as you believed, and makes C the top. D is lost. Two things help:

1. a version number beside the value, in a 16-byte word or in unused bits. It has a fixed width and starts again some day: with 16 bits after 65,536 writes, which is 15 ms in a crowd ([BY-23](#by-23), exercise 1). So take a wide one;
2. fresh objects that are never used again while somebody still has them, as in the Java code above.

Doesn't LL/SC notice every write? Only if the first look is already the watching one, in machine code written by hand. In [CI-11](#ci-11) the first look is an ordinary `ldr`, and the pair inside compares nothing but the value. So with the functions of C, Java or Go, ABA is as real on Arm as on x86-64.

The subject has a page of its own: [ABA Problem](../../concurrency-challenges/aba-problem/README.md).

Sources: [[14]](#r14)

<a id="cd-17"></a>
## `CD-17` The Loop That Stops at 128
<!-- Designs & Traps |  | Why a Java counter runs well up to 128 and then never again -->
A colleague counts games with an `AtomicReference<Integer>`. The tests are green. In production one processor core is suddenly busy for ever, and the counter stands at 128.

```java
    static void wrong(AtomicReference<Integer> games) {
        int old;                                                  // a bare number
        do { old = games.get(); } while (!games.compareAndSet(old, old + 1));
    }
    static void right(AtomicReference<Integer> games) {
        Integer old;                                              // the object that was read
        do { old = games.get(); } while (!games.compareAndSet(old, old + 1));
    }
```

```text
$ python3 stuck.py
int old    : 128, and still trying after 2 seconds
Integer old: 1000, done
AtomicInteger: 1000, done
127 == 127: true, 128 == 128: false, 128.equals(128): true
```

What happens inside? `compareAndSet` on a reference asks "is it the same **object**?" and not "is it the same number?". `int old` is a bare number. For the call Java has to wrap it into an object again, and:

1. Wrapping goes through `Integer.valueOf`, which keeps the objects for -128 to 127 ready and always hands out the same ones [[32]](#r32). So up to 127 the belief fits, by luck. The language itself promises this only for constants in the source code, and leaves everything else open [[15]](#r15).
2. At 127 the try still succeeds and writes a new object with 128.
3. At 128 Java makes one fresh object for the belief in each round. It's never the one on the board. So each try fails, and nobody else needs to be there for that.

With `Integer old` the loop keeps the very object that it read, and it works. Better: use `AtomicInteger`, which holds a bare number. The rule is short: **give the try exactly what the look gave you**, never a copy, a rounded value or a newly made object. A price that you read as text, turned into a number and back into text, has the same illness.

Sources: [[15]](#r15)[[32]](#r32)

<a id="cd-18"></a>
## `CD-18` Consensus Number
<!-- Designs & Traps |  | Why processors have CAS and not only a button -->
Why isn't the button enough? In 1991 Maurice Herlihy sorted operations by one question: for how many threads can they decide who was first, if any thread may stop at any time and nobody may wait for another?

| Operation | For how many [[16]](#r16) | In words |
|---|---:|---|
| atomic read and write | 1 | two threads can't even agree on which of them was first |
| fetch-and-add, exchange, test-and-set | 2 | the second one sees that somebody was there. A third can't tell who |
| compare-and-swap | any number | the first swap from "empty" to a name wins, and everybody can read the name |

Try it at the board. Eight people want to know who was first. With the button each one gets a number, and whoever gets the 0 was first. But that person can faint before telling anybody, and the others only know "not me". With the sentence "if it's empty, write Baran" the name itself stands on the board. An operation for any number of threads can build every other shared object without waiting. That's why it is the one that the hardware needs.

This is about threads in one memory that may stop. Computers that lose messages are another problem, and [Raft](../../../distributed-systems/consensus/raft/README.md) is one answer to it.

Sources: [[16]](#r16)

<a id="rc-19"></a>
## `RC-19` Jenkins, 2013: Pushed Without a Belief
<!-- Real Cases | Where it went wrong, and what replaced it | How a forced push sent projects two months back in time -->
Jenkins is a free program that builds and tests software. It and many of its extensions lie on GitHub in many *repositories*. A repository is one project with its whole history.

**What people saw.** On November 10, 2013 the newest commits of many of these projects had disappeared from their branches. By 12:54 GMT several developers had noticed [[17]](#r17).

**What happened inside.** One of the 680 developers started Gerrit, a server for reviewing code, on their own computer. It pointed at a folder with copies of 186 repositories, taken about two months before. An extension of Gerrit keeps *mirrors* up to date, copies that shall look exactly like the original. It took GitHub for the mirror and the old folder for the original, and sent the old state, for one repository after the other. A branch in Git is one word: the name of the newest commit. The commits were still there, but the words pointed to old ones.

**The cause.** The extension was partly misconfigured, and by default it did what `git push --force` does. An ordinary push asks first: does my newest commit build on the one that the server has? An old state doesn't, so it would have been refused. A small program plays it with two copies and one server. 70 is the state that both know, Jovan pushes 90, and then Baran comes with 75:

```text
$ python3 refs.py
70 is fdc20e6  90 is 5f0bfbc  75 is e92f525
1. Jovan pushes 90: exit code 0
   sent: fdc20e6781edfbc57189f0be0a969c4e689becb6 5f0bfbcbf20c4045b260b2be8cec2984cd0d2acd refs/heads/main
2. Baran pushes 75: exit code 1
   ! [rejected]        main -> main (fetch first)
   hint: Updates were rejected because the remote contains work that you do not
3. on the server: update-ref with an old value: exit code 128
   fatal: update_ref failed for ref 'refs/heads/main': cannot lock ref 'refs/heads/main': is at 5f0bfbcbf20c4045b260b2be8cec2984cd0d2acd but expected fdc20e6781edfbc57189f0be0a969c4e689becb6
4. Baran pushes 75 with --force-with-lease: exit code 1
   ! [rejected]        main -> main (stale info)
5. Baran pushes 75 with --force: exit code 0
   sent: 5f0bfbcbf20c4045b260b2be8cec2984cd0d2acd e92f525a5aad613da3482efa54195d3d60d62ef7 refs/heads/main
the branch on the server is now e92f525
```

The line behind `sent:` is what really goes to the server. The protocol calls it a command: **old value, new value, name** [[18]](#r18). It's Haruto's sentence, letter for letter: "if `main` is at fdc20e6, make it 5f0bfbc". (In front of it stand four digits with its length, and behind the name of the first one a list of what the client can do. Both are left out here.) The server checks before it writes that the old value is still the one.

![Three rows. Jovan's push says fdc20e6 to 5f0bfbc and is done. Baran's push with a lease believes in fdc20e6, and his own Git doesn't send it. Baran's forced push says 5f0bfbc to e92f525 and is done, and the 90 is gone from the branch](./figures/push.svg)

*Figure 18: The forced push also names an old value. But it's a value that the server told it a moment ago, and nobody has thought about it. Values from refs.py.*

- **Look at push 5.** Baran's Git asked the server where `main` stands, got 5f0bfbc, and used exactly that as its belief. It's a loop without the thinking: look, and write whatever you wanted anyway.
- **Pushes 2 and 4 aren't even sent**, for two different reasons. Before a push the server says where `main` stands: 5f0bfbc. The ordinary push looks for that commit behind Baran's 75, doesn't find it, and stops. It would stop too if he knew the 90. The lease asks whether the server is still at the fdc20e6 that he saw last. It isn't. `--force` asks neither. So of the three only the lease is Haruto's sentence with a belief of one's own. The version 1.8.5 of Git brought `--force-with-lease` [[19]](#r19).
- **Then what is the old value in the message good for?** For the moment after that. If somebody else pushes between the server's answer and Baran's command, only the server can notice. Step 3 plays its check: the belief is fdc20e6, the truth is 5f0bfbc, nothing is changed.
- **A lease is the client's choice**, and this client was set to force. What would have stopped it is a rule on the server: `receive.denyNonFastForwards` on a server of your own [[20]](#r20), or a protected branch at a hosting service.
- **The accident with the cure**: without a value behind it, `--force-with-lease` believes what your copy last fetched. If an editor fetches in the background, the belief is renewed without your having looked. Name the commit yourself, `--force-with-lease=main:fdc20e6`, or add `--force-if-includes` [[20]](#r20).

**What was changed.** Most popular projects were back within 24 hours, because developers pushed their newer copies, and GitHub helped with the rest. A dozen or so branches had slipped through and were repaired by hand. Announced were a program that records every change of a branch, and rights for each single repository. The team also hoped that GitHub would offer a switch against forced changes [[17]](#r17).

**In the arcade**: somebody came with a notebook from two months ago and copied it onto all the boards. Nobody asked them what they believed to be there.

Sources: [[17]](#r17)[[18]](#r18)[[19]](#r19)[[20]](#r20)

<a id="rc-20"></a>
## `RC-20` Linux lockref, 2013 to 2023
<!-- Real Cases |  | A lock and a counter in one word, and a polite pause that cost a factor of five -->
**What people saw.** Whoever opens a file in Linux walks through objects called dentries, one for each part of the path. Each has a counter of its users, guarded by a lock. With many cores in the same folder, the lock of one dentry became a serious bottleneck [[21]](#r21).

**What happened inside.** To add 1 to the counter one had to take the lock. An atomic addition alone wouldn't do: while somebody holds the lock, the counter must not move. So the change has a condition, "add 1, **if** the lock is free". That's a sentence for CAS, if both lie in one word. In September 2013 Linus Torvalds put them there [[22]](#r22):

![One word of 8 bytes. The first 4 bytes are the lock, 0 means free. The other 4 bytes are the counter, which goes from 7 to 8](./figures/lockref.svg)

*Figure 19: One CAS over 8 bytes checks the lock and changes the counter. If somebody has taken the lock or changed the counter in the meantime, it fails.*

**The mistake that looked like good manners.** One day later a pause was added after each failed try, to be "power and thread friendly" [[23]](#r23). It stayed, with changes, for more than nine years:

| When | What changed in the loop | Why, in the words of the commits |
|---|---|---|
| September 2, 2013 | lock and counter in one CAS | no more waiting for the lock |
| September 3, 2013 | a pause after each failed try | friendly to power and to the other thread |
| June 2019 | after 100 failed tries, take the lock | on some hardware there can be very many tries. An open-close test gained 60 to 70 % on ThunderX2 [[24]](#r24) |
| January 2023 | the pause is gone | on x86-64 a failed try has already brought the line, so try again at once [[25]](#r25) |

![Dots for a test that asks for the state of one file, with 1 to 96 processes. With the pause the rate falls from 4.3 million with 2 processes to 1.3 million with 96. Without it, it stays above 5 million from 8 processes on and reaches 6.6 million](./figures/pausefree.svg)

*Figure 20: The same kernel with and without the pause. Test `fstat2`, numbers from the commit message, kernel 6.2-rc3, a server with 2 × 24 cores and two threads per core [[25]](#r25).*

**The cause.** With 96 processes the test did 1,269,157 operations a second with the pause and 6,649,326 without: 5.2 times as many (**calc**). In [CI-12](#ci-12) you saw why. After a failed try on x86-64 the line lies in your core, and the next try costs next to nothing. Whoever pauses now gives the line away and needs a new trip.

**And [CC-15](#cc-15), where a pause helped?** There the short pauses brought nothing either. Only long ones did, which keep a thread away for as long as some thirty tries (with 4 threads) or a hundred (with 8). The kernel's was a short, fixed one.

**In the arcade**: you've put your hand on the board and read the new number. That's not the moment to go for a coffee. And whoever was wrong a hundred times stands in line for the key.

Sources: [[21]](#r21)[[22]](#r22)[[23]](#r23)[[24]](#r24)[[25]](#r25)

<a id="rc-21"></a>
## `RC-21` PostgreSQL 19: From the Loop to the Button
<!-- Real Cases |  | One word with three meanings, and what had to change before a subtraction was allowed -->
**What people saw.** PostgreSQL keeps pages of its tables in shared memory. Some of them, such as the root page of an index, where every search begins, are wanted by everybody. Andres Freund, one of its developers, wrote in August 2025 what that can cost. On a machine with forty cores he had seen the same work get about 8 times as much done when it ran as four separate copies inside one server, instead of all of it on the same pages [[26]](#r26). He named several reasons for the crowd at these words. One of them is this case.

**What happened inside.** Each page in memory has a state word. In version 18 it has 32 bits: 18 for the number of users, 4 for how often the page was used, 10 for flags [[27]](#r27). One of the flags is a small lock. Whoever is done with a page takes 1 from the number of users, and until version 18 that was a CAS loop:

```c
for (;;)                                                          /* PostgreSQL 18, shortened */
{
    if (old_buf_state & BM_LOCKED)                                /* the small lock in the same word */
        old_buf_state = WaitBufHdrUnlocked(buf);
    buf_state = old_buf_state - BUF_REFCOUNT_ONE;
    if (pg_atomic_compare_exchange_u32(&buf->state, &old_buf_state, buf_state))
        break;
}
```

**The cause.** Subtracting 1 is a case for the button. It wasn't allowed, because of an old saving: the small lock was given back with a plain write of the whole word. If somebody had subtracted 1 in the meantime, that write would have put the old number back. It's Baran with his sponge. So everybody had to wait until the lock was free, and that's a condition, and a condition needs the loop. Freund's message says it plainly: atomic subtraction scales a lot better, because there's no need to retry, and with more contention the retries increase further and further [[26]](#r26).

**What was changed.** First the lock was given back with an atomic operation too, which leaves the other bits alone. Then the loop could go. In PostgreSQL 19 the word has 64 bits, and one line stands in place of the loop [[28]](#r28):

```c
old_buf_state = pg_atomic_fetch_sub_u64(&buf->state, BUF_REFCOUNT_ONE);
```

The commit says that this improves scalability significantly, and gives no number [[29]](#r29). How much of the 8 times is due to the loop isn't published.

**In the arcade**: the button had been there all the time. But as long as one person still came with sponge and chalk, nobody was allowed to press it.

Sources: [[26]](#r26)[[27]](#r27)[[28]](#r28)[[29]](#r29)

# Build your own
The board in five steps: lose a record, save it, get rid of the crowd, sell exactly 100 tickets, and do it all again in a database. C for the memory, because Python has no CAS for it, and Python for the database.

<a id="by-22"></a>
## `BY-22` The Board in Five Steps
<!-- Build Your Own | In five steps | From a lost record to two programs that share a database -->
You need a C compiler (`cc` comes with Apple's command line tools, `gcc` or `clang` on Linux) and Python 3.9 or newer. Open a terminal in one folder and put all files there. On a Mac `xcode-select --install` brings the compiler. This small program compiles a step and runs it, `run.py`:

```python
"""Compiles a C program and runs it. Run: python3 run.py step1.c [arguments]"""
import os, pathlib, shutil, subprocess, sys, tempfile

COMPILER = ["xcrun", "--sdk", "macosx", "cc"] if shutil.which("xcrun") else ["cc"]      # on a Mac, or anywhere else

def run(source, *arguments, seconds=60):
    with tempfile.TemporaryDirectory() as folder:
        program = os.path.join(folder, "program")
        if subprocess.run([*COMPILER, "-O2", "-pthread", "-o", program, str(source)]).returncode:
            sys.exit("The compiler refused it.")
        return subprocess.run([program, *arguments], timeout=seconds).returncode

if __name__ == "__main__":
    here = pathlib.Path(__file__).resolve().parent
    names = sorted(p.name for p in here.glob("*.c"))
    if len(sys.argv) < 2 or sys.argv[1] not in names: sys.exit("Name a program: " + ", ".join(names))
    sys.exit(run(here / sys.argv[1], *sys.argv[2:]))
```

In the programs `pthread_create` starts a thread, and `pthread_join` waits for its end.

Steps 1, 2, 3 and 5 are printed here whole. For step 4 and two exercises the page prints the part that matters and links the file.

**Step 1: look, then write.** Two threads, one board, thousands of evenings. On each one both players start at the same moment. `_Atomic` in C marks a number whose single reads and writes can't be interrupted. The program stops when the 90 has been lost 100 times, or after 5 seconds.

```c
// Step 1: look, then write. Baran has 75, Jovan has 90, and the board says 70.
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <time.h>

static _Atomic long board;
static atomic_long evening;                         // both players wait for the same evening to begin
static atomic_int home;                             // how many have gone home

static void write_up(long mine) {
    long seen = atomic_load(&board);                // look
    if (mine > seen) atomic_store(&board, mine);    // write
}
static void *player(void *score) {
    for (long day = 1; ; day++) {
        long now;
        while ((now = atomic_load(&evening)) != day) if (now < 0) return NULL;
        write_up((long)score);
        atomic_fetch_add(&home, 1);
    }
}
int main(void) {
    pthread_t baran, jovan;
    pthread_create(&baran, NULL, player, (void *)75);
    pthread_create(&jovan, NULL, player, (void *)90);
    long lost = 0; time_t end = time(NULL) + 5;     // gives up after 5 seconds
    for (long day = 1; lost < 100 && time(NULL) < end; day++) {
        atomic_store(&board, 70); atomic_store(&home, 0);
        atomic_store(&evening, day);
        while (atomic_load(&home) < 2) { }
        if (atomic_load(&board) == 75) lost++;
    }
    atomic_store(&evening, -1);
    pthread_join(baran, NULL); pthread_join(jovan, NULL);
    printf("evenings that ended at 75, with the 90 gone: %ld, then I stopped\n", lost);
}
```

```text
$ python3 run.py step1.c
evenings that ended at 75, with the 90 gone: 100, then I stopped
```

Every single access here is atomic, and it doesn't help. Between `atomic_load` and `atomic_store` there's room for a whole Jovan.

**Step 2: the loop.** `write_up` is now the loop of [US-05](#us-05), and `main` checks every evening. The program counts the tries of both players, and an `assert` stops it if an evening ends below 90 or needs more than the three tries of [CI-13](#ci-13).

```c
// Step 2: the loop. One try says what you believe and what you want to make of it.
#include <assert.h>
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>

enum { EVENINGS = 200000 };
static _Atomic long board;
static atomic_long evening;
static atomic_int home, tries;                      // tries: of both players, this evening

static int write_up(long mine) {                    // 1: I wrote it. 0: somebody was better
    long seen = atomic_load(&board);                // look
    while (mine > seen) {                           // think
        atomic_fetch_add(&tries, 1);
        if (atomic_compare_exchange_strong(&board, &seen, mine)) return 1;     // try
    }                                               // it failed, and `seen` holds what's really there
    return 0;
}
static void *player(void *score) {
    for (long day = 1; day <= EVENINGS; day++) {
        while (atomic_load(&evening) != day) { }
        write_up((long)score);
        atomic_fetch_add(&home, 1);
    }
    return NULL;
}
int main(void) {
    pthread_t baran, jovan;
    pthread_create(&baran, NULL, player, (void *)75);
    pthread_create(&jovan, NULL, player, (void *)90);
    for (long day = 1; day <= EVENINGS; day++) {
        atomic_store(&board, 70); atomic_store(&home, 0); atomic_store(&tries, 0);
        atomic_store(&evening, day);
        while (atomic_load(&home) < 2) { }
        assert(atomic_load(&board) == 90);
        assert(atomic_load(&tries) >= 1 && atomic_load(&tries) <= 3);
    }
    pthread_join(baran, NULL); pthread_join(jovan, NULL);
    printf("%d evenings, and each one ended at 90 after one to three tries\n", EVENINGS);
}
```

```text
$ python3 run.py step2.c
200000 evenings, and each one ended at 90 after one to three tries
```

**Break it.** Step 1 is the broken version of step 2: the same two threads, the same board, and only the try is missing.

**Step 3: eight pads.** Nobody wants the same word any more, so nobody needs a try.

```c
// Step 3: eight pads. Everybody counts games on a pad of their own, and the owner adds them up.
#include <assert.h>
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>

enum { PLAYERS = 8, GAMES = 100000 };
static struct { _Alignas(128) atomic_long games; } pad[PLAYERS];     // one cache line each, or they fight again

static void *player(void *number) {
    for (int i = 0; i < GAMES; i++) atomic_fetch_add_explicit(&pad[(long)number].games, 1, memory_order_relaxed);
    return NULL;
}
static long sum(void) {                                              // one pad after the other
    long total = 0;
    for (int i = 0; i < PLAYERS; i++) total += atomic_load(&pad[i].games);
    return total;
}
int main(void) {
    pthread_t t[PLAYERS];
    for (long i = 0; i < PLAYERS; i++) pthread_create(&t[i], NULL, player, (void *)i);
    long early = sum(), later = sum();                               // while they write: some number on the way
    assert(0 <= early && early <= later && later <= PLAYERS * GAMES);
    for (int i = 0; i < PLAYERS; i++) pthread_join(t[i], NULL);
    printf("after closing time: %ld games on %d pads, %zu bytes for 8 numbers of 8 bytes\n", sum(), PLAYERS, sizeof pad);
}
```

```text
$ python3 run.py step3.c
after closing time: 800000 games on 8 pads, 1024 bytes for 8 numbers of 8 bytes
```

The 128 bytes between two pads are the price. `sum` can be called while the others write, and gives some number on the way, never the exact one of a moment.

**Step 4: only 100 tickets.** [build/step4.c](./build/step4.c) puts `take` and `take_blind` from [US-07](#us-07) into a program in which 8 threads ask 1,000 times each. The first line of both refuses 0, a negative and a huge number. Without it `take(-5)` would create five tickets.

```text
$ python3 run.py step4.c loop
8000 wishes, 100 tickets handed out. The counter never showed more than 100
```

```text
$ python3 run.py step4.c blind
8000 wishes, 100 tickets handed out. On the way the counter can show more than 100
```

**Step 5: the board in a database.** The same sentence, now with a version. First Baran and Jovan one after the other, then two real programs at once:

```python
"""Step 5: the same sentence with a version, in a database file and two programs. Run: python3 step5.py, or step5.py blind"""
import os, sqlite3, subprocess, sys, tempfile

def connect(path):
    return sqlite3.connect(path, timeout=30, isolation_level=None)      # each statement is a transaction of its own

def look(db):
    return db.execute("SELECT value, version FROM board WHERE id = 1").fetchone()

blind = "blind" in sys.argv                                             # the broken variant: it believes everything
belief = "? IS NOT NULL" if blind else "version = ?"
def swap(db, version, value):                                           # True: written. False: somebody was faster
    return db.execute("UPDATE board SET value = ?, version = version + 1 WHERE id = 1 AND " + belief,
                      (value, version)).rowcount == 1

def add_one(db):
    tries = 1
    while True:
        value, version = look(db)
        if swap(db, version, value + 1): return tries
        tries += 1

if sys.argv[-1].endswith("arcade.db"):                                  # one of the two programs
    db = connect(sys.argv[-1])
    for _ in range(300): add_one(db)
    sys.exit()

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "arcade.db")
    baran, jovan = connect(path), connect(path)
    baran.execute("CREATE TABLE board (id INTEGER PRIMARY KEY, value INTEGER, version INTEGER)")
    baran.execute("INSERT INTO board VALUES (1, 70, 6)")
    b, j = look(baran), look(jovan)
    print("both read value and version:", b, j)
    print("Jovan, 90 if it's still version 6:", swap(jovan, j[1], 90))
    print("Baran, 75 if it's still version 6:", swap(baran, b[1], 75))
    print("Baran reads again:", look(baran))
    for _ in range(10 if blind else 1):                                 # blind: until both really met
        baran.execute("UPDATE board SET value = 0, version = 0")
        programs = [subprocess.Popen([sys.executable, __file__, *sys.argv[1:], path]) for _ in range(2)]
        assert [p.wait(timeout=60) for p in programs] == [0, 0]
        value, version = look(baran)
        if value < version: break
    if blind: print("two programs added 1 to a counter, 300 times each:", "some are lost" if value < version == 600 else "none lost this time")
    else:
        print("two programs added 1 to a counter, 300 times each:", (value, version))
        assert (value, version) == (600, 600)
    baran.close(); jovan.close()
```

```text
$ python3 step5.py
both read value and version: (70, 6) (70, 6)
Jovan, 90 if it's still version 6: True
Baran, 75 if it's still version 6: False
Baran reads again: (90, 7)
two programs added 1 to a counter, 300 times each: (600, 600)
```

**Break it.** With the word `blind` the condition is true for every version. Now Baran's 75 replaces the 90, and the two programs lose some of their 600 additions. That's step 1 once more, with a database around it:

```text
$ python3 step5.py blind
both read value and version: (70, 6) (70, 6)
Jovan, 90 if it's still version 6: True
Baran, 75 if it's still version 6: True
Baran reads again: (75, 8)
two programs added 1 to a counter, 300 times each: some are lost
```

The file [build/orders.py](./build/orders.py) tries all orders. The page's other programs print the tables of Level 2 and 3: `asm.py`, `registers.py`, `line.py`, `tries.py`, `stuck.py`, `refs.py`, and `speed.py` with the word `ways`, `between` or `pause`.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Four tasks, from a sum to a record in one statement, with answers -->
**1. Two sums** (easy). Twenty players finish at ten o'clock and all want to add 1 with the sentence. How many sentences at most, and how many for nothing? And: you put a version of 16 bits beside a value, against ABA, and a crowd writes 4.5 million times a second. After what time does the same version come back? With 32 bits, with 64?

<details><summary>Answer</summary>

```python
"""Exercise 1: two sums. Run: python3 exercise1.py"""
def sentences(players): return sum(range(1, players + 1))          # the first round has all of them, the last one has one
assert sentences(8) == 36 and sentences(20) == 20 * 21 // 2
print(f"20 players: at most {sentences(20)} sentences, {sentences(20) - 20} of them for nothing. With pads: 20 strokes, 20 numbers to add")
PACE = 4_500_000                                                   # writes a second, one word, 8 threads
print(f"a version of 16 bits is back after {2**16 / PACE * 1000:.1f} ms, one of 32 bits after {2**32 / PACE / 60:.1f} minutes,")
print(f"one of 64 bits after {2**64 / PACE / 3600 / 24 / 365.25:,.0f} years")
```

```text
$ python3 exercise1.py
20 players: at most 210 sentences, 190 of them for nothing. With pads: 20 strokes, 20 numbers to add
a version of 16 bits is back after 14.6 ms, one of 32 bits after 15.9 minutes,
one of 64 bits after 129,898 years
```

A thread that's stopped for 15 ms isn't rare. So 16 bits make ABA unlikely and not impossible.

</details>

**2. The record with its holder** (medium). Two single CAS, one for the score and one for the name, can leave Jovan's 90 with Baran's name. Put both into one word of 64 bits, so that this can't happen.

<details><summary>Answer</summary>

```c
static _Atomic uint64_t board;
static uint64_t pack(uint32_t score, uint32_t who) { return (uint64_t)score << 32 | who; }

static int write_up(uint32_t score, uint32_t who) {
    uint64_t seen = atomic_load(&board);
    while (score > (uint32_t)(seen >> 32))                       // only a higher score counts, never a higher name
        if (atomic_compare_exchange_weak(&board, &seen, pack(score, who))) return 1;
    return 0;
}
```

In [build/exercise2.c](./build/exercise2.c) four players raise the record 100,000 times each and look after every try whether score and name still belong together.

```text
$ python3 run.py exercise2.c
record 399999 by player 3. The word is 0x00061a7f00000003
```

`0x00061a7f` is 399,999 and `00000003` is player 3. The loop compares only the upper half. If it compared the whole word, the same score of a player with a higher number would count as a new record.

</details>

**3. The shout** (medium). Show with a program that a shout inside the loop comes too often, and that one behind it comes exactly once per record.

<details><summary>Answer</summary>

```c
static void write_up(long mine) {
    long seen = atomic_load(&board);
    while (mine > seen) {
        atomic_fetch_add(&inside, 1);                             // wrong: one shout for each try
        if (atomic_compare_exchange_strong(&board, &seen, mine)) {
            atomic_fetch_add(&written, 1);
            atomic_fetch_add(&behind, 1);                         // right: one shout for each record
            return;
        }
    }
}
```

In [build/exercise3.c](./build/exercise3.c) four threads do this until 100 shouts were for nothing.

```text
$ python3 run.py exercise3.c
shouts behind the loop: one for each record. Inside: at least 100 for nothing
```

</details>

**4. A record without a version** (medium). In a database the record can be raised in one statement, without a version and without a loop. How? And what else do you need for "add 1, and tell me whether I was the hundredth"?

<details><summary>Answer</summary>

```python
"""Exercise 4: a record in one statement, without a version and without a loop. Run: python3 exercise4.py"""
import sqlite3
db = sqlite3.connect(":memory:", isolation_level=None)
db.execute("CREATE TABLE board (id INTEGER PRIMARY KEY, value INTEGER)")
for first, second in ((75, 90), (90, 75)):
    db.execute("INSERT OR REPLACE INTO board VALUES (1, 70)")
    rows = [db.execute("UPDATE board SET value = ? WHERE id = 1 AND value < ?", (mine, mine)).rowcount for mine in (first, second)]
    print(f"{first}, then {second}: rows changed {rows}, the board says", db.execute("SELECT value FROM board").fetchone()[0])
    assert db.execute("SELECT value FROM board").fetchone() == (90,)
```

```text
$ python3 exercise4.py
75, then 90: rows changed [1, 1], the board says 90
90, then 75: rows changed [1, 0], the board says 90
```

The condition isn't "it's still what I saw" but the rule itself, "mine is higher". The database checks it at the moment of writing, so there's no belief that could be old. For the hundredth guest `value = value + 1` needs no belief either, but you must get the new number from the same statement: `UPDATE ... RETURNING value` gives it to you. A `SELECT` afterwards would be a second step, with room for somebody in between.

</details>

# Reference
What people get wrong, the sums, the words, and the sources.

<a id="rf-24"></a>
## `RF-24` Common Mistakes & Formulas
<!-- Reference | Look it up | What people believe about CAS, what's true, and the five sums -->
| People say | What's true |
|---|---|
| "Without a lock it's faster." | Not in a crowd: with 8 threads that want nothing else, the mutex did 9.9 times as much here. With some work in between it's the other way round ([CC-14](#cc-14)) |
| "Each access is atomic, so my program is right." | Look and write are two steps. The 90 disappears in between ([CI-13](#ci-13)) |
| "A failed try costs nothing." | On x86-64 it takes the line like a good one. And it's work that has to be done again ([CI-11](#ci-11)) |
| "After a failure I read the number again." | The failed try has already brought it, in C, Rust, JavaScript and with Java's `compareAndExchange`. In Go and in a database you do have to ask ([US-05](#us-05)) |
| "Lock-free means that nobody waits." | It means that somebody always gets on. You may be unlucky for a long time ([US-05](#us-05)) |
| "A pause always helps." | Linux took one out and got up to 5.2 times as much done ([RC-20](#rc-20)) |
| "The value is the same, so nothing has happened." | It can have been away and come back ([CD-16](#cd-16)) |
| "`compareAndSet` compares numbers." | On a reference it compares objects ([CD-17](#cd-17)) |
| "`--force-with-lease` is always safe." | Only if the belief is yours, and not one that a program fetched in the background ([RC-19](#rc-19)) |
| "`fetch_add` can sell 100 tickets." | It never sells the 101st if you take back, but it can refuse somebody although tickets are left ([US-07](#us-07)) |

| Question | Formula | Example |
|---|---|---|
| Time for one update in a crowd | tries per update × time per try | 4.49 × 50.3 ns = 225.7 ns |
| Tries by chance, n threads | 1 + (n−1)/n + (n−1)/n × (n−2)/n + ... | n = 4: 2.22 |
| Most tries if n want one update each | n × (n + 1) / 2 | 8 players: 36 |
| How often does a record fall? | 1 + 1/2 + ... + 1/n | a million scores: 14.4 |
| Most updates with a rest in between | threads / rest | 8 / 1 µs = 8 million a second |

<a id="rf-25"></a>
## `RF-25` Glossary
<!-- Reference |  | The terms of Levels 2 and 3 with their pictures from the arcade -->
The nine words of Level 1, from thread to striped counter, are in [ID-04](#id-04).

| Term | Meaning | In the arcade |
|---|---|---|
| **ABA** | the value is the same again, but the world has changed | the board says 70, and it's a different 70 |
| **Backoff** | wait a random, growing time after a failure | step back from the board |
| **Cache line** | the packet of memory that moves between cores | the board, which one hand covers |
| **Consensus number** | for how many threads an operation can decide who was first | whose name stands on the empty board |
| **Contention** | several threads want the same word | the crowd at ten o'clock |
| **Lock-free** | some thread always gets on, whoever is stopped | nobody can block the board by dreaming |
| **LL/SC** | read and watch, then write only if nobody touched it | a hair across the board |
| **Optimistic** | go ahead, and check at the end whether you were alone | the sentence instead of the guard |
| **Spurious failure** | the try fails although the value fits | somebody bumped into your arm |
| **Version, ETag** | a number or a text that changes with every write | "change number 6" in the corner of the board |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | OpenJDK 26, AtomicLong.java with its documentation [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/concurrent/atomic/AtomicLong.java) | `read` |
| <a id="r2"></a>2 | Go 1.26, package sync/atomic [link](https://pkg.go.dev/sync/atomic@go1.26.0) | `read` |
| <a id="r3"></a>3 | Rust 1.90, `AtomicI64::compare_exchange` [link](https://doc.rust-lang.org/1.90.0/std/sync/atomic/struct.AtomicI64.html) | `read` |
| <a id="r4"></a>4 | MDN, `Atomics.compareExchange()`, opened December 2026 [link](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/compareExchange) | `read` |
| <a id="r5"></a>5 | Grant, Kozicki and others, P0493R5 "Atomic minimum/maximum", C++ committee paper, 2024 [link](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2024/p0493r5.pdf) | `read` |
| <a id="r6"></a>6 | Linux, `mm/page_counter.c`, comment in `page_counter_try_charge` [link](https://raw.githubusercontent.com/torvalds/linux/c912c0c963de8cfd561de2f7711a06eb3a623f6c/mm/page_counter.c) | `read` |
| <a id="r7"></a>7 | OpenJDK 26, Striped64.java, comment on the design [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/concurrent/atomic/Striped64.java) | `read` |
| <a id="r8"></a>8 | OpenJDK 26, globals.hpp, ContendedPaddingWidth = 128 [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/hotspot/share/runtime/globals.hpp) | `read` |
| <a id="r9"></a>9 | Amazon S3 User Guide, "How to prevent object overwrites with conditional writes", opened December 2026 [link](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html) | `read` |
| <a id="r10"></a>10 | Intel SDM volume 2, CMPXCHG, in the copy by Félix Cloutier [link](https://www.felixcloutier.com/x86/cmpxchg) | `read` |
| <a id="r11"></a>11 | C++ working draft N4950 (2023), "Operations on atomic types" [link](https://timsong-cpp.github.io/cppwp/n4950/atomics.types.operations) | `read` |
| <a id="r12"></a>12 | Mark Smotherman, "Synchronization Instructions", which names Padegs, *IBM Journal of Research and Development*, September 1981, for the date [link](https://people.computing.clemson.edu/~mark/synch.html) | `read` |
| <a id="r13"></a>13 | Dice, Hendler, Mirsky, "Lightweight Contention Management for Efficient Compare-and-Swap Operations", 2013 [link](https://arxiv.org/abs/1305.5800) | `read` |
| <a id="r14"></a>14 | Intel SDM volume 2, CMPXCHG8B/CMPXCHG16B, in the copy by Félix Cloutier [link](https://www.felixcloutier.com/x86/cmpxchg8b:cmpxchg16b) | `read` |
| <a id="r15"></a>15 | Java Language Specification, Java SE 26, 5.1.7 "Boxing Conversion" [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-5.html) | `read` |
| <a id="r16"></a>16 | Herlihy, "Wait-Free Synchronization", *ACM TOPLAS* 13(1), 1991, figure 1 [link](https://cs.brown.edu/~mph/Herlihy91/p124-herlihy.pdf) | `read` |
| <a id="r17"></a>17 | Kohsuke Kawaguchi, "Summary Report: Git Repository Disruption Incident of Nov 10th", Jenkins, November 25, 2013 [link](https://www.jenkins.io/blog/2013/11/25/summary-report-git-repository-disruption-incident-of-nov-10th/) | `read` |
| <a id="r18"></a>18 | Git 2.98.0, gitprotocol-pack, "Reference Update Request" [link](https://raw.githubusercontent.com/git/git/v2.98.0/Documentation/gitprotocol-pack.adoc) | `read` |
| <a id="r19"></a>19 | Git 1.8.5, release notes [link](https://raw.githubusercontent.com/git/git/v2.98.0/Documentation/RelNotes/1.8.5.adoc) | `read` |
| <a id="r20"></a>20 | Git 2.98.0, git-push, `--force-with-lease` and `--force-if-includes` [link](https://raw.githubusercontent.com/git/git/v2.98.0/Documentation/git-push.adoc) | `read` |
| <a id="r21"></a>21 | Jonathan Corbet, "Introducing lockrefs", LWN.net, 2013 [link](https://lwn.net/Articles/565734/) | `read` |
| <a id="r22"></a>22 | Linux commit bc08b449ee14, September 2, 2013 [link](https://api.github.com/repos/torvalds/linux/commits/bc08b449ee14ace4d869adaa1bb35a44ce68d775) | `read` |
| <a id="r23"></a>23 | Linux commit d472d9d98b46, September 3, 2013 [link](https://api.github.com/repos/torvalds/linux/commits/d472d9d98b463dd7a04f2bcdeafe4261686ce6ab) | `read` |
| <a id="r24"></a>24 | Linux commit 893a7d32e8e0, June 2019 [link](https://api.github.com/repos/torvalds/linux/commits/893a7d32e8e04ca4d6c882336b26ed660ca0a48d) | `read` |
| <a id="r25"></a>25 | Linux commit f5fe24ef17b5, January 2023 [link](https://api.github.com/repos/torvalds/linux/commits/f5fe24ef17b5fbe6db49534163e77499fb10ae8c) | `read` |
| <a id="r26"></a>26 | Andres Freund, "Buffer locking is special", pgsql-hackers, August 22, 2025 [link](https://www.postgresql.org/message-id/fvfmkr5kk4nyex56ejgxj3uzi63isfxovp2biecb4bspbjrze7@az2pljabhnff) | `read` |
| <a id="r27"></a>27 | PostgreSQL 18.0, buf_internals.h and bufmgr.c [link](https://raw.githubusercontent.com/postgres/postgres/REL_18_0/src/include/storage/buf_internals.h) | `read` |
| <a id="r28"></a>28 | PostgreSQL 19.0, bufmgr.c [link](https://raw.githubusercontent.com/postgres/postgres/REL_19_0/src/backend/storage/buffer/bufmgr.c) | `read` |
| <a id="r29"></a>29 | PostgreSQL commits c75ebc657ffc and 5310fac6e0fc, November 6, 2025 [link](https://api.github.com/repos/postgres/postgres/commits/5310fac6e0fcb1c7fcefb3446767673f9107328c) | `read` |
| <a id="r30"></a>30 | PostgreSQL 19 documentation, 13.2 "Transaction Isolation" [link](https://www.postgresql.org/docs/19/transaction-iso.html) | `read` |
| <a id="r31"></a>31 | MySQL 8.4 manual, "Consistent Nonlocking Reads" [link](https://dev.mysql.com/doc/refman/8.4/en/innodb-consistent-read.html) | `read` |
| <a id="r32"></a>32 | Java SE 26 API, `Integer.valueOf(int)` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/lang/Integer.html) | `read` |
