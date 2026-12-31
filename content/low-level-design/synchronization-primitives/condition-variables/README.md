<!-- HP-05.85 | deep | M -->
# Condition Variables
`HP-05.85` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Synchronization Primitives · about 65 minutes

A condition variable is a place where a part of a program sleeps until another part says "something has changed, look again". Nearly every program that hands work from one of its parts to another has some, from the music player that waits for the next second of sound to the database that waits for a free connection. After this page you can explain at dinner how to sleep beside a nest without missing the egg, write a queue that never hangs, find the reason when somebody else's hangs once a month, and build a condition variable of your own that has passed every order of steps.

**Needs**: [Mutex (Mutual Exclusion)](../mutex/README.md). **Leads to**: [Signaling Pattern](../../concurrency-patterns/signaling-pattern/README.md), [Producer-Consumer Pattern](../../concurrency-patterns/producer-consumer-pattern/README.md), [Design a Thread-Safe Blocking Queue](../../concurrency-problems/design-a-thread-safe-blocking-queue/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Asleep Beside a Full Nest</a></td><td>How Minh sleeps through his egg although everybody does their part</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Board Behind the Door</a></td><td>Three small rules: the tag first, look again, and two boards</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From the Hay to the Computer</a></td><td>The same farm inside a program, its eight words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Waiting -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Waiting</h3>
    <h8>Sleep without missing the moment</h8></td>
    <td nowrap><code>WA-04</code></td><td><a href="#wa-04">wait & notify</a></td><td>The whole nest in 20 lines, and what wait does in one go</td></tr>
    <tr><td nowrap><code>WA-05</code></td><td><a href="#wa-05">Wait Loops & Predicates</a></td><td>while and never if, and why the wake-up itself carries nothing</td></tr>
    <tr><td nowrap><code>WA-06</code></td><td><a href="#wa-06">Polling vs Sleeping</a></td><td>What it costs to look again every millisecond, and when that's fine</td></tr>
    <!-- Signaling -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Signaling</h3>
    <h8>Who gets woken</h8></td>
    <td nowrap><code>SI-07</code></td><td><a href="#si-07">notify vs notify_all & Two Conditions</a></td><td>When one wake-up is enough, and when it reaches the wrong thread</td></tr>
    <tr><td nowrap><code>SI-08</code></td><td><a href="#si-08">Deadlines</a></td><td>Wait two seconds at most, also if somebody wakes you every second</td></tr>
    <!-- Alternatives -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Alternatives</h3>
    <h8>When the wait has a name</h8></td>
    <td nowrap><code>AT-09</code></td><td><a href="#at-09">Semaphores, Latches, Channels & Futures</a></td><td>Ready-made waits that remember the news</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 28 minutes</td></tr>
    <!-- Lost Wake-Ups -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Lost Wake-Ups</h3>
    <h8>Every order counts</h8></td>
    <td nowrap><code>LW-10</code></td><td><a href="#lw-10">Lost Wake-Up in Slow Motion</a></td><td>The first afternoon in nanoseconds, once with the gap and once without</td></tr>
    <tr><td nowrap><code>LW-11</code></td><td><a href="#lw-11">Every Order of Steps</a></td><td>A program that tries all orders finds each mistake, and the shortest way there</td></tr>
    <!-- Signaling in Numbers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Signaling in Numbers</h3>
    <h8>How many, how long</h8></td>
    <td nowrap><code>NU-12</code></td><td><a href="#nu-12">The 2n + 1 Rule</a></td><td>Why a test with four threads never finds the hang</td></tr>
    <tr><td nowrap><code>NU-13</code></td><td><a href="#nu-13">Thundering Herd & Requeueing</a></td><td>What it costs to wake 64 for one egg, and which libraries avoid it</td></tr>
    <tr><td nowrap><code>NU-14</code></td><td><a href="#nu-14">Signal Inside vs Outside the Lock</a></td><td>What each order costs, and which one can touch freed memory</td></tr>
    <!-- Hangs in Practice -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Hangs in Practice</h3>
    <h8>Correct at first sight</h8></td>
    <td nowrap><code>HG-15</code></td><td><a href="#hg-15">Unlocked Predicate Updates</a></td><td>A program that stands still once a month, with the arithmetic</td></tr>
    <tr><td nowrap><code>HG-16</code></td><td><a href="#hg-16">Nested Monitor Lockout</a></td><td>wait gives back one lock, and you hold two</td></tr>
    <!-- Inside the Libraries -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Inside the Libraries</h3>
    <h8>What is really stored</h8></td>
    <td nowrap><code>IN-17</code></td><td><a href="#in-17">Python's List of Waiters</a></td><td>The board of threading.Condition, seen while two threads sleep</td></tr>
    <tr><td nowrap><code>IN-18</code></td><td><a href="#in-18">Hoare vs Mesa & Spurious Wake-Ups</a></td><td>Why "look again" won over a stronger promise</td></tr>
    <tr><td nowrap><code>IN-19</code></td><td><a href="#in-19">pthread_cond_t in Bytes</a></td><td>48 bytes on a Mac while threads wait, and what is remembered</td></tr>
    <tr><td nowrap><code>IN-20</code></td><td><a href="#in-20">Java Object Monitors & Condition</a></td><td>A lock and one board in each object, and when that isn't enough</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two libraries that lost wake-ups</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">glibc Bug 25847, 2016 to 2025</a></td><td>The hang that isn't your bug, and an order of 209 steps</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">asyncio.Condition, 2023</a></td><td>Python loses a wake-up when the woken task is canceled in the same moment</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python 3.9 or newer</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">A Condition Variable in Five Steps</a></td><td>From looking again and again to a wait with a deadline</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It: Three Afternoons</a></td><td>The three mistakes of Level 1 with real threads, each one on purpose</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Four changes to your farm, with programs as answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Lookup</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Nine sentences that sound right and aren't</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Glossary</a></td><td>The words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A farm with a hen house, a barn full of hay, and two hungry children. No computer needed.

<a id="id-01"></a>
## `ID-01` Asleep Beside a Full Nest
<!-- The Idea | A scene | How Minh sleeps through his egg although everybody does their part -->
Minh wants a pancake, and for a pancake he needs an egg. The hens of his grandfather Elio lay wherever they like: under the hedge, in the wheelbarrow, in a cardboard box. Grandpa gathers the eggs and carries each one into the hen house, because the marten can't get in there. Inside is one nest, with room for one egg. And on the door hangs a rule: **only one person inside at a time**, or the hens go wild.

![A dark hen sits in a cardboard box full of straw and looks at the camera. Two eggs peek out under her](./figures/hen.jpg)

*Figure 1: This hen chose a cardboard box, and two eggs peek out under her. Whether an egg is there can only be seen by somebody who goes there and looks. Photo: Cleur Monie, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:A_broody_hen_on_a_nest.jpg). Scaled down.*

Minh goes in, shuts the door and looks: the nest is empty. What now?

- **He could stay inside and stare at the nest.** Then nobody else gets in, not even Grandpa with the egg. Minh would wait for something that he himself prevents.
- **He could go out and look again every ten seconds.** That works. But he gets no rest, the hens get none either, and each time he stands inside, Grandpa has to wait outside.
- **He could sleep until somebody wakes him.** So they agree: Minh lies down in the barn, and Grandpa calls "Egg!" into the barn as soon as there is one.

