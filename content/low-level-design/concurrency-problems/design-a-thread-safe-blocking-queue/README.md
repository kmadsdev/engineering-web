<!-- HP-05.150 | deep | M -->
# Design a Thread-Safe Blocking Queue
`HP-05.150` [Low-Level Design](../../README.md) › LLD Practice Problems › Concurrency Problems · about 55 minutes

A blocking queue is a row of places between those who make things and those who use them up. Whoever can't go on falls asleep, and is woken when it makes sense. It stands behind the upload in a photo app, in front of the workers of a web server, and in thousands of job interviews. After this page you can explain at dinner how eight people fall asleep around an empty sushi belt, write the queue in fifty lines, close it without losing anything, and show that nobody is forgotten instead of hoping so.

**Needs**: [Mutex (Mutual Exclusion)](../../synchronization-primitives/mutex/README.md), [Condition Variables](../../synchronization-primitives/condition-variables/README.md). **Leads to**: [Producer-Consumer Pattern](../../concurrency-patterns/producer-consumer-pattern/README.md), [Thread Pool Pattern](../../concurrency-patterns/thread-pool-pattern/README.md), [Lock-Free Data Structures](../../synchronization-primitives/lock-free-data-structures/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Belt With Sixteen Places</a></td><td>Three small rules that let people work together without talking</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Eight Sleepers Around an Empty Belt</a></td><td>How everybody follows the rules and nobody is awake in the end</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Two Bells and a Sign</a></td><td>Who hears which bell, and how an evening ends without wasted plates</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Belt to the Computer</a></td><td>The same eight in a program, and the words that this page needs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 11 minutes</td></tr>
    <!-- The Contract -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Contract</h3>
    <h8>What it promises</h8></td>
    <td nowrap><code>QU-05</code></td><td><a href="#qu-05">Questions Before the First Line</a></td><td>What to ask in an interview or a design review, and how 45 minutes go</td></tr>
    <tr><td nowrap><code>QU-06</code></td><td><a href="#qu-06">Four Ways to Say "Not Now"</a></td><td>Wait, wait a little, say no, or fail: the same table in three languages</td></tr>
    <!-- Waiting and Waking -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Waiting and Waking</h3>
    <h8>Who sleeps where</h8></td>
    <td nowrap><code>WA-07</code></td><td><a href="#wa-07">One Lock, Two Conditions</a></td><td>Which bell to ring after which change, and why every wait stands in a loop</td></tr>
    <tr><td nowrap><code>WA-08</code></td><td><a href="#wa-08">A Limit on Waiting</a></td><td>What a timeout has to mean, and why the last act is a look</td></tr>
    <tr><td nowrap><code>WA-09</code></td><td><a href="#wa-09">Closing Without Losing Anything</a></td><td>Three states, and what put and take do in each of them</td></tr>
    <!-- Choosing -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Choosing</h3>
    <h8>Which queue</h8></td>
    <td nowrap><code>CH-10</code></td><td><a href="#ch-10">No Place at All</a></td><td>A queue with zero slots, where put waits for the hands of a consumer</td></tr>
    <tr><td nowrap><code>CH-11</code></td><td><a href="#ch-11">Which Queue When</a></td><td>The queues of three standard libraries, and when to write your own</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- The Ring -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Ring</h3>
    <h8>Positions and bytes</h8></td>
    <td nowrap><code>RB-12</code></td><td><a href="#rb-12">Full or Empty</a></td><td>Why "head equals tail" means two things, and three ways out</td></tr>
    <tr><td nowrap><code>RB-13</code></td><td><a href="#rb-13">The Ring in Bytes</a></td><td>What lies in memory before, during and after the moment of figure 2</td></tr>
    <!-- One Take -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>One Take</h3>
    <h8>Microseconds</h8></td>
    <td nowrap><code>OT-14</code></td><td><a href="#ot-14">One Take in Slow Motion</a></td><td>Every step from Ozioma's grip for the tongs to Leif's plate on the belt</td></tr>
    <!-- Proof -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Proof</h3>
    <h8>Search instead of luck</h8></td>
    <td nowrap><code>PR-15</code></td><td><a href="#pr-15">Every Order, Not a Lucky One</a></td><td>How 40 lines find the way into the sleep of all, and which parties are at risk</td></tr>
    <tr><td nowrap><code>PR-16</code></td><td><a href="#pr-16">Seven Broken Lines</a></td><td>What each line of the queue is there for, found by taking it out</td></tr>
    <!-- Speed -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Speed</h3>
    <h8>Who stands in whose way</h8></td>
    <td nowrap><code>SP-17</code></td><td><a href="#sp-17">One Lock or Two</a></td><td>How Java's LinkedBlockingQueue lets a put and a take work at the same time</td></tr>
    <tr><td nowrap><code>SP-18</code></td><td><a href="#sp-18">Items per Second</a></td><td>Measured: places, locks and batches, and which of them matters most</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What happened</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Challenge Fourteen</a></td><td>Twenty lines on a wiki, and good programmers who couldn't find the mistake</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Python's Queue That Waited for Itself</a></td><td>One thread is enough for a hang, if it's interrupted in the wrong line</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Hands on</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">A Queue in Five Steps</a></td><td>From a ring for one person to a queue that closes, with an explorer in between</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Break It</a></td><td>Three commands that cause the failures of Level 3 with real threads</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Three tasks from easy to hard, with answers that run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Lookup</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>Eight sentences that sound right and aren't</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Glossary</a></td><td>The words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A small sushi bar with a round belt, four cooks and four guests. No computer needed.

<a id="id-01"></a>
## `ID-01` A Belt With Sixteen Places
<!-- The Idea | A scene | Three small rules that let people work together without talking -->
Yorick has a sushi bar. In the middle stand four cooks: Yorick himself, Saskia, Leif and Noor. Around them runs a belt, and on the other side sit four guests: Ozioma, Dele, Mirabel and Tycho. The cooks put plates on the belt, the guests take them off. Nobody has to call "Ready!" or "More, please!".

![A sushi bar from above. A cook cuts vegetables inside a round counter, and in front of the cook a curved belt carries dozens of small covered plates](./figures/belt.jpg)

*Figure 1: The cook stands inside the ring, the plates go round on the belt. The guests sit further out, below the edge of the picture. A sushi bar in Kent, England, 2007. Photo: Clem Rutter, Rochester Kent, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), [source](https://commons.wikimedia.org/wiki/File:Yo!_Sushi_conveyor_belt_restaurant_viewed_from_above,_Bluewater_Shopping_Centre,_19_December_2007.jpg). Cut out and scaled down.*

Yorick's belt has 16 places, numbered from 0 to 15. New plates go on the next place, always further round. The guests take the plate that has been there longest, because it's fish. And there are three house rules:

1. **There's one pair of tongs.** Only the person who holds the tongs may touch the belt, or even count the plates.
2. **Whoever can't do anything goes to sleep.** If all places are full, a cook puts the tongs back and closes his eyes, with his plate in his hand. If the belt is empty, a guest does the same.
3. **Whoever has put on or taken off a plate rings the bell once.** It's a strange bell: each ring wakes exactly one of the sleepers, and nobody knows in advance which one. If nobody sleeps, the ring fades away.

![Three pictures of the belt from above. The belt is full and Leif sleeps with a plate. Ozioma takes the plate from place 5 and rings. Leif wakes and puts his plate on place 5](./figures/good.svg)

*Figure 2: A good moment. The place that Ozioma empties is the place that Leif fills. The two never spoke to each other.*

In figure 2 the belt is full, and Leif sleeps with a plate in his hand. The oldest plate lies on place 5. Ozioma takes it and rings. Leif opens his eyes, reaches for the tongs, **looks at the belt**, sees 15 plates, and puts his own on place 5. The belt is full again.

He looks although he has just been woken. Between the ring and his grip for the tongs, Noor could have been faster.

It goes well for weeks.

<a id="id-02"></a>
## `ID-02` Eight Sleepers Around an Empty Belt
<!-- The Idea |  | How everybody follows the rules and nobody is awake in the end -->
On a Monday the big belt has to be repaired, and Yorick puts a small one on the counter, with 3 places. The rules stay the same.

At 8:40 in the evening the small belt is full. All four cooks sleep, each with a plate in his or her hand. Three of the guests sleep too, because the belt was empty when they last looked. (The cooks rang for each of the three plates. Two of these rings woke other cooks, and only one woke a guest.) Only Ozioma is awake, and she's hungry.

![Four pictures of eight people around a small belt. First only Ozioma is awake and three plates lie there. Her three rings wake Dele, Mirabel and Tycho. In the last picture the belt is empty and all eight sleep](./figures/sleepers.svg)

*Figure 3: Three plates, three rings, and each one wakes a guest. In the end every cook holds a plate for which there's room.*

1. Ozioma takes the first plate and rings. The bell could wake a cook now. It wakes Dele.
2. She takes the second plate and rings. That wakes Mirabel.
3. She takes the third plate and rings. That wakes Tycho.
4. The four guests look at the belt, one after the other. It's empty. All four go back to sleep.

Now eight people sit around an empty belt, all asleep. Nobody is left who could ring. **And each of them has done exactly what the rules say.** The mistake is in the rules: one bell for people who wait for different things.

It isn't bad luck that it happened on this Monday. With 16 places and eight people it *can't* happen, whatever the bell does. With 3 places it can. So the wrong rule was there from the first day, and the big belt had only hidden it.

<a id="id-03"></a>
## `ID-03` Two Bells and a Sign
<!-- The Idea |  | Who hears which bell, and how an evening ends without wasted plates -->
On Tuesday Yorick hangs up a second bell. The **blue** one means "there's a free place", and only cooks hear it. The **green** one means "there's a plate", and only guests hear it. Whoever takes a plate rings blue. Whoever puts one on rings green.

![Two pictures of the small belt. Ozioma takes a plate and rings the blue bell, which only the cooks hear, and Yorick wakes. He puts his plate on and rings the green bell, and Dele wakes](./figures/twobells.svg)

*Figure 4: The same moment with two bells. A ring now always reaches somebody who can use the news, if there is such a person.*

One question is left: how does the evening end? If the cooks simply go home, the guests sleep in front of an empty belt until morning. If everybody runs out at ten, plates with good fish are left lying there. So there's a **sign**:

- At ten Yorick puts up the sign "No more plates" and rings both bells until **everybody** is awake.
- A cook who sees the sign keeps the plate he's holding and goes home. He knows that it wasn't served.
- A guest who sees the sign still takes what lies on the belt. Only when the sign is up **and** the belt is empty does she go home.

<a id="id-04"></a>
## `ID-04` From the Belt to the Computer
<!-- The Idea |  | The same eight in a program, and the words that this page needs -->
You come back from a holiday and send 200 photos to a photo app. They arrive faster than the app can make small versions of them. So one part of the program receives photos and puts them in a row, and another part takes them out and shrinks them. Neither has to know the other. If the row is full, the first part waits. If it's empty, the second one does.

![Four parts of a program that receive photos, a row with photos, four parts that shrink them](./figures/computer.svg)

*Figure 5: The sushi bar inside a photo app. The receiving side has the color of the cooks, the shrinking side the color of the guests.*

| Word | In the bar | In plain words |
|---|---|---|
| **Thread** | a person | a part of a program that works at the same time as other parts |
| **Queue** | the belt | a row in which things wait, and the oldest comes out first |
| **Blocking** | falling asleep instead of going away | whoever can't go on waits right there |
| **Producer** | a cook | a thread that puts things in |
| **Consumer** | a guest | a thread that takes things out |
| **Lock** | the tongs | only one can have it, and only with it may you touch the queue |
| **Condition** | a bell with its sleepers | a place to sleep until one kind of news arrives |
| **Closing** | the sign | nothing more goes in, what's inside still comes out |
| **Thread-safe** | the house rules work | it stays correct, no matter who is faster |

**Where the picture stops being true**
- At some point somebody in the bar snores, or a door slams, and the eight wake up. Nothing slams in a program. Now and then a thread may wake although nobody rang, but nobody promises it, so it rescues nobody. It's one more reason to look again after waking up.
- A real sushi belt moves, and guests pick what they like. Here the places stand still and only the two positions "take here" and "put here" go round. The order is fixed.
- A real bell wakes everybody in the room. A program can choose: one, or all.

**Where you've met it**: a video that has loaded some seconds ahead and then stops loading until you've watched some of them. A printer that takes the pages of three people one after the other. The photo app.

**In one breath**: a blocking queue is a row of places with one pair of tongs, in which whoever can't do anything falls asleep. The hard part is waking the right one: people who wait for different things need different bells, and whoever wakes up looks again. For a small bar a program can check every possible order of events, and for two bells a short argument covers every size, so you don't have to hope that nobody sleeps forever.

Next question: what does the belt look like as a program, and what do you have to ask before you write its first line?

# Level 2: How it works
The bar grows: thousands of plates a second instead of one a minute. The eight people are threads now, and the plates are **items**: photos, orders, lines for a log. Five words first:

- A **slot** is one place of the belt, a cell in an array with a fixed length.
- **`put`** adds an item, **`take`** removes the oldest one. They're the two main functions of the queue.
- A **reference** is what a slot really holds: not the photo itself, only the address of the place in memory where the photo lies. It takes 8 bytes, and a byte is the space of one letter.
- **`wait`** gives the lock back and sleeps, in one step. **`notify`** wakes one sleeper of a condition, `notify_all` wakes all of them. How they work is in [Condition Variables](../../synchronization-primitives/condition-variables/README.md).
- A **hang** is the sleep of all: the program is still there, but no thread does anything any more.

![In the middle a ring with 16 slots, drawn as a row, with a lock around it. On the left four producers and the condition place, on the right four consumers and the condition plate](./figures/parts.svg)

*Figure 6: Everything inside the frame belongs to the queue, and is touched only with the lock in hand. The two conditions belong to the same lock.*

One item on its way, when nobody has to wait:

1. Cook 3 calls `put(photo)` and takes the lock.
2. It looks: 15 of 16 slots are in use, so there's room.
3. It writes the photo into the next free slot and raises the count to 16.
4. It calls `plate.notify()` and gives the lock back. One sleeping guest wakes, if there is one.
5. Guest 1 takes the lock, looks, takes the oldest item, lowers the count and calls `place.notify()`.

## Reference queue
| Parameter | Value | Origin |
|---|---|---|
| Slots | 16, numbered 0 to 15 | set |
| Threads | 4 producers (cook 1 to 4) and 4 consumers (guest 1 to 4) | set |
| Small belt, for everything that breaks | 3 slots, sometimes 1 | set |
| Lock | one, around everything | set |
| Conditions | `place` (a slot is free, cooks sleep here), `plate` (an item is there, guests sleep here) | set |
| Item | a reference of 8 bytes, so the array takes 16 × 8 = 128 bytes | set, calc |
| Fewest threads that can all fall asleep with one bell | 2 × places + 1: with 3 places 7, with 16 places 33. Found by the search in [PR-15](#pr-15) | calc |

**set** is a value chosen for this page, **calc** is computed or measured here. Yorick is cook 1, Leif cook 3, Ozioma guest 1.

<a id="qu-05"></a>
## `QU-05` Questions Before the First Line
<!-- The Contract | What it promises | What to ask in an interview or a design review, and how 45 minutes go -->
"Write a thread-safe blocking queue" leaves nearly everything open. Whoever asks first writes half as much code. These are the questions whose answers change the program:

| Question | Why it matters | The answer on this page |
|---|---|---|
| How many places, and may it grow? | a queue without a limit never makes a producer wait, and eats memory instead | fixed, at least 1 |
| How many producers and consumers? | one of each allows designs without a lock | any number |
| Which order? | "oldest first" holds for the order in which the producers got the lock, not for the time at which they called | oldest first |
| What happens when it can't go on? | wait, wait for a while, or say no at once | all three |
| How does it end? | the question that most first versions forget | `close`: nothing more in, everything out |
| Who's first among those who wait? | strict order costs speed | no promise |
| Is each item handled exactly once? | the queue only promises that it's **handed out** once. A consumer that crashes takes its item with it | handed out once |

And this is how the exercise fits into an interview of 45 minutes:

| Minutes | What you do | What the other side wants to see |
|---|---|---|
| 0 to 5 | ask the questions above, write down the answers and the four functions | you notice what's missing |
| 5 to 12 | the ring for one thread, with one example by hand across the end of the array | indices without off-by-one |
| 12 to 22 | lock, two conditions, `while` around each `wait` | you say aloud **why** two and why `while` |
| 22 to 30 | time limit and closing | you know who has to be woken, and what's still inside |
| 30 to 38 | tests: count everything, few places, many threads, then every order of steps for a small case | you don't rely on a test that happens to pass |
| 38 to 45 | speed: one lock or two, batches, how many places | numbers with a condition, not "lock-free is faster" |

If time gets short, drop the last row. A slow correct queue is an answer, a fast one that hangs once a month isn't.

<a id="qu-06"></a>
## `QU-06` Four Ways to Say "Not Now"
<!-- The Contract |  | Wait, wait a little, say no, or fail: the same table in three languages -->
A cook in front of a full belt can sleep, sleep for at most ten seconds, shrug and go, or complain. Every queue library offers most of these four, under different names:

| If it can't go on | Java `BlockingQueue` | Python `queue.Queue` | Go channel `c` |
|---|---|---|---|
| wait | `put(x)`, `take()` | `put(x)`, `get()` | `c <- x`, `<-c` |
| wait up to a limit | `offer(x, 10, SECONDS)`, `poll(10, SECONDS)` | `put(x, timeout=10)`, `get(timeout=10)` | `select` with a timer |
| say no at once | `offer(x)` returns `false`, `poll()` returns `null` | | `select` with `default` |
| raise an error at once | `add(x)`, `remove()` | `put_nowait(x)`, `get_nowait()` | |

Read one column, the one of a language that you know. (`select` in Go waits for several things at once and goes on with the first, here with the item or with a clock.) Two traps are in the table. Java's `poll()` answers "nothing there" with `null`, so a `BlockingQueue` refuses `null` as an item. And whoever ignores the `false` of `offer` has lost the item without a trace. That's why the queue on this page raises an error in both cases: an error can't be overlooked by accident.

What a program should do when the queue is full (wait, throw away the new one, throw away the oldest) is a decision of its own, and belongs to [Producer-Consumer Pattern](../../concurrency-patterns/producer-consumer-pattern/README.md).

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)

<a id="wa-07"></a>
## `WA-07` One Lock, Two Conditions
<!-- Waiting and Waking | Who sleeps where | Which bell to ring after which change, and why every wait stands in a loop -->
Whoever has changed something asks one question: **whom does this help?** A free place helps a producer, a new item helps a consumer.

| What happened | Who can use it | Call |
|---|---|---|
| one item put in | one consumer | `plate.notify()` |
| one item taken out | one producer | `place.notify()` |
| k items taken out at once | up to k producers | `place.notify(k)` |
| closed | everybody | `place.notify_all()` and `plate.notify_all()` |

This is the heart of `put`. `take` is its mirror image, and the whole class is step 4 of [Build your own](#by-21):

```python
with lock:
    while count == places: place.wait()      # look, sleep, look again
    store(item)
    plate.notify()                           # an item helps a consumer
```

Three details carry it. The **lock** is held from the first look to the ring, so nobody sees half a change. The wait stands in a **loop**, for two reasons: between the ring and the awakening somebody else can be faster, and Java and the threads of Unix systems allow `wait` to come back although nobody rang ([wait loops](../../synchronization-primitives/condition-variables/README.md#wa-05)). And `notify` wakes **one**, because one place helps one cook.

With a single condition you'd have two choices. Either `notify` can hit the wrong side, as on Yorick's small belt, or `notify_all` wakes everybody for each item, which is correct and wasteful. Two conditions cost one more line and make both unnecessary.

<a id="wa-08"></a>
## `WA-08` A Limit on Waiting
<!-- Waiting and Waking |  | What a timeout has to mean, and why the last act is a look -->
Tycho's train leaves at nine, so he wants to sleep until 8:50 at the latest. A time limit sounds like a detail, and it brings three decisions:

- **It's a point in time, not a length.** A sleeper can be woken several times for nothing. If each `wait` starts again with ten seconds, ten seconds become a minute. So the end is computed once ([time limits](../../synchronization-primitives/condition-variables/README.md#si-08)).
- **The last act is a look at the belt, not at the clock.** If Tycho's time is up and a plate lies there, he takes it. Leaving without a look can cost somebody else the evening: the ring that was meant for a sleeper is used up on Tycho, who's on his way out. [PR-16](#pr-16) finds this case.
- **`TimeoutError` means "not accepted".** The producer still has its item and decides: try again, store it, or tell the user.

In the code it's the order inside `_sleep_while` (step 4 of [Build your own](#by-21)): first `nothing_to_do()`, then the clock, then `wait` with the rest of the time. With `seconds=0` it becomes "say no at once", so one function serves three rows of the table above.

<a id="wa-09"></a>
## `WA-09` Closing Without Losing Anything
<!-- Waiting and Waking |  | Three states, and what put and take do in each of them -->
Yorick's sign splits the evening into three parts. The queue has the same three states:

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Open
    Open --> Draining: close(), items inside
    Open --> Ended: close(), empty
    Draining --> Ended: last item taken
    note right of Draining: nothing more in,<br/>the rest comes out
```

*Figure 7: Closing isn't the end. Between the sign and the end lies the time in which the belt is emptied.*

| | Open | Draining | Ended |
|---|---|---|---|
| `put` | adds, or waits | `Closed`, the item stays with the caller | `Closed` |
| `take` | removes, or waits | removes | `Closed` |
| a sleeping producer | sleeps | woken by `close`, gets `Closed` | woken by `close`, gets `Closed` |
| a sleeping consumer | sleeps | woken by `close`, takes what's there | woken by `close`, gets `Closed` |

**Who closes?** Somebody who knows that no producer will come any more: whoever started the producers and has waited for all of them. If one of four producers closes when it's finished itself, the other three get errors.

**What does it promise?** An item whose `put` returned comes out, as long as somebody keeps taking. An item whose `put` raised `Closed` was never inside. There's nothing between the two, and that's what makes a clean shutdown possible.

Java's `BlockingQueue` has no `close`. Its documentation says so, and names the usual way out: a special last item, called poison or end of stream. The producer puts in a plate that says "that's all", and the consumer that takes it goes home. That works under two conditions: there's one such item for each consumer, and each consumer takes its items **one by one**. Whoever takes several at once can swallow the end that was meant for somebody else ([SP-18](#sp-18)). Python's `Queue` has `shutdown()` since version 3.13, and it follows the table above. Go closes a channel with `close(c)`. Receivers empty it first. After that `<-c` returns at once with a zero value, and only the second result of `v, ok := <-c` tells that it's over. A sender panics, whether it comes later or already sleeps there, and so does a second `close`. So only the sending side closes.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[9]](#r9)

<a id="ch-10"></a>
## `CH-10` No Place at All
<!-- Choosing | Which queue | A queue with zero slots, where put waits for the hands of a consumer -->
Leave the belt away. A cook holds out a plate and stands there until a guest takes it from his hand. That's a queue with **zero places**, and it's useful: when `put` returns, somebody *has* the item. With 16 places, `put` only says that the item lies somewhere.

Java calls it `SynchronousQueue`, in Go it's what `make(chan int)` gives you without a number. The price is a meeting for every item: two threads have to be there at the same time, and mostly one of them has to be woken first. In the measurement in [SP-18](#sp-18) it moved, in Java, 0.40 million items a second with one pair, a queue with 1,024 places 7.51 million.

Take it when an item is worth more than the time: when a job that waits unseen would be worse than a producer that waits. A real hand-over queue in 20 lines is exercise 3.

Go does the same as a shortcut in every channel. If a receiver is already asleep, the sender copies the value straight to it, and the slots aren't touched.

Sources: [[3]](#r3)[[4]](#r4)

<a id="ch-11"></a>
## `CH-11` Which Queue When
<!-- Choosing |  | The queues of three standard libraries, and when to write your own -->
In a real program you take the one that's there. What to look for:

| Queue | Places | Locks | Can be closed | Take it when |
|---|---|---|---|---|
| Java `ArrayBlockingQueue` | fixed, array built at once | one, two conditions | no | the normal case with a limit |
| Java `LinkedBlockingQueue` | up to 2,147,483,647 **if you don't say a number** | two, one per end | no | many threads on both sides, after measuring |
| Java `SynchronousQueue` | 0 | not looked at here | no | hand-over |
| Python `queue.Queue(n)` | n, and **unlimited for 0 or nothing** | one, three conditions | since 3.13 | the normal case in Python |
| Python `queue.SimpleQueue` | unlimited | written in C | no | `put` from a signal handler or `__del__` ([RC-20](#rc-20)) |
| Go `make(chan T, n)` | n | one | yes | the normal case in Go |

A signal handler and `__del__` are pieces of Python code that can start in the middle of another line, and [RC-20](#rc-20) shows what that does to a lock. The two defaults in bold are the most frequent accident with these classes. A queue without a limit never makes a producer wait. It grows, until the memory is full.

**Who's first?** Nobody promises it by default, here neither. `new ArrayBlockingQueue<>(16, true)` serves those who wait in the order in which they came. Its documentation says that this generally lowers the throughput, and avoids that somebody is passed over forever.

**Write your own** for practice, for an interview, or if you need something the library lacks, such as `close` in Java. Then test it as in Level 3, because the mistakes don't show up in a normal test.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[5]](#r5)[[6]](#r6)

So the queue has two bells, a clock and a sign. The next question is the one from Yorick's Monday: how do you find out that a rule is wrong *before* the small belt is on the counter?

# Level 3: Under the hood
The belt drawn slot by slot, one ring of the bell in microseconds, and then the part that separates this exercise from others: going through **every** order of steps instead of hoping for a good one.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer of all measurements | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | |
| System | macOS 27.3, Python 3.15, Java 26 | |
| Names in the programs | `c1` to `c4` are cooks, `g1` to `g4` guests | set |
| Model of a step | from taking the lock to giving it back, or to falling asleep | set |

<a id="rb-12"></a>
## `RB-12` Full or Empty
<!-- The Ring | Positions and bytes | Why "head equals tail" means two things, and three ways out -->
Somebody tells you: "The next plate to take is on place 5, and the next free place is 5 as well." Is the belt full or empty? Both are possible, and that's the oldest trap of the ring.

![An empty baggage carousel that curves through an airport hall](./figures/carousel.jpg)

*Figure 8: A belt has no beginning and no end. Whoever knows only two positions on it can't tell a full round from none. Photo: Stimpy, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Baggage_carousel_at_Zurich_International_Airport.jpg). Scaled down.*

The **head** is the slot with the oldest item, the **tail** is the first free one behind the newest. After slot 15 comes slot 0 again: `(tail + 1) % 16`, where `%` is the remainder of a division, and 16 % 16 is 0. When the ring is empty, the tail has caught up with the head from behind. When it's full, it has gone round once and stands there again.

![Three rings with 16 slots. In the first all slots are empty, head and tail both at 5. In the second all are full, head and tail both at 5. In the third 15 are full, one is free, and the tail is one behind the head](./figures/rings.svg)

*Figure 9: The first two rings have the same head and the same tail. The third never becomes completely full, and so it can't be mistaken.*

| Way out | Full when | Costs | Goes well with |
|---|---|---|---|
| store a **count** as well | `count == 16` | a number that both sides change | one lock around everything: this page, Java's `ArrayBlockingQueue`, Go's channels |
| leave **one place free** | the tail is one behind the head | one slot | one producer and one consumer without a lock, each writes only its own position |
| let both positions **count on forever**, and take the remainder only when touching the array | `tail - head == 16` | the size has to divide the range of the counter: 2, 4, 8, 16 ... | rings that are shared without a lock |

The program [positions.py](./positions.py) tries every position of the head with every possible number of items, for rings of 1 to 5 places. With 5 places, 5 positions times 6 fill levels (0 to 5) are 30 states. From head and tail alone, 5 pairs can be read in two ways, one for each position. With a count or a free place none can. The end of its output is about the third way:

```text
$ python3 positions.py
...
two counters that never go back, stored in 8 bits: after 255 comes 0 again
     3 places: item 255 and item 256 both land on slot 0
     4 places: always the next slot
     5 places: item 255 and item 256 both land on slot 0
     8 places: always the next slot
```

A counter with 8 bits goes from 255 to 0. With 5 places, item 255 goes to slot 0 because 255 = 51 × 5, and the next one goes to slot 0 again, on top of it. With 4 or 8 places the step fits, because 256 can be divided by them. In a real program the counter has 32 bits, and the mistake comes after 4,294,967,296 items: at a million a second that's 72 minutes. Python's numbers don't overflow.

The documentation of the Linux kernel describes the second way for its own ring buffers: empty when head equals tail, full when the head is one less than the tail. (There "head" is the end where items go in. The names are swapped in half of the literature, so look before you copy.)

Sources: [[6]](#r6)[[3]](#r3)[[7]](#r7)

<a id="rb-13"></a>
## `RB-13` The Ring in Bytes
<!-- The Ring |  | What lies in memory before, during and after the moment of figure 2 -->
This is the belt of figure 2 as a C program would store it: 16 slots of 8 bytes, then four numbers of 4 bytes. Each item consists of the number of its cook and its own number. The rows are the content of the memory, the smallest byte of each number first:

```text
$ python3 ringbytes.py
full: head 5, tail 5, count 16
    0  01 00 00 00 10 00 00 00   02 00 00 00 11 00 00 00
   16  03 00 00 00 12 00 00 00   04 00 00 00 13 00 00 00
   32  01 00 00 00 14 00 00 00   02 00 00 00 05 00 00 00
   48  03 00 00 00 06 00 00 00   04 00 00 00 07 00 00 00
   64  01 00 00 00 08 00 00 00   02 00 00 00 09 00 00 00
   80  03 00 00 00 0a 00 00 00   04 00 00 00 0b 00 00 00
   96  01 00 00 00 0c 00 00 00   02 00 00 00 0d 00 00 00
  112  03 00 00 00 0e 00 00 00   04 00 00 00 0f 00 00 00
  128  05 00 00 00 05 00 00 00   10 00 00 00 00 00 00 00
guest 1 has taken item 5
   32  01 00 00 00 14 00 00 00   00 00 00 00 00 00 00 00
  128  06 00 00 00 05 00 00 00   0f 00 00 00 00 00 00 00
cook 3 has put item 21 there
   32  01 00 00 00 14 00 00 00   03 00 00 00 15 00 00 00
  128  06 00 00 00 06 00 00 00   10 00 00 00 00 00 00 00
```

Read it from the left. The first column is the distance from the start.

| Where | Bytes | Meaning |
|---|---|---|
| row 32, right half: slot 5 | `02 00 00 00 05 00 00 00` | cook 2, item 5: the oldest one |
| the same, later | `03 00 00 00 15 00 00 00` | cook 3 (Leif), item 21, because hex 15 = 1 × 16 + 5 |
| row 128, first number | `05` → `06` | head: the oldest item now lies in slot 6 |
| second number | `05` → `06` | tail: the next free slot, it moves when Leif puts his plate down |
| third number | `10` → `0f` → `10` | count: 16, 15, 16 |
| fourth number | `00` | the sign: not closed |

In the first and the last state head and tail are equal, 5 and 5, then 6 and 6. Only the count says that the ring is full.

**The slot is cleared when it's emptied**, and in C that would be cosmetic. In Python, Java or Go the slot holds a reference to the photo. If it stays there, the photo can't be thrown away, although nobody will ever ask for it again. With 16 slots and photos of 5 MB (set) that's up to 80 MB in a queue that says it's empty. That's why step 1 writes `None`, and `ArrayBlockingQueue` writes `null`.

Source: [[6]](#r6)

<a id="ot-14"></a>
## `OT-14` One Take in Slow Motion
<!-- One Take | Microseconds | Every step from Ozioma's grip for the tongs to Leif's plate on the belt -->
The belt is full with items 5 to 20, Leif sleeps with item 21 in his hand, and Ozioma takes the tongs. In Yorick's bar that takes a few seconds, in Python on this computer about 22.4 millionths of a second:

![Slow motion of a full ring with 16 slots. Guest 1 takes the lock, empties slot 5, rings the bell for free places and gives the lock back. Cook 3 wakes, takes the lock, looks, and fills slot 5](./figures/slow.svg)

*Figure 10: About half of the time lies between Ozioma's ring and the moment in which Leif has the tongs. The work at the belt is the small part. Times from timeline.py.*

```text
$ python3 timeline.py
   after      middle 80 %
   0.9 us     0.4 to   1.9   guest 1 has the lock
   2.7 us     1.1 to   5.4   guest 1 has emptied slot 5: head 6, count 15
   8.1 us     3.3 to  14.9   guest 1 has rung the bell for free places
   8.5 us     3.3 to  15.3   guest 1 has given the lock back
  20.1 us     8.0 to  37.5   cook 3 is awake and has the lock
  20.6 us     8.2 to  37.8   cook 3 has looked: 15 of 16
  21.5 us     8.5 to  38.9   cook 3 has filled slot 5: count 16
  22.4 us     8.8 to  40.2   cook 3 has rung for plates and given the lock back
```

The left column is the middle value of 600 rounds, counted from the moment in which guest 1 reaches for the lock. Your numbers will differ, and so do ours: in eight measurements the last line lay between 8.5 and 22.4 µs, and beside many busy programs higher still. Waking a thread is what varies most. What stays is the order, and these two gaps:

- **After the ring and before the lock is given back**, Leif is already called and can't do anything. He needs the lock.
- **Between giving back and Leif's grip** the lock is free. Whoever comes by in this gap gets it first. If that's another cook, Leif finds 16 of 16 and sleeps again. That's the reason for the loop.

Leif rings too, for a plate. Nobody sleeps on that side, so the ring costs almost nothing and changes nothing.

<a id="pr-15"></a>
## `PR-15` Every Order, Not a Lucky One
<!-- Proof | Search instead of luck | How 40 lines find the way into the sleep of all, and which parties are at risk -->
You could let eight people play for an evening and see whether they all fall asleep. If they don't, you know that it didn't happen this evening. The other way: write down **every situation** that can come after the present one, then every situation after those, until nothing new comes. That's possible, because a situation is small: how many plates lie there, and who's asleep.

What makes it honest is the lock. Whoever has the tongs is alone at the belt, so a whole turn (look, then act or fall asleep) is one step. All that's open is **who comes next** and **whom the bell wakes**. The program is step 3 of [Build your own](#by-21). For Yorick's Monday it needs less than a tenth of a second. These are the last lines of the shortest way:

```text
$ python3 step3.py 4 4 3 1
...
 25  cook 4 finds the belt full and sleeps
 26  guest 1 takes a plate, 2 on the belt, wakes guest 2
 27  guest 1 takes a plate, 1 on the belt, wakes guest 3
 28  guest 1 takes a plate, 0 on the belt, wakes guest 4
 29  guest 1 finds the belt empty and sleeps
 30  guest 2 finds the belt empty and sleeps
 31  guest 3 finds the belt empty and sleeps
 32  guest 4 finds the belt empty and sleeps
```

Lines 26 to 32 are Ozioma's three plates from figure 3. And this is the result for every party of 1 to 4 cooks and 1 to 4 guests:

![Three tables for 1, 2 and 3 places with 1 to 4 cooks and 1 to 4 guests. The red cells can hang and carry the number of steps, the white ones never hang. The border runs along 2, 4 and 6 people](./figures/grid.svg)

*Figure 11: Red parties can fall asleep, and the number says after how many steps at the earliest. The border is always the same: more than twice as many people as places. Computed by grid.py.*

**With one bell a party can fall asleep exactly when it has more people than twice the places.** For 3 places it takes 7 people, and Yorick has 8. That so many are enough can be seen with one cook and 2 × p guests at p places: his p plates wake p guests, their p rings wake the other p guests, and he sleeps through it all. The same rule was found on the page about [Condition Variables](../../synchronization-primitives/condition-variables/README.md#nu-12), and by Markus Kuppe with another tool ([RC-19](#rc-19)). It doesn't matter whether the bell wakes anybody or always the one who has slept longest. The program tries both.

Look at 3 cooks and 4 guests at 3 places: at least 43 steps, each one the right one. A test with threads would have to stumble over all of them. So a passed test says little here.

**Two bells are safe for every size**, and for that you don't need a program. Suppose everybody sleeps. Look at the last change on the belt, and say it was a take:

1. After it at least one place is free, and since then nothing has changed.
2. So since then no cook has fallen asleep, because cooks fall asleep only at a full belt.
3. All cooks sleep now, so they already slept at that moment.
4. But the take rang the blue bell, and that woke one of them. This one can't have fallen asleep again. That's a contradiction.

If the last change was a put, the same holds with guests and the green bell. With one bell, line 4 breaks: the ring may have woken a guest.

What the search **can't** do: it says nothing about sizes that it didn't try, it trusts the lock, and it examines a model. If the program does something else than the model, it proves nothing about the program. And "somebody is always awake" isn't "everybody gets a turn": one cook may be passed over again and again.

Tools like **TLA+** go further. In TLA+ you write the rules in a language made for it. It checks promises such as "every cook gets a turn someday", compares a simple design with a detailed one, and can prove a statement for all sizes, with a proof that a machine checks. Kuppe's repository shows all of this for this very queue. Its results are quoted here, not run again.

Sources: [[8]](#r8)

<a id="pr-16"></a>
## `PR-16` Seven Broken Lines
<!-- Proof |  | What each line of the queue is there for, found by taking it out -->
The finished queue can do more than Yorick's Monday: it has a time limit and a sign. So the second search plays with numbered plates and asks more. Does anybody sleep although they could go on, or although the bar has closed? Does a plate come out twice, never, or in the wrong order? Then it breaks one line at a time:

```text
$ python3 proof.py
right    nothing is broken                               right in all 144, 93,053 states
onebell  one bell for cooks and guests                   wrong in 25 of 144, first after 6 steps
if       whoever is woken doesn't look again             wrong in 120 of 144, first after 3 steps
ringone  closing rings each bell once                    wrong in 54 of 144, first after 5 steps
nosign   a cook who is woken doesn't look at the sign    wrong in 41 of 144, first after 6 steps
leave    guests go home at the sign, plates or not       wrong in 32 of 144, first after 4 steps
late     whoever is out of time leaves without a look    wrong in 20 of 144, first after 6 steps
thrifty  a cook rings only if the belt was empty         wrong in 12 of 144, first after 5 steps
```

144 settings: 1 or 2 cooks with two plates each, 1 to 3 guests who come back for more or go home after one plate, 1 or 2 places, with and without a sign, and a time limit for nobody, for guest 1 or for cook 1. Each broken design is found within six steps, and the right one passes all. **Taking lines out is the test of the test**: a search that finds nothing in a broken queue is broken itself.

The least known one is `late`. It needs three people and one place:

```text
$ python3 proof.py late
late     whoever is out of time leaves without a look    wrong in 20 of 144, first after 6 steps
cooks 1, guests 2, places 1, sign no, time limit for g1, guests come back for more
  1  g1 finds the belt empty and sleeps
  2  g1's time is up
  3  g2 finds the belt empty and sleeps
  4  c1 puts on its plate number 1, rings for g1
  5  c1 finds the belt full and sleeps
  6  g1 leaves, the time is up
  7  g2 sleeps for ever, and 1 on the belt
```

Guest 1's time is up, but it still has to wait for the lock to leave. Until then it counts as a sleeper, so one ring can reach it. If it goes without looking, the ring is lost: guest 2 sleeps in front of a plate. The cure is the order in `_sleep_while`: first look at the belt, then at the clock.

The same danger lurks wherever a sleeper can be called away: a limit, a canceled task, an interrupt in Java. Java's language specification forbids it for its built-in monitors in one sentence: "notifications cannot be lost due to interrupts".

Three rows are about the end of the evening:

- **`ringone`**: a single ring wakes one guest, who goes home. The others sleep on. News for everybody needs `notify_all`.
- **`nosign`**: a cook who slept through the closing puts his plate on an empty belt. All guests have left.
- **`leave`**: "closed" isn't "empty". The order of the two questions in `take` decides: first the belt, then the sign.

**`thrifty`** is the mistake that a good idea brings: "the belt wasn't empty, so nobody can be asleep, and I save the ring." Two guests sleep, two plates come quickly, only the first one rings. The second guest sleeps in front of a plate. This is found **only** in the settings in which guests take one plate and go. A guest who comes back for more takes the second plate too, and covers up the mistake. That's how it is in most tests, also in step 5 of [Build your own](#by-21).

What no row tests is time: a limit that starts again from zero after each ring ([WA-08](#wa-08)) would pass here.

The program: [proof.py](./proof.py), about 90 lines. Its function `turns` is the queue as a list of possible steps.

Source: [[9]](#r9)

<a id="sp-17"></a>
## `SP-17` One Lock or Two
<!-- Speed | Who stands in whose way | How Java's LinkedBlockingQueue lets a put and a take work at the same time -->
Yorick watches his bar and thinks: the cooks put plates on at one end, the guests take them off at the other. Why do they share one pair of tongs? With **two pairs** a cook and a guest could work at the same moment.

![On the left one frame with one lock around the whole queue. On the right two frames: a lock at the tail for producers, a lock at the head for consumers, and between them a count that both change](./figures/twolocks.svg)

*Figure 12: Two locks separate cooks from guests, not cooks from cooks. The count is touched by both sides, so it's a number that the processor changes in one step.*

`LinkedBlockingQueue` in Java 26 is built like this, after a design that Michael and Scott published in 1996. Four things are different from our ring:

1. **A chain instead of an array.** Each item gets a small object of its own that points to the next. An empty one always stands at the front, so that the two ends never touch the same object.
2. **The count is an `AtomicInteger`**, because it belongs to neither lock ([Compare-and-Swap](../../synchronization-primitives/compare-and-swap/README.md)). A producer that sees "full" may sleep all the same: as long as it holds its lock, the count can only fall, and whoever lowers it from "full" will wake somebody.
3. **Ringing for the other side costs its lock.** `notify` needs the lock of the condition. So a producer rings for the guests only when the queue was *empty* before. If something already lay there, it saves itself the trip.
4. **The bell is passed on.** Three guests sleep, three plates arrive quickly: only the first put rings. So a woken guest that sees more than one plate rings for the next guest:

```java
// LinkedBlockingQueue.take(), Java 26, shortened
while (count.get() == 0) notEmpty.await();
x = dequeue();
c = count.getAndDecrement();          // c = how many there were before
if (c > 1) notEmpty.signal();         // pass it on
...                                   // give takeLock back
if (c == capacity) signalNotFull();   // it was full: take putLock and wake one producer
```

Leave out the line "pass it on", and it's the mistake `thrifty` from [PR-16](#pr-16). That's the price of two locks: every saving is a new chance to forget somebody. Our `put` and `take` have two lines that ring, these have four.

Sources: [[5]](#r5)[[10]](#r10)

<a id="sp-18"></a>
## `SP-18` Items per Second
<!-- Speed |  | Measured: places, locks and batches, and which of them matters most -->
Which counts more: the number of locks or the number of places? This is measured in Java, whose threads really run side by side. "Ours" is the design of this page, written again in Java ([Speed.java](./Speed.java)). Every queue here gets pairs of one producer and one consumer that do nothing but put and take:

```text
$ python3 speed.py
million items per second, the best of 9 short rounds (in brackets the middle one)
places                                       1 pair         2 pairs         4 pairs         8 pairs
   16  one lock, ours                      3.02 ( 2.92)   2.92 ( 1.61)   2.17 ( 1.46)   2.16 ( 1.50)
   16  one lock, ArrayBlockingQueue        3.04 ( 2.87)   2.20 ( 1.57)   2.19 ( 1.48)   1.79 ( 1.39)
   16  two locks, LinkedBlockingQueue      2.92 ( 2.81)   1.69 ( 1.65)   2.70 ( 2.35)   2.65 ( 2.25)
 1024  one lock, ours                      6.30 ( 5.69)  20.76 (20.32)  19.48 (19.10)  15.44 (13.94)
 1024  one lock, ArrayBlockingQueue        7.51 ( 5.93)  20.74 (20.13)  19.55 (19.19)  15.24 (14.77)
 1024  two locks, LinkedBlockingQueue     13.00 ( 5.98)   9.38 ( 8.01)  14.67 (12.96)  14.73 (11.94)
 1024  one lock, guests take up to 64     21.51 (21.26)  25.22 (24.77)  23.65 (23.54)  18.76 (16.30)
    0  no places, SynchronousQueue         0.40 ( 0.39)   0.53 ( 0.50)   0.39 ( 0.38)   0.30 ( 0.29)
```

![Items per second for 1, 2, 4 and 8 pairs. The queues with 1,024 places lie between 7 and 25 million, the one with 16 places stays at about 2 to 3](./figures/speed.svg)

*Figure 13: From 2 pairs on, the step from 16 to 1,024 places changes more than a second lock. Best of 9 rounds, measured by speed.py.*

- **Places matter most.** With 4 pairs `ArrayBlockingQueue` moves 2.19 million items a second with 16 places and 19.55 million with 1,024.
- **Two locks aren't faster in general.** In this run, with 1,024 places, two locks lead with 1 pair in the best round (13.00 against 7.51 million), and one lock leads with 2 pairs. When it was repeated on a busier computer, the order changed at several points. So don't choose by this table: it isn't explained here, and it isn't stable. Java's documentation says that linked queues "typically have higher throughput than array-based queues", and less predictable performance. Measure it with your own items and threads.
- **Batches help when few are at work.** A guest that takes up to 64 plates on one tray (`drainTo`) needs the lock once instead of 64 times. The advantage is large with one pair and shrinks with more.
- **Ours keeps up with the library's queue.** They're the same design.

The numbers in brackets are the middle of the nine rounds. Where they lie far from the best one, the outcome depends on who's awake when. So read ratios of two and more, and nothing finer.

**In Python the picture is another one.** The same 4 pairs with the queue from step 4, measured by [speed_python.py](./speed_python.py):

```text
$ python3 speed_python.py
   16 places, 4 pairs, in Python: best of 9  0.38, the middle one  0.37 million items per second
 1024 places, 4 pairs, in Python: best of 9  0.77, the middle one  0.76 million items per second
```

That's far slower, and more places help less. How much they help changes from run to run. The usual Python lets only one thread at a time run Python code, so the two sides never really work side by side. How much of the difference comes from that wasn't measured.

Back to Java. Why do places help so much there? Count how often somebody falls asleep:

```text
$ python3 speed.py sleeps
one lock, ours, 4 pairs, the middle one of 9 rounds
places   million items per second   sleeps per 1,000 items
     1                       0.20                   1999.7
     4                       0.40                   1000.1
    16                       1.51                    250.0
    64                       5.61                     57.4
   256                       8.66                     30.3
  1024                      19.37                      4.0
```

With one place there are two sleeps for every item, with 16 places one for every fourth. And sleeping and waking are trips through the operating system. With many places the sides rarely meet the end of the belt, and most calls find something to do. The price stands on the other side of the bill: an item can wait behind 1,023 others, and a crash loses all of them. What the length of a queue says about waiting is in [Producer-Consumer Pattern](../../concurrency-patterns/producer-consumer-pattern/README.md).

A trap from this very measurement: its first version hung. The guests are sent home with one "end" item each, and a guest with a tray took several of them at once. The others waited forever. **An end that travels as an item doesn't get along with batches.** Either everybody takes one by one, or whoever finds several ends in one tray keeps one and puts the others back. `close` doesn't have this problem, because the sign stays up for everybody.

And if threads on both sides do real work, such as shrinking a photo in 20 ms, all of this is invisible: 4 threads need 200 items a second (4 ÷ 0.020 s), and even the queue in Python moves hundreds of times as many.

Source: [[5]](#r5)

<a id="rc-19"></a>
## `RC-19` Challenge Fourteen
<!-- Real Cases | What happened | Twenty lines on a wiki, and good programmers who couldn't find the mistake -->
**What people saw.** On Ward Cunningham's wiki, the place where Extreme Programming was discussed, Tom Cargill doubted that programs with threads can be tested well. As a proof he posted a class `BoundedBuffer` in Java: an array of **4** places, `put` and `take`, `while` around `wait`, and `notify`. He asked for two things: change it so that it can be tested, and write a test that exposes its bug.

**What happened.** Ron Jeffries rebuilt it in Smalltalk and wrote that everything he tried worked: "I've convinced myself that the buffer can't over- or underflow". Don Wells wrote unit tests and came to the result that there are no bugs. Cargill asked whether somebody could give him an upper bound for the **number of threads** that a test needs. In his imagined use there could be up to 1,000. Jeffries didn't think that so many mattered: with 4 places he expected any mistake to show up with 4, 8 or 16 calls.

**The cause.** Java's `notify` wakes any one of the threads that wait on an object, and producers and consumers wait on the same one. It's Yorick's single bell. A later comment names it, and the cure `notifyAll`.

**The arithmetic.** Cargill's question has an answer:

```text
$ python3 grid.py 4
4 places, one bell: safe with up to 8 people, 9 can all fall asleep
```

Nine threads, not more calls. With fewer, no test in the world finds this mistake, however long it runs. Jeffries' other idea was the right one: make the buffer one place long. Then three threads are enough.

**The sequel.** Markus Kuppe made a course for TLA+ out of it: "Weeks of debugging can save you hours of TLA+". He names an article by Michel Charpentier as inspiration and Cargill's challenge as the origin. It begins with a program in Java and C with the mistake inside, 4 producers, 3 consumers and 3 places. Those are 7 threads, exactly as many as needed. The tool finds the hang first with 1 producer, 2 consumers and 1 place. Then he lets it try many sizes with up to 8 people and reads the rule from its output: at 1 place 3 to 8 people can fall asleep, at 2 places 5 to 8, at 3 places 7 and 8. It's free of the hang exactly when twice the places are at least as many as the people. Our `grid.py` finds the same twelve pairs, and an `assert` holds them against his list.

**The lesson.** Ask of every test with threads: *is it large enough that the mistake could show up at all?* In the bar's words: eight people at a belt with 16 places can eat for years and learn nothing about their bell.

Sources: [[11]](#r11)[[8]](#r8)

<a id="rc-20"></a>
## `RC-20` Python's Queue That Waited for Itself
<!-- Real Cases |  | One thread is enough for a hang, if it's interrupted in the wrong line -->
**What people saw.** Programs in Python stood still. In June 2012 somebody reported that a signal in the wrong moment makes Python's queue wait forever. Later the report got the title that it has today: `queue.Queue` isn't *reentrant* (it can't be entered a second time by the thread that's inside), so signals and the garbage collector can cause [deadlocks](../../concurrency-challenges/deadlock/README.md). Itamar Turner-Trauring described in 2017 how it hit a user of his library Crochet, when another library wrote a log line at a bad moment.

**What happened inside.** One thread is enough:

1. The thread calls `put(2)` and gets the lock of the queue.
2. In the middle of `put` Python's garbage collector starts, in the same thread. It throws away an old object.
3. That object has a method `__del__`, a last word before it goes. It writes a log line, and the log goes through the same queue: `put(1)`.
4. `put(1)` wants the lock. The lock is taken, so it waits for the thread that holds it. That's itself.

**The cause** is a lock that doesn't know who holds it, plus code that can start between any two lines. The queue's own logic was right.

**What was changed.** On September 9, 2016 the report was closed as "wont fix", and the documentation got a warning. On August 17, 2017, the day after the article, it was opened again. In January 2018 it was closed as "fixed": Antoine Pitrou had added a small queue without a limit and without extras, written in C, that can be entered twice. It's called `queue.SimpleQueue` and is there since Python 3.7. `queue.Queue` itself stayed as it was: its documentation still says that these queues "are not designed to handle reentrancy within a thread".

**Our queue has the same weakness**, and so has nearly every queue with a lock. The rule: never call `put` or `take` from `__del__`, from a signal handler, or from anything else that can interrupt your own thread.

In the bar: Ozioma holds the tongs. Her phone rings, a voice says "please put a plate on", and she reaches for the tongs. They're gone. She waits politely until whoever has them puts them back.

Sources: [[12]](#r12)[[13]](#r13)[[2]](#r2)

# Build your own
Five files in Python, with nothing but the standard library (3.9 or newer). In the end you have a queue that you'd put into a program, and two tests that you can trust.

<a id="by-21"></a>
## `BY-21` A Queue in Five Steps
<!-- Build Your Own | Hands on | From a ring for one person to a queue that closes, with an explorer in between -->
Put all files into one folder. **Step 1** is the ring, without threads. Whoever gets this right alone has the hard arithmetic behind them:

```python
# Step 1: a ring of places, for one person alone.
class Ring:
    def __init__(self, places):
        self.slots, self.head, self.count = [None] * places, 0, 0     # head: where the oldest item lies

    def put(self, item):
        assert self.count < len(self.slots), "full"
        self.slots[(self.head + self.count) % len(self.slots)] = item
        self.count += 1

    def take(self):
        assert self.count > 0, "empty"
        item, self.slots[self.head] = self.slots[self.head], None     # the place forgets the item
        self.head = (self.head + 1) % len(self.slots)
        self.count -= 1
        return item

if __name__ == "__main__":
    ring = Ring(3)
    for order in "put A, put B, take, put C, put D, take, take, take".split(", "):
        got = ring.put(order[-1]) if order != "take" else ring.take()
        print(f"{order:6} {got or '':2} slots {ring.slots}  head {ring.head}  count {ring.count}")
```

```text
$ python3 step1.py
put A     slots ['A', None, None]  head 0  count 1
put B     slots ['A', 'B', None]  head 0  count 2
take   A  slots [None, 'B', None]  head 1  count 1
put C     slots [None, 'B', 'C']  head 1  count 2
put D     slots ['D', 'B', 'C']  head 1  count 3
take   B  slots ['D', None, 'C']  head 2  count 2
take   C  slots ['D', None, None]  head 0  count 1
take   D  slots [None, None, None]  head 1  count 0
```

In the fifth line D goes to slot 0, although it's the newest: that's the turn around the end. After it, B in slot 1 is still the oldest.

**Step 2** adds the lock and one bell. It's the version that most people write first. Three words of Python in it: `super().put(item)` calls the `put` of the class before, here the ring's. `lambda:` makes a small function without a name, so that a thread can run it. And `with` takes the lock and gives it back at the end of the block, also after an error:

```python
# Step 2: the same ring for many threads. One lock, one bell.
import threading
from step1 import Ring

class OneBell(Ring):
    def __init__(self, places):
        super().__init__(places)
        self.bell = threading.Condition()                 # a lock and a room for sleepers in one

    def put(self, item):
        with self.bell:                                   # alone at the belt
            while self.count == len(self.slots): self.bell.wait()
            super().put(item)
            self.bell.notify()                            # one ring wakes one sleeper

    def take(self):
        with self.bell:
            while self.count == 0: self.bell.wait()
            item = super().take()
            self.bell.notify()
            return item

if __name__ == "__main__":
    queue, got = OneBell(3), []
    cook = threading.Thread(target=lambda: [queue.put(n) for n in range(10_000)])
    guest = threading.Thread(target=lambda: [got.append(queue.take()) for n in range(10_000)])
    cook.start(); guest.start(); cook.join(); guest.join()
    print("one cook, one guest, 3 places:", len(got), "plates, all in order:", got == list(range(10_000)))
```

```text
$ python3 step2.py
one cook, one guest, 3 places: 10000 plates, all in order: True
```

Ten thousand plates, all in order. The test passes, and the queue is wrong. With two threads and three places it can't show it.

**Step 3** is the explorer. It has no threads and no queue, only the rules. A **state** is one situation: how many plates lie there, and who's asleep. `moves` lists everything that can happen next, and `explore` follows all of it until nothing new comes. Because it goes in rings, first everything after one step, then after two, the first sleep of all that it finds is the shortest way there. (`yield` hands out one result, and the function goes on from there when the next one is wanted.)

```python
# Step 3: no threads at all. Walk through every state that eight people can get into.
import sys

def moves(state, cooks, guests, places, bells):
    plates, asleep = state
    for who in cooks + guests:
        if who in asleep: continue
        cook = who in cooks
        if plates == (places if cook else 0):                       # nothing to do here: sleep
            yield f"{who} finds the belt {'full' if cook else 'empty'} and sleeps", (plates, asleep | {who})
            continue
        left = plates + (1 if cook else -1)
        did = f"{who} {'puts a plate on' if cook else 'takes a plate'}, {left} on the belt"
        hears = asleep if bells == 1 else asleep & set(guests if cook else cooks)
        if not hears: yield did, (left, asleep)
        for sleeper in sorted(hears):                               # one ring wakes one of them, no matter which
            yield f"{did}, wakes {sleeper}", (left, asleep - {sleeper})

def explore(cooks, guests, places, bells):
    """Returns the shortest way into the sleep of all (or None) and the number of states."""
    cooks = [f"cook {n + 1}" for n in range(cooks)]
    guests = [f"guest {n + 1}" for n in range(guests)]
    start = (0, frozenset())
    came_from, line = {start: None}, [start]
    for state in line:                                              # the line grows while we walk along it
        if len(state[1]) == len(cooks + guests):
            way = []
            while came_from[state]: state, words = came_from[state]; way.append(words)
            return way[::-1], len(line)
        for words, after in moves(state, cooks, guests, places, bells):
            if after not in came_from: came_from[after] = (state, words); line.append(after)
    return None, len(line)

if __name__ == "__main__":
    cooks, guests, places, bells = map(int, sys.argv[1:5])
    way, states = explore(cooks, guests, places, bells)
    print(f"{cooks} cooks, {guests} guests, {places} places, {bells} bell{'s' * (bells > 1)}: ", end="")
    print(f"{states} states, and in none of them is everybody asleep" if way is None else f"everybody can fall asleep in {len(way)} steps")
    for number, words in enumerate(way or [], 1): print(f"{number:3}  {words}")
```

The smallest party that falls asleep, one cook and two guests at one place:

```text
$ python3 step3.py 1 2 1 1
1 cooks, 2 guests, 1 places, 1 bell: everybody can fall asleep in 7 steps
  1  guest 1 finds the belt empty and sleeps
  2  guest 2 finds the belt empty and sleeps
  3  cook 1 puts a plate on, 1 on the belt, wakes guest 1
  4  cook 1 finds the belt full and sleeps
  5  guest 1 takes a plate, 0 on the belt, wakes guest 2
  6  guest 1 finds the belt empty and sleeps
  7  guest 2 finds the belt empty and sleeps
```

Now the small belt with two bells (`4 4 16 1` is the big one with one bell, 103 states and no hang either):

```text
$ python3 step3.py 4 4 3 2
4 cooks, 4 guests, 3 places, 2 bells: 370 states, and in none of them is everybody asleep
```

**Step 4** is the finished queue. `time.monotonic()` is a clock that only runs forward, even if somebody sets the time of the computer. The time limit is measured with it:

```python
# Step 4: two bells, a time limit, and an end.
import threading, time
from step1 import Ring

class Closed(Exception): pass

class BlockingQueue(Ring):
    def __init__(self, places):
        if places < 1: raise ValueError("a queue needs at least one place")
        super().__init__(places)
        self.lock, self.closed = threading.Lock(), False
        self.place = threading.Condition(self.lock)       # rung when a place is free: cooks sleep here
        self.plate = threading.Condition(self.lock)       # rung when a plate is there: guests sleep here

    def _sleep_while(self, nothing_to_do, bell, seconds):
        end = None if seconds is None else time.monotonic() + seconds
        while nothing_to_do():                            # first look, then look at the clock
            rest = None if end is None else end - time.monotonic()
            if rest is not None and rest <= 0: raise TimeoutError
            bell.wait(rest)

    def put(self, item, seconds=None):
        with self.lock:
            self._sleep_while(lambda: self.count == len(self.slots) and not self.closed, self.place, seconds)
            if self.closed: raise Closed                  # not accepted: the caller still has the item
            super().put(item)
            self.plate.notify()

    def take(self, seconds=None):
        with self.lock:
            self._sleep_while(lambda: self.count == 0 and not self.closed, self.plate, seconds)
            if self.count == 0: raise Closed              # closed, and everything has been taken
            item = super().take()
            self.place.notify()
            return item

    def close(self):
        with self.lock:
            self.closed = True
            self.place.notify_all(); self.plate.notify_all()

if __name__ == "__main__":
    queue = BlockingQueue(2)
    def attempt(words, action):
        try: print(f"{words:18} {action()}")
        except (Closed, TimeoutError) as error: print(f"{words:18} {type(error).__name__}")
    attempt("take, 0.1 s", lambda: queue.take(0.1))
    for plate in "ABC": attempt(f"put {plate}, 0.1 s", lambda: queue.put(plate, 0.1))
    attempt("close", queue.close)
    attempt("put C", lambda: queue.put("C"))
    for _ in range(3): attempt("take", queue.take)
```

The lines at the end try all its answers, one after the other, on a queue with 2 places:

```text
$ python3 step4.py
take, 0.1 s        TimeoutError
put A, 0.1 s       None
put B, 0.1 s       None
put C, 0.1 s       TimeoutError
close              None
put C              Closed
take               A
take               B
take               Closed
```

The third `put` finds no place for 0.1 s and gives up, with C still in its hand. After `close`, C is refused at once. A and B still come out, and only then does `take` say `Closed`.

**Step 5** counts. The explorer has examined the rules, this test examines the program:

```python
# Step 5: count everything. Four cooks, four guests, three places, and a queue that this test doesn't trust.
import threading
from collections import Counter
from step4 import BlockingQueue, Closed

def count(queue, cooks=4, guests=4, each=5_000, patience=20):
    accepted, taken = [0] * cooks, [[] for _ in range(guests)]    # every thread writes only its own entry

    def cook(me):
        for number in range(each): queue.put((me, number)); accepted[me] += 1
    def guest(me):
        try:
            while True: taken[me].append(queue.take())
        except Closed: pass

    at_work = [threading.Thread(target=cook, args=(n,), daemon=True) for n in range(cooks)]
    at_table = [threading.Thread(target=guest, args=(n,), daemon=True) for n in range(guests)]
    for thread in at_work + at_table: thread.start()
    for thread in at_work: thread.join(patience); assert not thread.is_alive(), "a cook sleeps for ever"
    queue.close()                                                 # after the last cook, never before
    for thread in at_table: thread.join(patience); assert not thread.is_alive(), "a guest sleeps for ever"

    assert sum(accepted) == cooks * each
    everything = Counter(plate for plates in taken for plate in plates)
    assert everything == Counter((c, n) for c in range(cooks) for n in range(each)), "lost, doubled or invented"
    for plates in taken:
        for c in range(cooks):
            numbers = [n for who, n in plates if who == c]
            assert numbers == sorted(numbers), "one cook's plates in the wrong order"
    return sum(everything.values())

if __name__ == "__main__":
    for places in (1, 3, 16):
        print(f"{places:2} places: {count(BlockingQueue(places)):,} plates, each came out once, each cook's in order")
```

```text
$ python3 step5.py
 1 places: 20,000 plates, each came out once, each cook's in order
 3 places: 20,000 plates, each came out once, each cook's in order
16 places: 20,000 plates, each came out once, each cook's in order
```

`Counter` finds a lost item, a doubled one and an invented one, all in one comparison. "In order" can only be checked for each cook and each guest: when two guests take plates 7 and 8, nobody can say from outside who was first. The test with 1 place is the most valuable one, because there people sleep most often. Two things it can't see: the mistake `thrifty`, because its guests always come back, and a `close` that forgets sleeping cooks, because it closes only after the last cook has finished. The explorer in [PR-16](#pr-16) sees both.

<a id="by-22"></a>
## `BY-22` Break It
<!-- Build Your Own |  | Three commands that cause the failures of Level 3 with real threads -->
The explorer said what goes wrong. Now with real threads. [break.py](./build/break.py) breaks one line each time, and ends as soon as the mistake is seen, or after 15 seconds with "nothing happened":

```text
$ python3 break.py onebell
all eight are asleep
```

Step 2 with one place, four cooks and four guests. To know for sure that all sleep, the program doesn't wait for a while and hope. It counts the names on Python's own list of sleepers.

```text
$ python3 break.py if
a guest woke up, didn't look, and found an empty ring
```

`if` instead of `while`. A guest is woken, and before it has the lock somebody else takes the plate.

```text
$ python3 break.py ringone
1 guest went home, 3 sleep for ever
```

`close` with `notify` instead of `notify_all`. Four guests slept, one heard the bell.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Three tasks from easy to hard, with answers that run -->
**1. A tray (easy).** Write `drain(most)`: it takes up to `most` plates while holding the lock once, and doesn't wait if none is there. How often does it have to ring?

<details><summary>Answer</summary>

As often as places became free. The heart is `self.place.notify(len(plates))`. With `notify()` alone, one cook wakes and the other sleeps in front of a free place. The [whole file](./build/exercise1.py) lets two cooks sleep at a full belt with 2 places and drains it. Without the word `once`, it says "2 of 2 places filled again, 0 cooks asleep". With it, it rings only once:

```text
$ python3 exercise1.py once
drained ['A', 'B']
1 of 2 places filled again, 1 cooks asleep
```

</details>

**2. How large must the test be? (medium)** Your colleague has written a queue with one condition and `notify`, 16 places. The test runs all night with 10 producers and 10 consumers and finds nothing. Which change makes the test able to find the mistake, without more threads?

<details><summary>Answer</summary>

With 16 places the sleep of all needs 2 × 16 + 1 = 33 threads:

```text
$ python3 grid.py 16
16 places, one bell: safe with up to 32 people, 33 can all fall asleep
```

20 threads can never show it. So make the queue smaller: with 20 threads it can hang if 2 × places is less than 20, so with up to 9 places. With 1 place it happens within moments, as `break.py onebell` shows. A queue whose size can't be set in a test can't be tested.

</details>

**3. Zero places (hard).** Write a queue without slots. `put` comes back only when a consumer has taken exactly this item.

<details><summary>Answer</summary>

Each cook needs their own mark, "mine is taken". The mark lies next to the item in the list `offers`, and `offered` and `taken` are two conditions of one lock ([whole file](./build/exercise3.py)):

```python
    def put(self, item):
        with self.lock:
            offer = [item, False]
            self.offers.append(offer)
            self.offered.notify()
            while not offer[1]: self.taken.wait()         # my own offer, not just any
    def take(self):
        with self.lock:
            while not self.offers: self.offered.wait()
            offer = self.offers.popleft()
            offer[1] = True
            self.taken.notify_all()                       # the cooks wait for different offers, so all must look
            return offer[0]
```

Here `notify_all` is right: all cooks sleep on one condition, but each waits for a different mark. With `notify` the ring could hit a cook whose plate is still there. A condition per cook would save the useless awakenings.

```text
$ python3 exercise3.py
the cook holds out a plate, and is back at work: False
taken: A
back at work now: True
4000 plates from four cooks to four guests, all different: True
```

</details>

The other programs of this page: `python3 grid.py`, `python3 proof.py`, `python3 positions.py`, `python3 ringbytes.py`, `python3 timeline.py`, `python3 speed_python.py`, and `python3 speed.py`, which needs Java 21 or newer.

# Reference
For looking things up: the mistakes, the words, the sources.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference | Lookup | Eight sentences that sound right and aren't -->
| What people say | What's true |
|---|---|
| "It has run for weeks, so it's right" | With 16 places and 8 threads one bell can't hang. After a change of a setting it can ([PR-15](#pr-15)) |
| "One condition is enough if I use `while`" | `while` protects against old news. It doesn't help a ring that hits the wrong side |
| "`notify_all` is a sign of bad design" | With one condition it's correct, only wasteful. For closing it's necessary |
| "Head equals tail means empty" | Or full. Store a count or leave a place free ([RB-12](#rb-12)) |
| "Closing means throwing away the rest" | Nothing more goes in, and everything inside comes out ([WA-09](#wa-09)) |
| "When the time is up, I can just leave" | First look at the queue: the ring may have been meant for you ([PR-16](#pr-16)) |
| "Two locks are twice as fast" | Not in general. In our runs in Java neither was ahead every time. Measure with your own items ([SP-18](#sp-18)) |
| "The consumers take the items in order, so they finish in order" | The order holds for the handing out. After that every consumer has its own pace |

**Formulas**

| What | Formula | Example |
|---|---|---|
| Slot of item n (counted from 0) in a ring with p places | n mod p | 21 mod 16 = 5 |
| First free slot | (head + count) mod p | (6 + 15) mod 16 = 5 |
| One bell can end in the sleep of all | threads > 2 × p | 8 > 6 yes, 8 > 32 no |

<a id="rf-25"></a>
## `RF-25` Glossary
<!-- Reference |  | The words of this page in one line each -->
| Term | Meaning | In the bar |
|---|---|---|
| Batch | several items for one lock | a tray |
| Bounded, capacity | with a limit, and how many places it allows | the size of the belt |
| Close, shutdown | nothing more in, the rest comes out | the sign |
| Hang | everybody waits, and nobody is left who could wake them | eight sleepers |
| Head, tail | the oldest item, the first free slot | where to take, where to put |
| Model checker | a program that goes through all states of a set of rules | writing down every possible evening |
| Poison, end of stream | a special last item | a plate that says "that's all" |
| Reentrant | can be entered again by the same thread while it's inside | reaching for the tongs in your own hand |
| Ring buffer | an array in which slot 0 follows the last one | the round belt |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Oracle, "Interface BlockingQueue", Java SE 26 API [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/concurrent/BlockingQueue.html) | `read` |
| <a id="r2"></a>2 | Python 3.15 documentation, "queue: A synchronized queue class" [link](https://docs.python.org/3/library/queue.html) | `read` |
| <a id="r3"></a>3 | Go 1.27.0, `src/runtime/chan.go` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/runtime/chan.go) | `read` |
| <a id="r4"></a>4 | Oracle, "Class SynchronousQueue", Java SE 26 API [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/concurrent/SynchronousQueue.html) | `read` |
| <a id="r5"></a>5 | OpenJDK 26, `LinkedBlockingQueue.java` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/concurrent/LinkedBlockingQueue.java) | `read` |
| <a id="r6"></a>6 | OpenJDK 26, `ArrayBlockingQueue.java` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/concurrent/ArrayBlockingQueue.java) | `read` |
| <a id="r7"></a>7 | Howells, McKenney, "Circular Buffers", Linux kernel documentation [link](https://docs.kernel.org/core-api/circular-buffers.html) | `read` |
| <a id="r8"></a>8 | Kuppe, "BlockingQueue", README of the tutorial, commit 3be640c [link](https://raw.githubusercontent.com/lemmy/BlockingQueue/3be640c84d4d490f8af3910f07d6d85c450440ed/README.md) | `read` |
| <a id="r9"></a>9 | "The Java Language Specification", Java SE 26 Edition, chapter 17.2 [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-17.html) | `read` |
| <a id="r10"></a>10 | Michael, Scott, "Simple, Fast, and Practical Non-Blocking and Blocking Concurrent Queue Algorithms", PODC 1996 [link](https://www.cs.rochester.edu/~scott/papers/1996_PODC_queues.pdf) | `read` |
| <a id="r11"></a>11 | "Extreme Programming Challenge Fourteen", c2 wiki, last edited on May 6, 2009 [link](http://c2.com/wiki/remodel/pages/ExtremeProgrammingChallengeFourteen) | `read` |
| <a id="r12"></a>12 | "queue.Queue() is not reentrant, so signals and GC can cause deadlocks", Python issue 14976 [link](https://bugs.python.org/issue14976) | `read` |
| <a id="r13"></a>13 | Turner-Trauring, "The tragic tale of the deadlocking Python queue", August 16, 2017 [link](https://codewithoutrules.com/2017/08/16/concurrency-python/) | `read` |
