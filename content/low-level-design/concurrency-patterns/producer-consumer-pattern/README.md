<!-- HP-05.102 | deep | M -->
# Producer-Consumer Pattern
`HP-05.102` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Patterns · about 54 minutes

One side makes things, another side uses them up, and between them lies a place where a few can wait. That's how a camera works with the program that stores its film, and how an online shop works with the diary in which it writes down each order. The two sides hardly ever have the same speed, so sooner or later the place in the middle is empty or full. After this page you can say at dinner why a larger one doesn't help for long, choose what happens when it's full before it happens, tell from outside what a queue hides, and build one that ends properly.

**Needs**: [Condition Variables](../../synchronization-primitives/condition-variables/README.md). **Leads to**: [Thread Pool Pattern](../thread-pool-pattern/README.md), [Design a Thread-Safe Blocking Queue](../../concurrency-problems/design-a-thread-safe-blocking-queue/README.md), [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Plate for Five</a></td><td>Why everything goes well for ten minutes, and what a full plate says</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Four Answers and a Dog</a></td><td>What Magnus can do with number 21, and why each answer costs something</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Raisin Face and the Empty Garden</a></td><td>How everybody learns that it's over, and what happens if nobody says it</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Kitchen to the Computer</a></td><td>The same Sunday inside a computer, its words, and where you've met it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Buffering -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Buffering</h3>
    <h8>The plate</h8></td>
    <td nowrap><code>BU-05</code></td><td><a href="#bu-05">Bounded Queue</a></td><td>The two calls, who waits where, and the way of one frame</td></tr>
    <tr><td nowrap><code>BU-06</code></td><td><a href="#bu-06">Bursts vs Sustained Overload</a></td><td>How many places a burst needs, and why no number is enough for a rate</td></tr>
    <tr><td nowrap><code>BU-07</code></td><td><a href="#bu-07">Queue Length vs Queue Age</a></td><td>What the length tells you, and the three things that it hides</td></tr>
    <!-- Full Queues -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Full Queues</h3>
    <h8>Four answers</h8></td>
    <td nowrap><code>FQ-08</code></td><td><a href="#fq-08">Full Queue Policies</a></td><td>Wait, drop the newest, drop the oldest, thin out: when each is right and when it loses</td></tr>
    <!-- The End -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The End</h3>
    <h8>It's over</h8></td>
    <td nowrap><code>EN-09</code></td><td><a href="#en-09">Poison Pill vs Closing</a></td><td>How one or many consumers learn that nothing comes any more</td></tr>
    <tr><td nowrap><code>EN-10</code></td><td><a href="#en-10">Dead Consumers</a></td><td>How a producer finds out that nobody eats any more, and how long that takes</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 20 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>50 milliseconds</h8></td>
    <td nowrap><code>SM-11</code></td><td><a href="#sm-11">Frame 182 in Slow Motion</a></td><td>What each of the four rules does with the same frame at the same moment</td></tr>
    <tr><td nowrap><code>SM-12</code></td><td><a href="#sm-12">The Ring in Bytes & Who Owns a Frame</a></td><td>128 bytes for 30 places, why full and empty look alike, and who may touch 6 MB</td></tr>
    <!-- The Rules Measured -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Rules Measured</h3>
    <h8>What comes out</h8></td>
    <td nowrap><code>RU-13</code></td><td><a href="#ru-13">Age at the Exit</a></td><td>Why dropping the oldest hardly helps a live picture, and what does</td></tr>
    <tr><td nowrap><code>RU-14</code></td><td><a href="#ru-14">Logback's Two Rules</a></td><td>How a widely used Java library thins out at 80 %, and what it does at 100 %</td></tr>
    <!-- Throughput -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Throughput</h3>
    <h8>Bundles and stages</h8></td>
    <td nowrap><code>TH-15</code></td><td><a href="#th-15">Batching</a></td><td>What 10 or 100 items at a time gain, what they cost in time, and when they bring nothing</td></tr>
    <tr><td nowrap><code>TH-16</code></td><td><a href="#th-16">Pressure Travels Backwards</a></td><td>A slow last stage stops the first one, and the queues fill up from the back</td></tr>
    <tr><td nowrap><code>TH-17</code></td><td><a href="#th-17">Several Encoders & Their Order</a></td><td>Why two consumers mix up the frames, and why dropped ones have to be reported</td></tr>
    <!-- Shutting Down -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Shutting Down</h3>
    <h8>Who leaves last</h8></td>
    <td nowrap><code>SD-18</code></td><td><a href="#sd-18">Shutdown Order</a></td><td>Five endings tried with 1 to 8 consumers, and the order with two stages</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>A default and a dead server</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Amazon ECS, June 25, 2025</a></td><td>How a default changed from "wait" to "drop" for everybody who had chosen nothing</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Bitbucket, January 5, 2012</a></td><td>One dead log server, and nearly everything that wrote to it stood still</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From the plate to the pipeline</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">A Plate in Four Steps</a></td><td>Waiting, four rules, closing, two stages</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Break It: The Child in the Garden</a></td><td>A consumer dies in three ways, and you see what the producer learns</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Four tasks, from a missing number to a table that empties slowly</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>Nine sentences that sound right, and what's true</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Glossary</a></td><td>The terms of the levels 2 and 3 with their picture from the kitchen</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A kitchen on a Sunday morning, a long plate and a patient dog. No computer needed.

<a id="id-01"></a>
## `ID-01` A Plate for Five
<!-- The Idea | A scene | Why everything goes well for ten minutes, and what a full plate says -->
Magnus makes pancakes for Oriane and Pepijn. One comes out of the pan every minute.

![A single pancake in a black pan, light brown, with a few pale bubbles at its edge](./figures/pancake.jpg)

*Figure 1: One pancake, one minute. It can't lie in the hot pan until somebody is hungry: a minute later its edge is black. Photo: Shisma, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:Pancake_on_pan.jpg). Scaled down.*

On the table stands a long plate, with room for five pancakes side by side. Magnus puts each new one down at his end, and the others move up a little. The children take theirs from the other end, so they always get the one that has waited longest.

**The first ten minutes** are perfect. The children are hungry, and each pancake is eaten as soon as it lies there. If one of them has to tie a shoelace, a pancake or two wait on the plate, and nobody notices. That's what the plate is for.

**Then they slow down.** Now the two of them together eat one pancake every two minutes, and Magnus still makes one every minute. So every two minutes one is left over. Ten minutes later, ten new pancakes have come and five were eaten. Five lie on the plate, number 16 to number 20. It's full.

![A kitchen. Magnus stands on the left with pancake number 21 in his pan. On the long plate in the middle lie number 16 to 20. Oriane and Pepijn sit at the right end, and beside them sits a dog](./figures/kitchen.svg)

*Figure 2: Minute 21. Nobody did anything wrong. One comes every minute, one goes every two minutes, and number 21 is ready.*

The plate has done its work well: it made up for the shoelace. But it can't make children eat faster. **A plate helps with a short difference. If more comes in than goes out, every plate gets full, and then you must know what happens to the next pancake.**

<a id="id-02"></a>
## `ID-02` Four Answers and a Dog
<!-- The Idea |  | What Magnus can do with number 21, and why each answer costs something -->
Magnus stands there with number 21 in the pan. He has four answers.

![Four pictures. Magnus waits and number 21 gets black. Number 21 goes to the dog. Number 16 flies over the edge to the dog and number 21 gets a place. The last place is kept free for blueberries, and the plain number 19 goes to the dog](./figures/answers.svg)

*Figure 3: Four answers to a plate that has no room for the next one. The children eat no faster with any of them. What differs is who pays: the cook, the newest, the oldest, or the plain ones, here number 19 two minutes earlier.*

1. **He waits** until a child takes one. The dog gets nothing, but number 21 lies in the hot pan for another minute and gets black. From now on he can make only one every two minutes: the children set his pace.
2. **The new one goes to the dog.** The plate stays as it is.
3. **The oldest one goes to the dog.** He pushes number 21 onto the plate, and at the other end number 16 falls over the edge, where the dog has been sitting for a while with great patience.
4. **He thins out in time.** Every third pancake has blueberries, and the children love those. As soon as four lie on the plate, the last place is only for blueberries, and a plain one goes to the dog.

He goes on like this until minute 40. The second and the third answer give the dog ten pancakes each, only different ones. The fourth gives it eleven, and not one with blueberries is among them.

**And a bigger plate?** Magnus fetches one for twenty. For half an hour it's quiet in the kitchen. In minute 51 the big plate is full as well, and he has the same question again. Only now each pancake that still finds a place lies there for 40 minutes before a child gets to it. **A bigger plate doesn't answer the question. It asks it later, with colder pancakes.**

The best answer for this kitchen is the first one, done a little earlier: Magnus waits **before** he pours the batter into the pan. Batter can wait, a finished pancake can't. And whatever the dog gets, somebody should count it, or in the evening nobody knows where the flour went.

<a id="id-03"></a>
## `ID-03` The Raisin Face and the Empty Garden
<!-- The Idea |  | How everybody learns that it's over, and what happens if nobody says it -->
"How do we know when it's over?", asks Pepijn. Magnus has an idea. Into the last pancake he bakes a face of raisins. Whoever finds the face knows that nothing comes after it.

![Two pictures. Oriane finds the pancake with the face and goes out to play. Pepijn sits at the empty plate and waits](./figures/face.svg)

*Figure 4: One message, two people who need it. An empty plate doesn't tell Pepijn anything, because it was empty often this morning.*

The next Sunday it goes wrong the other way round. In minute 15 the ice cream van rings in the street, and both children run out through the garden. Magnus has his back to them. The plate fills up, he waits with the pan in his hand, and he goes on waiting.

![Two pictures that look nearly the same. In the first Magnus waits at a full plate while the children eat slowly. In the second he waits at a full plate and the chairs are empty](./figures/garden.svg)

*Figure 5: From the stove both look alike: a full plate. In the first picture a place gets free in a minute. In the second it never does, and nothing rings, breaks or smokes.*

Two small habits cure both Sundays. A **sign on the kitchen door** says "closed", and everybody who sits at an empty plate can read it, whether there are two children or eight. And Magnus has an **egg timer**: when he has to wait at a full plate, he sets it to five minutes. If it rings and still no place is free, he turns round and looks.

![Two pictures. A sign on the door says closed, and both children read it. The egg timer rings, and Magnus turns round to the empty chairs](./figures/cure.svg)

*Figure 6: A sign reaches everybody, however many there are. A timer turns "I wait politely" into "I go and look".*

<a id="id-04"></a>
## `ID-04` From the Kitchen to the Computer
<!-- The Idea |  | The same Sunday inside a computer, its words, and where you've met it -->
A camera makes 60 pictures a second, and it can't stop the world while it does. A second part of the program, the encoder, squeezes each picture so that the finished film doesn't get too large. On this computer it manages 50 a second. Between the two lies a row of 30 places in the computer's memory, where a running program keeps whatever it's working on. Magnus's plate had five. Ten pictures a second are left over, so after about three seconds all 30 places are taken, and picture number 182 is the first that finds none. It's the camera's number 21.

![Three boxes. The camera makes 60 pictures a second, the queue has 30 places, the encoder takes 50 a second. Below the queue a red box: what found no place, counted](./figures/computer.svg)

*Figure 7: Magnus is the camera, the long plate is the queue, the children are the encoder. Only the dog has to be built: a program loses things without anybody getting fat.*

| Word | In the kitchen | In plain words |
|---|---|---|
| **Producer** | Magnus | The part that makes things |
| **Consumer** | Oriane and Pepijn | The part that uses them up |
| **Item** | a pancake | One thing that's handed over |
| **Queue** | the row on the plate | Items that wait, the oldest first |
| **Capacity** | room for five | How many may wait |
| **Policy** | the four answers | What happens when it's full, decided beforehand |
| **Drop** | the dog gets it | An item is thrown away on purpose |
| **End signal** | face, or sign on the door | "Nothing comes after this" |
| **Time limit** | the egg timer | How long somebody waits before they go and look |

**Where the picture stops being true**
- A cold pancake is still a pancake. A picture that's ten seconds old is worth nothing to somebody who watches live, and an order that's ten seconds old is worth as much as a new one. So a program chooses its policy by what an item is worth later.
- Magnus sees the plate and the dog. A program sees only what somebody has built in: a counter for each loss, a clock for each wait.
- Magnus can turn the stove off. A camera, or a million visitors, can't always be slowed down.

**Where you've met it**: the bar under an online film that runs ahead of what you see, the documents that wait in front of a printer, and the letters that appear all at once after a slow computer has caught its breath.

**In one breath**: a queue between two sides makes up for short differences in speed, never for a lasting one. If more comes in than goes out, any queue gets full, and then somebody waits or something is thrown away. So decide beforehand which, count what's lost, and make sure that everybody learns when it's over.

How large should the plate be, and which answer is right for a camera, a log and an order?

# Level 2: How it works
The kitchen gets faster: a camera with 60 pictures a second instead of a pancake a minute. The words that this level adds:
- A **frame** is one picture of a film. The **encoder** turns frames into a small file.
- A **thread** is one of several things that a program does at the same time. Producer and consumer are two threads.
- A **rate** says how many items come or go in a second. A **burst** is a short time with a high rate.
- **To block** means that a call doesn't come back until it can do its work. Meanwhile its thread **sleeps**: it uses no time of the processor until somebody wakes it.
- An **address** is the number of a place in memory. Passing on the address of a frame is like passing on a shelf number instead of the box.
- A **log** is the diary of a program: a line for each thing that happened.

## Reference pipeline
| Parameter | Value | Origin |
|---|---|---|
| Camera | 60 frames a second, one every 16.7 ms | set |
| Frame | 1,920 x 1,080 points of 3 bytes = 6,220,800 bytes, 6.2 MB | calc |
| Encoder | 50 frames a second, 20 ms for each | set |
| Queue | 30 places, the frame in the encoder's hand not counted | set |
| Memory for 30 frames | 30 x 6,220,800 bytes = 187 MB | calc |
| Thinning out | while 24 or more wait (80 %), every second new frame is refused | set |
| Second stage: uploader | 25 frames a second, 40 ms for each, its own 30 places | set |

**set** is a value chosen for this page, **calc** is computed here.

<a id="bu-05"></a>
## `BU-05` Bounded Queue
<!-- Buffering | The plate | The two calls, who waits where, and the way of one frame -->
A queue with a limit has two calls. `put` places an item at the back and blocks while there's no room. `take` gets the oldest and blocks while there's none. Everything else on this page is a variation of these two.

```mermaid
flowchart LR
  C["Camera thread<br/>makes a frame"] -->|put| Q["Queue<br/>30 places,<br/>one lock"]
  Q -->|take| E["Encoder thread<br/>20 ms per frame"]
  Q -.->|"full: wait<br/>for room"| C
  Q -.->|"empty: wait<br/>for goods"| E
```

*Figure 8: Two threads that know nothing of each other. Each knows only the queue, so either can be exchanged, slowed down or doubled.*

The way of one frame:
1. The camera thread has frame 7 in its hand and calls `put`.
2. `put` takes the queue's lock, so that nobody else changes the row at that moment. There's room, so it writes down **where** frame 7 lies in memory, and wakes the encoder if it sleeps.
3. The camera thread is free again after about a microsecond. As long as there's room, it doesn't wait for the encoder's 20 ms.
4. The encoder has finished frame 6 and calls `take`. It gets the address of frame 7, and one place is free again.

Every language has such a queue. In Python it's `queue.Queue(30)`, in Java `new ArrayBlockingQueue<>(30)`. In Go a channel made with room for 30 does it.

**The most dangerous line is the one without the 30.** `queue.Queue()` has no limit, and neither has Java's `new LinkedBlockingQueue<>()`, whose limit of 2,147,483,647 nobody reaches. Nothing ever blocks, no policy is ever asked, and the leftover 10 frames a second go into memory: 10 x 6.2 MB = 62 MB each second. 8 GB of free memory are used up after 8,000 / 62 = 129 seconds, and if the program dies then, the error points at whoever asked for memory last. [[1]](#r1)[[2]](#r2)

How the threads sleep and are woken, and why there are two conditions, is in [Condition Variables](../../synchronization-primitives/condition-variables/README.md#si-07).

<a id="bu-06"></a>
## `BU-06` Bursts vs Sustained Overload
<!-- Buffering |  | How many places a burst needs, and why no number is enough for a rate -->
The children tied their shoelaces, and the plate made up for it. Later they ate more slowly for good, and it couldn't. For a queue these are two different sums.

![Two curves over four seconds. The burst climbs to 25 of 30 places in half a second and falls back to 0 at three seconds. The lasting overload climbs slowly and stays at 30 from the third second on](./figures/fill.svg)

*Figure 9: The burst is much faster, and it fits. The overload is only 20 % above the encoder's rate, and it doesn't. Computed by [`frames.py`](./frames.py).*

- **Burst**: for 0.5 s come 100 frames a second, afterwards 40. In that half second (100 - 50) x 0.5 = 25 more come than go, and 25 of 30 places are used. Then the encoder is faster by 10 a second, so it needs 25 / 10 = 2.5 s to catch up. Nothing is lost.
- **Overload**: 60 come and 50 go, for good. 10 a second are left over, so 30 places last 30 / 10 = 3 s. Twice as many places last 6 s.

Exactly, counted frame by frame, the last place is first used by frame 176, at 2.92 s, and frame 182 at 3.02 s is the first that finds none. Of every 60 frames 10 are left over, that's one of six. So 30 places are used up after 30 x 6 = 180 frames, and two more have to be added. The rule for whole frames, for any two rates:

> first refused frame = ⌊places x in / (in - out)⌋ + 2 = ⌊30 x 60 / 10⌋ + 2 = 182

The brackets ⌊ ⌋ mean "rounded down". The 2 has two parts: the first frame goes straight into the encoder's hand, and the one after the last place is the one refused. It holds if the encoder takes the first frame at once and nobody is late. (In the kitchen number 11, the first after the children slowed down, lay on the plate for a minute. So only 1 is added there: 10 + ⌊5 x 1 / 0.5⌋ + 1 = 21, and 10 + 40 + 1 = 51 for the big plate.) `frames.py check` compares it with a simulation:

```text
$ python3 frames.py check
3600 pairs of rates, 144000 cases with 1 to 40 places: formula and simulation agree
60 in, 50 out, 30 places: frame 182 is the first to find it full with wait, newest and oldest
thin out from 24 on: frame 146 is the first one lost, and at most 25 of 30 places are ever used
thin out with 120 in and 50 out: frame 111 finds the queue full
```

**Size a queue by its burst**: (rate in - rate out) x length of the burst. If you can't name the burst, you don't have a queue size, only a number.

<a id="bu-07"></a>
## `BU-07` Queue Length vs Queue Age
<!-- Buffering |  | What the length tells you, and the three things that it hides -->
Magnus looks at the plate and sees five pancakes. Are the children slow, very slow, or gone? The number five is the same each time. A queue's length has three readings:

| Length over time | What it says |
|---|---|
| nearly always 0 | The consumer waits for the producer, as after the burst in Figure 9. For a camera that's healthy. If you want more to come out, the producer is the slow side |
| up, and back to 0 | Bursts, and the queue does its work |
| always at the limit | More comes than goes, or nobody takes anything. It doesn't say how bad it is |

At the limit the length is a constant, and a constant carries no news. Three other numbers do:

- **The age of the oldest item.** In a full queue where everybody waits their turn, age = places / rate out. That's 30 / 50 = 0.6 s with a healthy encoder. If the encoder falls to 5 frames a second, the length is still 30, and the age is 30 / 5 = 6 s. If it's dead, the age grows by a second each second. So put the alarm on the age. Why number, rate and time always hang together like this is [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md).
- **What was dropped**, as a counter that only grows. Its slope is the overload: 10 frames a second here.
- **How long the producer waited.** Under the policy "wait" nothing is ever dropped, and this is the only number that moves.

All items are somewhere, at every moment:

> offered = arrived + dropped + waiting

If the three don't add up, an item was lost where nobody counts. "Arrived" here means "taken out by the consumer". What happens to it in the consumer's hand is a story of its own ([Dead Consumers](#en-10)).

<a id="fq-08"></a>
## `FQ-08` Full Queue Policies
<!-- Full Queues | Four answers | Wait, drop the newest, drop the oldest, thin out: when each is right and when it loses -->
Which answer is right doesn't depend on the queue. It depends on what an item is worth later, and on whether the producer can stand still.

![A round stone funnel, wider than a car, lies in a lake near a footbridge. Its rim is just above the water, and grass grows inside](./figures/spillway.jpg)

*Figure 10: The overflow of Pontsticill Reservoir in Wales. When the lake reaches the rim of this funnel, the extra water runs down inside it. Somebody chose that height, and the way the water takes, when the lake was built and not on the day of the flood. Photo: Andy Dingley, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Bell-mouth_spillway,_Pontsticill_Reservoir.jpeg). Scaled down.*

| Policy | Right when | For example | It loses when |
|---|---|---|---|
| **Wait** (block) | each item counts, and the producer can stand still without harm | reading a file, copying a table, orders from another queue | the producer is a clock, a camera or a waiting customer, or the consumer is dead |
| **Drop the newest** | what's waiting is worth more than what comes | requests whose senders have waited already | the end of the story matters: the last lines before a crash are the newest |
| **Drop the oldest** | only the present counts | live picture, position on a map, temperature | the beginning matters: the first error, from which all others follow |
| **Thin out** | items aren't equally important, or half of them are enough | debug lines before warnings, every second frame | all are equal, or more comes than the thinning takes away |

The same Sunday from minute 1 to 40, with each of the four rules:

```text
$ python3 sunday.py
rule    made  eaten  dog  with blueberries  the dog's first ones  still on the plate
wait      30     25    0                 0  -                     26 27 28 29 30
newest    40     25   10                 4  21 23 25 27           32 34 36 38 40
oldest    40     25   10                 3  16 18 20 22           36 37 38 39 40
thin      40     25   11                 0  19 22 23 25           33 36 38 39
a plate for 5 is full for number 21, in minute 21
a plate for 20 is full for number 51, in minute 51, and the oldest one eaten is 40 minutes old
```

- **"Wait" makes only 30.** Nothing falls, because ten pancakes were never made. The loss has moved to the producer, and that's only good if it costs nothing there.
- **"Newest" and "oldest" lose the same number.** 40 came, 25 were eaten, 5 lie on the plate, so 10 are too many, whatever the rule. A policy doesn't choose how much is lost. It chooses what.
- **"Thin" loses one more, and none with blueberries.** It starts before the plate is full, and keeps the last place for what matters.

Thinning out alone isn't enough. If too many important items come, the queue gets full in spite of it, and one of the other three rules has to stand behind. With a camera of 120 frames a second and every second one left out, 60 still come and 50 go: `frames.py check` above names frame 111 as the first that finds the queue full.

The camera of an Android phone offers the choice by name. Its library CameraX has `STRATEGY_KEEP_ONLY_LATEST`, the default, which drops frames, and `STRATEGY_BLOCK_PRODUCER`, which keeps several and stops the camera when they're full. The second one is for a program that's faster than the camera on average. If it isn't, everything that's connected to the camera stands still, the preview on the screen too. [[3]](#r3) In GStreamer, a toolbox for sound and video, the `queue` waits unless you set its property `leaky`: `upstream` drops new items, `downstream` old ones. [[4]](#r4)

What to do before work even reaches the queue is [Load Shedding](../../../reliability-performance/resilience-patterns/load-shedding/README.md).

<a id="en-09"></a>
## `EN-09` Poison Pill vs Closing
<!-- The End | It's over | How one or many consumers learn that nothing comes any more -->
Pepijn sat at an empty plate and couldn't know that it was the last time. A consumer thread in the same position blocks in `take`, and the program never ends. There are two cures.

- **The raisin face** is called a **poison pill**: a special item that means "stop". It waits in the queue like all others, so it comes after the last real one. It needs one pill for each consumer. Or each consumer puts it back before leaving, and one pill is enough.
- **The sign on the door** is **closing**: the queue itself has a state "closed". `take` still hands out what's left, and then tells everybody that it's over, those who sleep in it too. `put` refuses from then on.

| | Pill | Closing |
|---|---|---|
| Consumers must be counted | yes, or passed on | no |
| Several producers | the last one that's done puts all of them | the last one that's done closes |
| A consumer that has died | its pill is left over. If one pill is passed on and dies in a hand, nobody else goes home | nothing to do |
| Works with every queue | yes | only if the queue can do it |
| A producer that blocks at a full queue | isn't woken | is woken and gets an error |

Python's queue can be closed since version 3.13: `q.shutdown()` lets the consumers empty it, and then `get` raises `ShutDown`. With `immediate=True` the rest is thrown away. [[1]](#r1) Java's blocking queues have no such call in their common interface, and its manual suggests pills. [[13]](#r13)

**Go is stricter.** In this language the queue is called a channel, and it has `close`. But a `put` into a closed channel ends the whole program with an error if nobody catches it, also a `put` that was waiting already. [[12]](#r12) So there only the producing side closes, after its last item. A consumer that gives up says so through a second channel, and the producer waits for whichever is ready first: room, or that message.

**Close after the last `put`, and wait for the consumers before you leave.** The usual order is: producers finish, queue closes, consumers empty it, the program waits until their threads have ended (the call for that is `join`). A program that ends without the last step loses what's still on the plate.

<a id="en-10"></a>
## `EN-10` Dead Consumers
<!-- The End |  | How a producer finds out that nobody eats any more, and how long that takes -->
The children ran into the garden, and Magnus waited politely. In a program it goes like this: the encoder meets a broken frame, an error ends its thread, and the rest of the program lives on. The queue fills up. The camera blocks in `put` for good. There's no error message at the camera, no load on the processor, and the last line in the log is hours old.

The core of [`build/break.py`](./build/break.py) lets the only child die of its third pancake. First nobody says anything:

```text
$ python3 break.py silent
the child: number 3 has a hair in it
after 2 s Magnus still waits: 5 on the plate, no error, no work
```

**First cure: whoever leaves says so.** The consumer closes the queue in a `finally` block. That's a piece of code that runs at the end in any case, after an error too. The waiting producer is woken at once and gets an error:

```text
$ python3 break.py goodbye
the child: number 3 has a hair in it
Magnus learns it: the plate is closed
```

**Second cure: nobody waits without a limit.** `put` gives up after a time that you choose. Here it's 0.5 s, counted from the moment when the plate is full:

```text
$ python3 break.py deadline
the child: number 3 has a hair in it
Magnus learns it: no room for 9 within 0.5 s
```

- The first cure is faster, but a consumer can only say goodbye if its code still runs. A killed process, or a thread that hangs in an endless loop, says nothing. Only the limit finds those.
- **How long does it take in all?** The time to fill the free places plus the limit. For the camera and an empty queue that's 30 / 60 + 0.5 = 1 s at the latest. A producer that makes one item a minute needs half an hour to fill 30 places. There the age of the oldest item is the faster alarm.
- The limit has to be longer than the longest honest wait. A place gets free every 20 ms, so 0.5 s is 25 times the normal wait. If the encoder now and then rests for a second, 0.5 s raises a false alarm.
- With several consumers the first that dies doesn't close the queue, or the healthy ones lose their work. The last one does (exercise 4).

**And the item in the dead hand?** It's no longer in the queue and never arrived. If the consumer takes it out first and works afterwards, a crash loses it: **at most once**. If it takes it out only after the work, a crash means that somebody does the work again: **at least once**. For a frame the first is fine. For an order you want the second, and work that may be done twice. [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md) shows how that works between computers.

You now know the rules. But what exactly happens at the moment when frame 182 stands before a full queue, and is the picture really fresher if the oldest one goes?

# Level 3: Under the hood
The same pipeline with its real times, its bytes, and the places where it breaks.

<a id="sm-11"></a>
## `SM-11` Frame 182 in Slow Motion
<!-- Slow Motion | 50 milliseconds | What each of the four rules does with the same frame at the same moment -->
Number 21 stood before a full plate. Here it's frame 182, and it has 3.3 milliseconds until the next place gets free.

![Slow motion in eight steps. Frame 180 and 181 get the last place, frame 182 finds none. Then each rule in turn: the camera holds 182, 182 falls, 152 falls, or the thinning began long before](./figures/slow-frame.svg)

*Figure 11: The first four pictures are the same for "wait", "newest" and "oldest". Only then the rule is asked, for the first time in three seconds. Times from `frames.py steps`.*

```text
$ python3 frames.py steps
frame 176 fills the last place for the first time, at 2916.7 ms
 2983.3 ms   frame 180 gets a place      waiting: 151 to 180, 30 of 30
 3000.0 ms   the encoder takes 151       waiting: 152 to 180, 29 of 30
 3000.0 ms   frame 181 gets a place      waiting: 152 to 181, 30 of 30
 3016.7 ms   frame 182 finds no place    waiting: 152 to 181, 30 of 30
 3020.0 ms   the encoder takes 152       waiting: 153 to 181, 29 of 30
 3033.3 ms   frame 183 gets a place      waiting: 153 to 183, 30 of 30
```

Magnus chose by blueberries. Frames are all alike, so the camera's version of "thin out" simply refuses every second new one while 24 or more wait. After each refusal the queue falls below 24 for a moment and the rule rests. So in the long run it takes only as many as it must: one of six.

At 3,000 ms two things happen at the same moment. This model lets the encoder take first. The other way round, frame 181 would already be refused.

| Rule | What happens to frame 182 at 3,016.7 ms | What the encoder gets at 3,020 ms | From then on |
|---|---|---|---|
| Wait | The camera thread sleeps with it for 3.3 ms, then it gets the place | 152 | The camera makes only 50 a second, one every 20 ms |
| Drop the newest | falls | 152 | One of six new frames falls |
| Drop the oldest | gets the place at the end, 152 falls | 153 | One of six waiting frames falls |
| Thin out: from 24 on every second one | gets a place. Frame 146 was the first that was refused, and with 153, 159, 165, 171 and 177 only 25 places are in use | 154 | One of six new frames is refused, but at most 25 places are ever used |

**"Wait" isn't free of loss for a camera.** In 60 seconds it makes 3,031 frames instead of 3,600. The other 569 never existed, so no counter shows them. The film has a gap in each case, and with "wait" only the camera's own clock can tell.

<a id="sm-12"></a>
## `SM-12` The Ring in Bytes & Who Owns a Frame
<!-- Slow Motion |  | 128 bytes for 30 places, why full and empty look alike, and who may touch 6 MB -->
Nobody moves pancakes along in memory. The queue is a **ring**: 30 fixed places, one number that says how many were ever written, and one that says how many were ever taken. The remainder after dividing by 30 gives the place.

![Two rings with 30 places. Before frame 180 one place is free, place 29. After it both arrows, next write and next read, point at place 0](./figures/ring.svg)

*Figure 12: After frame 180 the next write and the next read are at the same place. In an empty ring it's the same. Only the two counts tell them apart: 180 - 150 = 30 is full, 150 - 150 = 0 is empty.*

The program [`ring.py`](./ring.py) stores it like this: 4 bytes `written`, 4 bytes `taken`, then 30 times 4 bytes with the number of a frame, together 8 + 120 = 128 bytes. The smallest byte of each number comes first. Three of its eight lines:

```text
$ python3 ring.py
before frame 180: written 179, taken 150, waiting 29, next write at place 29, next read at place 0
  00  b3 00 00 00 96 00 00 00 97 00 00 00 98 00 00 00
  10  99 00 00 00 9a 00 00 00 9b 00 00 00 9c 00 00 00
  70  b1 00 00 00 b2 00 00 00 b3 00 00 00 96 00 00 00
after frame 180 : written 180, taken 150, waiting 30, next write at place 0, next read at place 0
  00  b4 00 00 00 96 00 00 00 97 00 00 00 98 00 00 00
  10  99 00 00 00 9a 00 00 00 9b 00 00 00 9c 00 00 00
  70  b1 00 00 00 b2 00 00 00 b3 00 00 00 b4 00 00 00
```

- Byte `00`: `b3` is 179, and it becomes `b4`, 180. Byte `04`: `96` is 150, taken so far.
- Byte `08`: place 0 holds `97`, frame 151, the oldest that waits.
- Byte `7c`: place 29 holds `96`, the old frame 150. It was taken long ago, and nobody has wiped it out. Then `b4` is written over it. "Take" only moves a number.
- **The limit of this small ring**: at 60 frames a second a count of 4 bytes is used up after 2^32 / 60 seconds, that's 2.3 years. Then it would start at 0 again, and because 2^32 can't be divided by 30, the next place would jump from 15 to 0 and hit frames that still wait. Real rings use counts of 8 bytes, or a power of two as their size, such as 32.

A real queue has the address of a frame in each place, 8 bytes, and not the 6.2 MB. That makes it fast, and it makes a rule necessary: **whoever has put a frame doesn't touch it any more.** If the camera fills the same 6.2 MB again for the next picture, the encoder reads the upper half of one frame and the lower half of another, and no lock of the queue helps, because it only guards the ring. Three designs keep the rule:

| Design | What it costs | Who does it |
|---|---|---|
| New memory for each frame | 373 MB of fresh memory a second (60 x 6.2 MB) | simple programs |
| A fixed set that goes round: free frames come back through a second queue | at least 32 frames, 199 MB: 30 waiting, one with the camera, one with the encoder | cameras, sound cards |
| A finished copy before `put` | the copy | Logback, which turns the message into fixed text first, because the objects in it may change |

<a id="ru-13"></a>
## `RU-13` Age at the Exit
<!-- The Rules Measured | What comes out | Why dropping the oldest hardly helps a live picture, and what does -->
Whoever watches live wants a fresh picture, so "drop the oldest" sounds right. With 30 places it brings a tenth of a second.

![Bars with the greatest age of a frame when it reaches the encoder. With 30 places 603, 600, 500 and 483 milliseconds, with one place 20 and 17](./figures/ages.svg)

*Figure 13: The rule changes the age a little, the number of places changes it by a factor of 30. Computed by [`frames.py`](./frames.py).*

```text
$ python3 frames.py rules
60 seconds with 60 frames/s in and 50/s out
rule    places   made  encoded  lost  age when it's encoded (last 10 s)
wait        30   3031     3000     0   603 to 603 ms
newest      30   3600     3000   570   587 to 600 ms
oldest      30   3600     3000   570   487 to 500 ms
thin        30   3600     3000   576   470 to 483 ms
newest       1   3600     3000   599     7 to  20 ms
oldest       1   3600     3000   599     3 to  17 ms
```

- **Drop the newest**: a frame that gets the last place has 30 turns of 20 ms before it, 30 x 20 = 600 ms.
- **Drop the oldest**: the 30 that wait are the last 30 that came, and they came 16.7 ms apart. The oldest of them is 30 x 16.7 = 500 ms old.
- **One place, drop the oldest**: the encoder gets the frame that came last. It's never older than one interval of the camera, 16.7 ms.
- **One place, drop the newest**: the encoder gets the first frame that came after its last visit, and that one can be up to 20 ms old.
- **All four rules** deliver the same 3,000 frames in 60 seconds. The encoder is the narrow place, and no rule makes it wider.

So for a live picture the answer is "drop the oldest" **and** room for one. That's what `KEEP_ONLY_LATEST` means. The price: with one place there's nothing left to make up for a pause, and each hiccup of the encoder costs frames that 30 places would have saved.

<a id="ru-14"></a>
## `RU-14` Logback's Two Rules
<!-- The Rules Measured |  | How a widely used Java library thins out at 80 %, and what it does at 100 % -->
Magnus kept the last place for blueberries. Logback, a library with which Java programs write their logs, does the same with its `AsyncAppender`: the threads of the program put their lines into a queue, one thread writes them out. This is the heart of it, in version 1.5.18: [[5]](#r5)

```java
protected void append(E eventObject) {
    if (isQueueBelowDiscardingThreshold() && isDiscardable(eventObject)) {
        return;
    }
    preprocess(eventObject);
    put(eventObject);
}
```

The queue has 256 places, and the threshold is a fifth of that, 256 / 5 = 51. If fewer than 51 are free, so from 206 waiting lines on, everything discardable is thrown away. That's each line of the levels TRACE, DEBUG and INFO. [[5]](#r5)[[6]](#r6) Three things in it surprise people:

- **INFO lines vanish while the queue still has room**, and nobody counts them in this method. "It isn't in the log, so it didn't happen" is wrong under load.
- **Behind the first rule stands a second one**: WARN and ERROR go on to `put`. If the queue is really full, `put` blocks, unless `neverBlock` is set, and it isn't by default. So a stalled disk stops a program that writes many errors.
- **At the end it waits for one second.** `stop` gives the writing thread 1,000 ms to empty the queue. What's left after that may be discarded, and a warning with the number goes to Logback's own status.

<a id="th-15"></a>
## `TH-15` Batching
<!-- Throughput | Bundles and stages | What 10 or 100 items at a time gain, what they cost in time, and when they bring nothing -->
A waiter carries four plates at once, because the walk costs the same. For a queue the walk is the lock, the call and now and then waking a thread.

```text
$ python3 batch.py
Python 3.15.3, 50,000 items, room for 1,000, best of 40 rounds
              items at a time   ns per item   items per second
two threads                 1          1073         0.9 million
two threads                10           148         6.8 million
two threads               100            54        18.6 million
one thread                  1          1020         1.0 million
one thread                 10           134         7.4 million
one thread                100            44        22.5 million
```

![Bars with the time per item. One at a time costs more than ten times as much as a hundred at a time, with two threads as well as with one](./figures/batch.svg)

*Figure 14: Most of the price is paid per call and not per item. Measured by [`batch.py`](./batch.py) on an Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz.*

Two threads hand over a single item in 1,073 ns, and in bundles of 100 an item costs 54 ns. The row "one thread" is the control: nobody sleeps, nobody is woken, and a single item still costs 1,020 ns. So in this measurement most of the price is the call itself, not the waking.

- **When it helps**: many small items, such as log lines or numbers.
- **When it brings nothing**: our camera. A frame costs 20 ms of encoding, and the handing over about 0.001 ms. Whoever saves all of that saves 0.005 %.
- **What it costs**: waiting until the bundle is full. At 60 a second the first of 10 frames waits for nine others, 9 x 16.7 = 150 ms, and the first of 100 waits for 1.65 s. If nothing more comes, a half-full bundle lies there forever.

**The cure for the waiting is not to wait**: take one item, blocking, and then whatever else is there. With little work a bundle has one item and goes at once, under load the bundles grow by themselves. Logback's writing thread does exactly that: `take()`, then `drainTo(elements)`, then it writes them all. [[5]](#r5) If a bundle is lost in a crash, more is lost at once.

<a id="th-16"></a>
## `TH-16` Pressure Travels Backwards
<!-- Throughput |  | A slow last stage stops the first one, and the queues fill up from the back -->
Now the encoder hands its finished frames on, to an uploader with a slow line: 25 a second. Between them lies a second queue with 30 places. All of them use the rule "wait".

![Two curves. The queue before the uploader is full after 1.2 seconds, the queue before the encoder after 1.72](./figures/stages.svg)

*Figure 15: The queue in front of the slow stage fills first, and only then the one before it. Computed by `frames.py stages`.*

```text
$ python3 frames.py stages
the queue before the uploader is full after 1.20 s
the queue before the encoder is full after 1.72 s
second 1: the camera makes 60 frames
second 2: the camera makes 51 frames
second 3: the camera makes 25 frames
second 6: the camera makes 25 frames
```

By hand:
1. The encoder delivers 50, the uploader takes 25. The last queue is full after 30 / (50 - 25) = 1.2 s.
2. Up to then (60 - 50) x 1.2 = 12 frames have gathered before the encoder.
3. Now the encoder blocks in its own `put` and does only 25 a second. The 18 free places before it fill at 60 - 25 = 35 a second: 18 / 35 = 0.51 s, so the camera stands after 1.71 s. The program counts whole frames and says 1.72.

This is called **backpressure**: "slower, please" goes from stage to stage without a message, only by waiting. Three things follow from it.

- **Search for the slow stage from the front**: queues in front of it are full, those behind it are nearly empty. The culprit stands between the last full and the first empty one.
- **One stage that drops breaks the chain.** If the encoder throws away what the uploader can't take, the camera never notices, and the encoder works for the bin. If something has to be dropped, drop it before the work, at the first queue. For film there's a second reason. In the format VP8, for example, most frames build on those before them, so after a missing one nothing can be decoded correctly until the next complete picture, a "key frame". [[14]](#r14)
- **The pressure needs an end that can wait.** A file can, a camera can't. There the first queue needs one of the other rules.

The same between two computers, where the receiver says how much still fits, is [Flow Control](../../../networking/tcp/flow-control/README.md).

<a id="th-17"></a>
## `TH-17` Several Encoders & Their Order
<!-- Throughput |  | Why two consumers mix up the frames, and why dropped ones have to be reported -->
Two encoders of 50 a second would be enough for the camera. But frame 8 may need less time than frame 7, and then it's finished first. A film in the wrong order is broken. (This works if each frame is packed on its own, like a series of photos. Where a frame builds on the one before, whole groups of frames are dealt out instead, and the rest stays the same.)

**The cure is a number and a waiting room.** The camera numbers the frames, and behind the encoders a sorter holds back what comes too early. It's called a **reorder buffer**. Exercise 3 builds one in 20 lines.

**It gets along badly with dropping.** If frame 4 fell from the queue, the sorter waits for it for good, and 5, 6 and all others pile up behind the gap. There are two ways out:

| | The sorter sees | Good | Bad |
|---|---|---|---|
| Number the frames when they **leave** the queue | 1 2 3 4 5, never a gap | nothing to report | the number no longer says when the frame was made, so it needs a time as well |
| Number them in the camera, and **report** each drop | 1 2 3, "4 won't come", 5 | the number stays the true position in the film | one forgotten report stops everything |

If only the order per customer or per film matters, give each consumer its own queue, and always the same films to the same one. Then nothing has to be sorted, but a consumer can be idle while its neighbor drowns.

<a id="sd-18"></a>
## `SD-18` Shutdown Order
<!-- Shutting Down | Who leaves last | Five endings tried with 1 to 8 consumers, and the order with two stages -->
"Put a face into the last pancake" sounds easy. [`ending.py`](./ending.py) tries it with one to eight children:

```text
$ python3 ending.py
closed by the cook           1000 rounds: every pancake eaten once, every child went home
closed with 0 to 5 left over each of them is still given out
one face for each child      1000 rounds: every pancake eaten once, every child went home
one face, put back each time 1 to 8 children: every child went home, one face stays behind
one face, kept               8 children: 1 went home, 7 sit there for good
two cooks with their faces   eaten: M1 M2, left on the plate: P1 P2 P3
```

- **The second line lays out its case itself.** Threads that run freely hardly ever leave exactly one pancake at the moment of closing. A version of `close` that lost the last one only then passed all 1,000 rounds of the first line. So this test puts 0 to 5 on the plate, closes it, and only then lets a child come.
- **One face that's kept** sends one of eight home. The others sleep at an empty plate.
- **Two cooks are the mean case.** Magnus was done first and put his two faces. Both children went home, and the second cook's three pancakes stayed. Each cook had done it right. The rule has to be: **the last producer** gives the signal. So they count themselves: each one subtracts 1 when it's done, under a lock, and whoever reaches 0 closes the queue.
- **One face that's put back** leaves one behind at the end. If the queue is used again, it's poisoned.

With stages in a row the closing goes from front to back, and each stage closes only its **own** exit:
1. The camera stops and closes the first queue.
2. The encoder empties it, puts its last frame into the second queue, and then closes that one.
3. The uploader empties the second queue and ends.
4. The program waits for all three and ends as well.

If somebody closes both queues at once, the encoder still has a frame in its hand and stands at a closed queue. With several encoders step 2 needs the same counting as with the cooks: the last one closes.

<a id="rc-19"></a>
## `RC-19` Amazon ECS, June 25, 2025
<!-- Real Cases | A default and a dead server | How a default changed from "wait" to "drop" for everybody who had chosen nothing -->
Amazon ECS is a service that runs programs for customers. What a program prints, it can send on to a log service, for instance CloudWatch. Between the two lies a decision that many customers had never made.

**What can happen.** This case is a changed default and not an outage: AWS names no customer and no day. Its article describes the danger. If the logs can't be sent, a program that prints a line blocks in that call. That may keep it from working, and then the health check can fail and the program is stopped. [[7]](#r7) So a shop could stop selling because its diary can't be sent.

**What's behind it.** The option `mode` has two values. In `blocking` the producer waits. In `non-blocking` the lines go into a buffer in memory, and once it's full, further lines are lost. Whoever set nothing had `blocking`. [[7]](#r7)[[8]](#r8)

**What was changed.** On April 17, 2025, came a setting with which each customer chooses the default for their account. [[9]](#r9) On June 25, 2025, AWS turned the default round, "to prioritize task availability over logging". [[8]](#r8)

| Nothing set | Until June 25, 2025 | Since then |
|---|---|---|
| Log service can't be reached | The program blocks when it prints | The program goes on |
| Lines | none lost while it waits | lost as soon as the buffer is full |
| Policy in the words of this page | wait | drop the newest |

So this is how you say what you want, instead of living with a default:

```json
"logConfiguration": {
  "logDriver": "awslogs",
  "options": {
    "awslogs-group": "/shop/web",
    "awslogs-region": "eu-west-1",
    "awslogs-stream-prefix": "web",
    "mode": "non-blocking",
    "max-buffer-size": "25m"
  }
}
```

`max-buffer-size` is the capacity, and its default in ECS is `10m` today. [[8]](#r8) AWS tested sizes: with 4 MB or more it saw no loss up to 2 MB of log lines a second, with 25 MB or more up to 5 MB a second. That was with a healthy log service. [[7]](#r7) For an outage you have to calculate yourself: a program that writes 100 KB a second fills 10 MB in 100 seconds. If the outage lasts ten minutes, 60 MB come, and about 50 of them are gone.

**The accident next to it**: with this driver nobody counts the dog's share. The article says that there's neither a log line nor a metric when lines are lost. [[7]](#r7) And whoever must be able to prove each transaction needs `blocking`, set by hand, since the default no longer does it.

In the kitchen: until June Magnus stopped cooking when the plate was full. Since then the dog gets what doesn't fit, and nobody tells you how much that was.

<a id="rc-20"></a>
## `RC-20` Bitbucket, January 5, 2012
<!-- Real Cases |  | One dead log server, and nearly everything that wrote to it stood still -->
Bitbucket stores the source code of other people's programs. In January 2012 it was down, and its report is one of the clearest about a consumer that died. [[10]](#r10)

**What people saw.** The systems became unresponsive: Bitbucket's own programs and, in the words of the report, almost every other piece of the technology stack. How long it lasted isn't in the report.

**What happened inside.**

```mermaid
sequenceDiagram
  participant R as logrotate
  participant L as Central rsyslogd
  participant A as All applications
  A->>L: log lines over TCP
  R->>L: 04:05:04 HUP, start afresh
  Note over L: stops completely<br/>and doesn't come back
  A-xL: log lines
  Note over A: block while logging,<br/>systems unresponsive
```

*Figure 16: The consumer died during a nightly routine. The producers did nothing but wait politely.*

1. Every night a job renames the log files and tells the log server `rsyslogd` to start afresh. On January 5 at 04:05:04 it stopped and didn't come up again. The team suspected a known bug in version 4.6.2.
2. That alone, they write, they wouldn't have expected to be much of a problem.
3. But all machines sent their lines with this setting:

```
*.* @@syslog.private.bitbucket.org
```

**The cause was one character.** Two `@` mean TCP, one would have meant UDP. TCP delivers in order and holds back the sender while nobody takes anything. UDP sends and forgets. So the `@@` was a policy, "wait", and nobody had read it as one. The weakness had been there for over a year, and shortly before the team had begun to log much more.

**What was changed**: the setting by which `rsyslogd` restarted itself completely every night was switched off, a watchdog now starts it again after a crash, and the lines go over UDP instead of TCP. [[10]](#r10) That's the policy "drop the newest", and its price is on this page as well: from then on lines can get lost without anybody noticing.

PostgreSQL knows the same with a queue inside one computer. In 2017 David Pacheco reported a server whose log process had apparently died of a lack of memory. The main process wanted to log something and blocked on the pipe to the dead one, probably because it was full. New connections hung for hours. The main process was also the only one that could have started the log process again. [[11]](#r11)

In the kitchen: the children had left at five past four in the morning, and every cook in the house stood there with a full pan.

What would you have to build so that neither of the two can happen to you?

# Build your own
A plate with room for five, in four steps and about 160 lines. It needs Python 3.9 or later and nothing else. Each step is a file that imports the one before it, so put them all into one folder.

<a id="by-21"></a>
## `BY-21` A Plate in Four Steps
<!-- Build Your Own | From the plate to the pipeline | Waiting, four rules, closing, two stages -->
**Step 1: wait.** A row, a limit, one lock and two conditions. The cook waits for `space`, the children for `goods`.

```python
# Step 1: a plate with room for five. When it's full the cook waits, when it's empty the child waits.
from collections import deque
from threading import Condition, Lock, Thread

class Plate:
    def __init__(self, room):
        self.room, self.row = room, deque()
        self.lock = Lock()
        self.goods = Condition(self.lock)       # whoever is hungry waits here
        self.space = Condition(self.lock)       # the cook waits here

    def put(self, item):
        with self.lock:
            while len(self.row) == self.room:
                self.space.wait()
            self.row.append(item)
            self.goods.notify()

    def take(self):
        with self.lock:
            while not self.row:
                self.goods.wait()
            item = self.row.popleft()
            self.space.notify()
            return item

if __name__ == "__main__":
    plate = Plate(5)
    cook = Thread(target=lambda: [plate.put(n) for n in range(1, 21)])
    cook.start()
    eaten = [plate.take() for _ in range(20)]
    cook.join()
    print("eaten:", *eaten)
    print("left on the plate:", len(plate.row))
```

```text
$ python3 step1.py
eaten: 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
left on the plate: 0
```

Twenty pancakes went over a plate for five, in their order. `while` and not `if`: between the call and the waking somebody else may have taken the place, so whoever wakes up looks again ([more](../../synchronization-primitives/condition-variables/README.md#wa-05)).

**Step 2: the four rules.** The rule becomes a setting. An unknown one is refused at once, not on the day when the plate is full. And the dog gets a list, so nothing disappears uncounted.

```python
# Step 2: the rule for a full plate becomes a setting, and whatever falls is counted.
from step1 import Plate

RULES = ("wait", "newest", "oldest", "thin")

class RulePlate(Plate):
    def __init__(self, room, rule, mark=4):
        if rule not in RULES:
            raise ValueError(f"unknown rule {rule!r}, choose one of {RULES}")
        super().__init__(room)
        self.rule, self.mark = rule, mark
        self.offered = self.eaten = 0
        self.dog = []                           # everything that fell, in order

    def put(self, item, dear=False):
        with self.lock:
            while self.rule == "wait" and len(self.row) == self.room:
                self.space.wait()
            self.place(item, dear)

    def place(self, item, dear):                # whoever calls this holds the lock
        self.offered += 1
        full = len(self.row) == self.room
        if full and self.rule == "oldest":
            self.dog.append(self.row.popleft())
        elif full or (self.rule == "thin" and not dear and len(self.row) >= self.mark):
            self.dog.append(item)
            return
        self.row.append(item)
        self.goods.notify()

    def take(self):
        with self.lock:
            while not self.row:
                self.goods.wait()
            self.eaten += 1
            self.space.notify()
            return self.row.popleft()

if __name__ == "__main__":
    for rule in RULES[1:]:
        plate = RulePlate(5, rule)
        for n in range(1, 8):                   # seven pancakes, nobody eats
            plate.put(n, dear=n % 3 == 0)       # every third one has blueberries
        assert plate.offered == plate.eaten + len(plate.dog) + len(plate.row) == 7
        print(f"{rule:6}  on the plate: {list(plate.row)}   for the dog: {plate.dog}")
```

```text
$ python3 step2.py
newest  on the plate: [1, 2, 3, 4, 5]   for the dog: [6, 7]
oldest  on the plate: [3, 4, 5, 6, 7]   for the dog: [1, 2]
thin    on the plate: [1, 2, 3, 4, 6]   for the dog: [5, 7]
```

Seven pancakes, no child, two too many each time. Number 6 has blueberries, so "thin" keeps the last place for it. The `assert` is the equation from [Queue Length vs Queue Age](#bu-07).

**Step 3: closing.** `close` wakes everybody, sleeping children and a waiting cook. `take` gives out what's left before it says that it's over. With `__iter__` a child is a simple `for` loop.

```python
# Step 3: "nothing comes after this" is a state of the plate, so every child learns it.
import sys
from threading import Thread
from step2 import RulePlate

class Closed(Exception):
    pass

class ClosingPlate(RulePlate):
    closed = False

    def close(self):
        with self.lock:
            self.closed = True
            self.goods.notify_all()             # every child looks again
            self.space.notify_all()             # and so does a waiting cook

    def put(self, item, dear=False):
        with self.lock:
            while self.rule == "wait" and len(self.row) == self.room and not self.closed:
                self.space.wait()
            if self.closed:
                raise Closed("the plate is closed")
            self.place(item, dear)

    def take(self):
        with self.lock:
            while not self.row and not self.closed:
                self.goods.wait()
            if not self.row:
                raise Closed("nothing comes after this")
            self.eaten += 1
            self.space.notify()
            return self.row.popleft()

    def __iter__(self):                         # for pancake in plate: ...
        while True:
            try:
                yield self.take()
            except Closed:
                return

def breakfast(children, pancakes=100):
    plate, stomachs, home = ClosingPlate(5, "wait"), [[] for _ in range(children)], []

    def child(n):
        for pancake in plate:
            stomachs[n].append(pancake)
        home.append(n)
    crowd = [Thread(target=child, args=(n,)) for n in range(children)]
    for c in crowd:
        c.start()
    for n in range(1, pancakes + 1):
        plate.put(n)
    plate.close()                               # after the last one, never before
    for c in crowd:
        c.join()
    return sorted(sum(stomachs, [])) == list(range(1, pancakes + 1)), len(home)

if __name__ == "__main__":
    if sys.argv[1:] not in [[str(n)] for n in range(1, 9)]:
        raise SystemExit("how many children? python3 step3.py 1 to 8")
    children = int(sys.argv[1])
    all_eaten, home = breakfast(children)
    print(f"{children} children, 100 pancakes, each eaten exactly once: {all_eaten}")
    print(f"children who learned that it's over: {home}")
```

```text
$ python3 step3.py 8
8 children, 100 pancakes, each eaten exactly once: True
children who learned that it's over: 8
```

Eight children, and nobody had to count faces.

**Step 4: two stages.** Oriane puts jam on, Pepijn eats, and at first he isn't hungry. The main program looks once every millisecond whether everybody stands still, and then counts where all the pancakes are. They always end up in the same places, however the threads take turns, so the numbers are the same in every run.

```python
# Step 4: two plates in a row. Oriane puts jam on, Pepijn eats, and at first he doesn't.
from threading import Event, Thread
from time import sleep
from step3 import ClosingPlate

plain, jam = ClosingPlate(5, "wait"), ClosingPlate(5, "wait")
hungry, held, eaten = Event(), [], []

def magnus():
    for n in range(1, 31):
        held.append(n)                          # out of the pan, in his hand
        plain.put(n)
    plain.close()

def oriane():
    for n in plain:
        jam.put(f"{n}+jam")
    jam.close()                                 # only now: her own last one is on the plate

def pepijn():
    hungry.wait()
    for n in jam:
        eaten.append(n)

def stands_still():
    """Both plates are full, and Magnus and Oriane each wait with one in the hand."""
    with plain.lock, jam.lock:
        return (len(plain.row) == len(jam.row) == 5
                and plain.offered == jam.offered + len(plain.row) + 1 and len(held) == plain.offered + 1)

crowd = [Thread(target=who) for who in (magnus, oriane, pepijn)]
for t in crowd:
    t.start()
while not stands_still():
    sleep(0.001)                                # look again in a millisecond
print("Pepijn isn't hungry yet")
print(f"  plate with jam: {len(jam.row)}   Oriane's hand: 1   plain plate: {len(plain.row)}   Magnus's hand: 1")
print(f"  made: {len(held)} of 30, then everybody stands still")
hungry.set()
for t in crowd:
    t.join()
print(f"Pepijn eats: {len(eaten)} arrived, the last one is {eaten[-1]}")
```

```text
$ python3 step4.py
Pepijn isn't hungry yet
  plate with jam: 5   Oriane's hand: 1   plain plate: 5   Magnus's hand: 1
  made: 12 of 30, then everybody stands still
Pepijn eats: 30 arrived, the last one is 30+jam
```

Magnus made 12 and then stood still, although nobody had told him anything: 5 + 1 + 5 + 1. That's the pressure that travels backwards, and also a sum worth knowing: **a pipeline holds all its places plus one item in each hand**. In a crash that's how much is on the way.

<a id="by-22"></a>
## `BY-22` Break It: The Child in the Garden
<!-- Build Your Own |  | A consumer dies in three ways, and you see what the producer learns -->
You've seen the three outputs in [Dead Consumers](#en-10). This is the core of [`build/break.py`](./build/break.py), with the two cures in it:

```python
class PatientPlate(ClosingPlate):
    def put_within(self, item, seconds):
        end = time.monotonic() + seconds
        with self.lock:
            while len(self.row) == self.room and not self.closed:
                if not self.space.wait(max(0, end - time.monotonic())) and time.monotonic() >= end:
                    raise Late(f"no room for {item} within {seconds} s")
        self.put(item)                          # one cook only: nobody else can take the place

plate, told, learned = PatientPlate(5, "wait"), [], []

def child(says_goodbye, picky=True, pause=0):
    try:
        for pancake in plate:
            if picky and pancake == 3:
                raise ValueError("number 3 has a hair in it")
            time.sleep(pause)
    except ValueError as error:
        told.append(str(error))                 # a thread's error ends the thread, not the program
    finally:
        if says_goodbye:
            plate.close()
```

Now the opposite mistake. This child is healthy and needs 0.03 s for each pancake. Magnus tries two limits:

```text
$ python3 break.py healthy
limit 0.5 s: all 20 placed
limit 0.003 s: Magnus gives up, and the child is sitting there
```

A limit that's shorter than an honest wait is an alarm that nobody believes any more.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Four tasks, from a missing number to a table that empties slowly -->
**1. The missing three.** A counter says: 1,000 frames offered, 930 written to the file, 40 dropped, 27 waiting. How many are missing, and where are they in a program with three encoders?

<details><summary>Answer</summary>

1,000 - 930 - 40 - 27 = 3. Each of the three encoders has one in its hand. They were taken out but aren't in the file yet. That's no mistake, as long as the number never gets larger than the number of encoders. If it does, frames are lost in dead hands, and each dead one adds one for good.

</details>

**2. A burst.** For 1.5 seconds 90 items a second come, 50 go. How many places do you need, and how long does the queue take to empty if 40 a second come afterwards? What if it's 50? Write two functions.

<details><summary>Answer</summary>

(90 - 50) x 1.5 = 60 places, and 60 / (50 - 40) = 6 seconds. With 50 it never gets empty, and dividing by zero is what the function has to refuse:

```python
# Exercise 2: how many places does a burst need, and how long until the queue is empty again?
def places(rate_in, rate_out, seconds):
    return max(0, (rate_in - rate_out) * seconds)

def drain(waiting, rate_in, rate_out):
    if rate_in >= rate_out:
        raise ValueError("it never drains: as much comes in as goes out")
    return waiting / (rate_out - rate_in)

need = places(90, 50, 1.5)
print(f"a burst of 90/s for 1.5 s needs {need:.0f} places")
print(f"and with 40/s afterwards it's gone in {drain(need, 40, 50):.0f} s")
try:
    drain(need, 50, 50)
except ValueError as error:
    print("with 50/s afterwards:", error)
```

```text
$ python3 exercise2.py
a burst of 90/s for 1.5 s needs 60 places
and with 40/s afterwards it's gone in 6 s
with 50/s afterwards: it never drains: as much comes in as goes out
```

</details>

**3. The sorter.** Three children put jam on, and the pancakes come back mixed up. Write a class that gives them out in the order of their numbers, and that gets over a dropped one.

<details><summary>Answer</summary>

The core of [`build/exercise3.py`](./build/exercise3.py):

```python
class Sorter:
    """Holds back whatever comes too early. A gap has to be reported, or everything behind it waits for good."""
    def __init__(self):
        self.next, self.early = 1, {}

    def arrive(self, number, item):             # item None: this one was dropped
        if number < self.next or number in self.early:
            raise ValueError(f"number {number} came twice")
        self.early[number] = item
        ready = []
        while self.next in self.early:
            item = self.early.pop(self.next)
            self.next += 1
            if item is not None:
                ready.append(item)
        return ready
```

```text
$ python3 exercise3.py
in: 2          out: -          held back: [2]
in: 3          out: -          held back: [2, 3]
in: 1          out: p1 p2 p3   held back: []
in: 5          out: -          held back: [5]
in: 6          out: -          held back: [5, 6]
in: 4 dropped  out: p5 p6      held back: []
```

Take out the report about number 4, and 5 and 6 stay inside for good.

</details>

**4. The table empties slowly.** Three children eat from one plate. One dies of number 7, then in a second run all three die, of 7, 11 and 15. The cook should go on in the first case and learn it in the second, and no pancake may be missing without a record.

<details><summary>Answer</summary>

Whoever leaves subtracts 1, and only the last one closes the plate. The pancake in the hand is written down. The core of [`build/exercise4.py`](./build/exercise4.py):

```python
def child(allergic_to):
    in_hand = None
    try:
        for in_hand in plate:
            if in_hand in allergic_to:
                raise ValueError(in_hand)
            with lock:
                eaten.append(in_hand)
    except ValueError:
        lost.append(in_hand)                    # taken, not eaten: put it back, or write it down
    finally:
        with lock:
            at_table[0] -= 1
            last = at_table[0] == 0
        if last:
            plate.close()
```

```text
$ python3 exercise4.py
1 of 3 children leave: all 40 placed. In a dead hand: [7]
3 of 3 children leave: Magnus learns that nobody is left. In a dead hand: [7, 11, 15]
```

</details>

The other programs of this page: [`frames.py`](./frames.py) with `steps`, `rules`, `burst`, `stages` or `check` for the camera, [`ring.py`](./ring.py) for the bytes, [`ending.py`](./ending.py) for the endings, [`batch.py`](./batch.py) for the measurement, and [`build/sunday.py`](./build/sunday.py) for the kitchen.

# Reference
What people get wrong, the words, and the sources.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that sound right, and what's true -->
| People say | What's true |
|---|---|
| "The queue is full, make it larger" | That helps against a burst. Against a lasting overload it moves the same moment, and each item waits longer |
| "A queue makes the program faster" | It uncouples two sides. The slowest stage still sets the pace |
| "It isn't full, so all is well" | A queue that thins out never gets full and loses all the same. Look at the age and at the counter |
| "Waiting loses nothing" | The producer loses time, and a camera loses frames that nobody counts |
| "Drop the oldest gives a live picture" | With 30 places it's 500 ms old instead of 600. Only one place makes it live |
| "The policy decides how much is lost" | For a camera that can't stop, the rates do. The policy decides what |
| "A full queue means a slow consumer" | Or a dead one. The length is the same |
| "One poison pill is enough" | One for each consumer, or it's put back, or the queue can be closed |
| "Logging can't stop a program" | It can if the log is a queue with the rule "wait": Bitbucket 2012, ECS until June 2025 |

<a id="rf-25"></a>
## `RF-25` Glossary
<!-- Reference |  | The terms of the levels 2 and 3 with their picture from the kitchen -->
| Term | In the kitchen | Exactly |
|---|---|---|
| Backpressure | The cook stops because the plate is full | Waiting that passes from a slow stage to the one before it |
| Batching | Four plates in one walk | Several items for one call and one lock |
| Bounded queue | A plate for five | A queue with a fixed capacity |
| Closing | Sign on the door | A state of the queue: nothing new, the rest is given out |
| In-flight item | The pancake on the fork | Taken out, not finished yet |
| Poison pill | Raisin face | An item that means "stop" |
| Queue age | How long the oldest has been lying there | Now minus the time at which the oldest item was put |
| Reorder buffer | Plates that wait for number 4 | Holds back what comes too early |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Python 3.15 documentation, "queue: A synchronized queue class" [link](https://docs.python.org/3/library/queue.html) | `read` |
| <a id="r2"></a>2 | Oracle, Java SE 26 API, "LinkedBlockingQueue" [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/concurrent/LinkedBlockingQueue.html) | `read` |
| <a id="r3"></a>3 | Android Developers, "Image analysis" (CameraX) [link](https://developer.android.com/media/camera/camerax/analyze) | `read` |
| <a id="r4"></a>4 | GStreamer documentation, core elements, "queue" [link](https://gstreamer.freedesktop.org/documentation/coreelements/queue.html) | `read` |
| <a id="r5"></a>5 | Logback 1.5.18, AsyncAppenderBase.java [link](https://raw.githubusercontent.com/qos-ch/logback/v_1.5.18/logback-core/src/main/java/ch/qos/logback/core/AsyncAppenderBase.java) | `read` |
| <a id="r6"></a>6 | Logback 1.5.18, AsyncAppender.java [link](https://raw.githubusercontent.com/qos-ch/logback/v_1.5.18/logback-classic/src/main/java/ch/qos/logback/classic/AsyncAppender.java) | `read` |
| <a id="r7"></a>7 | AWS Containers Blog, "Preventing log loss with non-blocking mode in the AWSLogs container log driver" [link](https://aws.amazon.com/blogs/containers/preventing-log-loss-with-non-blocking-mode-in-the-awslogs-container-log-driver/) | `read` |
| <a id="r8"></a>8 | Amazon ECS API Reference, "LogConfiguration" [link](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_LogConfiguration.html) | `read` |
| <a id="r9"></a>9 | AWS, "Amazon ECS adds the ability to set a default log driver blocking mode", April 17, 2025 [link](https://aws.amazon.com/about-aws/whats-new/2025/04/amazon-ecs-set-default-log-driver-blocking-mode) | `read` |
| <a id="r10"></a>10 | Bitbucket, "Follow Up On Our Downtime Last Week", January 12, 2012 [link](https://web.archive.org/web/2013/http://blog.bitbucket.org/2012/01/12/follow-up-on-our-downtime-last-week/) | `read` |
| <a id="r11"></a>11 | David Pacheco, "postmaster deadlock while logging after syslogger exited", pgsql-general, November 6, 2017 [link](https://www.postgresql.org/message-id/CACukRjOaR2_DY2tLzPe-ZJUActf8RcZ%3Dr1HimQxFgYBy%2B%2BaR8Q%40mail.gmail.com) | `read` |
| <a id="r12"></a>12 | "The Go Programming Language Specification", Go 1.26, sections "Close" and "Send statements" [link](https://raw.githubusercontent.com/golang/go/go1.26.0/doc/go_spec.html) | `read` |
| <a id="r13"></a>13 | Oracle, Java SE 26 API, "BlockingQueue" [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/concurrent/BlockingQueue.html) | `read` |
| <a id="r14"></a>14 | RFC 6386, "VP8 Data Format and Decoding Guide", 2011, overview of the format [link](https://www.rfc-editor.org/rfc/rfc6386.txt) | `read` |