![A yard. On the left the hen house with a door and one nest, on the right the barn with hay, between them a pump and a minute's walk. Minh and Grandpa Elio stand in the yard](./figures/yard.svg)

*Figure 2: The nest is on one side of the yard, the hay on the other. Between "I looked" and "I sleep" lies a minute's walk.*

**The first afternoon.** At 3:00 Minh looks: empty. He goes out, shuts the door and strolls over to the barn. On the way he stops at the pump and washes his hands. At 3:01 Grandpa goes in, puts an egg into the nest, walks to the barn and calls "Egg!" into the hay. Nobody is there. At 3:02 Minh arrives, lies down and falls asleep.

![Three pictures. At 3:00 Minh sees an empty nest and goes out. At 3:01 Grandpa puts an egg in and calls into an empty barn. At 3:02 Minh lies down and sleeps](./figures/lost.svg)

*Figure 3: Everybody did what they had promised. The call came after Minh's look and before his sleep, so it reached nobody.*

In the evening Grandpa finds him, a minute's walk from a full nest. Minh looked properly, and Grandpa called properly. The mistake is the gap between them: **a call wakes only those who already sleep, and nobody remembers it.**

<a id="id-02"></a>
## `ID-02` The Board Behind the Door
<!-- The Idea |  | Three small rules: the tag first, look again, and two boards -->
Next morning Grandpa nails a small board to the hen house, on the **inside**. Each child gets a name tag. Whoever finds the nest empty hangs up the tag *before* leaving, while still alone in there. And Grandpa doesn't call any more. When he has put an egg in, he takes a tag off the board and lays it on that child's pillow in the hay. If the child sleeps there, that wakes them. If nobody has arrived yet, the tag lies there and waits.

![Three pictures. Minh hangs his tag on the board while he's still inside. Grandpa puts an egg in, takes the tag and lays it on the empty pillow. Minh finds his own tag there and turns round](./figures/tag.svg)

*Figure 4: The same three minutes with the board. Minh washes his hands again and is late again, and this time it doesn't matter: the tag on the pillow has waited for him.*

There's no gap any more. Either Minh is still inside, then Grandpa can't get in. Or Minh is outside, then his tag already hangs there.

**The second afternoon.** Minh sleeps. Grandpa brings an egg and lays the tag on Minh's pillow. Minh wakes, rubs his eyes, looks for his shoes. Meanwhile Linh comes by. She hasn't slept at all, she just wants an egg too. Nobody is inside, so she goes in, finds the egg and takes it. That's allowed. Then Minh arrives, reaches into the nest without looking, and a hen pecks him.

![Three pictures. Grandpa wakes Minh. Linh, who never slept, goes in and takes the egg. Minh reaches into the empty nest without looking and is pecked](./figures/pecked.svg)

*Figure 5: The news was true when Minh was woken, and no longer true when he got there.*

So the second rule: **being woken doesn't mean "there's an egg". It means "go and look again".** If the nest is empty, the tag goes back on the board, and Minh goes back to the hay.

**The third afternoon.** Grandpa finds many eggs. But the nest has room for one, so sometimes it's his turn to wait: he hangs up his tag and lies down in the hay with an egg in his hand. The rule is now: whoever puts an egg in *or takes one out* wakes the person whose tag has hung there longest.

Minh and Linh sleep. Grandpa puts an egg in and wakes Minh. Grandpa is straight back with the next egg, but Minh hasn't been there yet, so the nest is still full. So Grandpa hangs his tag next to Linh's and lies down. Now Minh takes the egg. There's room again, so he wakes the first one on the board. That's Linh. She gets up, looks, finds the nest empty, and goes back to sleep.

![Three pictures. Linh's and Grandpa's tags hang on one board. Minh takes the egg and wakes Linh, who has waited longest. In the end Linh and Grandpa sleep, the nest is empty, and Grandpa has an egg in his hand](./figures/board.svg)

*Figure 6: Minh's wake-up was meant for Grandpa and reached Linh. She couldn't use it, and nobody passed it on.*

There lies Grandpa with an egg in his hand, and next to him a child who wants exactly that egg. Nobody will wake either of them. **One board held people who wait for different things.** Two cures work:

- **Two boards**: "I want an egg" and "I want room". Whoever takes an egg out wakes somebody from the second board, whoever puts one in wakes somebody from the first.
- **Wake everybody each time.** Then the right one is always among them. But if ten children lie in the hay, ten get up for one egg, and nine walk back.

<a id="id-03"></a>
## `ID-03` From the Hay to the Computer
<!-- The Idea |  | The same farm inside a program, its eight words, and where you used it today -->
A program can do several things at once, like several people on one farm. Each of these workers is called a *thread*. In a music player one thread fetches the song from the internet, and another one gives it to the loudspeaker. When the second one has nothing left to play, it has to wait. It could look again thousands of times a second and drain your battery. Or it sleeps until the first one wakes it.

![The farm in the computer. On the left three threads: Minh and Linh want an egg, Grandpa brings one. On the right one door with a lock, behind it a nest and two boards, one for those who want an egg and one for those who want room](./figures/farm.svg)

*Figure 7: The farm with the cure for the third afternoon. Everybody goes through the one door, and behind it hang two boards, one for each thing that somebody can wait for.*

| On the farm | In the computer | In one sentence |
|---|---|---|
| Minh, Linh, Grandpa | **Thread** | A worker inside a program. Several run at the same time. |
| The door: one person inside | **Lock** (mutex) | Whoever has it may touch the shared thing, all others wait outside. |
| "Is there an egg?" | **Predicate** | The fact that you're really waiting for. It can only be checked inside. |
| The board | **Condition variable** | The list of those who sleep until something changes. |
| Hang up the tag, go out, sleep | **Wait** | It gives back the lock and sleeps, without a gap in between. |
| Lay one tag on a pillow | **Notify** (signal) | It wakes one sleeper. If nobody's tag hangs there, nothing happens. |
| Lay all tags on the pillows | **Notify all** (broadcast) | It wakes everybody on this board. |
| The call into the empty barn | **Lost wake-up** | The news came before the sleep, and nobody repeats it. |

- **Where the picture stops being true.** Minh would get hungry one day and look by himself. A thread doesn't. It sleeps until somebody wakes it, for years if need be, unless it was given a time limit. And a walk through the yard takes a minute, while the gap inside a computer is usually less than a millionth of a second. Only now and then is it much longer, when the computer interrupts the thread right there. That's why it's so rarely hit, and so hard to find.
- **Where you've met it.** When a video stops for lack of data and goes on by itself, something was asleep and has been woken. The same happens when a print job waits for the printer, or a web shop waits for one of its few connections to the database.

**In one breath**: Whoever finds nothing signs up on a list while still behind the locked door, and only then goes to sleep, so no wake-up can slip through between the look and the sleep. Being woken only means "look again", because somebody else may have been faster. And people who wait for different things need different lists, or the call reaches the wrong one.

How do you write that down in a program, and whom do you wake when?

# Level 2: How it works
The same nest in a program: Minh and Linh are two threads that take, Grandpa is one that puts. In a real system the eggs are orders, pictures or log lines, a few thousand a second instead of one in an afternoon. Four words first:

- A **core** is the part of the processor that runs one thread at a time. A laptop has around ten.
- A thread that **sleeps** has no core. The operating system has put it aside and runs somebody else, so sleeping costs no processor time.
- A **queue** is a line of things that wait for somebody to take them. The nest is a queue with room for one.
- A **producer** puts things into the queue, a **consumer** takes them out.

![Three threads stand on the left: Minh and Linh call take, Grandpa calls put. On the right one object with a door, a nest with one egg and two boards for sleepers](./figures/parts.svg)

*Figure 8: The parts with the names that they have in the program. No thread touches the nest directly, each goes through `door`. Both boards belong to the same lock.*

This is one egg on its way, when Minh comes too early:

1. Minh takes the lock and looks. The nest is empty.
2. He calls `wait`. That puts him on the list, gives the lock back and lets him sleep, in this order.
3. Grandpa takes the lock, puts the egg in and calls `notify`. That takes Minh off the list and wakes him.
4. Grandpa gives the lock back.
5. Minh's `wait` takes the lock again, before it returns.
6. Minh looks again. There's an egg. He takes it and gives the lock back.

## Reference nest
| Parameter | Value | Origin |
|---|---|---|
| Room in the nest | 1 egg | set |
| Protection | one lock, `door` | set |
| Conditions | `egg_there` for those who take, `room_there` for those who put | set |
| Threads | Minh and Linh take, Grandpa puts | set |
| Taking a free lock and giving it back | 10 ns together, from [Mutex](../mutex/README.md) | set |
| A look at the nest, the lock held | 5 ns | set |
| From the wake-up until the sleeper has the egg | roughly 7 to 25 µs, measured in [NU-14](#nu-14) and [WA-06](#wa-06) | calc |

**set** is a value chosen for this page, **calc** is computed or measured here, **typ** is a usual order of magnitude. A nanosecond (ns) is a billionth of a second, a microsecond (µs) is 1,000 of them.

<a id="wa-04"></a>
## `WA-04` wait & notify
<!-- Waiting | Sleep without missing the moment | The whole nest in 20 lines, and what wait does in one go -->
Two methods are enough for the farm: one puts an egg in, one takes it out. This is the version for real life, with the condition variable that Python brings along. The rest of [level2.py](./build/level2.py) lets three children take three eggs:

```python
# The nest for real life: Python's own Condition, one lock, two boards.
import threading

class Nest:
    def __init__(self, room=1):
        self.room, self.eggs = room, []
        self.door = threading.Lock()
        self.egg_there = threading.Condition(self.door)     # both boards belong to the same door
        self.room_there = threading.Condition(self.door)

    def put(self, egg):
        with self.door:                                     # go in
            while len(self.eggs) == self.room:              # look, and look again after each sleep
                self.room_there.wait()                      # hang up the tag, go out, sleep, come back in
            self.eggs.append(egg)                           # change something
            self.egg_there.notify()                         # wake one who waits for exactly this

    def take(self):
        with self.door:
            while not self.eggs:
                self.egg_there.wait()
            egg = self.eggs.pop(0)
            self.room_there.notify()
        return egg
```

```text
$ python3 level2.py
3 children, 3 different eggs, nest: []
```

Both methods have the same shape, and nearly every correct use of a condition variable has it too: **take the lock, look in a loop, wait in the loop, change something, notify, give the lock back.**

- **`wait` does three things**: it signs up, gives the lock back and sleeps. To everybody who uses the lock, this looks like one single step. *POSIX*, the standard that Linux, macOS and their relatives follow, promises exactly that: once the waiter has let the lock go, a signal from the next one who takes it reaches the waiter, whether it already sleeps or not [[1]](#r1). When it's woken, `wait` takes the lock again before it returns.
- **That's why a condition variable needs a lock.** In Python it's given when the condition is made, in C it's handed over with each call. Without it, `wait` couldn't close the gap of the first afternoon.
- **`notify` remembers nothing.** If nobody sleeps, it has no effect [[7]](#r7). What must not be forgotten stands in the queue itself.
- **`notify` doesn't hand over the lock.** The woken thread can only go on when the one who woke it has left the `with` block [[20]](#r20).

| | Python | Java, built into every object | Java, own lock | C (POSIX) | C++ |
|---|---|---|---|---|---|
| Sleep | `wait()` | `wait()` | `await()` | `pthread_cond_wait` | `wait(lock)` |
| Wake one | `notify()` | `notify()` | `signal()` | `pthread_cond_signal` | `notify_one()` |
| Wake all | `notify_all()` | `notifyAll()` | `signalAll()` | `pthread_cond_broadcast` | `notify_all()` |
| Loop included | `wait_for(test)` | no | no | no | `wait(lock, test)` |

Sources: [[1]](#r1)[[7]](#r7)[[20]](#r20)

<a id="wa-05"></a>
## `WA-05` Wait Loops & Predicates
<!-- Waiting |  | while and never if, and why the wake-up itself carries nothing -->
Minh was pecked because he took the wake-up for the egg. In the program the difference is a single word: `while not self.eggs` looks again after each sleep, `if not self.eggs` doesn't.

![Three boxes in a circle. Look under the lock leads to take if there's an egg, and to wait if there's none. From wait an arrow leads back to look, never directly to take](./figures/loop.svg)

*Figure 9: There's only one way to the egg, and it starts at the look. No arrow leads from the sleep directly to the egg.*

Three things can make the predicate false again although somebody was woken:

| Reason | What happens with `if` |
|---|---|
| **Somebody was faster** | Minh is woken. Before he has the lock, Linh comes, takes the lock and the egg. Minh reaches into an empty nest |
| **More were woken than can be served** | `notify_all` wakes ten for one egg, and nine find nothing |
| **Nobody has notified** | the standards allow `wait` to return for no reason, see [IN-18](#in-18) |

The first one isn't rare. In the measurement of [NU-12](#nu-12), with 10 places and 22 threads, about one item in ten caused a wake-up for nothing, although the program is correct.

- **The predicate is everything that you wait for.** If the farm can close, it's "an egg, or closed". Each part of it is changed under the lock, also the flag "closed". [Exercise 3](#by-25) does this.
- **A flag called `notified` isn't a way out.** It's a predicate itself, and needs the lock and the loop like any other.
- **`wait_for` in Python and the second form of `wait` in C++ contain the loop**, so it can't be forgotten: `self.egg_there.wait_for(lambda: self.eggs)`.

Sources: [[1]](#r1)[[3]](#r3)

<a id="wa-06"></a>
## `WA-06` Polling vs Sleeping
<!-- Waiting |  | What it costs to look again every millisecond, and when that's fine -->
The child that looks again every ten seconds is called *polling*. It needs no agreement with anybody, and it can't miss anything for ever. Its price has two sides: whoever looks rarely comes late, and whoever looks often never rests.

![Bars. The condition variable has the item after a few microseconds. With a nap of 0.1 ms it takes under a tenth of a millisecond, with 1 ms about three quarters of one, with 10 ms about ten](./figures/delay.svg)

*Figure 10: The longer the nap, the later the item is found. The bar of the condition variable is too short to be seen. Measured by look.py.*

![Bars. Naps of 0.1 ms cost about 21 ms of processor time per second, naps of 1 ms about 3, naps of 10 ms and the condition variable less than 1](./figures/looks.svg)

*Figure 11: The shorter the nap, the more processor time goes into looking at nothing. Measured by look.py in the same runs.*

```text
$ python3 look.py
the waiting thread                looks per item   median delay   processor time per second     per item   a nap really lasts
condition variable                           2.0          15 us                   0.62 ms       6.2 us                    -
looks, then naps for 0.1 ms                 60.2          78 us                  21.40 ms     196.1 us              0.15 ms
looks, then naps for 1.0 ms                  8.1         719 us                   2.88 ms      30.7 us              1.51 ms
looks, then naps for 10.0 ms                 2.2        9770 us                   0.34 ms       6.2 us             14.83 ms
```

An item comes 0 to 20 ms after the last one was taken. The machine is described in [Level 3](#reference-machine).

- **The condition variable is good at both.** Its thread looks twice per item: once too early, once after the wake-up. And if nothing comes for an hour, it costs nothing at all, while a thread that naps goes on paying.
- **The 10 ms nap only seems cheaper per second.** The next item comes only after the last one was taken, so a late thread also gets fewer of them. Per item it doesn't save anything: 6.2 µs against 6.2 µs.
- **A nap is longer than you ask for.** 1 ms lasted 1.51 ms here, and 10 ms lasted 14.83 ms. An operating system may put several alarms together to save energy.
- **Polling is right when nobody can wake you**: a file on another computer, or a web service that answers questions but never calls. If you wait for a network connection, the operating system can wake you, see [Event-Driven Servers](../../../networking/high-performance-servers/event-driven-servers/README.md).
- **Python itself did it until version 3.1.** A `wait` with a time limit was a loop there: try, nap for 1 ms, then 2, 4, 8, up to 50 ms, try again. The comment in the code calls it a "balancing act" [[21]](#r21). Since version 3.2 a lock can wait with a limit, and the loop is gone [[22]](#r22).

Sources: [[21]](#r21)[[22]](#r22)

<a id="si-07"></a>
## `SI-07` notify vs notify_all & Two Conditions
<!-- Signaling | Who gets woken | When one wake-up is enough, and when it reaches the wrong thread -->
On the third afternoon Minh woke Linh, and Grandpa slept on. `notify` wakes *one*, and you can't choose which. So it's only right if it doesn't matter which. (Strictly it's at least one: POSIX allows `pthread_cond_signal` to wake more [[7]](#r7), and Python's manual warns that `notify` may do so in the future [[20]](#r20). So never count wake-ups.)

![A row of old bells on coiled springs on a dark board. Under each one stands the name of a room: Yellow Room, Oak Dressing Room, Blue Room, Green Dressing Room, Blue Drawing Room, Green Room](./figures/bells.jpg)

*Figure 12: The servants' bells of Speke Hall, a house in Liverpool: one bell for each room, with its name below. Whoever heard one knew where they were needed. One bell for the whole house would have called everybody everywhere. Photo: Rodhullandemu, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Servants%27_bells,_Speke_Hall.jpg). Scaled down.*

**The rule**: `notify` is enough if both are true.

1. Everybody on this condition waits for the same predicate.
2. One change lets at most one of them go on.

| Situation | Take | Because |
|---|---|---|
| One egg put in, all sleepers want an egg | `notify` | any of them can use it |
| Takers and bringers on one condition | `notify_all`, better two conditions | the wake-up may reach the wrong kind |
| A box of six eggs put in at once | `notify_all`, or `notify(6)` in Python | one change serves six |
| The farm closes | `notify_all` | it concerns everybody |
| One wants two eggs, others want one | `notify_all` | the predicates differ: whoever is woken may not have enough |

- **Two conditions with one lock** is the normal design of a queue. Java's `ArrayBlockingQueue` has one lock and the conditions `notEmpty` and `notFull` [[6]](#r6).
- **Never two locks for one condition.** All who wait on it at the same time must use the same lock. In POSIX anything else is undefined [[1]](#r1).
- **Notify on every change, not only when the nest was empty.** It's tempting to save calls: "if there was an egg already, somebody is on the way." But two eggs can arrive before the first child is up. Then the second child is never called, and sleeps beside the second egg. [LW-11](#lw-11) finds this order under the name `first`.
- **If in doubt, `notify_all`.** Too many wake-ups cost time, too few cost the whole program. How much time, [NU-13](#nu-13) measures.

Sources: [[1]](#r1)[[6]](#r6)[[7]](#r7)[[20]](#r20)

<a id="si-08"></a>
## `SI-08` Deadlines
<!-- Signaling |  | Wait two seconds at most, also if somebody wakes you every second -->
Linh's bus leaves at five. She sleeps until there's an egg, but no longer than that. In a program this is a `wait` with a time limit, and there are three ways to get it wrong.

```python
limit = monotonic() + patience            # once, before the loop
with self.door:
    while not self.eggs:
        left = limit - monotonic()        # what's left of it
        if left <= 0:
            return None                   # looked, found nothing, time is up
        self.egg_there.wait(left)
```

- **The limit is worked out once.** Written as `wait(2)` in the loop, each wake-up for nothing starts a new two seconds. If one comes every 1.5 s, the wait never ends.
- **After the time is up, look once more.** The egg may have come in the same moment. Worse: the wake-up for it may have been meant for *you*. If you leave without a look, it's used up, and somebody else sleeps on beside a full nest. Python's own library has a close relative of this mistake up to version 3.12, in `asyncio.Condition`: a waiter is called off in the moment in which it's woken, and the wake-up is gone. See [RC-22](#rc-22).
- **The clock must not jump.** A computer has two clocks. The *wall clock* shows the time of day, and somebody can set it. The *monotonic* clock only counts seconds and never goes back. The C function for a wait with a limit, `pthread_cond_timedwait`, wants to know *until when* and by default means the wall clock [[1]](#r1). Say it's 5:00:00 and you wait until 5:00:05. If somebody now sets the clock back to 4:00:00, it takes 3,600 + 5 = 3,605 s until it shows 5:00:05 (**calc**). Why such clocks jump is told in [Monotonic vs Wall Clocks](../../../distributed-systems/time-order/monotonic-vs-wall-clocks/README.md).

| Call | Clock | Safe if the time of day is changed |
|---|---|---|
| `pthread_cond_timedwait`, default | wall clock | no |
| the same with `pthread_condattr_setclock(CLOCK_MONOTONIC)` (macOS doesn't have it) | monotonic | yes |
| `pthread_cond_clockwait(..., CLOCK_MONOTONIC, ...)`, in POSIX since 2024 | monotonic | yes |
| C++ `wait_for` in GCC's library, version 9.3 | wall clock [[33]](#r33) | no |
| the same from version 10.1 on, if the C library has `pthread_cond_clockwait` | monotonic [[32]](#r32) | yes |
| Python's `wait_for(test, timeout)`, for its own limit | monotonic [[19]](#r19) | yes |

Sources: [[1]](#r1)[[19]](#r19)[[32]](#r32)[[33]](#r33)

<a id="at-09"></a>
## `AT-09` Semaphores, Latches, Channels & Futures
<!-- Alternatives | When the wait has a name | Ready-made waits that remember the news -->
A condition variable forgets a wake-up that nobody waits for. Most waits have a usual shape, and for each one there's a tool that keeps the state together with the wait. Then there's no predicate that you could forget.

- A **semaphore** is a bowl of tokens. Whoever takes one goes on, whoever finds the bowl empty sleeps until somebody puts one in.
- A **latch** counts down to zero. All who wait go on together when it gets there, and it's used once.
- A **future** is an empty box for one result. Whoever opens it too early sleeps until it's filled.
- A **channel** is a queue that belongs to the language, as in Go: threads hand things to each other through it.

| You wait for | Tool | What it remembers | On the farm |
|---|---|---|---|
| a free place, or an item | [Semaphore](../semaphores/README.md) | a number | as many tokens as eggs in the nest |
| "all five are ready", once | [Latch](../barriers-latches/README.md) | how many are missing | all five children sit at the table |
| the next item | a ready-made queue, a channel | the items | the nest, with everything around it |
| one result | future | the result | this one pancake |
| a mixture, such as "an egg, or closed" | condition variable | nothing, you keep it | what's left for this page |

A queue with 10 places can be built from two bowls: one with a token for each free place, one with a token for each item. Whoever puts something in takes a token from the first bowl and drops one into the second. At the start they hold 10 and 0, after 3 items 7 and 3, whether anybody was asleep or not (**calc**). The list itself still needs a lock.

**Rule of thumb**: take a ready-made queue. Write your own condition only if the predicate puts together two facts that no tool keeps together.

Now you know the rules. But why does the gap of the first afternoon open again in programs that follow them nearly to the letter, and what does it look like when a machine tries every order?

# Level 3: Under the hood
From here on it's about real threads. First the gap of the first afternoon in nanoseconds, then every possible order of the steps, then the counts and measurements, and at the end what the libraries really store.

<a id="reference-machine"></a>
## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer of all measurements | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | |
| System | macOS 27.3, its own pthreads, Apple clang | |
| Programs | `.c` files in C, each started by a small `.py` file of its own. [run.py](./build/run.py) compiles them with `cc -O2` | |
| Queue of the deep part | 10 places, one lock, conditions `not_empty` and `not_full` | set |
| Its threads | 11 producers and 11 consumers | set |
| Fewest threads that can hang if both kinds share one condition | 2 × 10 + 1 = 21 | calc |
| Quiet hours | 1 item per second, one consumer | set |
| Gap between look and sleep in the broken programs | 400 ns, for example a line written to a log | set |

<a id="lw-10"></a>
## `LW-10` Lost Wake-Up in Slow Motion
<!-- Lost Wake-Ups | Every order counts | The first afternoon in nanoseconds, once with the gap and once without -->
Here are Minh's walk to the pump and Grandpa's call once more, with the times of the reference table. Minh has the lock for 15 ns. Then a line for the log takes 400 ns, that's his stop at the pump. Grandpa comes after 100 ns.

![Slow motion in nine steps. Minh looks and gives the lock back. Grandpa puts the egg in and finds an empty board. 290 ns later Minh hangs up his tag and sleeps beside the egg](./figures/slow-lost.svg)

*Figure 13: The board is empty at the only moment at which somebody reads it. Times computed by timeline.py from the set values.*

![Slow motion in twelve steps. Minh hangs up his tag while he still has the lock. Grandpa finds the tag and opens it. Minh comes to his sleep, finds the tag open and goes back at once](./figures/slow-saved.svg)

*Figure 14: Only one step has moved: the tag goes up before the lock is given back. Minh is as late as before, and he has his egg after 430 ns without having slept.*

The same steps as a table. The column "tags" says how many hang on the board:

```text
$ python3 timeline.py
the tag is hung up after the lock is given back
           ns  who      eggs  tags  what
            5  Minh       0     0  takes the lock
           10  Minh       0     0  looks: no egg
           15  Minh       0     0  gives the lock back
          105  Grandpa    0     0  takes the lock
          115  Grandpa    1     0  puts the egg in
          120  Grandpa    1     0  reads the board: empty, wakes nobody
          125  Grandpa    1     0  gives the lock back
          415  Minh       1     1  hangs up his tag and sleeps
1,000,000,000  Minh       1     1  still sleeps, a second later
the tag is hung up before the lock is given back
           ns  who      eggs  tags  what
            5  Minh       0     0  takes the lock
           10  Minh       0     0  looks: no egg
           10  Minh       0     1  hangs up his tag
           15  Minh       0     1  gives the lock back
          105  Grandpa    0     1  takes the lock
          115  Grandpa    1     1  puts the egg in
          120  Grandpa    1     0  reads the board: opens Minh's tag
          125  Grandpa    1     0  gives the lock back
          415  Minh       1     0  finds his tag open, doesn't sleep
          420  Minh       1     0  takes the lock
          425  Minh       0     0  looks: an egg. Takes it
          430  Minh       0     0  gives the lock back
```

- **What the order guarantees.** Whoever changes the nest needs the lock. Minh has it from his look until his tag hangs. So each change comes either before his look, then he sees it, or after his tag, then somebody finds the tag.
- **The tag has to remember.** At 120 ns Minh isn't asleep yet. If Grandpa could only wake sleepers, the wake-up would be lost all the same. The tag is therefore a small lock of its own: Grandpa opens it, and whoever wants to sleep on an open lock goes straight through.
- **Libraries in C use a number instead of a tag**, a *sequence word* that every signal raises. The waiter reads it while it still has the lock, and later asks the kernel: "let me sleep, if the number is still the one I saw." The kernel compares and puts to sleep in one step [[2]](#r2). On Linux this call is named *futex*. [Mutex](../mutex/README.md#kw-15) shows this call.

```c
void cond_wait(cond *c, mutex *m) {
    unsigned seen = atomic_load(&c->seq);   // 1. while still holding the lock
    unlock(m);                              // 2. from here on somebody can put an egg in
    futex_wait(&c->seq, seen);              // 3. sleeps only if seq is still what we saw
    lock(m);                                // 4. then the caller looks again
}
void cond_signal(cond *c) { atomic_fetch_add(&c->seq, 1); futex_wake(&c->seq, 1); }
```

The program [seq.c](./seq.c) runs this sketch on a Mac, where `os_sync_wait_on_address` does the work of `futex_wait`. Three threads take 100,000 eggs, one brings them. Then steps 1 and 2 change places, with a short nap between them. The program gives up when no egg was eaten for a second:

```text
$ python3 seq.py
number read before the unlock: 100,000 eggs eaten
number read after  the unlock: nobody moves any more
```

The sketch has a limit of its own: the word has 32 bits, so after exactly 2³² signals between step 1 and step 3 it shows the old number again. At a million signals a second that takes 4,295 s, about 72 minutes (**calc**). And it doesn't care who has waited longest: somebody who came after the signal may take it.

Sources: [[2]](#r2)

<a id="lw-11"></a>
## `LW-11` Every Order of Steps
<!-- Lost Wake-Ups |  | A program that tries all orders finds each mistake, and the shortest way there -->
How do you find a gap that's hit once a month? Not by trying it often. In [Build your own](#build-your-own) stands a program of about 120 lines that tries **every order**. It reads the real files `condition.py` and `nest.py`, puts a stop before each line, and at each stop lets every thread go on once that can. If two orders lead to the same state, it goes on with one of them. Then mistakes are planted, by exchanging one or two pieces of the text:

```text
$ python3 orders.py
case     what's in the program                       states  steps  what happens
late     tag on the board after the door is open         57     14  nobody can go on: Minh
nolock   egg put in without the door                     57     11  nobody can go on: Minh
if       if instead of while, two children              912     24  Minh: IndexError, pop from empty list
ghostif  if, one child, one wake-up for nothing         176     14  Minh: IndexError, pop from empty list
board    one board for both kinds                     1,651     47  nobody can go on: Grandpa and Linh
first    notify only if the nest was empty            1,111     36  nobody can go on: Linh
leaves   time is up, leaves without a look            4,243     44  nobody can go on: Grandpa and Linh
forgets  time is up, leaves the tag behind            4,875     45  nobody can go on: Grandpa and Linh
right    no mistake, two children                     1,556      -  nothing goes wrong
ghost    no mistake, one wake-up for nothing            216      -  nothing goes wrong
all      one board, everybody is woken                1,628      -  nothing goes wrong
patient  no mistake, one with a limit                 5,438      -  nothing goes wrong
```

"Steps" is the length of the shortest order that ends badly. The first line is Minh's first afternoon, step by step:

```text
$ python3 orders.py late
  1  Minh     with self.door:
  2  Minh     while not self.eggs:
  3  Minh     self.egg_there.wait()
  4  Minh     tag = Lock()
  5  Minh     tag.acquire()
  6  Minh     self.door.release()
  7  Grandpa  with self.door:
  8  Grandpa  while len(self.eggs) == self.room:
  9  Grandpa  self.eggs.append(egg)
 10  Grandpa  self.egg_there.notify()
 11  Grandpa  if self.board:
 12  Grandpa  self.door is free again
 13  Minh     self.board.append(tag)
 14  Minh     tag.acquire()
57 states, nobody can go on: Minh
```

Steps 6 and 13 are the mistake: the door is free again before the tag hangs. In between, in step 11, Grandpa looks at the empty board.

- **Eight planted mistakes, eight found.** The four programs below them have none, and there every reachable state was visited. The largest has 5,438 states and takes about a second.
- **`board`** needs 47 steps. That's the third afternoon exactly as in Level 1. In a test it would have to come about by chance.
- **`ghostif`** shows that `if` is wrong even with a single consumer, as soon as somebody wakes it for nothing.
- **What "all orders" doesn't cover.** The threads and eggs are few: up to three threads and two eggs. A step is a line of Python, not an instruction of the processor. And a mistake that needs a fourth thread stays invisible. The next topic has such a case.

<a id="nu-12"></a>
## `NU-12` The 2n + 1 Rule
<!-- Signaling in Numbers | How many, how long | Why a test with four threads never finds the hang -->
On Minh's farm three people are enough to fall asleep together. In Level 1 Minh went home with his egg. If he wants another one, all three end up in the hay:

1. Minh and Linh find the nest empty and sleep.
2. Grandpa puts an egg in, and that wakes Minh. Grandpa is back at once, finds the nest full and sleeps.
3. Minh takes the egg, and that wakes Linh. Minh comes back, finds the nest empty and sleeps.
4. Linh finds the nest empty and sleeps. Nobody is awake.

With a larger nest it takes more people. The program [states.py](./states.py) walks through all states of a queue with n places, with one shared condition and `notify`, for more and more threads:

```text
$ python3 states.py
places   one condition, signal: fewest threads that can hang    two conditions    one condition, broadcast
     1     3, producers + consumers: 1 + 2 or 2 + 1              no hang           no hang   (tried with 6 + 6)
     2     5, producers + consumers: 1 + 4 or 4 + 1              no hang           no hang   (tried with 10 + 10)
     3     7, producers + consumers: 1 + 6 or 6 + 1              no hang           no hang   (tried with 14 + 14)
     5    11, producers + consumers: 1 + 10 or 10 + 1            no hang           no hang   (tried with 22 + 22)
    10    21, producers + consumers: 1 + 20 or 20 + 1            no hang           no hang   (tried with 42 + 42)
```

**With n places and one shared condition a hang takes 2n + 1 threads.** That fewer are never enough is the result of the search for these five sizes, not a proof for all. For the queue with 10 places it's 21 threads, for example 1 producer and 20 consumers. A test with 4 threads passes for ever.

That 2n + 1 are enough can be shown by hand for every n. One producer and 2n consumers start with an empty queue, and all consumers sleep. The producer puts n items in, which wakes n consumers. Then it finds the queue full and sleeps. Each of the n takes one item, and each time the wake-up hits one of the *other* n consumers instead of the producer. The queue is empty now, so all 2n consumers lie down again. For n = 1 these are the four steps above.

In real threads, 11 producers and 11 consumers. Each of the seven runs ends after 0.15 s, or as soon as everybody sleeps:

```text
$ python3 hang.py
places  way to wake                hangs         items   woken for nothing, per item
     1  one condition, signal     7 of 7           368   0.70
     3  one condition, signal     1 of 7        210814   0.29
    10  one condition, signal     0 of 7        462974   0.10
     1  one condition, broadcast  0 of 7        143598   1.06
     3  one condition, broadcast  0 of 7        252308   0.36
    10  one condition, broadcast  0 of 7        563863   0.14
     1  two conditions, signal    0 of 7        345634   0.00
     3  two conditions, signal    0 of 7        219263   0.25
    10  two conditions, signal    0 of 7        444087   0.10
```

Read the first three lines. With 1 place every run hangs within a moment. With 3 places some do, here one of seven and in another measurement five. **With 10 places none did, and yet 22 threads are enough for it.** Hundreds of thousands of items went through. That program passes its test and stops one day in production.

The last column counts wake-ups after which the thread found nothing. With two conditions and one place it's 0.00 after rounding. The two boards only make sure that the right *kind* is woken. A thread that never slept may still be faster, as Linh was on the second afternoon, so it can happen there too. Why it's so much rarer with one place than with three isn't explained here.

<a id="nu-13"></a>
## `NU-13` Thundering Herd & Requeueing
<!-- Signaling in Numbers |  | What it costs to wake 64 for one egg, and which libraries avoid it -->
If ten children are woken for one egg, nine have walked for nothing. In a server with many sleeping threads this is called a *thundering herd*. The program lets N threads sleep, brings one item, and waits until all sleep again:

![A graph. Waking one costs about 4 microseconds for any number of sleepers. Waking all rises with their number, to well over 1,000 microseconds with 64 sleepers](./figures/crowd.svg)

*Figure 15: Waking one costs about the same, whether 1 or 64 threads sleep. Waking all costs more with each sleeper. Measured by crowd.py.*

```text
$ python3 crowd.py
sleepers   signal: woken per item, processor time   broadcast: woken per item, processor time
       1                     1.00           3.9 us                        1.00           3.9 us
       2                     1.00           3.6 us                        2.00           7.3 us
       4                     1.00           3.7 us                        4.00          18.8 us
       8                     1.00           3.7 us                        8.00          57.5 us
      16                     1.00           4.0 us                       16.00         166.8 us
      32                     1.00           3.8 us                       32.00         418.9 us
      64                     1.00           5.2 us                       64.00        1368.1 us
```

With 64 sleepers one item costs 1368.1 µs of processor time instead of 5.2. The value for 64 moves: in nine runs on a calm computer it lay between 716 and 1,472 µs. At 1,000 items a second that would keep 0.7 to 1.5 cores busy, nearly all of it for threads that find nothing.

All who are woken want the same lock, and only one can have it. *Requeueing* avoids the crowd: wake one, and move the others from the list of the condition to the list of the lock without waking them. Each unlock then wakes the next one. Linux has the operation `FUTEX_CMP_REQUEUE` for it [[8]](#r8). Whether it's used depends on the library:

| Implementation | What a broadcast does |
|---|---|
| glibc up to 2.24 | requeues, except for variables shared between processes [[9]](#r9) |
| glibc 2.41 | wakes all waiters of a group (`futex_wake` with `INT_MAX`), no requeue [[10]](#r10) |
| musl 1.2.5 | requeues, one waiter after the other [[11]](#r11) |
| Java 26, `notifyAll` | moves the threads to the list of the lock, later unlocks wake them [[12]](#r12) |

*glibc* is the C library of most Linux distributions, *musl* the one of small ones such as Alpine.

**Requeueing doesn't save the nine walks.** Each of the others still gets the lock once, looks, and lies down again. It only stops them from all running at the same time. The better cure is to wake as many as can be served.

Sources: [[8]](#r8)[[9]](#r9)[[10]](#r10)[[11]](#r11)[[12]](#r12)

<a id="nu-14"></a>
## `NU-14` Signal Inside vs Outside the Lock
<!-- Signaling in Numbers |  | What each order costs, and which one can touch freed memory -->
Grandpa can lay the tag on the pillow while he's still inside, or after he has come out. In C you have the choice, in Python and with Java's own monitors you don't: there `notify` demands the lock.

```text
$ python3 order.py
the producer                      from the signal until the sleeper has the item (median, best of 7 rounds)
unlock, then signal                10.0 us
signal, then unlock                10.0 us
signal, 20 us of work, unlock      30.7 us
20 us of work, signal, unlock      10.0 us
```

- **The first two lines are a tie.** The sleeper needs roughly ten microseconds to get up, and until then the lock has long been free. That time moves by a few microseconds from run to run, so smaller differences mean nothing.
- **The last line is the same tie.** Work under the lock before the signal doesn't make the way from the signal to the item longer. Of course everybody else waits for the lock during these 20 µs.
- **The third line is the one to avoid.** The sleeper is up, stands before the lock, and waits until the 20 µs of work are done. In each of five runs it took more than twice as long as the other three. So `signal` is the last thing you do before `unlock`.
- **POSIX allows both**, and asks for the lock "if predictable scheduling behavior is required" [[7]](#r7).
- **Outside has a trap: the condition may be gone.** The consumer isn't bound to your signal. It may take the last item right after your unlock, see that it was the last one, and free the queue. Your `signal` then touches freed memory. If a waiter may destroy the object, signal inside.

In both cases the *change* happens under the lock. The next topic is about what happens if it doesn't.

Sources: [[7]](#r7)

<a id="hg-15"></a>
## `HG-15` Unlocked Predicate Updates
<!-- Hangs in Practice | Correct at first sight | A program that stands still once a month, with the arithmetic -->
A producer sends an item, waits for the answer, and only then sends the next one. About once a month everything stands still. No error, no processor time, and a restart heals it. The consumer is perfect: lock, loop, wait. The producer has a small "optimization". The counter is atomic, so somebody raised it without the lock:

```c
// consumer, correct                      // producer, broken
lock(&m);                                 atomic_fetch_add(&count, 1);   // no lock
while (count == 0)                        signal(&not_empty);            // nobody waits yet
    wait(&not_empty, &m);                 // right: lock, count++, signal, unlock
```

The gap is back, this time *before* `wait`: the consumer has read `count == 0` and hasn't called `wait` yet. It holds the lock, but the producer doesn't ask for it. It's as if Grandpa put the egg in through a hole in the wall, while Minh turns to the board. In the search of [LW-11](#lw-11) this is `nolock`, the shortest bad order of all.

This program makes the gap wider and wider. Each item comes 0 to 2 µs after the last one was taken:

![A graph. Without the lock the share of lost wake-ups rises in a straight line, from 0 at a gap of 50 ns to about 75 % at 1,600 ns. With the lock it stays at zero](./figures/gap.svg)

*Figure 16: The wider the gap, the more pushes fall into it. With the lock at the producer, none does. Measured by gap.py.*

```text
$ python3 gap.py
10 ms of work took 10.0 ms
   gap    push without the lock    push under the lock
   0 ns      0 of 5000 =  0.0 %      0 of 5000
  50 ns      0 of 5000 =  0.0 %      0 of 5000
 100 ns     68 of 5000 =  1.4 %      0 of 5000
 200 ns    331 of 5000 =  6.6 %      0 of 5000
 400 ns    794 of 5000 = 15.9 %      0 of 5000
 800 ns   1804 of 5000 = 36.1 %      0 of 5000
1200 ns   2833 of 5000 = 56.7 %      0 of 5000
1600 ns   3803 of 5000 = 76.1 %      0 of 5000
```

The first two lines explain why no test finds this: with a gap of 0 or 50 ns nothing was lost in 5,000 tries. From 100 ns on the points lie close to a straight line, (gap − 90 ns) / 2,000 ns. For 800 ns that's 710 / 2,000 = 35.5 %. The count and the signal both have to fall into the gap, so the smallest gaps lose nothing here. (A wake-up counts as lost after 1 ms without an answer. If other programs keep the computer busy, a late one is counted too, and then the right column isn't 0 either.)

**From there to "once a month", by hand.** In quiet hours items arrive at random moments, one a second on average, and the gap is 400 ns, because a log line stands in it. Minus the 90 ns, 310 ns are dangerous. The chance per item is 310 × 10⁻⁹ s ÷ 1 s = 3.1 × 10⁻⁷. So about one wake-up in 3.2 million is lost, and 3.2 million seconds are 37 days (**calc**). That's a mean: it may also happen twice in one week.

- **Without the wait for the answer it hides.** A producer that simply goes on sending wakes the consumer with the next item, and the consumer takes both. Then nothing stands still. What you see is one item that came a second late.
- **How to recognize it**: take a list of what each thread is doing (`py-spy dump`, `jstack`, `gdb`, on a Mac `sample`). A consumer sleeps in `wait`, and the counter in memory says 1. In a correct program that lasts microseconds, not minutes.

**Checklist for a program that sleeps beside a full nest:**

| Look for | Your mistake? | Topic |
|---|---|---|
| the predicate is changed without the lock, often a flag such as `closed` | yes | here |
| two kinds of waiters on one condition, woken with `notify` | yes | [NU-12](#nu-12) |
| `notify` only when the queue was empty | yes | [SI-07](#si-07) |
| one change serves several, woken with `notify` | yes | [SI-07](#si-07) |
| a waiter that leaves on time-out or cancel without looking | yes | [SI-08](#si-08) |
| the waiter keeps a second lock that the producer needs | yes | [HG-16](#hg-16) |
| glibc 2.25 to 2.40 | no | [RC-21](#rc-21) |

<a id="hg-16"></a>
## `HG-16` Nested Monitor Lockout
<!-- Hangs in Practice |  | wait gives back one lock, and you hold two -->
Suppose the yard has a gate too, and Minh locks it behind him before he goes to the hen house. When he sleeps, the door is free, but the gate is still shut, and Grandpa stands outside with the egg.

`wait` gives back the lock that belongs to the condition, and no other. Java's documentation says it about all the others: they "remain locked while the thread waits" [[17]](#r17). This program holds the gate during the wait, and asks Java after one second what's going on:

```text
$ python3 lockout.py
Minh: WAITING, waits for a call at the nest, holds the gate
Grandpa: BLOCKED, wants the gate
deadlocks that Java finds: none
```

```text
Minh:     lock(gate) --> lock(nest) --> wait(nest)      gives back nest, keeps gate
Grandpa:  lock(gate) ... blocked, never reaches the nest, never notifies
```

- **Java doesn't call it a deadlock**, and by its definition it's right. In a [deadlock](../../concurrency-challenges/deadlock/README.md) the threads wait for each other's locks in a circle. Here only Grandpa waits for a lock. Minh waits for a call. So a tool that looks for circles stays silent, and a list of the threads shows it only to somebody who reads who holds what.
- **The rule**: hold no other lock when you call something that may sleep. `queue.take()` is such a call, and so is asking for a connection from a pool.

Sources: [[17]](#r17)

<a id="in-17"></a>
## `IN-17` Python's List of Waiters
<!-- Inside the Libraries | What is really stored | The board of threading.Condition, seen while two threads sleep -->
Python's `threading.Condition` is written in Python itself, in the file [threading.py](https://github.com/python/cpython/blob/v3.15.3/Lib/threading.py) of the standard library. So you can look at the board while somebody sleeps. It's called `_waiters`:

```text
$ python3 waiters.py
nobody waits                       _waiters = []
Minh waits                         _waiters = [lock 1, shut]
Linh waits                         _waiters = [lock 1, shut; lock 2, shut]
after notify(), still in the with  _waiters = [lock 2, shut]   no longer in it: lock 1
after two more, both are gone      _waiters = []   no longer in it: lock 1, lock 2
type of the list: deque, type of an entry: lock
notify() without the lock: cannot notify on un-acquired lock
```

- **Each entry is a lock**, made anew for each `wait` and shut at once. To sleep means: take this lock a second time. To wake means: open it. That's the tag of [LW-10](#lw-10).
- **`notify` takes the first one off the list**, the one that has waited longest. But the manual doesn't promise this order.
- **The second of the "two more" did nothing**, because the list was empty, and it left no trace.

These are the lines of version 3.15.3 that matter in `wait`, shortened [[19]](#r19):

```python
waiter = _allocate_lock()
waiter.acquire()
self._waiters.append(waiter)          # the tag hangs
saved_state = self._release_save()    # and only now the lock is given back
try:
    ...                               # waiter.acquire(), with or without a limit
finally:
    self._acquire_restore(saved_state)
    if not gotit:                     # time is up: take the tag off the board
        try:
            self._waiters.remove(waiter)
        except ValueError:
            pass                      # somebody has already opened it
```

The last line is the case of [SI-08](#si-08): the time was up, and in the same moment the wake-up came. `wait` then returns `False`, and the wake-up is used up. `wait_for` looks at the predicate once more after that. Whoever writes the loop by hand has to do it too.

Sources: [[19]](#r19)

<a id="in-18"></a>
## `IN-18` Hoare vs Mesa & Spurious Wake-Ups
<!-- Inside the Libraries |  | Why "look again" won over a stronger promise -->
Couldn't Grandpa stop Linh at the door until Minh has his egg? Tony Hoare's monitors of 1974 worked like that: a signal hands the lock directly to the waiter, which runs at once. The predicate is then certain, and `if` is enough. The system Mesa at Xerox weakened this in 1980. There a signal is only a hint, and the waiter has to look again [[4]](#r4). Python, Java, C and C++ all follow Mesa.

| | Hoare | Mesa |
|---|---|---|
| After the signal runs | the waiter, the signaler stops | the signaler goes on |
| Predicate when the waiter runs | certainly true | may be false again |
| Code | `if (count == 0) wait` | `while (count == 0) wait` |
| Extra switches of threads for one item | 2: to the waiter and back | 0 |
| Broadcast and time limits | need rules of their own | simple, since everybody looks again |

A switch takes 1 to 2 µs (**typ**, [Context Switching](../../../operating-systems-virtualization/processes-scheduling/context-switching/README.md)), so Hoare's two would cost 2 to 4 µs per item. Mesa pays with one more look at the counter, a few nanoseconds.

And if everybody looks again anyway, a library may also wake somebody for nothing. The standards allow these *spurious wake-ups*:

| Text | Words |
|---|---|
| Mesa, 1980 | it's "perfectly all right to run the waiting process even if there is no NOTIFY" [[4]](#r4) |
| POSIX, 2024 | "Spurious wakeups [...] may occur" [[1]](#r1) |
| C++ | unblocks when signaled "or spuriously" [[3]](#r3) |

- **Where they come from.** glibc, for example, wakes everybody when one of its counters would overflow [[5]](#r5).
- **Why nobody forbids them.** `pthread_cond_signal` may wake more than one thread. POSIX says that this could be avoided, but that the loss of efficiency would be "unacceptable, especially given that one has to check the predicate associated with a condition variable anyway" [[7]](#r7).
- **They're no safety net.** A lost wake-up isn't repaired by a spurious one. A program that works "because it wakes up now and then" is broken.
- **You can make them yourself.** The test in [BY-23](#by-23) wakes sleepers up to a thousand times a second for nothing, and no egg gets lost.

Sources: [[1]](#r1)[[3]](#r3)[[4]](#r4)[[5]](#r5)[[7]](#r7)

<a id="in-19"></a>
## `IN-19` pthread_cond_t in Bytes
<!-- Inside the Libraries |  | 48 bytes on a Mac while threads wait, and what is remembered -->
In C a condition variable is a block of 48 bytes, on a Mac as well as on Linux with glibc on x86-64 [[31]](#r31). This program prints it before, during and after the wait. The address of the mutex is different in each run, so its eight bytes are replaced by words:

```text
$ python3 bytes.py
sizeof(pthread_cond_t) = 48
fresh from PTHREAD_COND_INITIALIZER
     bb b1 b0 3c 00 00 00 00  00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00
     00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00
one thread waits
     45 4e 4f 43 00 00 00 00  00 00 00 00 00 00 00 80  <address of the mutex>
     00 01 00 00 00 00 00 00  00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00
two threads wait
     45 4e 4f 43 00 00 00 00  00 00 00 00 00 00 00 80  <address of the mutex>
     00 02 00 00 00 00 00 00  00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00
just after a signal, the lock still held
     45 4e 4f 43 00 00 00 00  00 00 00 00 00 00 00 80  <address of the mutex>
     00 02 00 00 00 01 00 00  00 01 00 00 00 00 00 00  00 00 00 00 00 00 00 00
both have gone on
     45 4e 4f 43 00 00 00 00  00 00 00 00 00 00 00 80  00 00 00 00 00 00 00 00
     00 02 00 00 01 02 00 00  00 02 00 00 00 00 00 00  00 00 00 00 00 00 00 00
after a signal that nobody waits for
     45 4e 4f 43 00 00 00 00  00 00 00 00 00 00 00 80  00 00 00 00 00 00 00 00
     00 02 00 00 01 02 00 00  00 02 00 00 00 00 00 00  00 00 00 00 00 00 00 00
```

What the fields mean stands in Apple's published source [[28]](#r28)[[29]](#r29)[[30]](#r30). Numbers are stored with the lowest byte first, so `45 4e 4f 43` is `0x434f4e45`.

![The 48 bytes in rows of eight. First the word CONE, then a lock and flags, then the address of the mutex, then three counters L, S and U, and 12 reserved bytes](./figures/bytes.svg)

*Figure 17: The state "two threads wait", field by field. The three counters count in steps of 256, because their lowest eight bits are used for marks. From bytes.py and Apple's types_internal.h.*

| Bytes | Field | In the output |
|---|---|---|
| 0 to 3 | `sig`, which kind of variable this is | first `bb b1 b0 3c`, read backwards `0x3cb0b1bb`: never used. Then `45 4e 4f 43`, read backwards `0x434f4e45`, the letters "CONE": used, with waiting in the kernel |
| 8 to 11 | a small lock for these fields | 0, free |
| 12 to 15 | flags, among them "not shared between processes" | `80 00 00 00` read backwards |
| 16 to 23 | `busy`, the mutex of those who wait | filled as long as somebody waits, then 0 again |
| 24 to 27 | counter L | grows by 256 with each thread that starts to wait |
| 28 to 31 | counter S | 0 until the first signal, 512 + 1 at the end |
| 32 to 35 | counter U | grows by 256 with each signal that finds somebody |

- **`busy` is the rule "one condition, one mutex" in memory.** As soon as somebody waits, the variable belongs to this mutex.
- **The last block equals the one before it.** A signal that nobody waits for changes not one byte. There's no place where it could be remembered.
- **What the lowest bit of S means** wasn't looked up. For the other fields the source has the names and the size of the step, and the output shows when they move.
- **glibc 2.41 fills its 48 bytes differently**: two 64-bit positions (`__wseq` and `__g1_start`), the sizes of two groups, two counts of open signals and a count of waiters [[31]](#r31). That's the subject of [RC-21](#rc-21).

Sources: [[28]](#r28)[[29]](#r29)[[30]](#r30)[[31]](#r31)

<a id="in-20"></a>
## `IN-20` Java Object Monitors & Condition
<!-- Inside the Libraries |  | A lock and one board in each object, and when that isn't enough -->
In Java every object can be a hen house: it has a lock (`synchronized`) and one single board (`wait`, `notify`, `notifyAll`). One board means one condition for all. So a queue with `synchronized` needs `notifyAll`. `ReentrantLock` with `newCondition()` gives you as many boards as you like.

| | `synchronized` and `wait` | `ReentrantLock` and `Condition` |
|---|---|---|
| Conditions per lock | 1 | any number |
| Who is woken by one signal | the choice is "arbitrary" [[17]](#r17) | the one that waited longest [[18]](#r18) |
| Right for a queue with a limit | `notifyAll` | `signal` on the right condition |
| Called without the lock | `IllegalMonitorStateException` | the same |
| Time limit | milliseconds, doesn't say why it returned | `awaitNanos` returns the time that's left |

- **In HotSpot, the usual Java machine, `notify` wakes nobody by itself.** It moves a thread from the list of the sleepers to the list of those who want the lock, and the unlock wakes it [[12]](#r12). So a signal inside the lock can't make the thread run into it.
- **Interrupting has the same trap as a time limit.** Java's language specification demands that a notification "cannot be lost due to interrupts": if the chosen thread leaves with an exception, another one has to be woken, or all of them have left too [[27]](#r27). POSIX says the same about canceled threads [[1]](#r1).

Sources: [[1]](#r1)[[12]](#r12)[[17]](#r17)[[18]](#r18)[[27]](#r27)

<a id="rc-21"></a>
## `RC-21` glibc Bug 25847, 2016 to 2025
<!-- Real Cases | Two libraries that lost wake-ups | The hang that isn't your bug, and an order of 209 steps -->
Your consumer waits in a proper loop, every change is made under the lock, and it still hangs once in a long while. On Linux it could be the library. From glibc 2.25 to 2.40, `pthread_cond_signal` could fail to wake a waiter.

**What people saw.** Programs stood still although there was work to do. The report came in April 2020, but people had run into it before. According to the comments on the bug, the runtimes of .NET Core, Python and OCaml were affected as well [[14]](#r14).

**What happens inside.** With a single sequence word, a thread that starts to wait *after* a signal can take it from one that waited before. The rewrite of December 31, 2016 forbids that [[13]](#r13). It splits the waiters into two groups. Signals go to the old ones only, and when these are used up, the new ones become the old ones.

![Two groups of sleepers. Signals go only to group G1 with the old ones, C4 and C5. The new ones, C7, C8 and C9, wait in group G2 until G1 is used up](./figures/groups.svg)

*Figure 18: The two groups take turns in the same two places in memory. This reuse is where it broke.*

**The cause.** A waiter that was stopped for a long time could wake up when its place already belonged to a newer group, and take a signal from there. The code noticed this "stealing" and tried to put the signal back. In a rare order the repair went wrong, and a waiter slept on although it should have been woken [[14]](#r14)[[15]](#r15).

| Date | Event |
|---|---|
| December 31, 2016 | the new algorithm is committed, first released in glibc 2.25 [[13]](#r13) |
| April 2020 | reported as bug 25847 [[14]](#r14) |
| October 31, 2020 | Malte Skarupke describes how he found it with a model in the language TLA+, which tries all orders [[14]](#r14) |
| January 17, 2025 | the repair by Frank Barrus is committed. It counts signals from the start of each group, so there's no stealing any more [[15]](#r15) |
| January 2025 | glibc 2.41 lists the bug as fixed [[16]](#r16) |

Skarupke's search is the big sister of the one in [LW-11](#lw-11). It needed four calls of signal before the bug appeared, ran for 1 hour and 5 minutes, and the shortest order had **209 steps**. At its end both workers slept although there was work left [[14]](#r14). Our longest one has 47.

- **What to do**: look at the version (`ldd --version`). A distribution may have brought the repair into an older version, so search its list of changes for 25847. If you can't update, a `wait` with a time limit in the loop turns the hang into a delay.
- **The lesson**: experts wrote this code, and it was in use for years. The order was found by checking *all* orders of a small model.

In the language of the farm: the pillows were used again for the next group, and one tag landed on the pillow of somebody who had long been up.

Sources: [[13]](#r13)[[14]](#r14)[[15]](#r15)[[16]](#r16)

<a id="rc-22"></a>
## `RC-22` asyncio.Condition, 2023
<!-- Real Cases |  | Python loses a wake-up when the woken task is canceled in the same moment -->
Grandpa lays the tag on Minh's pillow. In the same moment Minh's mother calls him home. He leaves, the tag stays on the pillow, and Linh sleeps on beside a full nest.

Python has a second condition variable, `asyncio.Condition`, for *tasks*: small jobs that share one thread and hand over to each other at each `await` ([Event Loop](../../execution-models/event-loop/README.md)). A task can be canceled from outside at any time, for example because a time limit is over.

**What people saw.** On November 17, 2023, Kristján Valur Jónsson reported that a `notify` can meet a `cancel` of the same task, so that none of the waiting tasks returns successfully from `wait`. The wake-up is lost, and a program may stand still [[23]](#r23).

This program does it on purpose: two tasks wait, one egg comes, `notify` chooses Minh, and Minh is canceled before he runs. It was run with two versions of Python:

```text
$ python3 cancel.py all
Python 3.9.6: eaten by nobody, 1 egg in the nest, Linh is still asleep after 1 s
Python 3.15.3: eaten by Linh, 0 egg in the nest, Linh has gone home
```

```mermaid
sequenceDiagram
    autonumber
    participant G as Grandpa
    participant C as asyncio.Condition
    participant M as Minh
    participant L as Linh
    M->>C: wait()
    L->>C: wait()
    G->>C: egg in, notify()
    C->>M: chosen: he has waited longest
    G->>M: cancel()
    M--xC: leaves with CancelledError
    Note over L: until 3.12: sleeps on<br/>beside the egg
    C-->>L: since 3.13: notified<br/>in his place
```

*Figure 19: The wake-up was delivered, and the one who got it left. Step 7 is the repair.*

**The cause.** `wait` passed the cancellation on to its caller and told nobody that it had been chosen. It's the trap of [SI-08](#si-08) in another form: a waiter leaves, and the wake-up that was spent on it is gone. A canceled task can't look again, so here the library has to pass the wake-up on.

**What was changed.** The repair, merged on February 3, 2024, is these three lines around the whole wait [[24]](#r24):

```python
        except BaseException:
            self._notify(1)      # somebody else, if anybody is there
            raise
```

It passes the wake-up on whenever `wait` ends with an error, even if it had never been chosen. That may wake a task for nothing. The author chose this openly: a missing wake-up means a hang, a superfluous one only costs another look [[24]](#r24). The repair is in Python 3.13 [[26]](#r26). In the source of 3.12.13 it isn't [[25]](#r25). There, whoever cancels waiting tasks can call `notify` once more after the cancellation, with the lock held.

In the language of the farm: whoever is called home first lays the tag on somebody else's pillow.

Sources: [[23]](#r23)[[24]](#r24)[[25]](#r25)[[26]](#r26)

<a id="build-your-own"></a>
# Build your own
A condition variable out of nothing but locks, a program that tries every order, and a nest that survives both. Python 3.9 or newer is enough. Put all files into one folder and start them there.

<a id="by-23"></a>
## `BY-23` A Condition Variable in Five Steps
<!-- Build Your Own | Python 3.9 or newer | From looking again and again to a wait with a deadline -->
**Step 1: look again and again.** The smallest thing that works, in the file `step1.py`. Grandpa brings five eggs, and Minh looks each millisecond.

```python
# Step 1: look again and again. It works, and it costs.
import threading, time

door = threading.Lock()          # only one at a time in the hen house
nest = []
looks = 0

def minh():
    global looks
    eaten = 0
    while eaten < 5:
        with door:               # go in, look, go out again
            looks += 1
            if nest:
                nest.pop()
                eaten += 1
                continue
        time.sleep(0.001)        # a millisecond in the yard, then once more

child = threading.Thread(target=minh)
child.start()
for egg in range(5):
    time.sleep(0.1)              # Grandpa finds an egg every tenth of a second
    with door:
        nest.append(egg)
child.join()
print("5 eggs eaten")
print("more than 100 looks into an empty nest:", looks - 5 > 100)
```

```text
$ python3 step1.py
5 eggs eaten
more than 100 looks into an empty nest: True
```

It never misses an egg. The second line shows the price.

**Steps 2 and 3: the board.** Your own condition variable, in the file `condition.py`. Each sleeper gets a lock of its own as a tag. The trick: whoever asks for a lock that's already taken is put to sleep until somebody opens it. A plain `Lock` does that even to the thread that took it itself. So taking the same lock twice means "sleep until I'm called". Type it as it stands, then look at the two numbered lines 1 and 2: everything depends on their order.

```python
# Steps 2 and 3: a condition variable of your own, made of nothing but locks.
from threading import Lock

class Condition:
    def __init__(self, door):
        self.door = door
        self.board = []                  # the name tags of those who sleep or are on their way

    def wait(self):                      # call it only while you hold the door
        tag = Lock()                     # a tag of your own, new for each sleep
        tag.acquire()                    # shut: whoever takes it once more has to wait
        self.board.append(tag)           # 1. hang it up while you're still alone inside
        self.door.release()              # 2. let the others in
        tag.acquire()                    # 3. sleep until somebody opens the tag
        self.door.acquire()              # 4. come back in, and look again

    def notify(self):                    # call it only while you hold the door
        if self.board:
            tag = self.board.pop(0)      # the one who has waited longest
            tag.release()                # open it, asleep or not yet asleep

    def notify_all(self):
        while self.board:
            self.notify()
```

If you exchange lines 1 and 2, you have the first afternoon. Would you notice? The explorer does. It turns the text of your file into a program that stops before each line. `yield` is Python's word for "stop here, and let somebody else decide when I go on". From the left side it makes the right side:

```text
self.board.append(tag)            yield "self.board.append(tag)"
self.door.release()               self.board.append(tag)
tag.acquire()                     yield "self.door.release()"
                                  self.door.release()
                                  yield "tag.acquire()"
                                  yield from tag.acquire()
```

Then it tries the orders, the shortest ones first:

```python
def explore(build):                           # shortest orders first. Returns (states, what went wrong, the order)
    seen, todo = set(), deque([()])
    while todo:
        order = todo.popleft()
        story, at, state, crash = play(build, order)
        if crash:
            return len(seen), crash, story
        if state in seen:
            continue
        seen.add(state)
        ready = [n for n, stop in at.items() if isinstance(stop, str) or not stop.held]
        if at and not ready:
            return len(seen), "nobody can go on: " + " and ".join(at), story
        todo.extend(order + (name,) for name in ready)
    return len(seen), None, None
```

This is the heart of [explorer.py](./build/explorer.py), the last 15 of its 120 lines. Copy the file instead of typing it. A `deque` is a list that's quick at both ends.

You don't have to follow the other parts to use it. This is what they do:

- **`Lock`** (in the file) is a toy. At each `yield` a thread hands something out: the words of its next line, or a lock. Words mean "I can go on". A lock means "I'm waiting for this one", and `explore` doesn't choose this thread again until that lock is free. The list `ready` holds those who may be chosen.
- **`load` and `Stops`** (in the file) read your program as text and write a second one from it, with a stop before each line, as above. `yield from` means: this call has stops of its own, pass them on.
- **`play`** (in the file) starts a new farm and lets the threads go in a given order. **`explore`** begins with the empty order and makes each one longer by one step, so the first bad one is also a shortest one.
- **`picture` and `where`** (in the file) describe the state. A state that's already known isn't followed again. Without this it wouldn't end.

**Step 4: the nest.** Take `level2.py` from [WA-04](#wa-04) and give it your own board. In [nest.py](./build/nest.py) only the beginning is different, `put` and `take` stay as they are:

```python
# Step 4: a nest with room for one egg, a door, and two boards.
from threading import Lock
from condition import Condition

class Nest:
    def __init__(self, room=1):
        self.room = room
        self.eggs = []
        self.door = Lock()
        self.egg_there = Condition(self.door)      # the board for those who want an egg
        self.room_there = Condition(self.door)     # the board for those who bring one

```

Three eggs for three children, just to see that it runs:

```text
$ python3 step4.py
3 children, 3 different eggs, nest: []
```

Now the explorer reads both files. These are the first planted mistakes in [orders.py](./build/orders.py), another file to copy: what stands in the text, and what takes its place.

```python
LATE = (("""        self.board.append(tag)
        self.door.release()
""", """        self.door.release()
        self.board.append(tag)
"""),)
IF = (("while not self.eggs:", "if not self.eggs:"),)
```

`python3 orders.py` prints the table of [LW-11](#lw-11), and `python3 orders.py board` the whole third afternoon.

**The test with real threads.** Your condition variable, 100,000 eggs, 1 to 8 children, and a ghost that wakes somebody for nothing up to a thousand times a second. If it isn't done after 20 seconds, [eggs.py](./build/eggs.py) says who still isn't. (Copy it as well.) Its last check is that the eaten eggs, sorted, are exactly the numbers that were put in:

```text
$ python3 eggs.py
100,000 eggs, 1 to 8 children: each egg eaten exactly once, and nobody is asleep
```

**Step 5: a deadline.** Two things are new. The sleep ends by itself, and whoever leaves takes their tag off the board. The limit is worked out once:

The file is `patient.py`:

```python
# Step 5: a wait that ends by itself, and a limit that's worked out once.
from threading import Lock
from time import monotonic
from condition import Condition
from nest import Nest

class PatientCondition(Condition):
    def wait(self, seconds):
        tag = Lock()
        tag.acquire()
        self.board.append(tag)
        self.door.release()
        woken = tag.acquire(timeout=seconds)       # False: nobody opened it in time
        self.door.acquire()
        if tag in self.board:
            self.board.remove(tag)                 # whoever leaves takes their tag along
        return woken

class PatientNest(Nest):
    def __init__(self, room=1):
        super().__init__(room)
        self.egg_there = PatientCondition(self.door)

    def take(self, patience):
        limit = monotonic() + patience             # once, before the loop
        with self.door:
            while not self.eggs:
                left = limit - monotonic()
                if left <= 0:
                    return None                    # looked, found nothing, time is up
                self.egg_there.wait(left)
            egg = self.eggs.pop(0)
            self.room_there.notify()
        return egg
```

At work, with one egg after 0.3 s and two children:

```python
# Step 5 at work: one egg after 0.3 s, two children who wait at most 0.1 s and 2 s.
import threading, time
from patient import PatientNest

nest, results = PatientNest(), {}

def child(name, patience):
    results[name] = nest.take(patience)

children = [threading.Thread(target=child, args=who) for who in (("Minh", 0.1), ("Linh", 2))]
for thread in children:
    thread.start()
children[0].join()                                # Minh's time is up
print("Minh got", results["Minh"], "and the board has", len(nest.egg_there.board), "tag")
time.sleep(0.2)
nest.put("an egg")
children[1].join()
print("Linh got", results["Linh"], "and the board has", len(nest.egg_there.board), "tags")
```

```text
$ python3 step5.py
Minh got None and the board has 1 tag
Linh got an egg and the board has 0 tags
```

Minh wanted to wait 0.1 s and got nothing, `None`. His tag is gone, so Linh's is the only one left on the board, and the egg reaches her. With his tag still there, `notify` would have woken a child that had left: that's the case `forgets` in the table of [LW-11](#lw-11).

**For real programs take `threading.Condition`.** It does the same, and more: it notices if you call it without the lock, and it puts everything in order when somebody presses Ctrl-C during the wait.

<a id="by-24"></a>
## `BY-24` Break It: Three Afternoons
<!-- Build Your Own |  | The three mistakes of Level 1 with real threads, each one on purpose -->
The explorer has found the bad orders in a model of the threads. This program brings them about with real ones. It doesn't hope for bad luck: it waits for the state in which the mistake hits.

This is the first of the three, the others stand in [break.py](./build/break.py). `start` starts a thread, and an `Event` is a flag for which other threads can wait. No afternoon lasts longer than a few seconds: the program waits 2 seconds for the sleepers, says who still sleeps, and ends.

```python
def late():                                            # first afternoon: the tag comes after the door is open
    on_the_way, called = threading.Event(), threading.Event()
    class Late(Condition):
        def wait(self):
            tag = Lock()
            tag.acquire()
            self.door.release()
            on_the_way.set()
            called.wait()                              # strolls to the hay until Grandpa has called
            self.board.append(tag)
            tag.acquire()
            self.door.acquire()
    nest = Nest()
    nest.egg_there = Late(nest.door)
    minh = start(nest.take)
    on_the_way.wait()
    nest.put("egg")                                    # the board is still empty: nobody is woken
    called.set()
    minh.join(2)
    print("late:  after 2 seconds Minh", "is still asleep," if minh.is_alive() else "has eaten,", len(nest.eggs), "egg in the nest")
```

```text
$ python3 break.py
late:  after 2 seconds Minh is still asleep, 1 egg in the nest
if:    Minh reaches into the nest, IndexError: pop from empty list
board: after 2 seconds 2 are asleep, Grandpa with an egg in his hand. Eggs in the nest: 0
```

Try each one alone with `python3 break.py late`, `python3 break.py if` and `python3 break.py board`. What the three have in common: no error message where the mistake is. Two of them say nothing at all.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Four changes to your farm, with programs as answers -->
**1. The forgotten lock (easy).** Python's own condition refuses `notify()` without the lock. Teach yours the same, for `wait` and `notify`. Which mistake does the check still not find?

<details><summary>Answer</summary>

```python
class Strict(Condition):
    def check(self):
        if not self.door.locked():
            raise RuntimeError("take the door first")
    def wait(self):
        self.check()
        super().wait()
    def notify(self):
        self.check()
        super().notify()
```

With two wrong calls and a right one, in [exercise1.py](./build/exercise1.py):

```text
$ python3 exercise1.py
wait: take the door first
notify: take the door first
notify with the door: fine
```

The check only sees that *somebody* holds the door, not who. If Minh holds it and Grandpa calls `notify` without it, nothing is noticed. For a plain `Lock` Python's own check is just as weak. An `RLock` ([Reentrant Locks](../reentrant-locks/README.md)) remembers which thread has taken it, so there the check is exact.
</details>

**2. The box (medium).** The nest gets room for two, and Grandpa brings two eggs at once. Is `notify` still enough? Ask the explorer.

<details><summary>Answer</summary>

These are the two edits, and [exercise2.py](./build/exercise2.py) hands them to the explorer:

```python
BOX = (("while len(self.eggs) == self.room:", "while len(self.eggs) + len(egg) > self.room:"),
       ("self.eggs.append(egg)", "self.eggs.extend(egg)"))
EVERYBODY = (("self.egg_there.notify()", "self.egg_there.notify_all()"),)
```

```text
$ python3 exercise2.py
a box of two eggs, notify: nobody can go on: Linh (447 states)
a box of two eggs, notify_all: nothing goes wrong (520 states)
```

One change now serves two, so rule 2 of [SI-07](#si-07) is broken. Minh gets his egg, and Linh sleeps beside the second one. Two calls of `notify` would do as well.
</details>

**3. Closing time (medium).** Write `close()`: all sleeping children go home, and whoever comes later gets `None` at once. Eggs that are still there may be taken.

<details><summary>Answer</summary>

```python
class Farm(Nest):
    closed = False
    def take(self):
        with self.door:
            while not self.eggs and not self.closed:
                self.egg_there.wait()
            if not self.eggs:
                return None                       # closed, and nothing left
            egg = self.eggs.pop(0)
            self.room_there.notify()
        return egg
    def close(self):
        with self.door:                           # the flag is part of what they wait for: change it under the lock
            self.closed = True
            self.egg_there.notify_all()           # this concerns everybody
```

Five children, one egg, then `close()`, in [exercise3.py](./build/exercise3.py):

```text
$ python3 exercise3.py
still asleep: 0
eggs: 1  went home without: 4
who comes after closing time gets: None
```

The flag is part of the predicate, so it's changed under the lock, and `notify_all` wakes everybody. If you set `closed = True` without the lock, you have built the hang of [HG-15](#hg-15). A real farm would also have to wake those who wait for room.
</details>

**4. The gate (hard).** Before the hen house there's a gate with a lock of its own. Show with the explorer what happens if everybody keeps the gate during the visit, and repair it.

<details><summary>Answer</summary>

```python
def through_the_gate(gate, visit, keeps_it):
    yield "takes the gate"
    yield from gate.acquire()
    if not keeps_it:
        gate.release()                            # only to get through
    yield from visit
    if keeps_it:
        yield "gives the gate back"
        gate.release()
```

The explorer lets both go through the gate in every order, in [exercise4.py](./build/exercise4.py):

```text
$ python3 exercise4.py
keep the gate during the visit: nobody can go on: Minh and Grandpa (36 states)
let the gate go first: nothing goes wrong (73 states)
```

This is the lockout of [HG-16](#hg-16). The cure isn't a better `wait`, but to hold only one lock when you may sleep.
</details>

The other programs of this page print its tables: `python3 timeline.py`, `states.py`, `waiters.py`, `cancel.py`, and with a C compiler `look.py`, `hang.py`, `crowd.py`, `order.py`, `gap.py`, `bytes.py` and `seq.py` (the last two only on a Mac). `lockout.py` needs Java 21 or newer. They lie next to the page.

# Reference
For looking things up: the mistakes, the words, the sources.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | Lookup | Nine sentences that sound right and aren't -->
| What people say | What's true |
|---|---|
| "The signal says that there's an item" | It says "look again". Somebody else may have been faster |
| "`if` is enough, I have only one consumer" | One wake-up for nothing, and it takes from an empty queue ([LW-11](#lw-11)) |
| "The counter is atomic, so I don't need the lock" | The lock isn't there for the counter. It closes the gap between the look and the sleep ([HG-15](#hg-15)) |
| "A signal is kept until somebody waits" | It's gone, and not one byte has changed ([IN-19](#in-19)). A semaphore keeps it |
| "`notify` is the fast version of `notify_all`" | It's a different promise: any one sleeper can use this change |
| "My test ran for hours" | With 10 places and one condition a hang needs 21 threads ([NU-12](#nu-12)) |
| "Spurious wake-ups will save me" | Nobody promises any |
| "Signal after the unlock is always better" | Here it was a tie, and the condition may be freed by then ([NU-14](#nu-14)) |
| "When the time is up, I can just leave" | First look again: the wake-up may have been meant for you ([SI-08](#si-08)) |

**Formulas**

| What | Formula | Example |
|---|---|---|
| Fewest threads for a hang, one condition, n places (searched for 1, 2, 3, 5 and 10) | 2n + 1 | 10 places: 21 |
| Mean time until a wake-up is lost, items at random moments | time between items ÷ (dangerous gap ÷ time between items) | 1 s ÷ (0.31 µs ÷ 1 s) = 3.2 million s, 37 days |
| Threads woken for nothing by `notify_all` for one item | sleepers − 1 | 64 sleepers: 63 |

<a id="rf-27"></a>
## `RF-27` Glossary
<!-- Reference |  | The words of this page in one line each -->
| Term | Meaning | On the farm |
|---|---|---|
| Broadcast, notify_all | wake everybody on this condition | all tags on the pillows |
| Condition variable | a list of sleepers that belongs to a lock | the board behind the door |
| Consumer, producer | a thread that takes things out, one that puts them in | Minh and Linh, Grandpa |
| Lock, mutex | whoever has it is the only one who may touch the shared thing | the door |
| Lost wake-up | the signal came before the sleep, and nobody repeats it | the call into the empty barn |
| Monitor | an object with its lock and its conditions built in | the hen house with door and board |
| Polling | look again after each nap | every ten seconds to the nest |
| Predicate | the fact that you wait for, checked under the lock | "is there an egg?" |
| Requeueing | move sleepers to the list of the lock instead of waking them | tags from the board to the queue at the door |
| Sequence word | a number that every signal raises | |
| Signal, notify | wake one sleeper (in C at least one), if there is one | one tag on a pillow |
| Spurious wake-up | `wait` returns although nobody signaled | Minh wakes up, and no tag is there |
| Thundering herd | many are woken, one can be served | ten children run for one egg |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | POSIX.1-2024 (Issue 8), pthread_cond_clockwait, pthread_cond_timedwait, pthread_cond_wait [link](https://pubs.opengroup.org/onlinepubs/9799919799/functions/pthread_cond_wait.html) | `read` |
| <a id="r2"></a>2 | Linux manual pages, FUTEX_WAIT(2const) [link](https://man7.org/linux/man-pages/man2/FUTEX_WAIT.2const.html) | `read` |
| <a id="r3"></a>3 | C++ working draft N4950 (2023), class condition_variable [link](https://timsong-cpp.github.io/cppwp/n4950/thread.condition.condvar) | `read` |
| <a id="r4"></a>4 | Lampson, Redell, "Experience with Processes and Monitors in Mesa", *Communications of the ACM* 23(2), 1980 [link](https://people.eecs.berkeley.edu/~brewer/cs262/Mesa.pdf) | `read` |
| <a id="r5"></a>5 | glibc 2.41, nptl/pthread_cond_wait.c [link](https://raw.githubusercontent.com/bminor/glibc/glibc-2.41/nptl/pthread_cond_wait.c) | `read` |
| <a id="r6"></a>6 | OpenJDK 26, ArrayBlockingQueue.java [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/concurrent/ArrayBlockingQueue.java) | `read` |
| <a id="r7"></a>7 | POSIX.1-2024, pthread_cond_broadcast, pthread_cond_signal [link](https://pubs.opengroup.org/onlinepubs/9799919799/functions/pthread_cond_broadcast.html) | `read` |
| <a id="r8"></a>8 | Linux manual pages, FUTEX_CMP_REQUEUE(2const) [link](https://man7.org/linux/man-pages/man2/FUTEX_CMP_REQUEUE.2const.html) | `read` |
| <a id="r9"></a>9 | glibc 2.24, nptl/pthread_cond_broadcast.c [link](https://raw.githubusercontent.com/bminor/glibc/glibc-2.24/nptl/pthread_cond_broadcast.c) | `read` |
| <a id="r10"></a>10 | glibc 2.41, nptl/pthread_cond_broadcast.c [link](https://raw.githubusercontent.com/bminor/glibc/glibc-2.41/nptl/pthread_cond_broadcast.c) | `read` |
| <a id="r11"></a>11 | musl 1.2.5, src/thread/pthread_cond_timedwait.c [link](https://git.musl-libc.org/cgit/musl/plain/src/thread/pthread_cond_timedwait.c?h=v1.2.5) | `read` |
| <a id="r12"></a>12 | OpenJDK 26, objectMonitor.cpp, comment on the design [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/hotspot/share/runtime/objectMonitor.cpp) | `read` |
| <a id="r13"></a>13 | glibc commit ed19993b, Riegel, "New condvar implementation that provides stronger ordering guarantees", December 31, 2016 [link](https://api.github.com/repos/bminor/glibc/commits/ed19993b5b0d05d62cc883571519a67dae481a14) | `read` |
| <a id="r14"></a>14 | Skarupke, "Using TLA+ in the Real World to Understand a Glibc Bug", October 31, 2020 [link](https://probablydance.com/2020/10/31/using-tla-in-the-real-world-to-understand-a-glibc-bug/) | `read` |
| <a id="r15"></a>15 | glibc commit 1db84775, Barrus, "pthreads NPTL: lost wakeup fix 2", committed January 17, 2025 [link](https://api.github.com/repos/bminor/glibc/commits/1db84775f831a1494993ce9c118deaf9537cc50a) | `read` |
| <a id="r16"></a>16 | glibc 2.41, NEWS, list of fixed bugs with 25847 [link](https://raw.githubusercontent.com/bminor/glibc/glibc-2.41/NEWS) | `read` |
| <a id="r17"></a>17 | Java SE 25 API, class Object, `notify` and `wait` [link](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html) | `read` |
| <a id="r18"></a>18 | Java SE 25 API, class ReentrantLock, `newCondition` [link](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/locks/ReentrantLock.html) | `read` |
| <a id="r19"></a>19 | CPython 3.15.3, Lib/threading.py, class Condition [link](https://raw.githubusercontent.com/python/cpython/v3.15.3/Lib/threading.py) | `read` |
| <a id="r20"></a>20 | Python 3.15.3 documentation, threading, Condition Objects [link](https://docs.python.org/3/library/threading.html) | `read` |
| <a id="r21"></a>21 | CPython 3.1.5, Lib/threading.py, `_Condition.wait` with a timeout [link](https://raw.githubusercontent.com/python/cpython/v3.1.5/Lib/threading.py) | `read` |
| <a id="r22"></a>22 | CPython 3.2, Lib/threading.py, `_Condition.wait` with a timeout [link](https://raw.githubusercontent.com/python/cpython/v3.2/Lib/threading.py) | `read` |
| <a id="r23"></a>23 | CPython issue 112202, Jónsson, "Race between asyncio Condition.notify() and Task.cancel() may result in lost wakeups", November 17, 2023 [link](https://api.github.com/repos/python/cpython/issues/112202) | `read` |
| <a id="r24"></a>24 | CPython pull request 112201, merged February 3, 2024, with its commit 6b53d5fe [link](https://api.github.com/repos/python/cpython/pulls/112201) | `read` |
| <a id="r25"></a>25 | CPython 3.12.13, Lib/asyncio/locks.py [link](https://raw.githubusercontent.com/python/cpython/v3.12.13/Lib/asyncio/locks.py) | `read` |
| <a id="r26"></a>26 | CPython 3.13.0, list of changes of 3.13.0 alpha 4 [link](https://raw.githubusercontent.com/python/cpython/v3.13.0/Misc/NEWS.d/3.13.0a4.rst) | `read` |
| <a id="r27"></a>27 | Java Language Specification, Java SE 25, chapter 17.2.4 [link](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html) | `read` |
| <a id="r28"></a>28 | Apple libpthread, src/types_internal.h, struct pthread_cond_s [link](https://raw.githubusercontent.com/apple-oss-distributions/libpthread/42d026df5b07825070f60134b980a1ec2552dfee/src/types_internal.h) | `read` |
| <a id="r29"></a>29 | Apple libpthread, src/pthread_cond.c, COND_GETSEQ_ADDR [link](https://raw.githubusercontent.com/apple-oss-distributions/libpthread/42d026df5b07825070f60134b980a1ec2552dfee/src/pthread_cond.c) | `read` |
| <a id="r30"></a>30 | Apple libpthread, kern/synch_internal.h, PTHRW_INC [link](https://raw.githubusercontent.com/apple-oss-distributions/libpthread/42d026df5b07825070f60134b980a1ec2552dfee/kern/synch_internal.h) | `read` |
| <a id="r31"></a>31 | glibc 2.41, sysdeps/nptl/bits/thread-shared-types.h, struct __pthread_cond_s, and pthreadtypes-arch.h for its size [link](https://raw.githubusercontent.com/bminor/glibc/glibc-2.41/sysdeps/nptl/bits/thread-shared-types.h) | `read` |
| <a id="r32"></a>32 | GCC 10.1, libstdc++, header condition_variable [link](https://raw.githubusercontent.com/gcc-mirror/gcc/releases/gcc-10.1.0/libstdc%2B%2B-v3/include/std/condition_variable) | `read` |
| <a id="r33"></a>33 | GCC 9.3, libstdc++, header condition_variable [link](https://raw.githubusercontent.com/gcc-mirror/gcc/releases/gcc-9.3.0/libstdc%2B%2B-v3/include/std/condition_variable) | `read` |
