<!-- AD-08.76 | deep | M -->
# Message Queues
`AD-08.76` [Distributed Systems](../../README.md) › Messaging › Messaging Models · about 69 minutes

A repair shop writes a slip for each bike, puts it into a rack, and lets the customer go home. A message queue does that for programs: it keeps a piece of work safe until somebody says it's finished, even if the one who started it is gone. Slack ran 1.4 billion jobs a day through such a queue in 2017. [[17]](#r17) After this page you can build a queue in one file, say what happens to a job whose worker dies, compute how many workers a busy evening needs, and know what your queue does on the day it's full.

**Needs**: [Synchronous vs Asynchronous Communication](../../../system-design/core-trade-offs/synchronous-vs-asynchronous-communication/README.md), [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md). **Leads to**: [At-Least-Once Delivery](../../delivery-guarantees/at-least-once-delivery/README.md), [Acknowledgments & Visibility Timeouts](../../delivery-guarantees/acknowledgments-visibility-timeouts/README.md), [Dead-Letter Queues](../../delivery-guarantees/dead-letter-queues/README.md), [Queue-Based Load Leveling](../../../system-design/scaling-techniques/queue-based-load-leveling/README.md), [Log-Based Streaming](../log-based-streaming/README.md), [RabbitMQ](../../brokers/rabbitmq/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Bikes in the Rack</a></td><td>Why Theo can go home while his bike waits for a repairer</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Tag on Bike 7</a></td><td>What happens to a bike when its repairer goes home ill</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">First Warm Saturday</a></td><td>Five ways in which a rack goes wrong although nobody is ill</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Rack to Queue</a></td><td>Which part of a web shop is the rack, the slip and the repairer</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Message Path -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Message Path</h3>
    <h8>From put to gone</h8></td>
    <td nowrap><code>MP-05</code></td><td><a href="#mp-05">Queue Parts & Message States</a></td><td>The way of receipt 7001, and who may change its state</td></tr>
    <tr><td nowrap><code>MP-06</code></td><td><a href="#mp-06">Acknowledgement & Deadline</a></td><td>When to throw the slip away, and how the broker notices a dead worker</td></tr>
    <tr><td nowrap><code>MP-07</code></td><td><a href="#mp-07">Worker Code</a></td><td>The loop of a worker in three systems, and the lines that people forget</td></tr>
    <tr><td nowrap><code>MP-08</code></td><td><a href="#mp-08">Queue, Log or Direct Call</a></td><td>Which of three ways a job should take, with the same receipt in each</td></tr>
    <!-- The Line -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Line</h3>
    <h8>Arrivals against service</h8></td>
    <td nowrap><code>LN-09</code></td><td><a href="#ln-09">Worker Count & Drain Time</a></td><td>From 116 receipts a second to 32 workers, and what 24 would cost</td></tr>
    <tr><td nowrap><code>LN-10</code></td><td><a href="#ln-10">Prefetch Count</a></td><td>How many messages a worker should hold in advance, computed</td></tr>
    <tr><td nowrap><code>LN-11</code></td><td><a href="#ln-11">Separate Queues</a></td><td>Why 1 slow job in 100 stops the other 99, and what a second rack changes</td></tr>
    <tr><td nowrap><code>LN-12</code></td><td><a href="#ln-12">Overflow & Expiry</a></td><td>Refuse, drop or slow down when the rack is full, and when old messages should end</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 26 minutes</td></tr>
    <!-- Crash & Redelivery -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Crash & Redelivery</h3>
    <h8>Millisecond by millisecond</h8></td>
    <td nowrap><code>CR-13</code></td><td><a href="#cr-13">Worker Crash in Slow Motion</a></td><td>Receipt 7001 from the first tag to the second, with measured times</td></tr>
    <tr><td nowrap><code>CR-14</code></td><td><a href="#cr-14">Late Worker & Tag Number</a></td><td>What the ack of a worker does that comes back after its deadline</td></tr>
    <tr><td nowrap><code>CR-15</code></td><td><a href="#cr-15">Completion Order</a></td><td>Why a queue hands out 1, 2, 3 and gets them back as 2, 3, 1</td></tr>
    <!-- A Queue in PostgreSQL -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>A Queue in PostgreSQL</h3>
    <h8>Two workers, one table</h8></td>
    <td nowrap><code>SQ-16</code></td><td><a href="#sq-16">SKIP LOCKED Queue</a></td><td>What two workers do without it, and what a long report does to the queue</td></tr>
    <tr><td nowrap><code>SQ-17</code></td><td><a href="#sq-17">Row Lock Bytes</a></td><td>Where the name tag hangs in the 24 bytes before a row</td></tr>
    <!-- Messages on the Wire -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Messages on the Wire</h3>
    <h8>Byte by byte</h8></td>
    <td nowrap><code>WB-18</code></td><td><a href="#wb-18">AMQP & SQS Messages</a></td><td>Receipt 7001 and its ack, as two real systems send them</td></tr>
    <!-- State & Storage -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>State & Storage</h3>
    <h8>Before the yes</h8></td>
    <td nowrap><code>ST-19</code></td><td><a href="#st-19">Durable Enqueue</a></td><td>What a broker has on its disk when it says yes, and what a producer may believe</td></tr>
    <tr><td nowrap><code>ST-20</code></td><td><a href="#st-20">Per-Message State</a></td><td>What it costs to know about each message, against one bookmark for all</td></tr>
    <tr><td nowrap><code>ST-21</code></td><td><a href="#st-21">Overflow Defaults</a></td><td>What four products do when nobody takes the messages and you haven't chosen</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three bad days</h8></td>
    <td nowrap><code>RC-22</code></td><td><a href="#rc-22">Slack's Job Queue, 2016</a></td><td>How a full memory stopped the people who wanted to empty it</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">GitHub's Webhooks, 2024</a></td><td>A configuration change after which nobody could put anything into the queue</td></tr>
    <tr><td nowrap><code>RC-24</code></td><td><a href="#rc-24">Level.io's Silent Queue, 2023</a></td><td>How a queue grew for five hours and nobody was called</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 12 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Start here</h8></td>
    <td nowrap><code>BY-25</code></td><td><a href="#by-25">Queue in One File</a></td><td>Six steps from a slip in a rack to a queue with deadlines, attempts and a measurement</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Break It</a></td><td>Lose a receipt with one line, and then send one four times</td></tr>
    <tr><td nowrap><code>BY-27</code></td><td><a href="#by-27">Exercises</a></td><td>Four tasks from a sum to a second rack, with answers that have run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-28</code></td><td><a href="#rf-28">What People Get Wrong</a></td><td>Eight sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Formulas</a></td><td>The five sums of this page, each with its worked value</td></tr>
    <tr><td nowrap><code>RF-30</code></td><td><a href="#rf-30">Glossary</a></td><td>Each term with its picture from the shop</td></tr>
    <tr><td nowrap><code>RF-31</code></td><td><a href="#rf-31">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A bicycle repair shop. No computer needed.

<a id="id-01"></a>
## `ID-01` Bikes in the Rack
<!-- The Idea | A scene | Why Theo can go home while his bike waits for a repairer -->
Theo's back wheel wobbles, so he brings his bike to the repair shop. Lotte stands at the counter. She writes a slip: "bike 7, wobbly back wheel, since Monday". She ties it to the bike, puts the bike into the rack, and gives Theo a ticket with the number 7. Theo goes home. The whole thing took two minutes.

![A long row of bicycles leans against the wall of a brick house. Above them hangs a yellow sign with the words Repairs, Spares, The Workshop](./figures/bikes-waiting.jpg)
*Figure 1: Bikes wait in front of a workshop, and nobody has to stand next to them. Photo: Kim Fyson, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Bicycle_Repair_Shop_-_geograph.org.uk_-_4029160.jpg). Scaled down.*

In the workshop at the back are the repairers, Samir and Greta, and on busy days Finn. When Theo brings his bike, he doesn't even see them. Whoever has free hands goes to the rack and takes the bike that has waited longest.

