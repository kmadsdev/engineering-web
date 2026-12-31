<!-- HP-05.73 | deep | M -->
# Race Conditions & Critical Sections
`HP-05.73` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Basics · about 61 minutes

A race condition is a mistake that appears only when two people, or two parts of a program, do the right thing at the wrong moment. It has emptied accounts, silenced the alarms of a power grid, and hurt patients. After this page you can explain at dinner how a bank loses money although nobody made a mistake, find the few steps that nobody may interrupt, compute how often a gap will be hit, and write a program that finds the bad moment instead of waiting for it.

**Needs**: [Introduction to Concurrency](../introduction-to-concurrency/README.md). **Leads to**: [Mutex (Mutual Exclusion)](../../synchronization-primitives/mutex/README.md), [Compare-and-Swap (CAS)](../../synchronization-primitives/compare-and-swap/README.md), [Memory Models & Happens-Before](../memory-models-happens-before/README.md), [Data Race Freedom](../../../languages-compilers/safety-guarantees/data-race-freedom/README.md), [Lost Updates & Write Skew](../../../data-storage/isolation-locking/lost-updates-write-skew/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Two Surprises, One Account</a></td><td>How a bank pays out 160 from an account with 100, and its book looks right</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Look Again, One Sentence, Stay on the Line</a></td><td>Three cures: one only makes the accident rarer, and two end it</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From the Card to a Number</a></td><td>The same Thursday inside a computer, its nine words, and where you met it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Race Shapes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Race Shapes</h3>
    <h8>What it looks like</h8></td>
    <td nowrap><code>RS-04</code></td><td><a href="#rs-04">Four Shapes of the Gap</a></td><td>How to recognize a race in a review, and the single call that closes it</td></tr>
    <tr><td nowrap><code>RS-05</code></td><td><a href="#rs-05">Data Race vs Race Condition</a></td><td>Why atomics silence the tool and leave the account overdrawn</td></tr>
    <!-- Critical Section -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Critical Section</h3>
    <h8>What belongs inside</h8></td>
    <td nowrap><code>CS-06</code></td><td><a href="#cs-06">The Rule Decides What's Inside</a></td><td>Which reads and writes form one step, for one variable and for several</td></tr>
    <tr><td nowrap><code>CS-07</code></td><td><a href="#cs-07">One Step or One Lock</a></td><td>Which cure fits, what it needs, and when it loses</td></tr>
    <tr><td nowrap><code>CS-08</code></td><td><a href="#cs-08">Critical Section Size</a></td><td>What a section costs if it's too small, too large or too global</td></tr>
    <!-- Without a Shared Lock -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Without a Shared Lock</h3>
    <h8>The same gap elsewhere</h8></td>
    <td nowrap><code>EL-09</code></td><td><a href="#el-09">Database Races & Conditional UPDATE</a></td><td>Why a lock in the program doesn't help two servers, and a WHERE clause does</td></tr>
    <tr><td nowrap><code>EL-10</code></td><td><a href="#el-10">One Thread, One File, One Text Box</a></td><td>How await, a file name and a slow answer make the same gap</td></tr>
    <!-- How Often -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>How Often</h3>
    <h8>Is it rare enough</h8></td>
    <td nowrap><code>HO-11</code></td><td><a href="#ho-11">Rate × Rate × Window</a></td><td>How often a window of 50 ns is hit, and what makes it more often</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>One line at a time</h8></td>
    <td nowrap><code>SM-12</code></td><td><a href="#sm-12">Both Withdrawals in 70 ns</a></td><td>Step by step through the order that pays twice, and through the cure</td></tr>
    <tr><td nowrap><code>SM-13</code></td><td><a href="#sm-13">One Line, Several Steps</a></td><td>What <code>balance -= 80</code> is for ARM, x86 and Python, and where another thread gets in</td></tr>
    <tr><td nowrap><code>SM-14</code></td><td><a href="#sm-14">The Number of Orders</a></td><td>Why nobody can test all orders by hand, and why fewer steps are the way out</td></tr>
    <!-- Finding Races -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Finding Races</h3>
    <h8>From luck to certainty</h8></td>
    <td nowrap><code>FR-15</code></td><td><a href="#fr-15">The Window, Measured</a></td><td>How the share of double payments follows the width of the gap</td></tr>
    <tr><td nowrap><code>FR-16</code></td><td><a href="#fr-16">Barriers & Explorers</a></td><td>How a test makes the bad order come every time</td></tr>
    <tr><td nowrap><code>FR-17</code></td><td><a href="#fr-17">A ThreadSanitizer Report, Line by Line</a></td><td>How to read the report, and why it falls silent too early</td></tr>
    <tr><td nowrap><code>FR-18</code></td><td><a href="#fr-18">Heisenbugs & Logging</a></td><td>Why the bug disappears when you look at it, or comes all the time</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What a gap has cost</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Therac-25, 1985 to 1987</a></td><td>Two races in a radiation machine whose older sister had fuses</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">The Blackout of August 14, 2003</a></td><td>How a gap of milliseconds kept the alarms silent while power lines failed</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Starbucks, 2015, and Twelve Web Shops</a></td><td>How 15 dollars became 20, and how common that is</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>About 150 lines</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">From Luck to Every Order in Four Steps</a></td><td>A race that you can call up at will, and a proof for the cure</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It: One Teller Keeps the Old Way</a></td><td>What a perfect cure is worth when a single caller doesn't use it</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Four exercises with answers that have run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Lookup</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">Common Mistakes & Formulas</a></td><td>What people believe about races, and what's right</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>The words that came after Level 1, in one line each</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A bank with two branches and one telephone at the head office. No computer needed.

<a id="id-01"></a>
## `ID-01` Two Surprises, One Account
<!-- The Idea | A scene | How a bank pays out 160 from an account with 100, and its book looks right -->
It's a Thursday in 1975. Caspar and Ngozi have one bank account together, number 7, and there's 100 in it. Tomorrow is their wedding anniversary, and each of them secretly wants to surprise the other. So at eleven o'clock Caspar stands at a counter in the North of the city, and Ngozi at another one in the South. Both ask for 80.

![An old color postcard of a long bank hall. On the right runs a marble counter with a brass lamp, on the left stand empty wooden chairs, and at the far end is the round door of the vault](./figures/bank.jpg)

*Figure 1: The hall of the Hamilton National Bank in Chattanooga, Tennessee, on an old postcard. Behind such a counter somebody has to find out what's on your account before they give you anything. Photo: Unknown author, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Interior_of_Hamilton_National_Bank,_Chattanooga,_Tennessee.jpg). Scaled down.*

The two tellers, Yannis in the North and Aylin in the South, do what they do every day. They telephone the head office. There sits Volker with one card for each account, a pencil and one telephone, so he talks with one teller at a time.

![Four pictures. At 11:00 Yannis asks Volker how much is on number 7 and hears 100. At 11:02 Aylin asks and hears 100 too. At 11:05 Yannis reports that number 7 now has 20, and the card changes from 100 to 20. At 11:07 Aylin reports the same, and the card says 20 already](./figures/thursday.svg)

*Figure 2: Four short calls, and each of them is answered correctly. Volker is even glad at the end: the card already says what Aylin tells him.*

| Time | Who calls | What they say | Volker's card | Paid out so far |
|---:|---|---|---:|---:|
| 11:00 | Yannis | "How much is on number 7?" "100." He starts to count out 80 | 100 | 0 |
| 11:02 | Aylin | "How much is on number 7?" "100." She starts to count out 80 | 100 | 0 |
| 11:05 | Yannis | "Number 7 now has 20." Caspar gets his money | 20 | 80 |
| 11:07 | Aylin | "Number 7 now has 20." Ngozi gets her money | 20 | 160 |

The bank has paid out 160. Its card says that only 80 are gone. Nobody lied, nobody made a mistake in a sum, and each teller alone would have been right. If Ngozi had come ten minutes later, Aylin would have heard "20" and said no.

![Caspar and Ngozi stand face to face, each with a large parcel behind the back. Between them hangs the card of account 7, and it says 20](./figures/parcels.svg)

*Figure 3: Two presents for 80 each, from an account with 100. The card between them doesn't show that anything went wrong.*

What broke the bank is the time between 11:00 and 11:05. When Yannis heard "100", it was true. When he acted on it, five minutes had passed, and he didn't know what had happened in them. **A check is a sentence about the past.** Whoever acts between your look and your act can make it worthless, and nobody tells you.

<a id="id-02"></a>
## `ID-02` Look Again, One Sentence, Stay on the Line
<!-- The Idea |  | Three cures: one only makes the accident rarer, and two end it -->
The bank finds the hole in the evening, when it adds up the slips of all counters. It tries three things.

**Look again.** The tellers count the money, telephone a second time, and only then report the new number and hand over the notes. On that Thursday it would have helped: at 11:07 Aylin would have heard "20". But suppose that Ngozi had come half a minute after Caspar. Yannis looks again at 11:05 and hears 100, Aylin looks again half a minute later and hears 100, and only then do the two reports come in. The gap has shrunk from five minutes to one. **It's smaller, and it's still a gap.**

**One sentence.** Nobody asks "how much?" any more. The tellers say: "Take 80 from number 7, if there are 80." Volker has the card in his hand, looks and writes, and answers yes or no. Then he takes the next call. Now looking and acting are one step, and nothing fits in between.

![Two pictures. At 11:00 Yannis says: take 80, if there are 80. Volker changes the card from 100 to 20 and says yes. At 11:02 Aylin says the same, the card says 20, and Volker says no](./figures/sentence.svg)

*Figure 4: The same two calls at the same times. The second one gets a true answer, because the question and the change are one sentence.*

It has a price. After a "yes" the 80 are gone from the card before they've left the counter. If Yannis then finds his cash box empty, he has to call again and put them back.

**Stay on the line.** Not everything fits in one sentence. "Look at number 7, let me check the signature in my files, and then we'll see." For such cases the teller says at the start: "Don't hang up, I'm not finished." Whoever calls in the meantime hears the busy tone and tries again later.

![Three pictures. At 11:00 Yannis asks Volker not to hang up. At 11:02 Aylin hears the busy tone. At 11:06 Yannis has hung up, Aylin gets through, and hears 20](./figures/busy.svg)

*Figure 5: Aylin has to wait, and that's the point. When she gets through, nobody is in the middle of anything.*

This price is higher. While Yannis counts notes for five minutes, nobody in the whole bank can ask Volker about any account. So one stays on the line for as short as possible, and the bank soon buys a telephone for each drawer of cards. And whoever forgets to hang up stops everybody else.

Both cures have one condition: **every teller has to follow them.** If a single one keeps the old way, with "how much?" and "it now has 20", the bank is back at that Thursday.

<a id="id-03"></a>
## `ID-03` From the Card to a Number
<!-- The Idea |  | The same Thursday inside a computer, its nine words, and where you met it -->
Today Volker's card is a number in the memory of a computer. The tellers are workers inside a program, which are called **threads**. Many of them run at the same moment, and all can read and write the same number. "Look at the balance, and if it's enough, subtract" sounds like one thing. It's two, and there's a gap between them.

![Two threads, Yannis and Aylin, on the left and right. In the middle lies the number 100 of account 7. Each thread has a note of its own that says: I saw 100](./figures/computer.svg)

*Figure 6: The danger isn't the number in the middle. It's the two private notes: each thread decides by what it saw, and not by what's there now.*

| In the bank | In the computer | In one sentence |
|---|---|---|
| A teller | **Thread** | A worker inside a program. Several of them run at the same time. |
| Volker's card | **Shared data** | Something that several threads can read and write. |
| Asking, then reporting | **Check, then act** | Two steps, of which the second relies on the first. |
| The five minutes of counting | **Window** | The time between check and act, in which others can come in. |
| The order of the four calls | **Interleaving** | One of the ways in which the steps of several threads can follow each other. |
| That Thursday | **Race condition** | A mistake that shows only in some orders of the steps. In others the result is right. |
| "Take 80, if there are 80" | **Atomic** | One step. Nobody sees it half done, and nothing fits in between. |
| From the first word to hanging up | **Critical section** | The steps in which nobody else may be. |
| The busy tone | **Lock** | It lets one thread into the critical section and makes the others wait. |

- **Where the picture stops being true.** Volker answers one call after the other, so at least each single call is whole. In a computer even one short line of a program can fall apart into several steps. The minutes shrink to billionths of a second, which sounds safe, and isn't when a thousand customers come in each second. And the bank can add up its slips in the evening, ring up Caspar and ask for its money. A machine that treats patients with radiation can't take anything back.
- **Where you've met it.** Two people look into the fridge, both see that there's no milk, and in the evening there are two bottles. The website said "1 seat left", and when you had typed in your card number, the seat was gone. That second one is a race that was handled well: somebody checked again in the same step in which they sold the seat.

**In one breath**: A check tells you what was true a moment ago, and somebody else can change it before you act. So you make looking and acting one step, or you keep everybody else out until you're done. A second look only makes the accident rarer, and rare accidents are the ones that nobody finds.

Which steps belong together, how does a program keep others out, and how rare is rare?

# Level 2: How it works
The bank grows to 6 million accounts and replaces Volker with a computer. A program with many threads answers the counters, and later there will be two such computers, because one isn't enough.

**Words of this level.** **Balance**: what's on an account. **Memory**: where a program keeps its numbers while it runs. **Core**: the part of a processor that runs one thread at a time, and today's computers have several. **Invariant**: a rule about the data that must be true whenever nobody is in the middle of a change. **To lock** and **to unlock**: to enter and to leave a critical section. **Compiler**: the program that translates source code into steps for the processor. **Java**, **C++** and **Python** are languages in which programs are written. **Request**: one question from outside to a server, such as "withdraw 80". **Database**: a program that keeps data on a drive and answers questions of other programs. A **millisecond** (ms) is a thousandth of a second, a **microsecond** (µs) a millionth, a **nanosecond** (ns) a billionth.

```mermaid
flowchart LR
  Y["thread Yannis<br/>his note: seen = 100"] -->|"1: looks"| M["memory:<br/>account 7 = 100"]
  A["thread Aylin<br/>her note: seen = 100"] -->|"2: looks"| M
  Y -->|"3: writes 20"| M
  A -->|"4: writes 20"| M
```

*Figure 7: The parts. The balance is shared, the notes are private. A withdrawal is a look, a private decision and a write.*

One withdrawal goes this way:

1. The thread copies the balance into a private note, `seen`.
2. It compares the note with 80. If it's less, it refuses.
3. It does what has to be done in between: checks a limit, writes a line into a log, or just computes.
4. It writes `seen - 80` into the shared balance and pays.

Between 1 and 4 the note grows old. All of this page is about those lines in between.

## Reference race
| Parameter | Value | Origin |
|---|---|---|
| Account | number 7, balance 100 | set |
| Rules (invariants) | the balance is never below 0, and balance + money paid out = 100 | set |
| Requests | Caspar's (thread Yannis) and Ngozi's (thread Aylin), 80 each | set |
| Correct end | one paid, one refused, balance 20 | calc |
| Window | 50 ns in memory, 5 ms if a call over the network lies in it. In the scene: 5 minutes, so one minute is 10 ns | set |
| The subtraction alone | 5 ns | set |
| Aylin starts | 20 ns after Yannis (2 minutes) | set |
| Bank | 6 million accounts, 2 withdrawals a day on each | set |
| Hot object | the stock counter of one product in a sale, 1,000 purchases a second | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Measured values come from one Apple computer, described at the start of Level 3.

<a id="rs-04"></a>
## `RS-04` Four Shapes of the Gap
<!-- Race Shapes | What it looks like | How to recognize a race in a review, and the single call that closes it -->
Nearly every race in a review has one of four shapes. In each, a program asks something and then acts on the answer in a second call. (A **map** is a list of pairs, here from the number of an account to what's on it. It's called **thread-safe** if several threads may use it at once without damaging it.)

| Shape | Broken | What gets lost | One step (Java) |
|---|---|---|---|
| Check-then-act | `if (balance.get() >= 80) balance.addAndGet(-80)` | the rule: the balance ends at −60 | a lock, or [compare-and-swap](../../synchronization-primitives/compare-and-swap/README.md): "write 20, but only if there's still 100", again and again until it works |
| Read-modify-write | `count = count + 1` | one of two increments | `count.incrementAndGet()` |
| Put-if-absent | `if (!map.containsKey(7)) map.put(7, new Account())` | the first object, with all that was written to it | `map.putIfAbsent(7, account)` |
| Update in a map | `map.put(7, map.get(7) - 80)` | one withdrawal: 20 instead of −60 | `map.compute(7, (id, b) -> b - 80)` |

- **A thread-safe map doesn't help if you call it twice.** Each call is whole, like Volker's telephone calls. The gap lies between them. Java's manual describes `putIfAbsent` as `containsKey` followed by `put`, "except that the action is performed atomically" [[9]](#r9). That half sentence is what you pay for.
- **The last row is only half a cure.** `compute` loses no withdrawal, but it doesn't check anything either: two of them end at −60. The rule has to go into the function: `(id, b) -> b >= 80 ? b - 80 : b`. And then the caller still has to learn whether it was a yes.
- **A race needs a writer.** If all threads only read, no order can be wrong. And data that only one thread can reach can't be raced for.

[Shapes.java](Shapes.java) runs the last three rows with two threads on Java 26: each broken line loses something, and the call beside it doesn't. It also shows the −60 of `compute`, and the 20 with the rule inside.

Sources: [[9]](#r9)

<a id="rs-05"></a>
## `RS-05` Data Race vs Race Condition
<!-- Race Shapes |  | Why atomics silence the tool and leave the account overdrawn -->
Two terms sound alike and mean different things. One is about the language, the other about your rule. You can have either without the other.

- **Data race**: two threads touch the same place in memory, at least one of them writes, at least one of the accesses isn't atomic, and nothing puts them in order. The rule book of the language C++ then promises nothing at all any more, not even for the rest of the program. It calls that *undefined behavior* [[2]](#r2).
- **Race condition**: in some orders of steps the result breaks a rule of yours. No compiler can know the rule "never below 0".

The program [withdraw.c](withdraw.c) withdraws in three ways. Its code stands in [FR-15](#fr-15), and in words it does this:

| Version | Look | Act |
|---|---|---|
| Plain | copy the balance into a note, with an ordinary read | write "note minus 80" into the balance |
| Atomic parts | read the balance, atomic | subtract 80 from whatever is there now, atomic |
| One step | copy the balance into a note | "write note minus 80, but only if the balance is still what my note says", atomic. If not, start again |

Each version ran five times. The two threads start at any moment within the same 1,000 ns:

```text
$ python3 withdraw.py versions
both paid, median (lowest to highest) of five runs of 100,000 rounds, window 50 ns, start at any moment of 1,000 ns
plain                            15.43 % (14.70 to 15.74)    lowest balance   20
atomic parts                     16.74 % (15.30 to 17.34)    lowest balance  -60
one step                          0.00 % (0.00 to 0.00)      lowest balance   20
```

- **Plain is the worse mistake.** Aylin writes her old 100 minus 80, so the other withdrawal vanishes. The bank has paid 160 and its book says 20. This is the scene, word for word.
- **Atomic parts** correspond to a teller who says "take off 80" instead of "it now has 20". Now nothing gets lost, but the check is as old as before. The balance is −60. At least the debt can be seen.
- **One step** never fails. It writes only if the balance is still the one that it looked at, and otherwise it looks again.

| | Race condition | No race condition |
|---|---|---|
| **Data race** | plain | a progress counter: one thread writes it, another shows it, both without [atomics](../../synchronization-primitives/atomics-memory-barriers/README.md). An old value breaks no rule of yours, but the language forbids it |
| **No data race** | atomic parts, two database sessions, one thread that waits in the middle | one step, or a lock around look and act |

What a data race lets a compiler and a processor do is a subject of its own: [Memory Models & Happens-Before](../memory-models-happens-before/README.md).

Sources: [[2]](#r2)

<a id="cs-06"></a>
## `CS-06` The Rule Decides What's Inside
<!-- Critical Section | What belongs inside | Which reads and writes form one step, for one variable and for several -->
A critical section doesn't protect a variable. It protects a rule. So write the rule down first, as a sentence that's true whenever nobody is inside. Then **every read and every write that the sentence mentions belongs inside, under the same lock.**

| Rule | Belongs inside | Typical mistake |
|---|---|---|
| Account 7 is never below 0 | the look and the subtraction | only the subtraction |
| Accounts 7 and 8 together hold 200 | both changes of a transfer, and both reads of an audit | each account has a correct lock of its own |
| `size` is the number of things in `slots` | the change of the slot and of `size` | two atomic variables |

**Safe parts don't add up to a safe whole.** Accounts 7 and 8 hold 100 each, and a transfer moves 80 from 7 to 8. Somebody adds up both in the meantime. If they read between the two steps, they see 20 + 100 = 120. If they read account 7 before the transfer and account 8 after it, they see 100 + 180 = 280. Each account can have its own perfect lock, and both still happen. So the transfer and the reader both need **both locks, from their first step to their last**. A transfer that locks 7, lets go, and then locks 8 leaves the 120 to be seen. And everybody has to take the two in the same order, or two threads wait for each other for ever ([Deadlock](../../concurrency-challenges/deadlock/README.md)). Exercise 2 in [BY-24](#by-24) tries it.

In a study of 105 real concurrency bugs in MySQL, Apache, Mozilla and OpenOffice, about 34 % of those that weren't deadlocks involved more than one variable [[3]](#r3).

Sources: [[3]](#r3)

<a id="cs-07"></a>
## `CS-07` One Step or One Lock
<!-- Critical Section |  | Which cure fits, what it needs, and when it loses -->
There are only two cures, the bank's sentence and the bank's busy tone. Everything else either builds one of them for you or only makes the gap smaller.

| Cure | How it looks | It needs | It loses when |
|---|---|---|---|
| **One step** | an atomic call, a compare-and-swap loop, `UPDATE ... WHERE balance >= 80` | the whole rule fits into one call | the rule spans several objects or a slow question, or the caller ignores the answer "no" |
| **One lock** around look and act | `with lock:` in Python, `synchronized` in Java | everybody who touches the data takes the same lock | a slow step lies inside, or two servers each have their own lock |
| **One owner** | only one thread ever touches account 7, and the others send it requests | look and act happen without waiting for anything in between | the owner is busy: nobody else can help out |
| **A guard in the data** | `CHECK (balance >= 0)` in the database | the rule can be written as a condition on one row | the old value is written over: 20 passes the check, and 160 are gone. It catches the −60 and not the scene |
| **Look again** | the check stands a second time, just before the act | nothing | always, just more rarely |

How a lock works inside is in [Mutex (Mutual Exclusion)](../../synchronization-primitives/mutex/README.md). In Python the locked version is one line longer than the broken one:

```python
with line:                          # wait until nobody is inside, then enter
    if card["balance"] >= 80:
        card["balance"] -= 80       # leaving the block opens the lock again, also after an error
        pay = True
```

<a id="cs-08"></a>
## `CS-08` Critical Section Size
<!-- Critical Section |  | What a section costs if it's too small, too large or too global -->
Too small is wrong, too large is slow. How slow can be computed: if a section is held for a time *t*, one lock lets through at most 1 / *t* a second, however many cores wait.

| Section | Held for | Limit per lock (**calc**) | Result |
|---|---:|---:|---|
| Only the subtraction | 5 ns | 200 million/s | wrong: 160 paid |
| Look and subtraction | 50 ns | 1 / 50 ns = 20 million/s | right |
| Look, a question to another server, subtraction, one lock per account | 5 ms | 1 / 5 ms = 200/s | right, and plenty for 2 withdrawals a day |
| The same with one lock for the whole bank | 5 ms | 200/s for 6 million accounts | right, and too slow at the first peak |

The last row by hand: 6 million accounts × 2 = 12 million withdrawals a day, divided by 86,400 seconds that's 139 a second on average. The lock is held 139 × 5 ms = 0.69 of the time. In an hour with twice the average, 278 arrive each second and 200 get through, so the line grows by 78 people a second.

- **Move slow work out.** Ask the other server first, then lock, look at *everything that could have changed* once more, and act. The second look is inside the section, so here it's a cure. What happens to a server that keeps the slow question inside is in [US-10 of Mutex](../../synchronization-primitives/mutex/README.md#us-10).
- **Start with one lock for one rule.** When to split it is a decision of its own: [Coarse-Grained vs Fine-Grained Locking](../../synchronization-primitives/coarse-grained-vs-fine-grained-locking/README.md).

<a id="el-09"></a>
## `EL-09` Database Races & Conditional UPDATE
<!-- Without a Shared Lock | The same gap elsewhere | Why a lock in the program doesn't help two servers, and a WHERE clause does -->
Now the bank has two servers, and the balance is a **row** in a database: one line of a table, with the number of the account and what's on it. A lock protects the memory of one program. Each server locks its own and both go on.

What about a **transaction**, the database's way to make several commands count as one? It begins with `BEGIN` and becomes final with `COMMIT`. Here are two real sessions, A for the North and B for the South, on PostgreSQL 17 with its default setting, *read committed* ([sessions.py](sessions.py)). In SQL, the language of databases, `SELECT` reads and `UPDATE` changes:

```text
$ python3 sessions.py
isolation level: read committed
-- 1. the program looks, computes 100 - 80, and writes 20
A  BEGIN;                                                                    BEGIN
B  BEGIN;                                                                    BEGIN
A  SELECT balance FROM account WHERE id = 7;                                 100
B  SELECT balance FROM account WHERE id = 7;                                 100
A  UPDATE account SET balance = 20 WHERE id = 7;                             UPDATE 1
B  UPDATE account SET balance = 20 WHERE id = 7;                             waits for A's row lock
A  COMMIT;                                                                   COMMIT
B                                                                            UPDATE 1
B  COMMIT;                                                                   COMMIT
A  SELECT balance FROM account WHERE id = 7;                                 20
-- 2. the same, but the database subtracts. Only its last line:
A  SELECT balance FROM account WHERE id = 7;                                 -60
-- 3. the look is part of the UPDATE
A  BEGIN;                                                                    BEGIN
B  BEGIN;                                                                    BEGIN
A  UPDATE account SET balance = balance - 80 WHERE id = 7 AND balance >= 80; UPDATE 1
B  UPDATE account SET balance = balance - 80 WHERE id = 7 AND balance >= 80; waits for A's row lock
A  COMMIT;                                                                   COMMIT
B                                                                            UPDATE 0
B  COMMIT;                                                                   COMMIT
A  SELECT balance FROM account WHERE id = 7;                                 20
```

The first run is the Thursday of Level 1: each program computes 100 − 80 and writes 20. 160 are paid, and the row looks fine. That's what usually happens when a program loads an object, changes it and saves it. In the second run the database does the subtraction, and the mistake at least shows: −60. In both, the database protected each `UPDATE`, and B waited until A was finished. But the look was in the program, and the database couldn't know that the `UPDATE` relied on it. In the third run the look is part of the command.

- **Why it works**: after the wait, PostgreSQL evaluates the `WHERE` condition again on the new version of the row [[4]](#r4). 20 ≥ 80 is false, so B changes no row.
- **The number of rows is the answer.** `UPDATE 0` is Volker's "no". A program that doesn't look at it hands out the money anyway. It can also mean that there's no account 7, or that the same request came a second time ([Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md)).
- **If the rule needs several rows**, there are two ways. `SELECT ... FOR UPDATE` reads rows and locks them until the `COMMIT`: that's staying on the line. It can only lock rows that exist, so a new row can still upset a count or a sum. Or you run all the transactions concerned at the strongest [isolation level](../../../data-storage/isolation-locking/isolation-levels/README.md), `SERIALIZABLE`. Then the database refuses one of two that don't fit together (error 40001), and your program has to repeat it. The level in between, `REPEATABLE READ`, isn't enough: two transactions that read both rows and change different ones can both commit [[4]](#r4).

Sources: [[4]](#r4)

<a id="el-10"></a>
## `EL-10` One Thread, One File, One Text Box
<!-- Without a Shared Lock |  | How await, a file name and a slow answer make the same gap -->
A race needs two activities that overlap. It doesn't need two threads. Three examples have none:

**One thread that waits.** Python's `async` functions and JavaScript run in one thread, and at each `await` somebody else may go on. The program [oneloop.py](oneloop.py) asks another service for 5 ms between look and act:

```python
async def withdraw(name, again):
    global balance
    if balance < 80: return print(f"  {name} refused")
    await limit_service()
    if again and balance < 80: return print(f"  {name} refused after the wait")
    balance -= 80                                          # no await since the last check
    print(f"  {name} paid, balance {balance}")

```

```text
$ python3 oneloop.py
check once, then wait
  Caspar paid, balance 20
  Ngozi paid, balance -60
check again after the wait
  Caspar paid, balance 20
  Ngozi refused after the wait
```

Between two `await`s nobody can come in. So the last look has to stand in the same stretch as the act. The race inside such a loop is told in [BL-10 of Event Loop](../../execution-models/event-loop/README.md#bl-10).

**One file name.** A program that may write to every file works for a user who may not. It asks the operating system "may this user write to the file with this name?" (the call is named `access`) and then opens the file by its name (`open`). In between, the user puts another file behind the same name, one that they may not touch. This is called *time-of-check to time-of-use*, **TOCTOU**, and the manual page of `access` warns of exactly that [[10]](#r10). The cure is one object instead of two looks at a name: open the file with the user's own rights, and ask further questions about the opened file (`fstat`), no longer about the name. A famous race inside an operating system itself, Dirty COW in Linux, is told in [Copy-on-Write](../../../operating-systems-virtualization/memory-management/copy-on-write/README.md).

**One text box.** You type "ac", then "account". Two questions go out, and the answer to "ac" comes last and wins. The window is the time that an answer takes. Give each question a number and drop every answer that isn't for the newest one ([Design Search Autocomplete](../../../system-design/easy-system-problems/design-search-autocomplete/README.md)).

Sources: [[10]](#r10)

<a id="ho-11"></a>
## `HO-11` Rate × Rate × Window
<!-- How Often | Is it rare enough | How often a window of 50 ns is hit, and what makes it more often -->
"It can't happen, the gap is only 50 ns" is a claim that you can compute. If requests for one object arrive at random with the rate λ (a number per second), then the next one falls into the window *w* of the one before with probability λ × *w*. There are λ requests a second, so the overlaps per second are **λ × λ × *w***, as long as λ × *w* is far below 1.

**One row by hand**, the stock counter: 1,000/s × 50 × 10⁻⁹ s = 5 × 10⁻⁵ for each purchase. Times 1,000 purchases a second that's 0.05 overlaps a second: one in 20 s, and 180 in a sale of one hour.

```text
$ python3 often.py
rate per object     window   rate x window   objects     one overlap in
2 a day              50 ns         1.2e-12 6,000,000          197 years
2 a day               5 ms         1.2e-07 6,000,000           17 hours
1,000 a second       50 ns         5.0e-05         1               20 s
1,000 a second        5 ms         5.0e+00         1 practically always
simulated: 20,000,000 arrivals at 1,000 a second, 967 of them within 50 ns of the one before. Formula: 1000
simulated: 1,000,000 arrivals at 1 a second, 5054 of them within 5 ms of the one before. Formula: 5000
a pair within the same second, window 5 ms: 1.0 %
```

![Two rising lines on logarithmic axes. The upper one is for a window of 5 ms, the lower one for 50 ns. Dots from the simulation lie on the lines. The rates of a quiet account and of the stock counter are marked](./figures/often.svg)

*Figure 8: Ten times the rate means a hundred times as many overlaps. A window that's 100,000 times as long means 100,000 times as many. One object, both axes logarithmic, computed by often.py. The marked point is the row by hand: 0.05 a second × 86,400 s = 4,320 a day. The circles are simulated. Beyond λ × w = 0.1 the simple formula no longer holds, so the lines end there.*

- **The rate counts twice, the window once.** A program that was safe by luck for years breaks when one object gets popular, or when somebody puts a network call into the gap. For the quiet bank that call turns 197 years into 17 hours.
- **An overlap isn't yet a loss.** It hurts only if the balance is between 80 and 159: below that both are refused, above it both are covered. So the table is an upper limit.
- **Where the model lies**: requests for one account aren't random. A double tap, a repeat after a timeout, and an attacker all send two on purpose. Take two requests at any moment of the same second. The gap of 5 ms is 0.005 of it. They miss each other with probability (1 − 0.005)² = 0.990, so they overlap in 1.0 % of the cases. Whoever can try 1,000 pairs succeeds about 10 times.
- **Attackers don't rely on luck.** In 2023 a researcher at the security company PortSwigger described how to get 20 to 30 requests at nearly the same moment onto a server that speaks HTTP/2, the newer version of the web's protocol: hold back the last small piece of each, and send all these pieces in one packet, the unit in which a network carries data. From Melbourne to Dublin, the first and the last of 20 requests started 1 ms apart in the middle case (the median) [[14]](#r14). A window of 5 ms is five times as wide.

Sources: [[14]](#r14)

The formula says how many overlaps there are. It doesn't say where the window really lies, which steps the processor makes of one line, or how you catch a gap that opens once in 17 hours. That's the next level.

# Level 3: Under the hood
The same Thursday in 70 nanoseconds, then the tools that find such a moment, and three systems in which nobody found it in time.

## Reference machine
| Parameter | Value |
|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns |
| C compiler | Apple clang 21, 64-bit ARM. x86-64 code is only shown here and wasn't run |
| Python | 3.9.6 from Apple and 3.15.3, both the usual build |
| Database | PostgreSQL 17 |
| Measured shares | median of five runs, and in brackets the lowest and the highest. Each measuring program ran alone, the other programs of the computer went on |

<a id="sm-12"></a>
## `SM-12` Both Withdrawals in 70 ns
<!-- Slow Motion | One line at a time | Step by step through the order that pays twice, and through the cure -->
Here is the scene once more, with the same four calls. One minute at the bank is 10 ns in the program.

![Slow motion. In the middle stands the balance of account 7, on both sides the threads Yannis and Aylin with their notes. Yannis reads 100, Aylin reads 100, Yannis writes 20 and pays, Aylin writes 20 and pays. Then the same start with one step: Yannis gets a yes, Aylin a no](./figures/seventy.svg)

*Figure 9: At 50 ns Aylin's note becomes wrong, and nothing tells her. With one step there's no note that could grow old. The times are the set values of this page, printed by slow.py.*

```text
$ python3 slow.py
scene      program  who     step  has seen  card after it
11:00       0 ns  Yannis  look       100            100
11:02      20 ns  Aylin   look       100            100
11:05      50 ns  Yannis  act        100             20
11:07      70 ns  Aylin   act        100             20
with one sentence
11:00       0 ns  Yannis  yes                        20
11:02      20 ns  Aylin   no                         20
```

- **The mistake happens at 50 ns, and the damage at 70 ns.** In between, every number on the computer is right except Aylin's note. That's why such a bug is so hard to see afterwards: each single step in the log looks correct.
- **It takes only four steps in the wrong order.** In the study of 105 real bugs, 92 % appeared for certain once no more than 4 memory accesses ran in the bad order [[3]](#r3). So small tests are worth the effort, if they control the order.
- **More cores aren't needed.** With one core the operating system can stop Yannis right after his look and let Aylin run. The window is then as long as her turn.

Sources: [[3]](#r3)

<a id="sm-13"></a>
## `SM-13` One Line, Several Steps
<!-- Slow Motion |  | What `balance -= 80` is for ARM, x86 and Python, and where another thread gets in -->
Volker does one call at a time. A processor makes no such promise about a line of your program. This is what the compiler makes of `balance -= 80`, first for a plain number and then for an atomic one ([asm.py](asm.py)). The third column holds the bytes of the instruction as they lie in memory. ARM stores the lowest byte first, so a disassembler prints the first one as `f9400008`:

```text
$ python3 asm.py
Apple clang version 21.0.0 (clang-2100.1.1.101)
arm64   plain   08 00 40 f9       ldr x8, [x0]
arm64   plain   08 41 01 d1       sub x8, x8, #0x50
arm64   plain   08 00 00 f9       str x8, [x0]
arm64   atomic  e8 09 80 92       mov x8, #-0x50
arm64   atomic  08 00 e8 f8       ldaddal x8, x8, [x0]
x86_64  plain   48 83 07 b0       addq $-0x50, (%rdi)
x86_64  atomic  f0 48 83 2f 50    lock subq $0x50, (%rdi)
```

- **ARM, plain**: `ldr` loads the balance into the register `x8`, a storage place inside the core. `sub` subtracts 80 there (0x50 is 80 in hexadecimal). `str` stores the result. The register is the private note. Between `ldr` and `str` another core can do anything with the balance.
- **ARM, atomic**: `mov` puts −80 into a register. Then `ldaddal` loads the balance, adds the −80 and stores the sum in one instruction, and nobody gets in between.
- **x86, plain**: it's a single instruction, `addq`, and still not safe between cores. Only the prefix `lock`, the byte `f0`, makes it one step for everybody else [[15]](#r15). **One instruction isn't the same as one step.**

Python goes through steps of its own, called bytecode. In its usual build only one thread runs at a time, and the interpreter hands the turn over at certain places. [switches.py](switches.py) lets two threads count the same number down, one million times each:

```text
$ python3 switches.py
Python 3.9.6
  card -= 1 is LOAD_GLOBAL, LOAD_CONST, INPLACE_SUBTRACT, STORE_GLOBAL
  plain        loses some
  with_a_call  loses some
Python 3.15.3
  card -= 1 is LOAD_GLOBAL, LOAD_SMALL_INT, BINARY_OP, STORE_GLOBAL
  plain        loses none in 5 x 2,000,000
  with_a_call  loses some
```

The four steps are nearly the same, but the places have changed. In the source of 3.9.6 the interpreter looks after `INPLACE_SUBTRACT` whether another thread wants the turn, exactly between the subtraction and the storing [[11]](#r11). In 3.15.3 the looks stand at the start of a function, after a call and at the jump back of a loop [[12]](#r12). None of these lies inside `card -= 1`, so nothing gets lost. As soon as a function is called between look and act, even an empty one, both versions lose counts.

So a program can be wrong for years, survive an update by luck, and break with the next harmless line. Nothing in the language promises the four steps to be one. Since version 3.13 Python also exists in a build whose threads really run at the same time, on several cores [[19]](#r19). There the list of places protects nobody. That build didn't run here.

Sources: [[11]](#r11)[[12]](#r12)[[15]](#r15)[[19]](#r19)

<a id="sm-14"></a>
## `SM-14` The Number of Orders
<!-- Slow Motion |  | Why nobody can test all orders by hand, and why fewer steps are the way out -->
Two threads with two steps each can take turns in 6 ways. Write c for check and s for subtract:

| Order | Paid | Card with "it now has 20" | Card with "take off 80" |
|---|---:|---:|---:|
| Yc Ys Ac As, or Ac As Yc Ys | 80 | 20 | 20 |
| Yc Ac Ys As, Yc Ac As Ys, Ac Yc As Ys, Ac Yc Ys As | 160 | 20 | −60 |

Only the two orders in which one thread is finished before the other begins are right. For *a* and *b* steps there are **(a + b)! / (a! × b!)** orders: choose at which of the a + b moments the first thread acts. (The sign ! means: multiply all whole numbers up to this one.) By hand for two and two: 4! / (2! × 2!) = 24 / 4 = 6.

![A curve that rises steeply on a logarithmic axis: 2 orders for one step each, 6 for two, 70 for four, 184,756 for ten. Dots for one to four steps were counted by the explorer](./figures/orders.svg)

*Figure 10: With ten steps on each side there are 184,756 orders. The dots were counted by build/step3.py, the line is the formula. The vertical axis is logarithmic.*

- **Nobody tests them all by hand, but a program can**, as long as the steps are few. [BY-22](#by-22) builds one that visits every order. For all *a* and *b* from 1 to 4 it finds exactly as many as the formula says.
- **Only steps on shared data count.** If Yannis scratches his head between look and act, there are more orders and no new results. Loom, an explorer for Rust, also leaves out what can't make a difference, so that the number of orders doesn't explode [[20]](#r20).
- **An order isn't a probability.** 4 of 6 orders are bad, but the share of bad rounds in [FR-15](#fr-15) is anything from nearly 0 to nearly 100 %. How often each order comes is decided by the window and by the moments at which the threads start.
- **The cure is to have fewer steps that others can see.** With one step each, 2 orders are left, and both are right.

Sources: [[20]](#r20)

<a id="fr-15"></a>
## `FR-15` The Window, Measured
<!-- Finding Races | From luck to certainty | How the share of double payments follows the width of the gap -->
How well does the simple formula hold on a real processor? [withdraw.c](withdraw.c) puts 0 to 1,000 ns of work between look and act. In one series both threads start as nearly together as they can. In the other each starts at any moment of the same 1,000 ns. This is the function that both threads call. `atomic_load` reads in one step, `atomic_fetch_sub` subtracts in one step, and `atomic_compare_exchange_strong` writes only if the balance is still `b`. If it isn't, it puts the new balance into `b`:

```c
}
static int withdraw(int me, int round, long turns) {
    line(me, LOG_BEFORE, round);
    if (version == PLAIN) {                       // plain accesses: data race and race condition
        long b = plain;
        if (b < 80) return 0;
        work(turns);
        plain = b - 80;
        return 1;
    }
    if (version == PARTS) {                       // every access is atomic, the pair is not
        if (atomic_load(&shared) < 80) return 0;
        line(me, LOG_BETWEEN, round);
        work(turns);
        atomic_fetch_sub(&shared, 80);
        return 1;
    }
    long b = atomic_load(&shared);                // the swap succeeds only if the balance is still b
    while (b >= 80) {
        work(turns);
        if (atomic_compare_exchange_strong(&shared, &b, b - 80)) return 1;
    }
    return 0;
```

The measurement uses the atomic parts:

```text
$ python3 withdraw.py windows
window     both start together          start at any moment of 1,000 ns  formula   as if wider by
   0 ns    0.01 % (0.01 to 0.01)        3.65 % (3.55 to 3.79)           0.00 %          18 ns
  10 ns    0.04 % (0.01 to 0.09)        6.85 % (5.61 to 9.35)           1.99 %          25 ns
  20 ns    0.64 % (0.04 to 1.15)       10.37 % (9.24 to 11.35)          3.96 %          33 ns
  50 ns   92.62 % (43.57 to 99.94)     16.24 % (13.40 to 20.70)         9.75 %          35 ns
 100 ns   99.97 % (99.91 to 100.00)    27.57 % (25.71 to 29.50)        19.00 %          49 ns
 200 ns   99.98 % (99.96 to 100.00)    43.27 % (42.06 to 44.58)        36.00 %          47 ns
 300 ns   99.98 % (99.97 to 100.00)    56.21 % (54.64 to 60.73)        51.00 %          38 ns
 500 ns   99.99 % (99.97 to 100.00)    76.95 % (76.51 to 78.09)        75.00 %          20 ns
 700 ns   99.99 % (99.98 to 100.00)    91.55 % (91.53 to 91.81)        91.00 %           9 ns
1000 ns   99.97 % (99.95 to 99.98)     99.67 % (99.61 to 99.75)       100.00 %
```

![A graph of the share of rounds in which both are paid, against the window from 0 to 1,000 ns. The dots of the random starts lie a little above the curve of the formula. The other series jumps from almost 0 to almost 100 percent at about 50 ns](./figures/window.svg)

*Figure 11: With starts at random the share follows the formula. With starts together it's a cliff: below a certain width nearly nothing, above it nearly always. Median of five runs, measured by withdraw.py.*

By hand for 200 ns: neither overlaps if the starts lie more than 200 ns apart. Of two random moments within 1,000 ns that has the probability (1 − 0.2)² = 0.64, so 36 % overlap.

- **The dots lie above the curve.** The last column says by how much each window seems wider. Look and act take time themselves, so even with no work in between the window isn't 0. We measured 3.65 % there. The extra differs from row to row and from one measurement to the next, and we didn't find out why. At 1,000 ns the dot lies just below 100 %, and that isn't explained either.
- **The cliff explains the famous sentence "it works on my machine".** Two threads that are started together don't really start together. One is a little ahead: with 20 ns of work the pair hardly ever overlapped, with 100 ns nearly always, so the lead mostly lay in between. If the window is shorter than the lead, the bug hides, and if a faster core or one more line changes either of the two, it's always there. At 50 ns the five runs of the same program gave anything from 43.57 to 99.94 %.
- **A normal test proves little.** With no work in the gap the pair overlapped in only 0.01 % of the rounds when started together. A test that runs the pair once would be green on nearly every day of its life. In a run beside other busy programs that share was 6 % once: what a test like this finds also depends on what else the computer is doing.

<a id="fr-16"></a>
## `FR-16` Barriers & Explorers
<!-- Finding Races |  | How a test makes the bad order come every time -->
You don't have to wait for the bad moment. You can order it. A **barrier** is a meeting point for threads: nobody goes on until all have arrived. Put one between look and act, and both tellers have looked before either acts, in every round.

```mermaid
sequenceDiagram
  participant Y as Yannis
  participant B as barrier for 2
  participant A as Aylin
  Y->>Y: looks: 100
  Y->>B: waits
  A->>A: looks: 100
  A->>B: waits
  B-->>Y: both are here
  B-->>A: both are here
  Y->>Y: writes 20
  A->>A: writes 20
```

*Figure 12: The test holds each teller by the sleeve until the other one has looked too.*

**With the cure in place this test would hang.** Yannis has the lock and stands at the barrier, and Aylin waits for the lock, so she never arrives. The barrier therefore needs a time limit, and running into it is the good result. That makes the limit dangerous: if it's too short, a slow computer turns the test green although the bug is there. So run the broken version with the same limit. It has to fail every time.

| Tool | How it finds the race | What it misses |
|---|---|---|
| Barrier in a test | brings the one order that you thought of, every time | orders that you didn't think of |
| Explorer: Loom for Rust [[20]](#r20), Lincheck in its model checking mode for Java and Kotlin [[17]](#r17), Coyote for C# [[21]](#r21) | steers a small test through many orders, and checks your rule after each. Coyote can also play a bad one again | whatever is too large to try, and steps that it can't see |
| Stress test: jcstress for Java [[18]](#r18) | runs a small test very often on real threads and counts which results came | results that didn't happen to come |
| Race detector: ThreadSanitizer, Go's `-race` [[22]](#r22) | notes which accesses were put in order by locks and the like, and reports a pair that wasn't | every race condition without a data race, code that didn't run, and pairs that another lock happened to put in order in this run |

None of the tools for Rust, Go, C#, Java and Kotlin ran here. The rows follow their manuals.

Sources: [[17]](#r17)[[18]](#r18)[[20]](#r20)[[21]](#r21)[[22]](#r22)

<a id="fr-17"></a>
## `FR-17` A ThreadSanitizer Report, Line by Line
<!-- Finding Races |  | How to read the report, and why it falls silent too early -->
**ThreadSanitizer** is a part of the compilers clang and GCC. It adds a note to every access to memory: who was here, and after which lock. Programs run about 5 to 15 times slower with it [[8]](#r8). The program [race.c](race.c) withdraws twice, in the bad order:

```c
static void *withdraw(void *paid_before_me) {
    long seen = balance;                                                          // look
    if (seen < 80) return NULL;
    atomic_fetch_add_explicit(&looked, 1, memory_order_relaxed);
    while (atomic_load_explicit(&looked, memory_order_relaxed) < 2) ;             // until both have looked
    while (atomic_load_explicit(&paid, memory_order_relaxed) < *(int *)paid_before_me) ;
    balance = seen - 80;                                                          // act
    atomic_fetch_add_explicit(&paid, 80, memory_order_relaxed);
    return NULL;
}
```

```text
$ python3 tsan.py
plain balance: paid 160, balance 20, reports: 1
  WARNING: ThreadSanitizer: data race
    Write of size 8 at 0x... by thread T1:
      #0 withdraw race.c:19
    Previous read of size 8 at 0x... by thread T2:
      #0 withdraw race.c:14
    Location is global 'balance' at 0x...
    Thread T1 (running) created by main thread at:
      #1 main race.c:26
    Thread T2 (running) created by main thread at:
      #1 main race.c:27
  SUMMARY: ThreadSanitizer: data race race.c:19 in withdraw
atomic balance: paid 160, balance 20, reports: 0
```

| Line | What it says |
|---|---|
| `Write of size 8 ... by thread T1` | Yannis writes the balance, 8 bytes, in line 19: `balance = seen - 80` |
| `Previous read of size 8 ... by thread T2` | Aylin has read the same 8 bytes in line 14. No lock and nothing else puts the two in order |
| `Location is global 'balance'` | the shared thing. In real programs this is often the quickest hint |
| `Thread T1 ... created ... at` | where to find out who the two are |

The addresses and thread numbers change from run to run, so [tsan.py](tsan.py) shortens the report to what stays.

- **The tool doesn't need the bad order.** It compares what's ordered and what isn't, so it usually reports the pair even in a run that ended well. Usually, because an unrelated lock, such as that of a log, can put the two in order by chance, and then it says nothing. It keeps a clock for each thread, an idea called [Vector Clocks](../../../distributed-systems/time-order/vector-clocks/README.md).
- **The last line is the important one.** The second build differs in one word: the balance is declared `_Atomic`. No access is unordered any more, so there's no report. And 160 are paid out as before. **A silent race detector says: in this run, in the code that ran, I saw no data race. It never says "no race".**

Sources: [[8]](#r8)

<a id="fr-18"></a>
## `FR-18` Heisenbugs & Logging
<!-- Finding Races |  | Why the bug disappears when you look at it, or comes all the time -->
You add a log line to find the race, and it's gone. Your colleague adds one two lines further down, and it's there all the time. Both are measured here, with the same program, a window of 50 ns and starts at random:

```text
$ python3 withdraw.py logs
both paid, median (lowest to highest) of five runs of 50,000 rounds, window 50 ns, start at any moment of 1,000 ns
no log line                      14.49 % (13.40 to 18.18)
log line before the check         0.00 % (0.00 to 0.00)
log line between check and act   43.05 % (43.01 to 46.22)
own buffer, before the check     14.98 % (13.48 to 16.28)
own buffer, between              14.79 % (13.32 to 15.94)
```

![Five bars. Without a log line about 15 percent of the rounds pay twice. With a line before the check almost none, with a line between check and act about 43 percent, and with a buffer for each thread about as many as without](./figures/logs.svg)

*Figure 13: The same bug, looked at in different ways. Bars show the median of five runs, measured by withdraw.py.*

- **Before the check the line hides the bug.** Both threads write to the same file, and the log has a lock of its own. The two leave it one after the other, so far apart that the second one looks when the first has already paid.
- **Between check and act the line helps.** The window now contains the log line. If you want to provoke a race, that's the place for a pause.
- **A buffer for each thread disturbs little.** Nobody waits for anybody. Write the events down there with their time, and print them when all is over.

A bug that changes when it's observed is called a [Heisenbug](../../../engineering-craft/debugging/heisenbugs/README.md). The line in the log isn't neutral, and neither are a debugger, a slower build or a faster processor.

<a id="rc-19"></a>
## `RC-19` Therac-25, 1985 to 1987
<!-- Real Cases | What a gap has cost | Two races in a radiation machine whose older sister had fuses -->
**What people saw.** The Therac-25 treated cancer patients with electrons or, at much higher energy, with X-rays. Between June 1985 and January 1987 six patients got massive overdoses, and some of them died of it [[1]](#r1). In Tyler, Texas, on March 21, 1986, an experienced operator typed X-ray instead of electrons, noticed it, moved the cursor up and corrected it. She was back on the command line within 8 seconds. The screen showed the right letters. The machine stopped with "Malfunction 54" and a *treatment pause*, which one key could end. Simulations later gave 16,500 to 25,000 rads in less than a second. About 200 is a usual single dose. Three weeks later, on April 11, the same happened to another patient there. After that the hospital's physicist and the operator tried until they could bring the message back at will, and found what mattered: the speed of typing [[1]](#r1).

**What happened inside.** Several tasks shared variables without any protection. When the entry was complete, a routine set the magnets, which took about 8 s. In the meantime another one watched for corrections. Shortened and in our words, after the figure in the report:

```text
Magnet   set the flag "magnets are being set"
         for each magnet:  start it, call Ptime
Ptime    until this magnet has settled:
             if the flag is set, and the operator has edited:  leave, start again
         clear the flag                                        <- too early
```

`Ptime` clears the flag at the end of its *first* call. There are several magnets, so during all later calls nobody looks for corrections any more.

A missed correction alone would have given a normal X-ray treatment. The harm came from a second reader. The choice of mode and energy lay in one shared variable of two bytes. The entry routine had read one byte and set up the beam for X-rays, which needs a far stronger current. Another task, `Hand`, read the other byte *after* the correction and turned the turntable to the place for electrons. So the strong beam came without the target that belongs in its way, and nothing in the program compared the two halves. That's [CS-06](#cs-06) again: two values, one rule, and no section around both.

![A time line of about 8 seconds. The operator's entry is complete, then the magnets are set one after the other. Only during the first one corrections are noticed. The operator's correction falls into the later part and isn't seen by the entry routine. Only the task that moves the turntable reads it](./figures/therac.svg)

*Figure 14: The window of Tyler. The entry routine keeps X-rays, the task Hand reads electrons, and nobody compares the two. The report gives the total of about 8 s. The places inside it are drawn without scale.*

**The second race**, in Yakima, Washington, in January 1987, was another one. A variable of one byte, `Class3`, meant "check the position of the collimator", the part that shapes the beam, whenever it wasn't 0. The program marked it by adding 1 in each pass. One byte counts up to 255 and then starts again at 0. So at every 256th pass the check was skipped, and if the operator pressed "set" in that moment, the full beam of 25 MeV (its energy) came with nothing in place to spread it. If the moment is random, that's 1 / 256 = 0.4 % for each press (**calc**).

**What was changed.** The flag is now cleared at the end of `Magnet`, which the report calls a repair of part of the problem. `Class3` gets a fixed value instead of plus 1. And the machine got hardware protection against software mistakes, together with many other changes [[1]](#r1).

**What makes it a lesson.** The same mistake in the entry was in the software of the older Therac-20. There it only blew fuses, because that machine had protection in hardware. The Therac-25 had replaced much of it by software. In the words of the scene: Yannis phoned, and while he counted, the customer corrected the slip. He never looked at it again, and this bank couldn't ask for its money back.

Sources: [[1]](#r1)

<a id="rc-20"></a>
## `RC-20` The Blackout of August 14, 2003
<!-- Real Cases |  | How a gap of milliseconds kept the alarms silent while power lines failed -->
**What people saw.** Nothing, and that was the trouble. In the control room of FirstEnergy in Ohio the alarms stopped at 14:14, and nobody was told. The operators trusted their screens and even discounted phone calls that warned them [[6]](#r6). From 15:05 on, three large power lines sagged into trees and switched off. At about 16:06 a fourth one failed, and with it the collapse began. About 50 million people in the USA and Canada lost power [[7]](#r7).

![Power lines on steel towers run over wooded hills under a cloudy sky](./figures/lines.jpg)

*Figure 15: Power lines between towers on wooded hills. A line that carries more current gets warmer and hangs lower, so the trees below it have to be kept short. Photo: Charles Devaux mclytir, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Power_lines_%28Unsplash%29.jpg). Scaled down.*

![A time line from 14:14 to 16:06. First the alarms stop, then the main server and its backup fail, then three power lines fail one after another, and at 16:06 the fourth](./figures/blackout.svg)

*Figure 16: The alarms had been dead for 51 minutes when the first of the four lines failed. Times from the final report of the task force.*

**What happened inside.** The final report quotes the company's own analysis: the alarm process "stalled" while it handled an alarm [[7]](#r7). The maker, GE Energy, found the reason behind it. Two processes shared one data structure. Through a coding error both could get write access at the same time. The structure was damaged, and the alarm program went into an endless loop. The unhandled events piled up, at 14:41 the server failed, and at 14:54 its backup too [[6]](#r6)[[7]](#r7).

**How it was found.** It took about eight weeks. The team went through about one million lines of code and, in the end, built *deliberate delays* into the program while they fed it with alarms. The window was only milliseconds wide. More than three million hours of operation had never hit it, said GE's manager [[6]](#r6). That's about 340 years (**calc**: 3,000,000 / 8,766 hours a year).

**What was changed.** GE sent a repair to all its customers with this system, more than 100 utilities [[6]](#r6).

**What it wasn't.** The race didn't cause the blackout by itself. The report puts most of the blame on the company: uncut trees, poor communication, too little training. The race kept people from seeing what they could still have stopped. And the fault that a watcher should fear most is silence. A bank whose telephone is dead gets no complaints. So an alarm system needs a sign of life that somebody misses when it stops.

Sources: [[6]](#r6)[[7]](#r7)

<a id="rc-21"></a>
## `RC-21` Starbucks, 2015, and Twelve Web Shops
<!-- Real Cases |  | How 15 dollars became 20, and how common that is -->
**What people saw.** Egor Homakov, who looks for security holes for a living, bought three Starbucks gift cards for 5 dollars each. The website could move money from one card to another. He sent the same transfer twice at the same moment. Five attempts failed. The sixth moved 5 dollars twice, from a card with 5 on it. Now his cards held 20 dollars instead of 15. To prove that the money was real he bought something for 16.70 in a shop, and then put 10 dollars from his credit card on a card, more than the 1.70 that he had won [[13]](#r13).

**What happened inside.** He describes it from the outside, and Starbucks never published its code. The transfer had two steps, and the first one kept its data in the *session*, the server's memory of one visitor. With one session the second transfer failed, because the first had cleared it. With two sessions both went through. So the two transfers were kept apart by the visitor, and not by the card that they both emptied. That's the invariant of [CS-06](#cs-06): the lock belongs to the thing that the rule talks about.

| Dollars on (**calc** from his text) | Before | After one transfer | After the sixth try |
|---|---:|---:|---:|
| Card that gave | 5 | 0 | 0 |
| Card that received | 5 | 10 | 15 |
| Third card | 5 | 5 | 5 |
| Together | 15 | 15 | 20 |

**What was changed.** He wrote to the company on March 23, 2015, and got an answer on April 29. He writes that he tried hard to find somebody who cared, and got the bug fixed in about ten days. A caller from the company spoke of "fraud" and "malicious actions" [[13]](#r13). To the press Starbucks said that it had put safeguards in place "to prevent replication" [[16]](#r16). What they are isn't public.

**His advice, and where we differ.** He calls a lock on the row, `FOR UPDATE`, the only right way. It's a right one. The conditional `UPDATE` in [EL-09](#el-09) closes the same gap in one step.

**It isn't one careless shop.** In 2017 two researchers at Stanford examined 12 widely used shop programs, which ran on more than 2 million websites. They found and confirmed 22 critical attacks of this kind: gift cards spent more than once, stock below zero, goods for nothing [[5]](#r5). An attack that ended a company, the bitcoin bank Flexcoin in 2014, is told in [RC-21 of Aggregates](../../../system-design/domain-driven-design/aggregates/README.md#rc-21).

In the words of the scene: Caspar goes to two counters at once, on purpose, and each teller keeps a perfectly correct record of his own visitor.

Sources: [[5]](#r5)[[13]](#r13)[[16]](#r16)

# Build your own
You write a bank with two tellers, a test that catches it every time, and a small explorer that tries every order. Python 3.9 or newer is enough, and all files go into one folder.

<a id="by-22"></a>
## `BY-22` From Luck to Every Order in Four Steps
<!-- Build Your Own | About 150 lines | A race that you can call up at will, and a proof for the cure -->
**Step 1: two tellers and one card.** Save this as `step1.py`:

```python
# Two tellers and one card. Run: python3 step1.py        and then: python3 step1.py pause
import sys, threading, time

class Bank:
    def __init__(self):
        self.card = 100                      # what Volker's card says about account 7
        self.till = [0, 0]                   # what each teller has paid out

def teller(bank, me, pause):
    seen = bank.card                         # "How much is on number 7?"
    if seen >= 80:
        pause()                              # counts the money
        bank.card = seen - 80                # "Number 7 now has 20."
        bank.till[me] = 80

def one_round(pause):
    bank = Bank()
    tellers = [threading.Thread(target=teller, args=(bank, me, pause)) for me in (0, 1)]
    for t in tellers: t.start()
    for t in tellers: t.join()
    return bank

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["pause"]): sys.exit("say nothing, or pause")
    pause = (lambda: time.sleep(0.001)) if sys.argv[1:] else (lambda: None)
    rounds = 1000 if sys.argv[1:] else 20000
    wrong = [bank for bank in (one_round(pause) for _ in range(rounds)) if sum(bank.till) > 80]
    print(f"both paid in {len(wrong)} of {rounds} rounds")
    if wrong: print(f"in the first of them: {sum(wrong[0].till)} paid out, and the card says {wrong[0].card}")
```

```text
$ python3 step1.py
both paid in 0 of 20000 rounds
```

The program is wrong, and 20,000 rounds don't show it. Creating a thread takes longer than a withdrawal, so the first teller has usually hung up for good before the second one lifts the receiver. Now with a pause of one millisecond between look and act:

```text
$ python3 step1.py pause
both paid in 999 of 1000 rounds
in the first of them: 160 paid out, and the card says 20
```

Now nearly every round is wrong, and a few may still be right, more of them on a busy computer. A pause makes a race likely. It doesn't make it certain.

**Step 2: a test that's certain.** The pause becomes a meeting point. `gate.wait` returns when both have arrived, or raises an error after `LIMIT` seconds:

```python
# A test in which the bad order comes every time. Run: python3 step2.py
import threading
from step1 import Bank, teller

LIMIT = 1.0                                  # seconds until a teller stops waiting for the other one

def stays_on_the_line(line):
    def cured(bank, me, pause):
        with line: teller(bank, me, pause)   # look and act under one lock
    return cured

def test(teller, rounds):
    both_paid = opened = 0
    for _ in range(rounds):
        bank, gate, met = Bank(), threading.Barrier(2), []
        def pause():                         # nobody goes on before both have looked
            try: gate.wait(LIMIT); met.append(1)
            except threading.BrokenBarrierError: pass
        crew = [threading.Thread(target=teller, args=(bank, me, pause)) for me in (0, 1)]
        for t in crew: t.start()
        for t in crew: t.join()
        both_paid += sum(bank.till) > 80
        opened += len(met) == 2
    return both_paid, opened

if __name__ == "__main__":
    print("without a lock: both paid in %d of 1000 rounds, both stood at the barrier in %d" % test(teller, 1000))
    print("with a lock:    both paid in %d of 3 rounds, both stood at the barrier in %d" % test(stays_on_the_line(threading.Lock()), 3))
```

```text
$ python3 step2.py
without a lock: both paid in 1000 of 1000 rounds, both stood at the barrier in 1000
with a lock:    both paid in 0 of 3 rounds, both stood at the barrier in 0
```

1,000 of 1,000. With the lock, the second teller can't look before the first one is done, so they never meet, and each round takes the full second. The first line is the control for the second: with the same limit the broken version was caught every time.

**Step 3: every order.** Real threads can't be steered, so the explorer uses tellers that can. In Python a function with `yield` is a **generator**: it stops at each `yield` and goes on only when somebody calls `next`. Each `yield` announces the next step, and until then the other teller may act.

```python
# Tries every order in which the steps of the tellers can follow each other. Run: python3 step3.py
from math import factorial
from step1 import Bank

NAMES = ["Yannis", "Aylin", "Third"]

def now_has(bank, me):                       # each yield announces a step, and others may go first
    yield "asks how much there is"
    seen = bank.card
    if seen >= 80:
        yield "says: now it has 20"
        bank.card = seen - 80
        bank.till[me] = 80

def ready(wish):                             # a wish is a text, or a text and a condition to wait for
    return wish is not None and (isinstance(wish, str) or wish[1]())

def explore(tellers, make, rule):
    result = {"orders": 0, "bad": [], "stuck": []}
    def go(plan):
        bank = make()                        # a new bank, and the plan again from its start
        crew = [t(bank, me) for me, t in enumerate(tellers)]
        wish, story = [next(t) for t in crew], []
        for me in plan:
            text = wish[me] if isinstance(wish[me], str) else wish[me][0]
            wish[me] = next(crew[me], None)  # runs this step, up to the next wish
            story.append(f"{NAMES[me]:7}{text:32}card {bank.card:4}   paid out {sum(bank.till):3}")
        can = [me for me, w in enumerate(wish) if ready(w)]
        for me in can: go(plan + [me])
        if not can:                          # nobody can go on: all are done, or somebody waits for ever
            result["orders"] += 1
            if any(wish): result["stuck"].append(story)
            elif not rule(bank): result["bad"].append(story)
    go([])
    return result

def honest(bank): return bank.card >= 0 and bank.card + sum(bank.till) == 100

if __name__ == "__main__":
    def walker(steps):
        def walk(bank, me):
            for _ in range(steps): yield "a step"
        return walk
    for a in range(1, 5):                    # the explorer against the formula
        for b in range(1, 5):
            seen = explore([walker(a), walker(b)], Bank, lambda bank: True)["orders"]
            assert seen == factorial(a + b) // (factorial(a) * factorial(b))
    print("orders for 4 and 4 steps:", seen)
    found = explore([now_has, now_has], Bank, honest)
    print(f"two tellers: {found['orders']} orders, {len(found['bad'])} of them bad. The first bad one:")
    print("\n".join(found["bad"][0]))
```

```text
$ python3 step3.py
orders for 4 and 4 steps: 70
two tellers: 6 orders, 4 of them bad. The first bad one:
Yannis asks how much there is          card  100   paid out   0
Aylin  asks how much there is          card  100   paid out   0
Yannis says: now it has 20             card   20   paid out  80
Aylin  says: now it has 20             card   20   paid out 160
```

`go(plan)` plays a plan such as "Yannis, Aylin, Yannis" from the start, looks who can go on, and calls itself once for each of them. The four lines at the end are the table of Level 1. Nobody had to guess them: the program found them.

**Step 4: the cures.** Now the explorer judges every idea of this page. `free` is a condition: a teller who wants the line is only let on when nobody has it.

```python
# Five cures in every order. Run: python3 step4.py
from step1 import Bank
from step3 import explore, honest, now_has

def free(bank): return lambda: getattr(bank, "line", None) is None

def take_off(bank, me):                      # "take off 80": a safe step, but the check is an older one
    yield "asks how much there is"
    if bank.card >= 80:
        yield "says: take off 80"
        bank.card -= 80; bank.till[me] = 80

def looks_again(bank, me):
    yield "asks how much there is"
    if bank.card >= 80:
        yield "asks once more"
        seen = bank.card
        if seen >= 80:
            yield "says: now it has 20"
            bank.card = seen - 80; bank.till[me] = 80

def line_for_the_act(bank, me):              # the lock is there, but the look is outside
    yield "asks how much there is"
    seen = bank.card
    if seen >= 80:
        yield "gets the line", free(bank)
        bank.line = me
        yield "says: now it has 20"
        bank.card = seen - 80; bank.till[me] = 80
        yield "hangs up"
        bank.line = None

def one_sentence(bank, me):
    yield "says: 80, if there are 80"
    if bank.card >= 80: bank.card -= 80; bank.till[me] = 80

def stays_on_the_line(bank, me):
    yield "gets the line", free(bank)
    bank.line = me
    yield "asks how much there is"
    seen = bank.card
    if seen >= 80:
        yield "says: now it has 20"
        bank.card = seen - 80; bank.till[me] = 80
    yield "hangs up"
    bank.line = None

if __name__ == "__main__":
    for teller in (now_has, take_off, looks_again, line_for_the_act, one_sentence, stays_on_the_line):
        found = explore([teller, teller], Bank, honest)
        assert (len(found["bad"]) == 0) == (teller in (one_sentence, stays_on_the_line)) and not found["stuck"]
        print(f"{teller.__name__:18}{found['orders']:4} orders, {len(found['bad']):3} bad")
```

```text
$ python3 step4.py
now_has              6 orders,   4 bad
take_off             6 orders,   4 bad
looks_again         20 orders,  12 bad
line_for_the_act    10 orders,   6 bad
one_sentence         2 orders,   0 bad
stays_on_the_line    2 orders,   0 bad
```

- `looks_again` leaves 12 bad orders of 20. In real time it helps, because the gap is shorter. In the list of all orders you see that it's no cure.
- `line_for_the_act` has a lock and is as wrong as before. The lock protects the subtraction, which was never in danger. The look stands outside.
- `one_sentence` and `stays_on_the_line` leave two orders each, and both are right. That's a proof for two tellers, these steps and this rule, and not for a program in which somebody has forgotten a step.

The page's other programs are `withdraw.py`, `often.py`, `slow.py`, `switches.py`, `asm.py`, `tsan.py`, `oneloop.py` and `sessions.py`. They print the tables of Levels 2 and 3. `Shapes.java` needs Java (it ran on version 26), `sessions.py` PostgreSQL 17, and `withdraw.py`, `asm.py` and `tsan.py` a Mac with Apple's compiler.

<a id="by-23"></a>
## `BY-23` Break It: One Teller Keeps the Old Way
<!-- Build Your Own |  | What a perfect cure is worth when a single caller doesn't use it -->
In Level 1 the bank had one condition: every teller has to follow. Here one has learned the cure, and the other one works as on that Thursday:

```python
# One teller has learned the cure, the other one works as before. Run: python3 break.py
from step1 import Bank
from step3 import explore, honest, now_has
from step4 import one_sentence, stays_on_the_line
for cure in (one_sentence, stays_on_the_line):
    found = explore([cure, now_has], Bank, honest)
    print(f"{cure.__name__} and now_has: {found['orders']} orders, {len(found['bad'])} bad")
found = explore([one_sentence, now_has], Bank, honest)
print("\n".join(found["bad"][0]))
```

```text
$ python3 break.py
one_sentence and now_has: 3 orders, 1 bad
stays_on_the_line and now_has: 14 orders, 9 bad
Aylin  asks how much there is          card  100   paid out   0
Yannis says: 80, if there are 80       card   20   paid out  80
Aylin  says: now it has 20             card   20   paid out 160
```

Yannis does everything right. His one sentence falls between Aylin's look and her report, and her old note wins. **A lock is an agreement, and a single thread that ignores it is enough to break it for all.** In a real program that's the report that somebody wrote last month, the script for repairs, or the second server. So let only one piece of the program touch the balance, and make everybody else ask it. That's called [encapsulation](../../four-pillars/encapsulation/README.md).

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Four exercises with answers that have run -->
1. **Count by hand.** Yannis has 2 steps and Aylin 3. How many orders are there? Write them down, and check with a program.
2. **The audit.** A transfer moves 80 from account 7 to account 8, both hold 100. Somebody adds up both accounts. Use the explorer to find every sum that they can see. Then give each account a line of its own and let both take the lines they need. What happens if one of them takes the lines in the other order?
3. **The forgotten receiver.** A teller who hears less than 80 goes away without hanging up. Is that found with two tellers? With three?
4. **A sale.** A stock counter gets 5,000 purchases a second, and look and act are 2 µs apart. How many overlaps a second do you expect? You put a lock around both. How much of the time is it taken?

<details><summary>Answer 1</summary>

5! / (2! × 3!) = 120 / 12 = 10. You choose 2 of 5 moments for Yannis.

```python
# Exercise 1: one teller with 2 steps, one with 3. Run: python3 ex1.py
from itertools import combinations
places = list(combinations(range(5), 2))     # at which two of the five moments does Yannis act?
for p in places: print("".join("Y" if i in p else "A" for i in range(5)), end=" ")
print("\n", len(places), " orders, 5! / (2! x 3!) = ", 120 // (2 * 6), sep="")
```

```text
$ python3 ex1.py
YYAAA YAYAA YAAYA YAAAY AYYAA AYAYA AYAAY AAYYA AAYAY AAAYY
10 orders, 5! / (2! x 3!) = 10
```

</details>

<details><summary>Answer 2</summary>

```python
# Exercise 2: 80 move from account 7 to account 8 while somebody adds up both. Run: python3 ex2.py
from step3 import explore

class Bank:
    def __init__(self): self.a7, self.a8, self.sum, self.lines, self.card, self.till = 100, 100, None, {}, 0, [0]

def get(bank, me, account):                  # wait for the line of this account, then take it
    return f"gets the line of {account}", lambda: account not in bank.lines

def transfer(first=None, second=None):
    def run(bank, me):
        for account in filter(None, (first, second)):
            yield get(bank, me, account); bank.lines[account] = me
        yield "takes 80 from account 7"; bank.a7 -= 80
        yield "puts 80 on account 8"; bank.a8 += 80
        if first: yield "hangs up both"; bank.lines.clear()
    return run

def audit(first=None, second=None):
    def run(bank, me):
        for account in filter(None, (first, second)):
            yield get(bank, me, account); bank.lines[account] = me
        yield "reads account 7"; seven = bank.a7
        yield "reads account 8"; bank.sum = seven + bank.a8; sums.add(bank.sum)
        if first: yield "hangs up both"; bank.lines.clear()
    return run

for name, crew in (("no common lock", [transfer(), audit()]),
                   ("both take 7, then 8", [transfer(7, 8), audit(7, 8)]),
                   ("one takes 8 first", [transfer(7, 8), audit(8, 7)])):
    sums = set()
    found = explore(crew, Bank, lambda bank: bank.sum == 200)
    print(f"{name:21}{found['orders']} orders, {len(found['bad'])} bad, {len(found['stuck'])} stuck, sums seen: {sorted(sums)}")
```

```text
$ python3 ex2.py
no common lock       6 orders, 2 bad, 0 stuck, sums seen: [120, 200, 280]
both take 7, then 8  2 orders, 0 bad, 0 stuck, sums seen: [200]
one takes 8 first    4 orders, 0 bad, 2 stuck, sums seen: [200]
```

Without a common lock the audit sees 120 or 280 in 2 of 6 orders. With both lines, taken in the same order by both, only 200 is left. If one takes them the other way around, each can get its first line and wait for ever for the second: that's the *stuck* orders, a [deadlock](../../concurrency-challenges/deadlock/README.md).

</details>

<details><summary>Answer 3</summary>

```python
# Exercise 3: a teller who gets a "no" goes away and forgets to hang up. Run: python3 ex3.py
from step1 import Bank
from step3 import explore, honest
from step4 import free

def forgets(bank, me):
    yield "gets the line", free(bank)
    bank.line = me
    yield "asks how much there is"
    if bank.card < 80: return                # the way out that nobody tested
    seen = bank.card
    yield "says: now it has 20"
    bank.card = seen - 80; bank.till[me] = 80
    yield "hangs up"
    bank.line = None

def three_tills():
    bank = Bank(); bank.till = [0, 0, 0]
    return bank

for n in (2, 3):
    found = explore([forgets] * n, three_tills, honest)
    print(f"{n} tellers: {found['orders']} orders, {len(found['bad'])} bad, {len(found['stuck'])} stuck")
print("\n".join(found["stuck"][0]))
```

```text
$ python3 ex3.py
2 tellers: 2 orders, 0 bad, 0 stuck
3 tellers: 6 orders, 0 bad, 6 stuck
Yannis gets the line                   card  100   paid out   0
Yannis asks how much there is          card  100   paid out   0
Yannis says: now it has 20             card   20   paid out  80
Yannis hangs up                        card   20   paid out  80
Aylin  gets the line                   card   20   paid out  80
Aylin  asks how much there is          card   20   paid out  80
```

With two tellers all looks well: the first one is paid and hangs up, the second hears "20" and leaves with the line in their hand, and nobody else needs it. With three, every order ends with somebody who waits for ever. In Python `with line:` hangs up on every way out, also after an error. And it shows a limit of small tests: two threads weren't enough to see it.

</details>

<details><summary>Answer 4</summary>

λ × w = 5,000 × 0.000002 = 0.01, far below 1, so the formula holds. Overlaps: 5,000 × 0.01 = 50 a second. The lock is taken for 5,000 × 2 µs = 10 ms of each second, that's 1 % of the time. So here the right version costs next to nothing.

</details>

# Reference
What people believe, the formulas, the words, and where the numbers come from.

<a id="rf-25"></a>
## `RF-25` Common Mistakes & Formulas
<!-- Reference | Lookup | What people believe about races, and what's right -->
| Belief | Right |
|---|---|
| "All variables are atomic, so it's thread-safe." | Atomic parts don't make an atomic pair. With a gap of 50 ns and starts at random within 1,000 ns, the atomic version paid twice in 16.74 % of the rounds ([RS-05](#rs-05)) |
| "The race detector is silent." | It finds data races that show in this run, not broken rules ([FR-17](#fr-17)) |
| "The gap is too short." | Rate × rate × window, and attackers choose the rate ([HO-11](#ho-11)) |
| "We have only one thread." | Every `await` between look and act is a gap ([EL-10](#el-10)) |
| "It's in a transaction." | At *read committed* both transactions read 100 ([EL-09](#el-09)) |
| "I'll check once more, right before." | The gap gets shorter and stays. Checking again *inside* the lock is right ([CS-08](#cs-08)) |
| "A `sleep` fixes it." | It moves the threads against each other. Only one step or a lock closes the gap |
| "There's a lock around the write." | The look has to be inside too ([BY-22](#by-22)) |
| "One line of code is one step." | It's three on ARM, and even one x86 instruction needs `lock` ([SM-13](#sm-13)) |
| "It never happened in five years." | The rate for one object wasn't high enough yet, or nobody added up the slips |

| Quantity | Formula | Example |
|---|---|---|
| Orders of two threads | (a + b)! / (a! × b!) | 2 and 2 steps: 6 |
| Overlaps a second | λ × λ × w, if λ × w is far below 1 | 1,000/s and 50 ns: 0.05 |
| Two starts within the time T overlap | 1 − (1 − w/T)² | 5 ms in 1 s: 1.0 % |
| Most that one lock lets through | 1 / t | 5 ms: 200/s |

**In a review, ask in this order**: What's shared? Which rule must hold? Which lines look, and which act? What closes the gap between them? Who else touches the data?

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | The words that came after Level 1, in one line each -->
Thread, shared data, window, interleaving, race condition, atomic, critical section and lock stand in the table of [ID-03](#id-03). These came later:

| Term | Meaning | At the bank |
|---|---|---|
| Data race | two unordered accesses to the same memory, at least one writes, at least one isn't atomic | two pencils on the same card |
| Invariant | a rule that's true whenever nobody is in the middle of a change | card and slips make 100 |
| Barrier | a meeting point: nobody goes on before all are there | holding each teller by the sleeve |
| TOCTOU | time-of-check to time-of-use: a check, a use, and an attacker in between | the slip is swapped while the teller counts |
| Heisenbug | a bug that changes when you look at it | with an inspector in the room all goes well |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Leveson, Turner, "An Investigation of the Therac-25 Accidents", *IEEE Computer* 26(7), 1993 [link](https://www.cs.columbia.edu/~junfeng/08fa-e6998/sched/readings/therac25.pdf) | `read` |
| <a id="r2"></a>2 | C++ working draft N4950 (2023), section 6.9.2.2 "Data races" [link](https://timsong-cpp.github.io/cppwp/n4950/intro.races) | `read` |
| <a id="r3"></a>3 | Lu, Park, Seo, Zhou, "Learning from Mistakes: A Comprehensive Study on Real World Concurrency Bug Characteristics", ASPLOS 2008 [link](https://www.cs.columbia.edu/~junfeng/09fa-e6998/papers/concurrency-bugs.pdf) | `read` |
| <a id="r4"></a>4 | PostgreSQL 17 documentation, section 13.2 "Transaction Isolation" [link](https://www.postgresql.org/docs/17/transaction-iso.html) | `read` |
| <a id="r5"></a>5 | Warszawski, Bailis, "ACIDRain: Concurrency-Related Attacks on Database-Backed Web Applications", SIGMOD 2017 [link](http://www.bailis.org/papers/acidrain-sigmod2017.pdf) | `read` |
| <a id="r6"></a>6 | Poulsen, "Tracking the Blackout bug", SecurityFocus in The Register, April 8, 2004, with statements of GE Energy [link](https://www.theregister.com/2004/04/08/blackout_bug_report/) | `read` |
| <a id="r7"></a>7 | U.S.-Canada Power System Outage Task Force, "Final Report on the August 14, 2003 Blackout", April 2004 [link](https://www.energy.gov/sites/default/files/oeprod/DocumentsandMedia/BlackoutFinal-Web.pdf) | `read` |
| <a id="r8"></a>8 | LLVM 21.1.0, clang/docs/ThreadSanitizer.rst [link](https://raw.githubusercontent.com/llvm/llvm-project/llvmorg-21.1.0/clang/docs/ThreadSanitizer.rst) | `read` |
| <a id="r9"></a>9 | Java SE 25 API, class ConcurrentHashMap [link](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html) | `read` |
| <a id="r10"></a>10 | Linux manual pages, access(2), notes [link](https://man7.org/linux/man-pages/man2/access.2.html) | `read` |
| <a id="r11"></a>11 | CPython 3.9.6, Python/ceval.c, `INPLACE_SUBTRACT`, `DISPATCH` and `FAST_DISPATCH` [link](https://raw.githubusercontent.com/python/cpython/v3.9.6/Python/ceval.c) | `read` |
| <a id="r12"></a>12 | CPython 3.15.3, Python/bytecodes.c, `_CHECK_PERIODIC` in `RESUME`, `CALL` and `JUMP_BACKWARD` [link](https://raw.githubusercontent.com/python/cpython/v3.15.3/Python/bytecodes.c) | `read` |
| <a id="r13"></a>13 | Homakov, "Hacking Starbucks for unlimited coffee", May 21, 2015 [link](https://sakurity.com/blog/2015/05/21/starbucks.html) | `read` |
| <a id="r14"></a>14 | Kettle, "Smashing the state machine: the true potential of web race conditions", PortSwigger Research, August 2023 [link](https://portswigger.net/research/smashing-the-state-machine) | `read` |
| <a id="r15"></a>15 | Intel's instruction reference, `LOCK`, in the copy of F. Cloutier [link](https://www.felixcloutier.com/x86/lock) | `read` |
| <a id="r16"></a>16 | Sullivan, "Starbucks value creation gift card hack adds money for nothing, hacker says", May 2015, with the company's statement [link](https://bobsullivan.net/cybercrime/starbucks-value-creation-gift-card-hack-adds-money-for-nothing-researcher-says/) | `read` |
| <a id="r17"></a>17 | Lincheck, README, commit 0c6982d [link](https://raw.githubusercontent.com/JetBrains/lincheck/0c6982dbd1fe1ae481992c57e188385e5c6dd5e0/README.md) | `read` |
| <a id="r18"></a>18 | jcstress, README, commit 1d143cb [link](https://raw.githubusercontent.com/openjdk/jcstress/1d143cbd430f4cca63a8f0c8c1fad3aabc065421/README.md) | `read` |
| <a id="r19"></a>19 | Python 3.15 documentation, "Python support for free threading" [link](https://docs.python.org/3.15/howto/free-threading-python.html) | `read` |
| <a id="r20"></a>20 | Loom, README, commit d450c26 [link](https://raw.githubusercontent.com/tokio-rs/loom/d450c264e138d1661721dd194d2dea1bca0e46cb/README.md) | `read` |
| <a id="r21"></a>21 | Coyote, README, commit 2772c20 [link](https://raw.githubusercontent.com/microsoft/coyote/2772c205cf1dc2e7e66b31157ac9ce58834e61db/README.md) | `read` |
| <a id="r22"></a>22 | Go, "Data Race Detector", commit 540d4ee [link](https://raw.githubusercontent.com/golang/website/540d4ee795d9944453a4432cd4b5a21c2cbd105e/_content/doc/articles/race_detector.html) | `read` |