![A repair shop from the side. At the counter Lotte has given Theo ticket 7, and he says that he'll go home. Bikes 7, 8 and 9 stand in the rack. Slip 7, tied to bike 7, says wobbly wheel, since Monday. Samir and Greta fetch the next bike from the rack, and on busy days Finn too](./figures/shop.svg)
*Figure 2: The rack stands between the people who bring work and the people who do it. Neither side has to wait for the other.*

Without the rack, Theo would stand next to Samir until the wheel is straight. If Samir were busy, Theo would wait for that too. And if Samir were ill today, Theo would have to come back tomorrow. With the rack, a bike can arrive while everybody is busy, or before anybody has come to work.

The rack doesn't make a repair faster. It makes it possible for Theo to leave.

The rules of the shop fit on a card:

1. **Bring**: Lotte writes the slip and puts the bike into the rack. *Then* she hands out the ticket, never before.
2. **Take**: a repairer takes the oldest bike without a name tag and hangs their own tag on it. The others now leave it alone.
3. **Finish**: when the repair is done, the repairer calls the customer and throws the slip away. Not earlier.

<a id="id-02"></a>
## `ID-02` Tag on Bike 7
<!-- The Idea |  | What happens to a bike when its repairer goes home ill -->
At nine Samir hangs his tag on bike 7, and Greta takes bike 8. Each repair takes about an hour. At half past nine Samir feels ill. Nobody sees him leave. He goes home, and in his bag is the back wheel of bike 7. He doesn't think of the tag.

![Four pictures. At 9:00 Samir hangs his tag on bike 7. At 9:30 he feels awful and goes home, the tag stays. At 10:00 Greta has finished bike 8 and walks past bike 7, because it's taken. At 17:00 Theo asks if it's ready](./figures/tag.svg)
*Figure 3: The tag says that somebody works on bike 7. It can't say that this somebody has gone home.*

Everybody did what the rules say, and bike 7 stands there for ever. The slip is still on it, so nothing is lost. But nobody will ever look at it, because a tag keeps the others away.

So Lotte changes one rule: **a tag gets a time**. An hour's work gets five hours, to be on the safe side. If the tag still hangs there when the time is up, Lotte takes it off, and the bike is free again.

![Four pictures. At 9:00 Samir's tag says to 14:00. At 14:00 Lotte takes the old tag off. Greta takes bike 7 with a new tag to 19:00 and fits a new wheel. At 14:30 Samir is back with the old wheel, which he repaired at home](./figures/deadline.svg)
*Figure 4: The time on the tag saves the bike. It can't prevent that two people do the same job.*

The last picture is the price. At two Greta finds bike 7 without its back wheel. She doesn't wonder for long, takes a new one from the shelf and starts to fit it. Samir, meanwhile, felt better at noon and repaired the old wheel at home. At half past two he stands in the shop with it. He has already called Theo, and he wants to throw the slip away. Now there are two wheels for one bike, and at three Greta calls Theo a second time.

Could Lotte have known? No. A repairer who is ill and a repairer who is only slow look the same from the counter: a tag, and nobody to be seen. She can wait longer, and then bikes of ill repairers stand around longer. Or she can wait less, and then more bikes are repaired twice. She can't have neither.

Two small rules help:

- **The newest tag counts.** Tags are numbered. Samir's was number 1, Greta's is number 2. Only the person with the newest tag may throw the slip away, so Samir can't remove a slip that Greta still needs.
- **Three tags are enough.** If a bike has had three tags and still isn't finished, while other bikes are, something is wrong with the bike. Lotte puts it on a shelf of its own and has a look herself.

And what if repairers threw the slip away when they *start*? Then no bike would ever be repaired twice. But if Samir goes home ill, nobody even knows that bike 7 was there to be repaired. Most shops prefer the second phone call.

<a id="id-03"></a>
## `ID-03` First Warm Saturday
<!-- The Idea |  | Five ways in which a rack goes wrong although nobody is ill -->
On the first warm Saturday in March, everybody remembers their bike. More bikes come in than go out, and the rack fills up. That's what a rack is for. But on such a day five things can go wrong.

**The line stays long after the rush is over.** If the repairers were just fast enough on normal days, they have no hands free for the bikes that piled up. The rush lasted a morning. The line may last a week.

**One long job blocks many short ones.** Three bikes need new gears, three hours each, and they came first. Behind them stand five flat tires that take ten minutes. All three repairers change gears, and the flat tires wait three hours.

![The same eight bikes twice. Left, one rack: Samir, Greta and Finn change gears on bikes 18, 19 and 20, and the flat tires 21 to 25 wait. Right, two racks: Finn repairs flat tire 21 and 22 to 25 wait behind it. Samir and Greta do the gears of 18 and 19, and 20 waits in the slow rack](./figures/racks.svg)
*Figure 5: Three people and the same eight bikes. With a second rack a flat tire waits only for other flat tires. The price is that one bike with broken gears waits longer.*

**One repairer takes too many at once.** Greta carries five bikes to her own bench, to save herself the way. Then Finn comes to work and finds an empty rack. Four bikes wait at Greta's bench while Finn drinks coffee.

**The rack is full.** Lotte has to decide: send the next customer away, or throw out an old bike, or lock the door for a while. All three hurt. The worst is not to have decided, because then somebody finds out on Saturday what happens.

**Nobody needs the bike any more.** A customer couldn't wait and bought another one. Repairing the old one now is an hour that a waiting customer would have liked to have. If a job loses its value with time, the slip should say until when.

<a id="id-04"></a>
## `ID-04` From Rack to Queue
<!-- The Idea |  | Which part of a web shop is the rack, the slip and the repairer -->
Programs have the same problem. Theo orders a bell in a web shop, and the shop has to send him a receipt. Drawing the receipt and handing it to the mail service takes a while, and sometimes the mail service doesn't answer at all. Theo shouldn't sit in front of a turning wheel for that.

So the shop's program writes a slip, "send the receipt for order 7001", and puts it into a **queue**. That's a program that keeps such slips. Theo sees "thank you" at once. Other programs, the **workers**, take one slip after the other and do the job.

![Theo orders at the web shop. The web shop puts the order's message into the queue. Workers A, B and C take messages from it. Worker B hands a receipt to the mail server](./figures/system.svg)
*Figure 6: The queue is the rack, and the workers are the repairers. Worker A is Samir, B is Greta, C is Finn.*

On this page bike 7 is the receipt for order **7001**, and bike 8 is **7002**. Samir will go home ill again, as worker A, and Greta will take over as worker B.

| Word | In the repair shop | In plain words |
|---|---|---|
| **Message** | the slip on the bike | a note that says what's to be done |
| **Queue** | the rack, with Lotte's rules | keeps messages until the work is done |
| **Producer** | Theo and his bike | the program that brings the work |
| **Worker** | Samir, Greta, Finn | a program that takes messages and does the work |
| **Acknowledgement** | throwing the slip away | "it's done, you may forget it" |
| **Deadline** | the time on the tag | how long a worker may keep a message to itself |
| **Redelivery** | Greta gets bike 7 | the same message is handed out again |
| **Backlog** | the full rack | the messages that wait |

**Where the picture stops being true.** There's only one bike 7. A message is a note, and every worker gets a *copy* of it. So two workers can really do the same job at the same moment without noticing each other. In the shop it took a second wheel for that. And an hour in the shop is a fifth of a second here: worker A will hold receipt 7001 for one second, and not from nine to two.

**Where you've met it.** A shop says "thank you for your order", and the mail comes a minute later. A video says "processing" after you've uploaded it. A form tells you that your export will be sent to you. Each time your request probably became a slip in somebody's rack. And if you've ever got the same mail twice, you may have met Samir and Greta.

**In one breath**: a message queue is a rack for work, so whoever brings the work doesn't have to wait for it. A worker hangs a tag on a job and throws the slip away only when it's finished. If the worker disappears, the tag runs out and somebody else does the job, so nothing gets lost, but now and then a job is done twice.

How does a program take a job so that nobody else gets it, and how many workers does a shop need?

# Level 2: How it works
Theo's web shop grows. It's called Maré now, and on its busiest day 116 orders arrive every second. Each needs a receipt.

These words come up all the time from here on:

- A **server** is a computer that answers other computers over a network. A **process** is a program that is running. Each worker is a process.
- A **database** keeps data safely in tables. A **row** is one line of such a table. PostgreSQL is a widely used database program.
- A **transaction** is a group of changes that count all together or not at all. The **commit** is its end: from then on the changes are final, and a power cut can't undo them.
- A **broker** is the program that runs the queue: Lotte and her rack. RabbitMQ is one that you install yourself, Amazon SQS is one that you rent. Kafka is a relative that keeps a diary instead of a rack. A table in a database can be a queue too.
- A **connection** is an open line between two programs. If one of them dies, its computer closes the line, and the other notices.
- A **confirm** is the broker's answer to the producer, "I have it". An **acknowledgement**, or **ack**, is the worker's answer to the broker, "it's done".
- **p99** is the value that 99 of 100 stay below. `ms` is a millisecond, a thousandth of a second.

These are the parts, and the way of receipt 7001 through them:

![The parts. The web shop stores the order in its database, puts the message into the broker and gets a confirm. 32 workers on 8 machines take messages from the broker and send an ack. They hand the receipts to the mail server](./figures/parts.svg)
*Figure 7: The shop only talks to the broker, and so do the workers. The two sides don't know each other.*

1. **Theo orders.** The web shop stores order 7001 in its database.
2. **Put.** The shop sends the message "receipt for 7001" to the broker.
3. **Confirm.** The broker writes it to a disk and says yes. Only now may the shop forget about it. It tells Theo "thank you", a few milliseconds after his click.
4. **Take.** Worker A asks for the next message and gets a copy of 7001. In the broker the message is still there, with a tag.
5. **Work.** A draws the receipt and hands it to the mail server.
6. **Ack.** A says "done", and the broker deletes the message.

## Reference queue
Maré is invented. The page uses these values everywhere:

| Parameter | Value | Origin |
|---|---|---|
| Message | one receipt per order, 2 KB | set |
| Arrivals | 11.6/s on average, 46/s on the strongest evening of a week, 116/s at the yearly peak on Black Friday | 1 M orders a day, 4 times and 10 times the average |
| Work | draw the receipt as a PDF 150 ms, hand it to the mail server 40 ms, acknowledge 10 ms = 200 ms | set |
| Busy workers | 116/s × 0.2 s = 23.2 at the peak, 2.3 on average | calc |
| Workers started | 32 = 8 machines with 4 each | set, derived in [Worker Count](#ln-09) |
| Deadline of a tag | 1 s in this page's program, 5 times the work. 30 s is the default of Amazon SQS | set, [[4]](#r4) |
| Outage to survive | all workers stopped for 10 minutes at the peak: 116 × 600 = 69,600 receipts, 139 MB | set, calc |
| Rare slow job | a yearly statement, 30 s of work | set |
| Login codes, to show overload | 150/s arrive, the workers finish 120/s, useless after 30 s | set |
| Worker to broker | 0.6 ms there and back | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="mp-05"></a>
## `MP-05` Queue Parts & Message States
<!-- Message Path | From put to gone | The way of receipt 7001, and who may change its state -->
A bike in the rack is free, tagged or gone. A message is the same: **ready**, **taken** or **gone**. Each change has exactly one author.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Ready: producer puts
    Ready --> Taken: worker takes
    Taken --> Gone: worker acks
    Taken --> Ready: deadline is over<br/>or connection is closed
    Taken --> Shelf: too many tags
    Gone --> [*]
```
*Figure 8: The arrow back from taken to ready is the reason why queues exist. A direct call has no such arrow: if the called program dies, the work dies with it.*

Putting is the producer's step, taking and acking are the worker's. Only the broker may take a message back.

How many messages are where? At the peak 116/s × 0.2 s = 23 are *taken* at any moment (**calc**). If that number stands still while *ready* grows, the workers are at their limit. If it falls to zero while *ready* grows, the workers are gone. Two numbers, and you know which problem you have.

**Several workers on one queue** are called *competing consumers*: each message goes to one of them. If two teams want to see every order, each needs a queue of its own.

<a id="mp-06"></a>
## `MP-06` Acknowledgement & Deadline
<!-- Message Path |  | When to throw the slip away, and how the broker notices a dead worker -->
A worker can throw the slip away before the work or after it. That decides what a crash costs.

| Ack | Worker dies in the middle | Name |
|---|---|---|
| when the message arrives | the receipt is lost, and nobody knows | at most once |
| when the work is done | the receipt is handed out again, and maybe Theo gets two | at least once |

*Exactly once*, so no receipt lost and none sent twice, isn't in the table, because the mail server and the broker are two programs. Between "mail is out" and "slip is gone" there's always a moment, and a worker can die in it. For a receipt the moment is short: the mail is out after 190 ms, and the ack is done after 200 ms. If crashes fall anywhere with equal chance, 10 / 200 = 5 % of them make a second mail. With the ack at the start, each crash in the first 190 ms would lose a receipt: 95 % (**calc**).

So almost everybody acks at the end and makes the job harmless when it runs twice. How, is the subject of [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md): the mail server gets the order's number and refuses a second mail with the same one.

**How does the broker notice that a worker is gone?** There are two ways:

| | The connection closes | The deadline runs out |
|---|---|---|
| Used by | RabbitMQ, and a table in PostgreSQL that locks the taken row | Amazon SQS, [Kafka](../../brokers/apache-kafka/README.md) when it's used as a queue (*share groups*), this page's program |
| Worker's program is killed | noticed in about a millisecond | noticed when the time is up |
| Worker hangs, but its line stays open | not noticed, so a second limit is needed | noticed when the time is up |
| Worker is only slow | not disturbed | loses the message, and it's done twice |

**How long should the deadline be?** Longer than the slowest normal job, not longer than the average one. A deadline of 30 s fits a receipt of 0.2 s. For the yearly statement of 30 s it's wrong every time. If the length of a job varies a lot, take a short deadline and let the worker *extend* it while it works. SQS calls the deadline *visibility timeout*. It's 30 s unless you change it, and a worker can extend it up to 12 hours after the take. [[4]](#r4)

The details of each product are in [Acknowledgments & Visibility Timeouts](../../delivery-guarantees/acknowledgments-visibility-timeouts/README.md).

<a id="mp-07"></a>
## `MP-07` Worker Code
<!-- Message Path |  | The loop of a worker in three systems, and the lines that people forget -->
Every worker is the same loop: take, work, throw away. Two brokers have ready-made libraries for it, `pika` for RabbitMQ and `boto3` for Amazon. You need only the shape of this code to go on (shortened, not run here):

```python
# RabbitMQ, library pika: the broker pushes messages to the worker
channel.basic_qos(prefetch_count=2)                       # at most 2 without an ack
def on_message(ch, method, properties, body):
    send_receipt(body)
    ch.basic_ack(delivery_tag=method.delivery_tag)        # last line, not first
channel.basic_consume("receipts", on_message)             # auto_ack stays off
channel.start_consuming()

# Amazon SQS, library boto3: the worker asks
while True:
    answer = sqs.receive_message(QueueUrl=url, MaxNumberOfMessages=1, WaitTimeSeconds=20)
    for m in answer.get("Messages", []):
        send_receipt(m["Body"])
        sqs.delete_message(QueueUrl=url, ReceiptHandle=m["ReceiptHandle"])
```

In a database the loop is three commands. `BEGIN` opens a transaction. `SELECT ... FOR UPDATE` reads a row and *locks* it: until the end of the transaction nobody else may change it. `SKIP LOCKED` means: pass over the rows that somebody has locked, and take the next free one. `DELETE` and `COMMIT` are the slip thrown away.

```sql
-- PostgreSQL: the queue is a table
BEGIN;
SELECT order_id, body FROM receipts ORDER BY id LIMIT 1 FOR UPDATE SKIP LOCKED;
-- send the receipt, then:
DELETE FROM receipts WHERE order_id = 7001;
COMMIT;
```

- **`auto_ack`** in RabbitMQ is the slip thrown away at the start. It looks simpler, and it loses each message that a dying worker holds.
- **`prefetch_count`** has no limit by default. [[10]](#r10) [Prefetch Count](#ln-10) shows what that does.
- **`WaitTimeSeconds=20`** lets SQS hold the question until a message comes, up to 20 s. Without it the worker asks an empty queue again and again, and each question costs money.
- **An error isn't an ack.** If `send_receipt` fails, don't delete the message. Give it back with a pause, and count the attempts. After some of them it goes to a [Dead-Letter Queue](../../delivery-guarantees/dead-letter-queues/README.md), Lotte's shelf.
- **A limit on attempts believes that the message is at fault.** If the mail server is down, *every* message fails, and within minutes the whole queue lies on the shelf. Then the workers should stop taking until the mail server answers again.
- **Stopping**: when a new version is installed, a worker should stop taking, finish what it holds, and then exit.

<a id="mp-08"></a>
## `MP-08` Queue, Log or Direct Call
<!-- Message Path |  | Which of three ways a job should take, with the same receipt in each -->
The receipt can be a call (Theo waits at the bench), a message (the rack), or an entry in a *log*: a diary in which each event stays, and each reader has a bookmark of their own. What separates the three is who still has the work when something dies.

| | Direct call | Queue | Log |
|---|---|---|---|
| Theo waits for | 200 ms of drawing and mailing | one confirm, a few ms | one confirm, a few ms |
| Mail server is down for 10 minutes | 69,600 orders fail or lose their receipt | 69,600 wait if the workers stop taking, gone 26 minutes later | 69,600 wait, same arithmetic |
| Worker dies in the middle | the shop gets an error and has to know what to do | this one receipt comes again | everything since the last saved bookmark comes again |
| One receipt takes 30 s | one customer waits | one worker of 32 is busy | the entries behind it wait, in this part of the log |
| Second team wants every order | the shop calls two services | a second queue | a second bookmark |
| After it's done | nothing is left | nothing is left | readable for days |

- **Direct call** if the caller needs the answer now: is the card accepted?
- **Queue** if the work has to be done once, nobody needs the message afterwards, and jobs are slow or uneven. Receipts belong here.
- **Log** if several readers need the same facts in order, or again next week. Orders and clicks belong there: [Log-Based Streaming](../log-based-streaming/README.md).

Don't take a queue for work that's fast and that the user waits for anyway. You'd get a second system that can fail, and nothing in return.

<a id="ln-09"></a>
## `LN-09` Worker Count & Drain Time
<!-- The Line | Arrivals against service | From 116 receipts a second to 32 workers, and what 24 would cost -->
If more bikes come in than go out, the rack fills up. So the first question is how many workers keep up. While one receipt is being worked on, for 0.2 s, 116 × 0.2 = 23.2 new ones arrive, and each needs a worker. So 23.2 workers are busy on average. That's [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md): the number in work is the arrivals per second times the time that each one takes. 24 would be just enough. It's still the wrong number.

The reason is the day after a problem. Say all workers stand still for ten minutes, from 20:00 to 20:10 on Black Friday, and 69,600 receipts pile up. New ones keep coming at 116/s. We assume that this lasts all evening, which is the worst case. Only the workers' *spare* speed shortens the line:

time to empty the line = backlog / (what the workers finish per second − what arrives per second)

![A graph of the line from 20:00 to 01:00. It rises to 69,600 in ten minutes. With 32 workers it's empty at 20:36, with 28 at 20:58, with 24 only at 01:00](./figures/backlog.svg)
*Figure 9: A third more workers clear the line eleven times as fast, because only the speed above the arrivals counts. Computed by [arithmetic.py](arithmetic.py).*

| Workers | Finished per second | Busy | Mean wait on a calm peak evening | Line of 69,600 is empty after | If one worker dies |
|---:|---:|---:|---:|---:|---|
| 23 | 115 | over 100 % | grows by 1 receipt per second | never | grows by 6/s |
| 24 | 120 | 96.7 % | 204 ms | 17,400 s = 4.8 h | grows by 1/s |
| 25 | 125 | 92.8 % | 69 ms | 7,733 s = 2.1 h | 4.8 h |
| 28 | 140 | 82.9 % | 11 ms | 2,900 s = 48 min | 61 min |
| **32** | 160 | 72.5 % | 1 ms | 1,582 s = 26 min | 30 min |

All values are **calc**. The row for 24 by hand:

- **Drain**: 24 / 0.2 s = 120/s. 120 − 116 = 4/s are left for the old ones. 69,600 / 4 = 17,400 s = 4 h 50 min. The outage ended at 20:10, and the last customer notices its end at 01:00.
- **Wait**: if orders come at random moments and the work varies at random, 81.7 % of the receipts find all 24 workers busy. That comes from *Erlang C*, a formula from the days of telephone exchanges for the chance that all lines are taken. It's in the program, and you can go on without it. Those wait 0.2 s / (24 − 23.2) = 0.25 s on average, so 0.817 × 0.25 s = 204 ms over all.

So the wait isn't the argument: nobody misses 204 ms on a receipt. The spare speed is. 24 workers have 4/s of it, 32 have 44/s. **Choose the number from the drain time that you promise**: to clear the outage in 30 minutes you need (116 + 69,600 / 1,800) × 0.2 s = 30.9 workers, so 31. 32 fill eight machines with four each, and if a whole machine dies, 28 still do it in 48 minutes.

- **Don't add workers by processor load.** A worker that waits for a mail server uses no processor time while the line grows. Go by the age of the oldest message, or by the messages per worker.
- **More workers move the line.** 32 workers open 32 connections to the mail server. If it accepts 20, the other 12 wait there, and your queue looks healthier than the system is.

The formula and its derivation belong to [Queueing & Utilization](../../../reliability-performance/performance-laws/queueing-utilization/README.md).

<a id="ln-10"></a>
## `LN-10` Prefetch Count
<!-- The Line |  | How many messages a worker should hold in advance, computed -->
Greta carries five bikes to her bench to save herself the way. For flat tires that's clever, and for long repairs it's unfair to everybody who waits. A worker does the same if it takes messages in advance. The limit is called *prefetch count*.

Why take any in advance? Because the way to the broker costs 0.6 ms, and a worker with one message at a time has nothing to do during it. The number that fills the gap is 1 + way / work:

| Work per message | Idle with one at a time | Prefetch that fills the way |
|---:|---:|---:|
| 200 ms (receipt) | 0.6 / 200.6 = 0.3 % | 1.003, so 1 is enough and 2 is plenty |
| 2 ms | 0.6 / 2.6 = 23 % | 1.3, so 2 |
| 0.2 ms | 0.6 / 0.8 = 75 % | 4 |

And what does too many do? 640 receipts wait, and 32 workers start one after the other. Each fills its hands first:

![A graph of the time until 640 receipts are done against the prefetch count. It stays at 4 seconds up to a count of 20, then rises to 20 seconds at 100 and 128 seconds at 640](./figures/prefetch.svg)
*Figure 10: Up to 640 / 32 = 20 messages per worker nothing happens. Beyond that the first workers hold everything and the others drink coffee. Computed by [arithmetic.py](arithmetic.py).*

The point at 100 by hand: the first six workers take 600, the seventh gets 40, and 25 get nothing. The first six need 100 × 0.2 s = 20 s. Shared evenly it would have been 20 × 0.2 s = 4 s.

- **No limit**: that's RabbitMQ's default, where 0 means infinite. [[10]](#r10) After the 10-minute outage the first worker to connect gets all 69,600 receipts, 139 MB. It would need 3.9 hours for them, while the other 31 see only what arrives from now on. That's so for RabbitMQ's *classic* queue, which lives on one server. Its *quorum* queue, kept in several copies on several servers, stops at 2,000 for each worker. [[2]](#r2)
- **100 to 300**: RabbitMQ's guide says that this usually gives the best throughput. [[2]](#r2) That's about how much the broker can hand out. By our sum, 100 pays off for jobs of 6 µs. With 200 ms each, the last of 100 waits 19.8 s inside a worker, and a crash sends all 100 back.
- **The deadline runs from the take, not from the start of the work.** A worker that takes ten statements of 30 s with a deadline of 30 s has lost nine of them before it begins them.

So for 200 ms take 1 or 2. Only for work far shorter than the way think about dozens.

<a id="ln-11"></a>
## `LN-11` Separate Queues
<!-- The Line |  | Why 1 slow job in 100 stops the other 99, and what a second rack changes -->
Three gear changes keep five flat tires waiting. That's *head-of-line blocking*. In numbers: suppose 1 message in 100 is a yearly statement with 30 s of work.

| | Work that arrives per second | Busy workers |
|---|---|---:|
| Receipts, 99 % | 114.84/s × 0.2 s | 22.97 |
| Statements, 1 % | 1.16/s × 30 s | 34.80 |
| Together | 116/s × 0.498 s | 57.77 |

One message in a hundred brings more work than the other 99. 32 workers finish only 32 / 0.498 s = 64 messages a second, and 116 arrive. On average 19 of them sit at a statement, the other 13 do receipts, and the line grows by 52 a second (**calc**). Theo's receipt waits behind it. 58 workers would only treat the symptom, since a burst of statements still delays everybody.

**Two queues** solve it: receipts with 32 workers as before, statements with 40 of their own. A burst of statements then delays statements. Split by the expected *duration*, or by customer if one customer can fill the whole line.

It's the second rack from Figure 5. Networks know the same effect: a lost piece of data holds up all pieces behind it on the same connection ([Head-of-Line Blocking](../../../networking/tcp/head-of-line-blocking/README.md)).

<a id="ln-12"></a>
## `LN-12` Overflow & Expiry
<!-- The Line |  | Refuse, drop or slow down when the rack is full, and when old messages should end -->
A line that grows without end meets a limit somewhere. Then there are three honest answers, and one of them is always chosen, by you or by a default:

| When the queue is full | What happens to receipt 7001 | Right for |
|---|---|---|
| **Refuse** the new one | it's safe, and the shop hears "no" for later ones and has to keep them itself | orders, receipts, payments |
| **Drop** the oldest one | it's the first to go, and nobody hears about it | positions on a map, where the newest replaces the older ones |
| **Slow down** the producers | it's safe, but the checkout may stand still because of a mail server | producers that can wait, such as a nightly import |

For receipts Maré takes *refuse*, with a limit of 1 million. That's far above the 69,600 of the outage. What's refused stays in the shop's own database and is sent later ([Transactional Outbox](../../transaction-protocols/transactional-outbox/README.md)). How a full system slows its senders is the subject of [Backpressure](../../../reliability-performance/resilience-patterns/backpressure/README.md). What each product does if you haven't chosen is in [Overflow Defaults](#st-21).

**Expiry.** Some messages lose their value: a login code is useless after 30 s. Suppose 150 codes arrive per second and the workers finish 120:

| | Oldest first | Newest first | Oldest first, expiry 30 s |
|---|---|---|---|
| Line grows by | 30/s | 30/s | stops at 120/s × 30 s = 3,600 |
| Wait after 10 minutes | 18,000 / 120 = 150 s | next to nothing for the lucky ones | just under 30 s |
| Useful codes | none after the first 2 minutes | 120 of 150 = 80 % | up to 80 %, all of them late |

The first column by hand: the wait reaches 30 s when 30 × 120 = 3,600 codes wait, and that takes 3,600 / 30 = 120 s. From then on every code goes to somebody who has given up. The workers are fully busy and help nobody. Facebook's services take the oldest first in calm times and the newest first when a line forms, together with a short limit on the time in the queue. [[18]](#r18) For a receipt neither is right: one that comes at 01:00 is still a receipt.

That's how a queue behaves when everybody follows the rules. What does it look like inside, in the millisecond in which worker A dies?

# Level 3: Under the hood
The second in which worker A dies, the bytes of a message in three systems, and three days on which a queue was the problem.

For the measurements and protocols of this level:

| Parameter | Value | Origin |
|---|---|---|
| Computer of all measurements | Apple M1 Max, macOS, Python 3.9 with SQLite, PostgreSQL 17.10 | |
| Versions of the brokers | RabbitMQ 4.4, Apache Kafka 4.4, Amazon SQS standard queue as documented in December 2026 | |
| A flush, the wait until a disk has really stored something | 0.9 ms p50, 12 ms p99 | set |
| Clicks of the shop's visitors, for comparison | 116,000/s at the peak | set |

<a id="cr-13"></a>
## `CR-13` Worker Crash in Slow Motion
<!-- Crash & Redelivery | Millisecond by millisecond | Receipt 7001 from the first tag to the second, with measured times -->
Samir goes home at half past nine, and Greta takes bike 7 at two. The same events in a real program, the queue that you build at the end of this page: an hour of the shop is 200 ms here, and the tag's five hours are 1,000 ms.

![Slow motion in eight steps. The shop puts 7001 and 7002. Worker A takes 7001 with tag 1, worker B takes 7002. A dies at 112 ms. B finishes 7002, then asks in vain until 1,013 ms. At 1,016 ms B takes 7001 with tag 2 and finishes it at 1,240 ms](./figures/crash.svg)
*Figure 11: The queue never learns that A is dead. It only knows what time it is. Times from one run of `build/step4.py` on an Apple M1 Max.*

| ms | What happens | Row 7001 | Row 7002 | In the shop |
|---:|---|---|---|---|
| −1 | the shop has put both and gets its confirm | ready | ready | shortly before 9:00 |
| 13 | A takes 7001, deadline 1,013 | tag 1, A | ready | 9:00, Samir's tag |
| 43 | B takes 7002 | tag 1, A | tag 1, B | Greta takes bike 8 |
| 112 | A is killed, its half-drawn PDF is gone | tag 1, A | tag 1, B | 9:30, Samir goes home |
| 268 | B says done | tag 1, A | gone | 10:00, bike 8 is finished |
| 268 to 1,013 | B asks every 5 ms and gets nothing | tag 1, A | gone | Greta walks past bike 7 |
| 1,016 | B takes 7001 | tag 2, B | gone | 14:00 |
| 1,224 | B hands the mail over | tag 2, B | gone | she calls Theo |
| 1,240 | B says done | gone | gone | 15:00 |

The work takes about 220 ms instead of 200, because a program that sleeps wakes up a little late each time. There's no Lotte in this program: whoever asks for work looks at the deadlines, so a free message is noticed by the next question, a few milliseconds later.

**How long does 7001 wait in a real broker?** That depends on *how* A goes silent, and the ways differ by a factor of ten million:

| How A goes silent | Row lock in PostgreSQL | RabbitMQ 4.4 | Amazon SQS |
|---|---|---|---|
| Program killed, computer alive | 0.8 ms in the lab: the system closes the connection | at once: a closed connection returns everything without an ack [[2]](#r2) | what's left of the deadline, 30 s by default [[4]](#r4) |
| Computer loses power, nobody closes the connection | up to 7,200 s + 9 × 75 s = 7,875 s = 2 h 11 min with Linux defaults [[5]](#r5) | about 60 s: two missed heartbeats, sent every half timeout [[6]](#r6) | the same 30 s |
| Program hangs, connection stays open | never, by default: no limit for idle transactions [[7]](#r7) | 30 min, since version 4.3 only for quorum queues [[8]](#r8) | the same 30 s |

A *heartbeat* is a small message that says "I'm still here". The first row is the one that everybody tests, and there the connection wins easily. The other two rows are the ones that happen at night. A queue in PostgreSQL needs two repairs. Against lost power: `tcp_keepalives_idle = 30`, `tcp_keepalives_interval = 10` and `tcp_keepalives_count = 3` notice it after 30 + 3 × 10 = 60 s. The first setting alone would leave 9 × 75 s, so 705 s. Against programs that hang: `idle_in_transaction_session_timeout` above the longest job.

<a id="cr-14"></a>
## `CR-14` Late Worker & Tag Number
<!-- Crash & Redelivery |  | What the ack of a worker does that comes back after its deadline -->
Samir isn't dead. He comes back at half past two, with the wheel. In a computer that's a worker that stood still for a second: its language cleaned up memory, its virtual machine was moved, or the mail server took its time. It doesn't know that anything has happened.

![Three bars over time. Tag 1 of worker A ends at 1,007 ms, then tag 2 of worker B begins. Worker A stands still from 106 to 1,060 ms, mails at 1,109 and is refused at 1,120. Worker B works on 7001 from 1,007 to 1,227 ms](./figures/late.svg)
*Figure 12: Two mails leave, at 1,109 and 1,210 ms. The tag number protects the queue from A's late ack. It can't take A's mail back. Times from one run of `build/step4.py late`.*

Look at the moment 1,120 ms. A says "done with 7001". If the queue believed it, the row would disappear while B still works. If B then died, nobody would notice: a slip thrown away by someone who no longer held the tag. So the ack carries the number of its tag, and the queue compares:

```sql
DELETE FROM slips WHERE id = 1 AND tags = 1;     -- A's tag was 1, the row says 2: 0 rows, refused
```

| System | What plays the tag number | A late ack |
|---|---|---|
| This page | column `tags` | 0 rows deleted, A knows it |
| Amazon SQS | *receipt handle*, a new one with each take | "the request will succeed, but the message might not be deleted" [[22]](#r22) |
| RabbitMQ | *delivery tag*, counts per channel | there's no deadline of a second here. While A's connection is open, B gets nothing and A's ack counts. After 30 minutes a quorum queue takes the message back [[8]](#r8) |
| PostgreSQL row lock | the transaction itself | the same: a sleeping A keeps its lock, B gets nothing, and A's commit counts. If the server has ended the session, the commit fails |

SQS is the trap: the late worker gets an "OK", whether the message was deleted or not. Whoever wants to know must compare the times. RabbitMQ has a trap of its own: after a new connection the delivery tags begin at 1 again, so an old number can ack a different message. Never carry one over. The mail that went out twice needs its own protection, on the mail server's side: [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).

<a id="cr-15"></a>
## `CR-15` Completion Order
<!-- Crash & Redelivery |  | Why a queue hands out 1, 2, 3 and gets them back as 2, 3, 1 -->
The oldest bike is taken first. That doesn't mean that it's finished first, because no two repairs take the same time.

![Three bars. Worker A needs 310 ms for 7001, worker B 180 ms for 7002, worker C 190 ms for 7003. So they finish as 7002, 7003, 7001](./figures/order.svg)
*Figure 13: The queue kept its order when it handed out. With more than one worker that promises nothing about the end.*

For receipts it doesn't matter. It matters as soon as two messages speak about the same thing: "address changed" and "address changed again" from one customer can end with the older address. A redelivery makes it worse. After a deadline of 30 s, receipt 7001 comes back behind 30 × 116 = 3,480 newer ones that have been handed out (**calc**).

There are two cures: give all messages with the same key to one worker at a time, or let the receiver compare versions and ignore what's older. Both are in [Message Ordering](../../delivery-guarantees/message-ordering/README.md).

<a id="sq-16"></a>
## `SQ-16` SKIP LOCKED Queue
<!-- A Queue in PostgreSQL | Two workers, one table | What two workers do without it, and what a long report does to the queue -->
Samir and Greta reach for the same bike. One of them has to let go. In a database it's the same: two workers that ask for "the oldest receipt" get the same row. `FOR UPDATE` locks it for the first one. The second one *waits*, although other rows are free. `SKIP LOCKED` tells it to pass over locked rows.

![Left, FOR UPDATE: A has locked 7001, B points at the same row and stands still for 202 ms, then gets 7002. Right, SKIP LOCKED: B passes over the locked row and locks 7002 at once](./figures/skip-locked.svg)
*Figure 14: Two words turn a table into a queue. Measured by [row_lock.py](row_lock.py), PostgreSQL 17.10 on an Apple M1 Max.*

```text
$ python3 row_lock.py
...
plain FOR UPDATE: B gets 7002 after 202 ms
NOWAIT: B gets no row after 0 ms
SKIP LOCKED: B gets 7002 after 1 ms
32 receipts of 50 ms, plain FOR UPDATE: 1 worker 1.96 s, 4 workers 1.96 s
32 receipts of 50 ms, SKIP LOCKED: 1 worker 1.98 s, 4 workers 0.51 s
```

Without `SKIP LOCKED`, four workers are exactly as slow as one: 32 × 50 ms = 1.6 s, plus some overhead per receipt. They stand in line for the *first* row, not for work. With it, they're four times as fast. `NOWAIT` gives an error instead of waiting.

PostgreSQL's manual recommends `SKIP LOCKED` only for tables like this one, because the answer leaves out rows that exist. [[1]](#r1) A report must never use it.

The state "taken" isn't in any column. It's a row lock, the lock belongs to the transaction, and the transaction belongs to the connection. What happens to it when a worker is killed shows [sql_queue.py](sql_queue.py), with a counter of attempts in the table:

```text
$ python3 sql_queue.py
worker A takes 7001 and counts the attempt
worker B takes 7002 and finishes it
rows while A works (order | attempts | marked by a transaction)
    7001|0|t
    7003|0|f
kill -9 A. B has 7001 after 0.8 ms
rows after the crash
    7001|0|t
    7003|0|t
pages read by one take, 100,002 receipts waiting: 4
100,000 done while a report holds an old snapshot: 25276 pages, second take 25276
report ended, vacuum ran: 4 pages
```

1. **Taking**: A locks 7001. PostgreSQL writes the number of A's transaction into the row, the `t` in the last column. B reads past it and gets 7002.
2. **Crash**: `kill -9` lets A run no last line. The system closes its connection, PostgreSQL notices the end and undoes the open transaction. 0.8 ms later the receipt is free.
3. **The lost count**: A had run `attempts = attempts + 1`. The crash took that back too, so the counter says 0. A receipt that kills every worker is handed out for ever, and the table doesn't know it.

The repair for the third point is a tag with a deadline: `UPDATE ... SET attempts = attempts + 1, taken_until = now() + interval '30 s'`, commit, and then work without a lock. The crash leaves a trace, and no transaction stays open while the mail server thinks. The price is that a clock replaces the connection. It's the design of SQS, and of the program below.

**Where it stops being enough.** A deleted row stays in the table as a dead one until PostgreSQL's cleaner, *vacuum*, removes it. Vacuum has to leave every row that an older open transaction could still see. In the lab 100,000 receipts were finished while one long report was running. That's 862 s, 14 minutes of the peak. Each take then walked over all the dead rows: 25,276 pages of 8 KB = 207 MB, against 4 pages before. The queue isn't slow because it's a table. It's slow because somebody else has a long transaction. What a lock does in general is in [Optimistic vs Pessimistic Locking](../../../data-storage/isolation-locking/optimistic-vs-pessimistic-locking/README.md).

<a id="sq-17"></a>
## `SQ-17` Row Lock Bytes
<!-- A Queue in PostgreSQL |  | Where the name tag hangs in the 24 bytes before a row -->
A name tag is a thing that you can see. So where's the lock? PostgreSQL keeps no list of locked rows in memory. It writes the lock into the row itself, into a header of 24 bytes in front of the data. The extension `pageinspect` shows it. [[25]](#r25)

![The 24 bytes of the row header in three states. Ready: xmax is 0. Taken by worker A: xmax is e6 02 00 00, transaction 742, and the flags say locked. Worker A is dead: the bytes are the same as before](./figures/row.svg)
*Figure 15: The name tag is the field `xmax`. After the crash it still hangs there. Bytes read by [row_lock.py](row_lock.py) from a page of PostgreSQL 17.10.*

- **`xmin`** is the transaction that wrote the row, 741. The lowest byte comes first, so `e5 02 00 00` is 0x02e5 = 741.
- **`xmax`** is the transaction that deleted or locked it. `e6 02 00 00` = 742, and that's A's transaction.
- **The flags** say what `xmax` means. `c2 01` is 0x01c2: 0x0080 "only a lock, not a delete", 0x0040 "exclusive", 0x0100 "`xmin` is committed", 0x0002 "has a field of variable length". [[26]](#r26) When B deletes the row later, the two lock bits are gone and the flags read 0x0102.

After the crash the bytes haven't changed. Nobody has to clean up. The next worker reads 742, looks up whether transaction 742 is still running, and learns that it isn't. So the tag counts for nothing. That's why the lock of a dead worker is free as soon as PostgreSQL has undone its transaction, whatever the row says.

It's also the price: taking a message *writes* to its page, and the ack writes again.

<a id="wb-18"></a>
## `WB-18` AMQP & SQS Messages
<!-- Messages on the Wire | Byte by byte | Receipt 7001 and its ack, as two real systems send them -->
Greta gets a copy of the slip and gives back only a number. On the wire you see the same: the message is long, the ack is short, and what connects them is the number of the tag.

**RabbitMQ** speaks AMQP 0-9-1, a protocol of *frames*. A delivery is three of them: the method, a header with the properties, and the body. The ack is one frame of 21 bytes.

![The bytes of basic.deliver: type 1, channel 1, size 27, class 60, method 60, consumer w-a, delivery tag 1, not redelivered, no exchange, routing key receipts, end. Below, basic.ack with method 80 and the same delivery tag 1](./figures/amqp.svg)
*Figure 16: Eight orange bytes are all that the ack says about the message. Built from the specification by [wire.py](wire.py), not recorded from a broker.*

```text
$ python3 wire.py
basic.deliver, 35 bytes
  00  01 00 01 00 00 00 1b 00 3c 00 3c 03 77 2d 61 00  ........<.<.w-a.
  10  00 00 00 00 00 00 01 00 00 08 72 65 63 65 69 70  ..........receip
  20  74 73 ce                                         ts.
content header, 45 bytes
  00  02 00 01 00 00 00 25 00 3c 00 00 00 00 00 00 00  ......%.<.......
  10  00 00 1f 90 80 10 61 70 70 6c 69 63 61 74 69 6f  ......applicatio
  20  6e 2f 6a 73 6f 6e 02 04 37 30 30 31 ce           n/json..7001.
body, 39 bytes
  00  03 00 01 00 00 00 1f 7b 22 6f 72 64 65 72 22 3a  .......{"order":
  10  37 30 30 31 2c 22 6b 69 6e 64 22 3a 22 72 65 63  7001,"kind":"rec
  20  65 69 70 74 22 7d ce                             eipt"}.
basic.ack, 21 bytes
  00  01 00 01 00 00 00 0d 00 3c 00 50 00 00 00 00 00  ........<.P.....
  10  00 00 01 00 ce                                   .....
...
```

- **Frame**: one byte type, two bytes channel, four bytes size, the content, and `ce` at the end. [[20]](#r20) If the last byte isn't `ce`, somebody has counted wrong, and the connection is closed.
- **`00 3c 00 3c`**: class 60 is *basic*, method 60 is *deliver*. The ack has method 80 = `50`. [[20]](#r20)
- **Delivery tag**: 8 bytes, counted per *channel*. A channel is a conversation inside a connection, and several share one line. That's why an ack on another channel is an error.
- **`redelivered`**: one bit. When B gets 7001 after A's death, this byte is `01`. It means "somebody may have had this before". It isn't a counter.
- **`multiple`** in the ack: with 1, the ack counts for all messages up to this number. That saves frames for tiny jobs, and it acks too much if a worker finishes out of order.
- **Property flags**: `90 80` in the content header says which properties follow. `90` is content type (`80`) and delivery mode (`10`), and the `80` after it is the message id. The next byte, `10`, is already the length of `application/json`: 16. The delivery mode `02` is *persistent*: write me to the disk.
- **The body** has only 31 bytes here, so that it fits on the page. Around it are 88 bytes, and with a receipt of 2 KB they don't matter.

**Amazon SQS** speaks HTTP with JSON. The worker asks, and the answer to `ReceiveMessage` is:

```json
{
  "Messages": [
    {
      "MessageId": "219f8380-5770-4cc2-8c3e-5c715e145f5e",
      "ReceiptHandle": "AQEBaZ+j5qUoOAox...Ws7q",
      "MD5OfBody": "93b985bb4a6abc930c38417575c71810",
      "Body": "{\"order\":7001,\"kind\":\"receipt\"}",
      "Attributes": { "ApproximateReceiveCount": "1" }
    }
  ]
}
```

And the ack:

```text
POST / HTTP/1.1
Host: sqs.us-east-1.amazonaws.com
X-Amz-Target: AmazonSQS.DeleteMessage
Content-Type: application/x-amz-json-1.0

{"QueueUrl": "https://sqs.us-east-1.amazonaws.com/177715257436/receipts",
 "ReceiptHandle": "AQEBaZ+j5qUoOAox...Ws7q"}
```

The form, the ids and the account number are those of Amazon's own example, with our body in it and the handle cut short: the one in the example has 388 characters. [[21]](#r21)[[22]](#r22) The checksum is that of our body.

- **`MessageId`** names the slip and stays the same. You can't delete with it.
- **`ReceiptHandle`** names *this take*. The next one gets another. It's the tag number.
- **`ApproximateReceiveCount`** counts the takes. It's sent only if you ask for it.

<a id="st-19"></a>
## `ST-19` Durable Enqueue
<!-- State & Storage | Before the yes | What a broker has on its disk when it says yes, and what a producer may believe -->
Lotte hands out the ticket only when the bike stands in the rack. The ticket is the confirm. It's the one moment at which the producer may forget its message, and each product means something else by it:

| Queue | What has happened before the "yes" |
|---|---|
| RabbitMQ, classic durable queue, persistent message | written to the disk of one server [[2]](#r2) |
| RabbitMQ, quorum queue | a majority of the copies has it [[2]](#r2) |
| Amazon SQS | stored on several servers [[3]](#r3) |
| SQL table | the transaction is committed |
| This page's program | SQLite has committed to its file |

- **The disk is slow, so brokers collect.** RabbitMQ's classic queue writes to the disk in batches, and under constant load a confirm can take a few hundred milliseconds. [[2]](#r2) Don't wait for each one before you send the next. Send many and collect the confirms.
- **Without confirms there's no yes.** In AMQP a `publish` has no answer unless the producer turns confirms on. The library returns, the program goes on, and the message may never have arrived.
- **No answer isn't a no.** If the connection breaks before the confirm, the receipt is stored or it isn't. The producer has to send again. That's the first way to get two of them, before any worker has done anything ([At-Least-Once Delivery](../../delivery-guarantees/at-least-once-delivery/README.md)).
- **Two systems, one crash.** A shop that commits order 7001 and dies before it puts the message has an order without a receipt, and no error anywhere. If the queue is a table in the same database, order and message commit together. Every other queue needs a [Transactional Outbox](../../transaction-protocols/transactional-outbox/README.md).

<a id="st-20"></a>
## `ST-20` Per-Message State
<!-- State & Storage |  | What it costs to know about each message, against one bookmark for all -->
Lotte's rack has a tag for every bike. A diary has one bookmark for each reader. The rack knows more, and that has a price.

| | State for each message (queue) | One position per reader ([log](../log-based-streaming/README.md)) |
|---|---|---|
| Changes per receipt | 3: put, take, ack | 1: append |
| At 116/s | 348 changes per second | 116 appends, and a saved position now and then |
| At the 116,000 clicks/s | 348,000 changes per second | 116,000 appends, written in batches |
| Ack message 3 before 2 | yes | no |
| Hand out one message again | yes | only by going back for all after it |
| Second reader of the same message | needs a second queue | free |

In memory it's little: a quorum queue of RabbitMQ keeps at least 32 bytes per message. [[9]](#r9) For the 69,600 receipts of the outage that's 2.2 MB (**calc**), next to 139 MB of messages. The changes are what costs. Each has to be found, written and, if it should survive a crash, stored on a disk.

At 116/s nobody notices, and the individual state is worth a lot: it's what lets worker B finish before worker A. At 116,000/s it's most of what the broker does, and that's why clicks go through a log. Kafka's *share groups* bring tags to the log: up to 2,000 messages per part of the log can be taken at once, each with a deadline of 30 s and at most 5 attempts by default. [[24]](#r24)

<a id="st-21"></a>
## `ST-21` Overflow Defaults
<!-- State & Storage |  | What four products do when nobody takes the messages and you haven't chosen -->
It's 20:00 on Black Friday, all workers are dead, and nobody has set a limit. What happens to receipt 7001 has been decided by somebody else:

| Queue | Limit by default | What happens there |
|---|---|---|
| RabbitMQ 4.4 | memory above 60 % of the server's [[11]](#r11), or less than 50 MB of free disk [[12]](#r12) | the broker stops reading from every connection that puts messages. Takers go on [[13]](#r13) |
| RabbitMQ 4.4 with `max-length` | the number you set | the **oldest** message is dropped or moved to another queue, and the producer isn't told. With `overflow: reject-publish` the newest is refused, and the producer hears it if confirms are on [[14]](#r14) |
| Amazon SQS | no limit on the backlog [[15]](#r15), but 4 days of storage, 14 at most [[16]](#r16) | each message is deleted when its time is up |
| Amazon SQS, taken without an ack | about 120,000 for most standard queues [[15]](#r15) | an error `OverLimit`, or with long polling no messages and no error [[15]](#r15) |
| Kafka 4.4, share group | 7 days of storage in the log [[27]](#r27) | the log deletes its oldest part, read or not |
| PostgreSQL table | the disk | every insert fails, also those of the orders |

What that means for the receipt:

- **`max-length` 100,000**: full after 100,000 / 116 = 862 s, at 20:14:22. The first one thrown away is the oldest, the receipt of order 7001. The producer gets a confirm for each new one all the same.
- **SQS**: nothing is lost for four days. Then 7001 is deleted on Tuesday at 20:00, and after it one receipt after the other, in the rhythm in which they came. No error, only the age of the oldest message shows it.
- **RabbitMQ's memory alarm** stops the producers of *all* queues. A dead receipt worker can so stop the checkout, if the shop waits for the confirm while the customer waits for the shop.
- **A share group that's new** begins at the *end* of the log by default, so everything that was put before its first start is never handed out. [[24]](#r24)

**The hopeless ones** have a default too. RabbitMQ's quorum queues give up after 20 failed deliveries, since version 4.0, and then the message is dropped unless you've named a place for it. [[9]](#r9) A Kafka share group stops after 5 attempts, and its shelf is off until you name a topic. [[24]](#r24) SQS has no limit unless you set up a dead-letter queue: a hopeless message comes back until its 4 days are over.

<a id="rc-22"></a>
## `RC-22` Slack's Job Queue, 2016
<!-- Real Cases | Three bad days | How a full memory stopped the people who wanted to empty it -->
**What people saw.** Slack uses a job queue for every message, every push notification and every reminder. One day about a year before December 2017, nothing that needed it worked any more. In 2017 it carried up to 1.4 billion jobs a day, on average 16,200 a second (**calc**), and 33,000 at the peak. [[17]](#r17)

**What happened inside.** The queue was kept in Redis, a program that holds everything in memory.

1. The database behind the workers got slow, so each job took longer.
2. Jobs came in faster than they went out. The line grew.
3. Redis reached the memory limit that was set. No new job could be put.
4. The database recovered. The workers wanted to empty the queue, but taking a job out needed a little free memory too. There was none.

![The web app wants to put jobs into Redis and has no room. The workers want to take jobs out and have no room either. Between them is a memory full of jobs](./figures/slack.svg)
*Figure 17: A rack so full that nobody can pull a bike out. The cause was gone, and the queue stayed stuck until people repaired it by hand. After Slack's report.*

**The cause** was the third line. A queue in memory has room for a bad hour and not for a bad day, and nothing had been decided for the moment when it's full. How large the limit was and how long the outage took isn't in the report.

**What they changed.** They put Kafka, a log on disks, in front of Redis: 16 servers, three copies, two days of storage. A small program carries jobs from there into Redis, at a limited speed. If Redis is full, the jobs wait on disks. Today's rule for this is [Overflow & Expiry](#ln-12): decide what happens at the limit, and leave enough room to empty the queue. One more decision is worth a look: a job counts as accepted when *one* Kafka server has it, not three. They chose speed and accept a small risk of lost jobs. [[17]](#r17)

In the shop: the workshop was so full of bikes that the repairers couldn't get to the rack.

<a id="rc-23"></a>
## `RC-23` GitHub's Webhooks, 2024
<!-- Real Cases |  | A configuration change after which nobody could put anything into the queue -->
**What people saw.** A *[webhook](../../../apis-backend/push-streaming-styles/webhooks/README.md)* is a call that GitHub makes to your server when something happens in your project, such as a new commit. Many teams start their tests that way. On 5 July 2024 from 16:31 UTC these calls came late: 24 minutes on average, and 71 at most. [[23]](#r23)

![A time line of the afternoon. From 16:31 to 18:08 jobs were rejected, and webhooks came 24 minutes late on average. From 18:21 to 21:14 too few machines took jobs in, and jobs came 45 seconds late on average](./figures/github.svg)
*Figure 18: The first problem was at the counter, not in the workshop. The second came minutes after the repair of the first. Times from GitHub's report.*

**What happened inside.** Webhooks are jobs in a background queue. A configuration change removed the authentication from the requests of these jobs, that is, the proof of who is asking. So the requests were rejected, for 97 minutes. The queue did the right thing with a stranger.

**The cause** was a change in the configuration, on the side of the *producer*. The report doesn't say what the line looked like, or where the refused webhooks waited. They came late and weren't lost, so something kept them. The longest delay is 71 minutes and the problem lasted 97, so probably not all of them waited until the repair.

In general, a refused job never shows in the length of a line. A queue that refuses everybody is empty, and that looks like a very good day.

Thirteen minutes after the repair a second problem began. The health checks of the program that takes jobs in failed, it was restarted again and again, and there was less of it. Tests on pull requests started 45 seconds late on average, until 21:14.

**What they changed.** Better dashboards and health checks, and alarms for this kind of failure. [[23]](#r23) The rule is in [Durable Enqueue](#st-19): a producer watches its confirms, counts the refusals, and keeps what was refused.

In the shop: Lotte no longer recognized a regular customer and sent them away with their bikes. In the rack there was nothing to see.

<a id="rc-24"></a>
## `RC-24` Level.io's Silent Queue, 2023
<!-- Real Cases |  | How a queue grew for five hours and nobody was called -->
**What people saw.** Level.io makes a program with which companies look after their computers. On 4 December 2023 more and more things in it didn't happen. At 13:17 its support team heard of it from customers. [[19]](#r19)

**What happened inside**, in the company's own times:

| Time (US East) | Event |
|---|---|
| about 8:00 | the background queue begins to grow |
| later | the monitoring raises an alarm. The service that should wake the engineers doesn't pass it on |
| 13:17 | customers report it. The engineers find over 700,000 jobs in the queue |
| 15:47 to 17:10 | over 17,000 jobs a minute are finished, and the line still grows, "at an alarming rate of approximately 18k jobs per minute" |
| 17:44 | five more servers for the queue |
| 18:23 | 800 workers, about 34,000 jobs a minute |
| 19:50 | the queue is normal again |

The report also says that the queue went from under 100 jobs to nearly a million "in just four hours".

**The cause of the length** is a sum, and the report's numbers don't fit together at first. A growth of 18,000 a minute for 83 minutes would be 1.5 million *more* jobs, and the whole queue had nearly 1 million. It fits if 18,000 is what *arrived*: 17,000 finished and 18,000 new ones make the line 1,000 longer each minute. Then 34,000 a minute need 1,000,000 / (34,000 − 18,000) = 63 minutes for a million, and from 18:23 that's 19:26, close to the 19:50 of the report (**calc**, our reading). It's the row for 23 workers in [Worker Count](#ln-09): a little too slow is as bad as standing still. Why the queue began to grow isn't in the report. It does say that a mistake in a change to Redis made things worse on the way.

**The cause of the late start** is another one: the alarm was raised, and it reached nobody. A queue makes this easy to miss, in every company. It separates the producer from the failure of the worker, and also from the *news* of it. The shop puts its jobs and gets its confirms, and from there all looks well.

**What they announced**: a second way for alarms, among other things. What helps in general:

- **Watch the age of the oldest message**, with an alarm at a value that a customer would notice. The length says little: 5,000 receipts are 31 s of work for 32 workers, and 5,000 statements are 78 minutes.
- **Watch finished work too, where it ends.** If workers or producers stop, "receipts sent in the last five minutes" falls to zero. If more arrives than they can do, as here, that number looks high and healthy, and only the age shows the trouble.
- **Test the alarm itself**, up to the telephone.

In the shop: the repairers were hopelessly behind, and Lotte went on handing out tickets with a smile.

# Build your own
A queue in one file that survives the death of a worker. You need Python 3.9 or later on macOS or Linux, and nothing else. SQLite, a small database that keeps everything in one file, comes with Python.

<a id="by-25"></a>
## `BY-25` Queue in One File
<!-- Build Your Own | Start here | Six steps from a slip in a rack to a queue with deadlines, attempts and a measurement -->
Make a folder with the name `build`, open a terminal in it, and save each program under the name that stands above it. Each step uses the ones before, so you only type what's new. The line with `$` is what you type to start it. Your times will differ a little from ours.

**Step 1: put, take, done.** The rack is a table with a row for each slip. `step1.py`:

```python
# Step 1: put a slip into the rack, take it, throw it away.
import os, sqlite3, time

class Rack:
    def __init__(self, file="rack.db"):
        self.db = sqlite3.connect(file, timeout=10, isolation_level=None)
        self.db.execute("""CREATE TABLE IF NOT EXISTS slips (id INTEGER PRIMARY KEY,
            job TEXT, worker TEXT, until REAL DEFAULT 0, tags INTEGER DEFAULT 0)""")

    def put(self, job):
        self.db.execute("INSERT INTO slips (job) VALUES (?)", (job,))    # saved when this returns

    def take(self, worker):
        self.db.execute("BEGIN IMMEDIATE")            # from here on nobody else may change the file
        slip = self.db.execute("SELECT id, job FROM slips WHERE worker IS NULL ORDER BY id LIMIT 1").fetchone()
        if slip:
            self.db.execute("UPDATE slips SET worker = ? WHERE id = ?", (worker, slip[0]))
        self.db.execute("COMMIT")
        return slip                                   # (1, "7001"), or None if nothing is ready

    def done(self, slip):
        return self.db.execute("DELETE FROM slips WHERE id = ?", (slip[0],)).rowcount == 1

    def show(self):
        rows = self.db.execute("SELECT job, worker FROM slips ORDER BY id").fetchall()
        return ", ".join(f"{job} {'taken by ' + worker if worker else 'ready'}" for job, worker in rows) or "empty"

def new_rack(kind=Rack, file="rack.db"):              # every run starts with an empty rack
    if os.path.exists(file):
        os.remove(file)
    return kind(file)

if __name__ == "__main__":
    rack = new_rack()
    for job in ("7001", "7002"):
        rack.put(job)
    print("put  :", rack.show())
    slip = rack.take("A")
    print("take :", rack.show())
    rack.done(slip)
    print("done :", rack.show())
```

```text
$ python3 step1.py
put  : 7001 ready, 7002 ready
take : 7001 taken by A, 7002 ready
done : 7002 ready
```

The important line is `BEGIN IMMEDIATE`. A take is two things, *look* and *hang the tag on*, and nobody may come between them. SQLite lets one program at a time change the file, and this line asks for that right before looking.

**Step 2: two workers.** Each worker is a process of its own, as if it ran on another computer. They meet only in the file. `step2.py`:

```python
# Step 2: workers are programs of their own, and they share one rack.
import time
from multiprocessing import Process
from step1 import Rack, new_rack

def worker(name, start, seconds, kind=Rack):
    say = lambda words: print(f"{1000 * (time.time() - start):5.0f} ms  {name} {words}", flush=True)
    rack = kind()
    time.sleep(max(0, start - time.time() + (0.03 if name == "B" else 0)))    # A looks first
    while time.time() < start + seconds:
        slip = rack.take(name)
        if not slip:
            time.sleep(0.005)                         # nothing ready: look again in 5 ms
            continue
        job, tag = slip[1], f", tag {slip[2]}" if len(slip) > 2 else ""
        say(f"takes {job}{tag}")
        time.sleep(0.150)                             # draw the receipt as a PDF
        time.sleep(0.040)                             # hand it to the mail server
        say(f"has mailed {job}")
        time.sleep(0.010)
        say(f"throws slip {job} away" if rack.done(slip) else f"is too late with {job}{tag}: refused")

def run(jobs, seconds, kind=Rack, meanwhile=lambda a, start: None):
    rack, start = new_rack(kind), time.time() + 0.5   # half a second for the workers to start up
    a, b = (Process(target=worker, args=(name, start, seconds, kind)) for name in "AB")
    a.start(), b.start()
    time.sleep(start - 0.02 - time.time())
    for job in jobs:
        rack.put(job)
    print(f"{1000 * (time.time() - start):5.0f} ms  saved: {rack.show()}", flush=True)
    meanwhile(a, start)
    b.join(), a.join()
    print("at the end the rack is:", rack.show())

if __name__ == "__main__":
    run(["7001", "7002", "7003", "7004"], 0.6)
```

```text
$ python3 step2.py
   -1 ms  saved: 7001 ready, 7002 ready, 7003 ready, 7004 ready
    3 ms  A takes 7001
   45 ms  B takes 7002
  210 ms  A has mailed 7001
  228 ms  A throws slip 7001 away
  229 ms  A takes 7003
  251 ms  B has mailed 7002
  267 ms  B throws slip 7002 away
  269 ms  B takes 7004
  438 ms  A has mailed 7003
  454 ms  A throws slip 7003 away
  470 ms  B has mailed 7004
  487 ms  B throws slip 7004 away
at the end the rack is: empty
```

Four receipts of 200 ms are done in about half a second, by two workers that know nothing of each other. The time 0 is the moment in which A may begin.

**Step 3: pull the plug.** `kill` ends a process on the spot. It can't clean up, call anybody or finish its line. `step3.py`:

```python
# Step 3: worker A is killed in the middle of receipt 7001.
import time
from step2 import run

def kill_a(a, start):
    time.sleep(start + 0.100 - time.time())
    a.kill()                                          # like pulling the plug: A can't run another line
    print(f"{1000 * (time.time() - start):5.0f} ms  A is dead", flush=True)

if __name__ == "__main__":
    run(["7001", "7002"], 3, meanwhile=kill_a)
```

```text
$ python3 step3.py
  -16 ms  saved: 7001 ready, 7002 ready
   13 ms  A takes 7001
   50 ms  B takes 7002
  110 ms  A is dead
  260 ms  B has mailed 7002
  276 ms  B throws slip 7002 away
at the end the rack is: 7001 taken by A
```

That's Figure 3. B looks for work for almost three seconds, 200 times a second, and 7001 stays "taken by A" for ever. Nothing is lost, and nothing happens.

**Step 4: a tag with a deadline and a number.** `take` now asks for slips whose deadline is over. A slip that was never taken has the deadline 0, so both cases are one question. `step4.py`:

```python
# Step 4: every tag has a deadline and a number.
import os, signal, sys, time
from step1 import Rack
from step2 import run
from step3 import kill_a

class TimedRack(Rack):
    DEADLINE = 1.0                                    # seconds

    def take(self, worker):
        now = time.time()
        self.db.execute("BEGIN IMMEDIATE")
        slip = self.db.execute("""SELECT id, job, tags + 1 FROM slips
            WHERE until < ? ORDER BY id LIMIT 1""", (now,)).fetchone()      # never taken, or overdue
        if slip:
            self.db.execute("UPDATE slips SET worker = ?, until = ?, tags = ? WHERE id = ?",
                            (worker, now + self.DEADLINE, slip[2], slip[0]))
        self.db.execute("COMMIT")
        return slip                                   # (1, "7001", 1): the last number is the tag

    def done(self, slip):                             # only the newest tag may throw the slip away
        return self.db.execute("DELETE FROM slips WHERE id = ? AND tags = ?",
                               (slip[0], slip[2])).rowcount == 1

def pause_a(a, start):
    time.sleep(start + 0.100 - time.time())
    os.kill(a.pid, signal.SIGSTOP)                    # A stands still, but it isn't dead
    print(f"{1000 * (time.time() - start):5.0f} ms  A falls asleep", flush=True)
    time.sleep(start + 1.050 - time.time())
    os.kill(a.pid, signal.SIGCONT)
    print(f"{1000 * (time.time() - start):5.0f} ms  A wakes up", flush=True)

if __name__ == "__main__":
    run(["7001", "7002"], 1.15, TimedRack, pause_a if "late" in sys.argv else kill_a)
```

```text
$ python3 step4.py
   -1 ms  saved: 7001 ready, 7002 ready
   13 ms  A takes 7001, tag 1
   43 ms  B takes 7002, tag 1
  112 ms  A is dead
  252 ms  B has mailed 7002
  268 ms  B throws slip 7002 away
 1016 ms  B takes 7001, tag 2
 1224 ms  B has mailed 7001
 1240 ms  B throws slip 7001 away
at the end the rack is: empty
```

That's the slow motion of [Worker Crash](#cr-13). And if A isn't dead but only asleep?

```text
$ python3 step4.py late
   -3 ms  saved: 7001 ready, 7002 ready
    4 ms  A takes 7001, tag 1
   45 ms  B takes 7002, tag 1
  106 ms  A falls asleep
  252 ms  B has mailed 7002
  269 ms  B throws slip 7002 away
 1007 ms  B takes 7001, tag 2
 1060 ms  A wakes up
 1109 ms  A has mailed 7001
 1120 ms  A is too late with 7001, tag 1: refused
 1210 ms  B has mailed 7001
 1227 ms  B throws slip 7001 away
at the end the rack is: empty
```

Two mails for Theo, and a refusal for A. The tag number has protected the slip, but not Theo.

**Step 5: three tags are enough.** A receipt without an address fails every time. It must not come back for ever, and not at once either: the pause doubles with each attempt. `step5.py`:

```python
# Step 5: a job that fails gets a pause, and after three tags it goes onto the shelf.
import time
from step1 import new_rack
from step4 import TimedRack

class ShelfRack(TimedRack):
    LIMIT = 3

    def __init__(self, file="rack.db"):
        super().__init__(file)
        self.db.execute("CREATE TABLE IF NOT EXISTS shelf (job TEXT, tags INTEGER)")

    def take(self, worker):
        full = (time.time(), self.LIMIT)              # overdue, and it had its three tags
        self.db.execute("BEGIN IMMEDIATE")
        self.db.execute("INSERT INTO shelf SELECT job, tags FROM slips WHERE until < ? AND tags >= ?", full)
        self.db.execute("DELETE FROM slips WHERE until < ? AND tags >= ?", full)
        self.db.execute("COMMIT")
        return super().take(worker)

    def give_back(self, slip):                        # "I can't do it": free again after a pause
        self.db.execute("UPDATE slips SET worker = NULL, until = ? WHERE id = ? AND tags = ?",
                        (time.time() + 0.1 * 2 ** slip[2], slip[0], slip[2]))

if __name__ == "__main__":
    rack = new_rack(ShelfRack)
    for job in ("7003 without an address", "7004"):
        rack.put(job)
    start = time.time()
    while rack.show() != "empty":
        slip = rack.take("A")
        if not slip:
            time.sleep(0.01)
            continue
        good = "without" not in slip[1]
        rack.done(slip) if good else rack.give_back(slip)
        print(f"{time.time() - start:.1f} s  tag {slip[2]} on {slip[1]}: {'done' if good else 'failed'}")
    print("shelf:", rack.db.execute("SELECT * FROM shelf").fetchall())
```

```text
$ python3 step5.py
0.0 s  tag 1 on 7003 without an address: failed
0.0 s  tag 1 on 7004: done
0.2 s  tag 2 on 7003 without an address: failed
0.6 s  tag 3 on 7003 without an address: failed
shelf: [('7003 without an address', 3)]
```

During the pauses 7004 gets its turn. A failed job at the head of the line doesn't block it. The shelf keeps the job for a person to look at. Its three tags are used up after 0.2 + 0.4 = 0.6 s. If the mail server were down for a minute, every receipt would end there, so real pauses have to be longer than a usual outage, or the workers stop taking.

**Step 6: measure.** How fast does the line get shorter? `step6.py`:

```python
# Step 6: how fast does the line get shorter with more workers?
import time
from multiprocessing import Process
from step1 import new_rack
from step4 import TimedRack

def helper(start, work):
    rack = TimedRack()
    time.sleep(max(0, start - time.time()))
    while slip := rack.take("w"):                     # stop when nothing is left
        time.sleep(work)
        rack.done(slip)

def measure(workers, jobs, work):
    rack = new_rack(TimedRack)
    for number in range(jobs):
        rack.put(str(number))
    start = time.time() + 0.3 + 0.03 * workers
    team = [Process(target=helper, args=(start, work)) for _ in range(workers)]
    [w.start() for w in team], [w.join() for w in team]
    return time.time() - start

if __name__ == "__main__":
    print("workers  work   jobs  seconds  jobs/s  if waiting cost nothing")
    for workers, jobs, work in ((1, 32, 0.05), (2, 32, 0.05), (4, 32, 0.05), (8, 32, 0.05), (1, 1000, 0), (8, 1000, 0)):
        took = measure(workers, jobs, work)
        ideal = f"{workers / work:.0f}" if work else "-"
        print(f"{workers:7} {1000 * work:3.0f} ms {jobs:6} {took:8.2f} {jobs / took:7.0f}  {ideal}")
```

```text
$ python3 step6.py
workers  work   jobs  seconds  jobs/s  if waiting cost nothing
      1  50 ms     32     2.10      15  20
      2  50 ms     32     1.06      30  40
      4  50 ms     32     0.55      58  80
      8  50 ms     32     0.32     101  160
      1   0 ms   1000     0.75    1330  -
      8   0 ms   1000     0.96    1043  -
```

- **With work of 50 ms**, twice the workers bring nearly twice the speed. The rest is lost to sleeps that last a little too long, and to looking for work.
- **Without any work** eight workers aren't faster than one: a bit over a thousand jobs a second is the limit of the *file*. Only one program at a time may write, and each job needs two writes, take and done. That's the cost of a state per message, now as a number of your own.
- **Don't size anything with it.** On macOS SQLite doesn't wait until the drive has emptied its own memory, unless you turn on `PRAGMA fullfsync`. [[28]](#r28) A disk that keeps its word is slower.

<a id="by-26"></a>
## `BY-26` Break It
<!-- Build Your Own |  | Lose a receipt with one line, and then send one four times -->
Now cause both failures yourself. **First: throw the slip away when the work begins.** It's the `auto_ack` of real brokers. `break1.py`:

```python
# Break it, 1: the slip is thrown away when the work begins, not when it ends.
from step2 import run
from step3 import kill_a
from step4 import TimedRack

class HastyRack(TimedRack):
    def take(self, worker):
        slip = super().take(worker)
        if slip:
            super().done(slip)
        return slip

    def done(self, slip):
        return True                                   # it's gone already

if __name__ == "__main__":
    run(["7001", "7002"], 1.15, HastyRack, kill_a)
```

```text
$ python3 break1.py
   -7 ms  saved: 7001 ready, 7002 ready
   14 ms  A takes 7001, tag 1
   45 ms  B takes 7002, tag 1
  105 ms  A is dead
  248 ms  B has mailed 7002
  259 ms  B throws slip 7002 away
at the end the rack is: empty
```

Compare the last line with step 3. There the rack said "7001 taken by A". Here it says "empty", and that's what your monitoring sees: everything done. Receipt 7001 was never sent, and no trace of it is left.

**Second: a deadline that's shorter than the work.** Nobody is killed here, and both workers are healthy. `break2.py`:

```python
# Break it, 2: the deadline is shorter than the work, 150 ms for a job of 200.
from step2 import run
from step4 import TimedRack

class ShortRack(TimedRack):
    DEADLINE = 0.150

if __name__ == "__main__":
    run(["7001"], 0.6, ShortRack)
```

```text
$ python3 break2.py
   -6 ms  saved: 7001 ready
   17 ms  A takes 7001, tag 1
  167 ms  B takes 7001, tag 2
  224 ms  A has mailed 7001
  236 ms  A is too late with 7001, tag 1: refused
  313 ms  A takes 7001, tag 3
  374 ms  B has mailed 7001
  386 ms  B is too late with 7001, tag 2: refused
  472 ms  B takes 7001, tag 4
  515 ms  A has mailed 7001
  526 ms  A is too late with 7001, tag 3: refused
  680 ms  B has mailed 7001
  700 ms  B throws slip 7001 away
at the end the rack is: empty
```

Four mails for one receipt. Each worker is refused, because the other one has taken the slip in the meantime. It ends only because the workers' time is up after 600 ms and nobody takes the slip from B any more. With workers that go on, it would never end. With the shelf of step 5, a receipt that was mailed three times would lie there as "failed".

That happens in real systems when a job gets slower over the months, until one day it's slower than the deadline. The queue then gives itself more work, just when there's too much of it.

<a id="by-27"></a>
## `BY-27` Exercises
<!-- Build Your Own |  | Four tasks from a sum to a second rack, with answers that have run -->
**1. A longer outage.** (easy) On Black Friday the workers stand still for 30 minutes instead of 10. How many receipts wait, and how long is the drain with 32 and with 40 workers?

<details><summary>Answer</summary>

Three times the outage is three times the line, and three times the drain. With 40 workers the spare speed is 200 − 116 = 84/s instead of 44. `answer1.py`:

```python
# Exercise 1: the outage lasts 30 minutes instead of 10. How long is the drain with 32 and with 40 workers?
for workers in (32, 40):
    line = 116 * 30 * 60
    spare = workers / 0.2 - 116
    print(f"{workers} workers: {line:,} receipts, {spare:.0f}/s to spare, {line / spare / 60:.0f} minutes")
```

```text
$ python3 answer1.py
32 workers: 208,800 receipts, 44/s to spare, 79 minutes
40 workers: 208,800 receipts, 84/s to spare, 41 minutes
```

</details>

**2. A job longer than its deadline.** (medium) A statement takes 500 ms, and the deadline is 200 ms. You mustn't change the deadline. Give the worker a way to say "I'm still here".

<details><summary>Answer</summary>

`extend` moves the deadline, and only for the newest tag. The worker calls it between the parts of its work. If it's refused, the worker should stop, because somebody else has the job. In SQS this is `ChangeMessageVisibility`. `answer2.py`:

```python
# Exercise 2: a job of 500 ms under a deadline of 200 ms. The worker moves its deadline while it works.
import time
from step1 import new_rack
from step4 import TimedRack

class PatientRack(TimedRack):
    DEADLINE = 0.2

    def extend(self, slip):                           # refused if somebody else has a newer tag
        return self.db.execute("UPDATE slips SET until = ? WHERE id = ? AND tags = ?",
                               (time.time() + self.DEADLINE, slip[0], slip[2])).rowcount == 1

if __name__ == "__main__":
    for patient in (False, True):
        rack = new_rack(PatientRack)
        rack.put("statement")
        slip, stolen = rack.take("A"), None
        for part in range(10):                        # ten parts of 50 ms
            time.sleep(0.05)
            if patient:
                rack.extend(slip)
            stolen = stolen or rack.take("B")         # B asks all the time
        print("with extend" if patient else "without    ", "| B got it too:", bool(stolen), "| A's done counts:", rack.done(slip))
```

```text
$ python3 answer2.py
without     | B got it too: True | A's done counts: False
with extend | B got it too: False | A's done counts: True
```

The call has to come from the work itself. If a second thread extends the deadline while the first one hangs, the message is never free again.

</details>

**3. A second rack.** (medium) Three workers, three long jobs of 1 s, and behind them six short ones of 50 ms. Measure when the last short job is done, with one rack and with two.

<details><summary>Answer</summary>

With one rack all three workers begin a long job, so the short ones start after 1 s. With two racks one worker does only short jobs: 6 × 50 ms = 0.3 s, plus overhead. The price: three long jobs for two workers now take 2 s instead of 1. `answer3.py`:

```python
# Exercise 3: three workers, three long jobs of 1 s in front of six short ones of 50 ms. One rack, then two.
import time
from multiprocessing import Process
from step1 import new_rack
from step4 import TimedRack

class LongRack(TimedRack):
    DEADLINE = 5.0

def helper(file, start):
    rack = LongRack(file)
    time.sleep(max(0, start - time.time()))
    while slip := rack.take("w"):
        time.sleep(1 if slip[1] == "long" else 0.05)
        rack.done(slip)
        if slip[1] == "short":
            with open("finished.txt", "a") as f:
                f.write(f"{time.time() - start}\n")

def last_short(plan):                                 # plan: file -> (jobs, number of workers)
    open("finished.txt", "w").close()
    for file, (jobs, _) in plan.items():
        rack = new_rack(LongRack, file)
        [rack.put(job) for job in jobs]
    start = time.time() + 0.5
    team = [Process(target=helper, args=(file, start)) for file, (_, n) in plan.items() for _ in range(n)]
    [w.start() for w in team], [w.join() for w in team]
    return max(float(line) for line in open("finished.txt"))

if __name__ == "__main__":
    long, short = ["long"] * 3, ["short"] * 6
    print(f"one rack, 3 workers     : last short job done after {last_short({'rack.db': (long + short, 3)}):.1f} s")
    print(f"two racks, 2 + 1 workers: last short job done after {last_short({'rack.db': (long, 2), 'quick.db': (short, 1)}):.1f} s")
```

```text
$ python3 answer3.py
one rack, 3 workers     : last short job done after 1.1 s
two racks, 2 + 1 workers: last short job done after 0.4 s
```

</details>

**4. One mail for two workers.** (hard) In `step4.py late` two mails leave. The tag number can't prevent it. Who can, and what do they need to know?

<details><summary>Answer</summary>

Only the mail server sees both. It needs a key that's the same in both attempts. The tag number is the wrong one, since it's a new one each time. The number of the receipt is right. `answer4.py`:

```python
# Exercise 4: two mails for one receipt. A mail server that knows the number of the order sends one.
class MailServer:
    def __init__(self):
        self.sent, self.letters = set(), 0

    def send(self, key, text):
        if key not in self.sent:                      # looking and writing are one step in here
            self.sent.add(key)
            self.letters += 1

if __name__ == "__main__":
    for keys in (("tag 1", "tag 2"), ("receipt 7001", "receipt 7001")):
        server = MailServer()
        for key in keys:
            server.send(key, "your receipt")
        print(f"keys {keys}: {server.letters} mail(s)")
```

```text
$ python3 answer4.py
keys ('tag 1', 'tag 2'): 2 mail(s)
keys ('receipt 7001', 'receipt 7001'): 1 mail(s)
```

If the mail server knows no keys, the worker can keep its own list. Then there's again a moment between "mailed" and "written down" in which it can die. You can make it shorter, but you can't remove it. The rest of the story is in [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).

</details>

The page's other programs: `python3 arithmetic.py` prints the numbers of Levels 2 and 3, `python3 wire.py` the bytes, and `python3 sql_queue.py` and `python3 row_lock.py` run the PostgreSQL lab, if version 17 is installed.

# Reference
The wrong sentences, the sums, the words and the sources in one place.

<a id="rf-28"></a>
## `RF-28` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right, and what's true instead -->
| People say | What's true |
|---|---|
| "The queue makes it faster" | The user gets an answer sooner. The work takes as long as before, plus the wait in the line |
| "Each message is delivered once" | At least once, if the ack comes after the work. Make the job harmless when it runs twice |
| "First in, first out, so the order is kept" | The order of handing out is kept. With two workers the order of finishing isn't, and a redelivery comes late |
| "An ack means that the message has arrived" | It means "delete it". Send it when the work is done |
| "A long deadline is on the safe side" | It's safe against double work, and each crash then costs the whole deadline. Take a short one and extend it |
| "24 workers are enough for 23.2" | They never catch up after a problem: 4.8 hours for ten minutes of outage |
| "The queue is empty, so all is well" | It's also empty if nobody can put anything in, and if workers ack without working. Watch finished work |
| "A table can't be a queue" | It can, with `SKIP LOCKED` and short transactions. It gets slow when somebody else keeps a long one open |

<a id="rf-29"></a>
## `RF-29` Formulas
<!-- Reference |  | The five sums of this page, each with its worked value -->
| Question | Formula | On this page |
|---|---|---|
| Busy workers | arrivals per second × time per job | 116 × 0.2 s = 23.2 |
| Backlog of an outage | arrivals per second × duration | 116 × 600 s = 69,600 |
| Drain time | backlog / (workers / time per job − arrivals) | 69,600 / (160 − 116) = 1,582 s |
| Workers for a promised drain | (arrivals + backlog / promise) × time per job | (116 + 69,600 / 1,800) × 0.2 = 30.9 |
| Useful prefetch | 1 + way to the broker / time per job | 1 + 0.6 / 200 = 1.003 |

All **calc**, from the reference queue.

<a id="rf-30"></a>
## `RF-30` Glossary
<!-- Reference |  | Each term with its picture from the shop -->
| Term | Meaning | In the shop |
|---|---|---|
| Ack | the worker's word that the message may be deleted | throwing the slip away |
| Backlog | messages that wait | the full rack |
| Broker | the program that keeps the queue | Lotte and the rack |
| Competing consumers | several workers on one queue, each message goes to one | Samir, Greta and Finn |
| Confirm | the broker's word that it has the message | the ticket for Theo |
| Dead-letter queue | place for messages that failed too often | the shelf |
| Delivery tag, receipt handle | number of one take of a message | the number on the tag |
| Drain time | time until the backlog is gone while new ones arrive | the week after the warm Saturday |
| Head-of-line blocking | a slow job keeps quick ones behind it waiting | gears before flat tires |
| Prefetch | messages a worker holds in advance | five bikes at Greta's bench |
| Redelivery | handing out the same message again | Greta gets bike 7 |
| Visibility timeout | time for which a taken message is hidden from others | the time on the tag |

<a id="rf-31"></a>
## `RF-31` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | PostgreSQL 17 documentation, SELECT, The Locking Clause [link](https://www.postgresql.org/docs/17/sql-select.html) | `read` |
| <a id="r2"></a>2 | RabbitMQ 4.4 documentation, Consumer Acknowledgements and Publisher Confirms, read in December 2026 [link](https://www.rabbitmq.com/docs/confirms) | `read` |
| <a id="r3"></a>3 | Amazon SQS Developer Guide, Basic Amazon SQS architecture [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-basic-architecture.html) | `read` |
| <a id="r4"></a>4 | Amazon SQS Developer Guide, Visibility timeout, read in December 2026 [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html) | `read` |
| <a id="r5"></a>5 | Linux kernel documentation, IP Sysctl, `tcp_keepalive_time`, `_probes`, `_intvl` [link](https://docs.kernel.org/networking/ip-sysctl.html) | `read` |
| <a id="r6"></a>6 | RabbitMQ 4.4 documentation, Detecting Dead TCP Connections with Heartbeats [link](https://www.rabbitmq.com/docs/heartbeats) | `read` |
| <a id="r7"></a>7 | PostgreSQL 17 documentation, Client Connection Defaults, `idle_in_transaction_session_timeout` [link](https://www.postgresql.org/docs/17/runtime-config-client.html) | `read` |
| <a id="r8"></a>8 | RabbitMQ 4.4 documentation, Consumers, Delivery Acknowledgement Timeout [link](https://www.rabbitmq.com/docs/consumers) | `read` |
| <a id="r9"></a>9 | RabbitMQ 4.4 documentation, Quorum Queues, delivery limit [link](https://www.rabbitmq.com/docs/quorum-queues) | `read` |
| <a id="r10"></a>10 | RabbitMQ 4.4 documentation, Consumer Prefetch [link](https://www.rabbitmq.com/docs/consumer-prefetch) | `read` |
| <a id="r11"></a>11 | RabbitMQ 4.4 documentation, Memory Threshold and Limit [link](https://www.rabbitmq.com/docs/memory) | `read` |
| <a id="r12"></a>12 | RabbitMQ 4.4 documentation, Free Disk Space Alarms [link](https://www.rabbitmq.com/docs/disk-alarms) | `read` |
| <a id="r13"></a>13 | RabbitMQ 4.4 documentation, Memory and Disk Alarms [link](https://www.rabbitmq.com/docs/alarms) | `read` |
| <a id="r14"></a>14 | RabbitMQ 4.4 documentation, Queue Length Limit [link](https://www.rabbitmq.com/docs/maxlength) | `read` |
| <a id="r15"></a>15 | Amazon SQS Developer Guide, Standard queue quotas, read in December 2026 [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-queues.html) | `read` |
| <a id="r16"></a>16 | Amazon SQS Developer Guide, Message quotas, read in December 2026 [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html) | `read` |
| <a id="r17"></a>17 | Slack Engineering, "Scaling Slack's Job Queue" [link](https://slack.engineering/scaling-slacks-job-queue/) | `read` |
| <a id="r18"></a>18 | Maurer, "Fail at Scale", *ACM Queue* 13(8), 2015 [link](https://queue.acm.org/detail.cfm?id=2839461) | `read` |
| <a id="r19"></a>19 | Level.io status page, "Delayed Processing of Background Jobs", incident 296444 [link](https://status.level.io/en/incident/296444) | `read` |
| <a id="r20"></a>20 | AMQP 0-9-1 specification, 2.3.5 Frame Details, 4.2 Wire-Level Format, and class basic in its [XML form](https://www.rabbitmq.com/resources/specs/amqp0-9-1.xml) [link](https://www.rabbitmq.com/resources/specs/amqp0-9-1.pdf) | `read` |
| <a id="r21"></a>21 | Amazon SQS API Reference, ReceiveMessage, read in December 2026 [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_ReceiveMessage.html) | `read` |
| <a id="r22"></a>22 | Amazon SQS API Reference, DeleteMessage, read in December 2026 [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_DeleteMessage.html) | `read` |
| <a id="r23"></a>23 | GitHub Availability Report: July 2024, 14 August 2024 [link](https://github.blog/news-insights/company-news/github-availability-report-july-2024/) | `read` |
| <a id="r24"></a>24 | Apache Kafka 4.4 documentation, Group Configs, `share.*` [link](https://kafka.apache.org/44/configuration/group-configs/) | `read` |
| <a id="r25"></a>25 | PostgreSQL 17 documentation, pageinspect [link](https://www.postgresql.org/docs/17/pageinspect.html) | `read` |
| <a id="r26"></a>26 | PostgreSQL source, `htup_details.h`, tag REL_17_5 [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_5/src/include/access/htup_details.h) | `read` |
| <a id="r27"></a>27 | Apache Kafka 4.4 documentation, Broker Configs, `log.retention.hours` [link](https://kafka.apache.org/44/configuration/broker-configs/) | `read` |
| <a id="r28"></a>28 | SQLite documentation, PRAGMA fullfsync [link](https://www.sqlite.org/pragma.html) | `read` |
