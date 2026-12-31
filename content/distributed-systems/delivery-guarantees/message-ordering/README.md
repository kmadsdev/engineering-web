<!-- AD-08.85 | deep | M -->
# Message Ordering
`AD-08.85` [Distributed Systems](../../README.md) › Messaging › Delivery Guarantees · about 64 minutes

An order in a web shop is paid, and a moment later the customer cancels it. If the warehouse hears of the two in the wrong order, it sends out a parcel that nobody wants. This page shows where two messages change places, why that never happens in a test, and how to keep the order that matters without doing everything one after the other. After it you can choose the right key for a topic, work on one lane with sixteen workers, and tell which setting quietly gives the order up.

The mean part: every program on the way may work without a mistake, and the result is wrong all the same.

**Needs**: nothing for Level 1. For Level 2 it helps to know [Log-Based Streaming](../../messaging-models/log-based-streaming/README.md). **Leads to**: [Consumer Groups](../../messaging-models/consumer-groups/README.md), [Causal Consistency](../../consistency-models/causal-consistency/README.md), [Idempotent & Transactional Producers](../../log-internals/idempotent-transactional-producers/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Varnish on Bare Wood</a></td><td>How two careful people ruin a door</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">A Pile for Each Painter</a></td><td>Work side by side, and still in order</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Two Traps & a Note on the Door</a></td><td>How a good plan is broken by a kind thought</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Workshop to Computer</a></td><td>Orders instead of doors, messages instead of slips</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Keeping Order -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Keeping Order</h3>
    <h8>Where it breaks, and what holds it</h8></td>
    <td nowrap><code>KO-05</code></td><td><a href="#ko-05">Seven Places Where Order Is Lost</a></td><td>From two threads in the shop to two owners of one lane</td></tr>
    <tr><td nowrap><code>KO-06</code></td><td><a href="#ko-06">The Partition Key</a></td><td>Choose the thing whose events must not overtake each other</td></tr>
    <tr><td nowrap><code>KO-07</code></td><td><a href="#ko-07">Per Key, Causal & Total Order</a></td><td>Three strengths, and what each one costs per second</td></tr>
    <tr><td nowrap><code>KO-08</code></td><td><a href="#ko-08">Versions in Events</a></td><td>Handlers that don't mind the order, because each event says how new it is</td></tr>
    <tr><td nowrap><code>KO-09</code></td><td><a href="#ko-09">Kafka, SQS FIFO, Pub/Sub & RabbitMQ</a></td><td>The unit of order in each, and what breaks it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- How Messages Swap -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>How Messages Swap</h3>
    <h8>Slow motion, formula, bytes</h8></td>
    <td nowrap><code>SW-10</code></td><td><a href="#sw-10">The Race in a Thread Pool</a></td><td>Why it never happens in a test, and in every second case behind a backlog</td></tr>
    <tr><td nowrap><code>SW-11</code></td><td><a href="#sw-11">The Retry on One Connection</a></td><td>Two requests on their way, and the first one comes back</td></tr>
    <tr><td nowrap><code>SW-12</code></td><td><a href="#sw-12">14 Bytes That Keep the Order</a></td><td>Producer ID, epoch and sequence number in Kafka's batch header</td></tr>
    <!-- Keeping the Lane -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Keeping the Lane</h3>
    <h8>From the reader to the table</h8></td>
    <td nowrap><code>KL-13</code></td><td><a href="#kl-13">A Lane per Key in One Consumer</a></td><td>Many threads on one partition, and a bookmark that waits</td></tr>
    <tr><td nowrap><code>KL-14</code></td><td><a href="#kl-14">Retry Queues & Parked Keys</a></td><td>What waits when one event can't be done, and how much</td></tr>
    <tr><td nowrap><code>KL-15</code></td><td><a href="#kl-15">More Partitions at Noon</a></td><td>A change that's done in a second, and wrong orders for ten minutes</td></tr>
    <tr><td nowrap><code>KL-16</code></td><td><a href="#kl-16">Gaps & Late Checks</a></td><td>What to do when number 3 arrives and number 2 doesn't</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>One default, one lane on purpose, many lanes in one</h8></td>
    <td nowrap><code>RC-17</code></td><td><a href="#rc-17">Kafka's Default, 2021 to 2022</a></td><td>A protection that was announced, and wasn't on</td></tr>
    <tr><td nowrap><code>RC-18</code></td><td><a href="#rc-18">The New York Times' Single Partition</a></td><td>When one lane for everything is the right answer</td></tr>
    <tr><td nowrap><code>RC-19</code></td><td><a href="#rc-19">Monzo's Lanes, 2024</a></td><td>A bank takes locks out of its network and into one program</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Six steps</h8></td>
    <td nowrap><code>BY-20</code></td><td><a href="#by-20">Six Steps from One Pile to Numbered Events</a></td><td>From a ruined door to a reader that notices a gap</td></tr>
    <tr><td nowrap><code>BY-21</code></td><td><a href="#by-21">Break It</a></td><td>A third pile, while slips are still waiting</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Exercises</a></td><td>Four questions, from a sum to a race</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-23</code></td><td><a href="#rf-23">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-24</code></td><td><a href="#rf-24">Glossary</a></td><td>The words of this page, with their picture</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A workshop, three hundred doors and two painters. No computer needed.

<a id="id-01"></a>
## `ID-01` Varnish on Bare Wood
<!-- The Idea | A scene | How two careful people ruin a door -->
Jette runs a workshop that paints doors. An old hotel has sent her three hundred of them. Every door needs three jobs, and always in this order: first the primer, so that the paint holds. Then the color. Then a clear varnish that protects it. Jette writes each job on a slip of paper, "door 7: color", and puts it under the others on a pile. Whoever is free takes the top slip.

![Three open cans of paint, red, green and blue. A wide brush has just been dipped into the blue one](./figures/blue-paint.jpg)
*Figure 1: The color takes the longest, because it has to be stirred first. That's all it needs for the accident. Photo: United Soybean Board, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Open_Soy_Paint_Cans_%2810481728754%29.jpg). Scaled down.*

Cyril works alone at first. He takes slip after slip, and every door comes out right. But it's slow. Primer takes 15 minutes, color 30 and varnish 15, with the drying under hot lamps included. That's an hour per door, so three hundred hours, or 37 and a half working days.

So Priya joins him. Now two people take slips from the same pile.

![Three pictures. At 9:15 Cyril has the slip for the color of door 7 and stirs the blue. At 9:20 Priya takes the next slip and varnishes door 7, which only has its primer. At 9:45 Cyril puts the blue on top of the varnish](./figures/ruined.svg)
*Figure 2: Cyril took his slip before Priya took hers. He was only slower.*

Door 7 has its varnish under the color. The blue will peel off, and the door is ruined. Who made the mistake? Nobody. Both took the top slip, and both did exactly what it said. **The slips were in the right order on the pile. The work wasn't.**

<a id="id-02"></a>
## `ID-02` A Pile for Each Painter
<!-- The Idea |  | Work side by side, and still in order -->
Jette could send Priya home. Then all nine hundred slips are done one after the other again, and it takes 37 and a half days.

But she asks herself a better question: which slips really have to wait for each other? The color of door 7 has to wait for the primer of door 7. It doesn't have to wait for anything on door 8. The two doors have nothing to do with each other.

So she makes two piles. All slips of the odd doors go to Cyril, all slips of the even ones to Priya.

![Two pictures. Cyril's pile holds the color and the varnish of door 7 and the primer of door 9. Priya's pile holds the color and the varnish of door 8 and the primer of door 10](./figures/piles.svg)
*Figure 3: All slips of one door lie in one pile, and one person works through it from top to bottom.*

While Cyril stirs, the varnish of door 7 waits in his pile, and nobody else can take it. Priya paints on. The three hundred doors take about 19 days instead of 37 and a half, and each of them gets its jobs in order.

**Order is needed for each door, and never for the whole workshop.**

<a id="id-03"></a>
## `ID-03` Two Traps & a Note on the Door
<!-- The Idea |  | How a good plan is broken by a kind thought -->
The plan with the piles is good. Two everyday events break it.

![Two pictures. Cyril has no blue and puts the color of door 9 aside, so his next slip is the varnish of door 9. The new painter Joris has the varnish of door 11 on his new pile, while its color still lies on Cyril's old pile](./figures/traps.svg)
*Figure 4: Twice somebody means well, and twice a varnish comes before its color.*

- **The slip put aside.** The blue for door 9 is empty. Cyril doesn't want to stand around, so he lays the slip aside: "I'll do that later." His next slip is the varnish for door 9, and he paints it onto the bare primer.
- **The third painter.** On Wednesday Joris starts. Jette divides the doors anew, by counting through: one for Cyril, two for Joris, three for Priya, four for Cyril, and so on. Door 11 falls to Joris. Its color was written yesterday and lies on Cyril's pile, under ten other slips. Its varnish is written today and lies on top of the new pile of Joris.

Each trap has its cure, and there's a third cure that helps against both.

![Three pictures. Cyril puts both slips of door 9 aside. Joris waits with the varnish of door 11 until Cyril's old pile, where its color lies, is empty. Joris holds step 3 for door 11, and the note on the door says that only step 1 is done](./figures/cures.svg)
*Figure 5: Either nothing of a door can overtake, or somebody notices that it did.*

- If one slip of a door is put aside, **all later slips of this door** wait with it. The other doors go on.
- Before the doors are divided anew, **the old piles are emptied**.
- Jette numbers the steps of each door: 1, 2, 3. A note on the door says which one was done last. Joris comes with step 3, reads "done: step 1", and stops, because step 2 is missing. The note doesn't care why. It would have saved door 7 as well.

<a id="id-04"></a>
## `ID-04` From Workshop to Computer
<!-- The Idea |  | Orders instead of doors, messages instead of slips -->
You buy a kettle in a web shop. Your order gets the number 7001. The shop's order program writes a short message for each thing that happens to it: *created*, *paid*, *canceled*. Other programs read these messages, for example the one of the warehouse. It keeps a list with the state of each order, and whatever is "paid" gets packed.

You pay, and right after that you change your mind. Two messages lie there, *paid* and *canceled*, in the right order. The warehouse has two workers at the job, to be faster. A **worker** is a part of a program that does one thing after the other, like a painter. One takes *paid* and has to ask the bank something, which takes a moment. The other one takes *canceled* and is done at once. The list says "canceled" for a very short time, and then the slow one writes "paid" over it. The kettle is on its way to you.

The two traps come along as well. The bank doesn't answer, so *paid* is put aside for later, and *canceled* goes first. Or the shop takes on a third worker and divides the orders anew, while old messages are still waiting.

The cures are the same as for the doors. Each order has its lane. And each message about 7001 carries its number, 1, 2 or 3, and the list keeps the highest: that's the note on the door. Jette, who writes the slips and puts them on the right pile, is a program too.

![Above, one pile with paid and canceled, two workers, and a list that says canceled first and then paid. Below, both messages of order 7001 go through one lane to one worker, those of order 7002 through another, and the list ends at canceled](./figures/computer.svg)
*Figure 6: Above, the ruined door as an order. Below, two piles in a computer.*

| Word | In the workshop | In plain words |
|---|---|---|
| **Message** | a slip | a short note from one program to another |
| **Key** | the number of the door | what decides which messages belong together, here the number of the order |
| **Lane** | a painter's pile | a row of messages that are worked through one after the other |
| **Worker** | Cyril, Priya, Joris | whoever takes a message and does what it says |
| **Overtaking** | varnish before color | a later message is done before an earlier one |
| **Retry** | the slip put aside | doing something again that didn't work the first time |
| **Version** | the note "done: step 1" | a number that says how far a thing has come |

**Where the picture stops being true.** A painter can see that a door has no color yet. A program sees nothing: it writes "canceled" into its list, whatever stood there before. In return a list can be corrected, and a ruined door can't. That's why a program may often just leave out an old message that comes too late, while a door needs all three jobs.

**Where you've met it.** In a chat, "yes, gladly!" sometimes stands above the question that it answers. And an old mail that says "your parcel will arrive tomorrow" comes in after the parcel.

**In one breath**: messages about the same thing have to be worked through in their order, and all others may run side by side. So every thing gets one lane, and one worker at a time. And because lanes get mixed up now and then, each message carries a number, so that somebody notices.

Which part of a real system is the pile, who decides about the lanes, and what does it cost to put everything into one?

# Level 2: How it works
The workshop is a web shop now, with a million orders a day instead of three hundred doors. One minute there is a thousandth of a second here.

These words come up from here on:

- A **server** is a computer that answers others over a network. What one asks the other is a **request**, and it goes over a **connection**, a line that stays open between the two. **ms** is a thousandth of a second.
- A **database** keeps data in **tables**, one **row** per thing, here one per order. A **transaction** is a group of changes that happen all together or not at all. A **lock** makes sure that only one program at a time works on something: whoever wants it too has to wait.
- An **event** is a message that says what has happened: "order 7001 is paid". A program that writes events is a **producer**, one that reads them a **consumer**. Several events that travel together are a **batch**.
- A **broker** is a server that keeps events and hands them out. [Kafka](../../brokers/apache-kafka/README.md), RabbitMQ, Amazon SQS and Google Pub/Sub are brokers.
- A **topic** is a named stream of events, here `orders`. It's divided into **partitions**. Each partition is a **log**: new events are added at its end, and each gets the next number, its **offset**.
- A **hash** turns a key into a number that looks random and is always the same for the same key. Divide the hash by the number of partitions, and the remainder is the partition (the remainder is also called *modulo*): that's Jette's "odd or even". More about it is in [Hash Partitioning](../../sharding-strategies/hash-partitioning/README.md).
- A **consumer group** is a team of programs that share the partitions. Each partition belongs to one **member** at a time ([Consumer Groups](../../messaging-models/consumer-groups/README.md)).
- To **commit** an offset is to move the bookmark: "I'm done up to here". After a crash the reading goes on from the bookmark.
- A **thread** is a worker inside a program. A **pool** is a group of them that share one pile.
- A **backlog** is what has been written and not yet read.

This is the way of one event:

1. The customer pays. The order service changes the row of order 7001 in its database and raises its version from 1 to 2.
2. Its producer computes the hash of the key `7001`. It says partition 2 of 12.
3. The broker adds the event at the end of partition 2, behind *created*.
4. The member that owns partition 2 reads it.
5. The member does the work and writes "paid" into the table of the warehouse.
6. It commits the offset.

![The order service changes its database and sends events to the broker. Order 7002 goes to partition 0, order 7001 to partition 2. Each partition has one member, and both write into the table of the warehouse](./figures/parts.svg)
*Figure 7: Two of the twelve partitions. Order 7001 always goes the lower way.*

The order can break at every one of these steps.

## Reference topic
| Parameter | Value | Origin |
|---|---|---|
| Orders | 1,000,000 a day = 11.6/s, with 4 events each | set |
| Peaks | 4 times the average on the strongest evening of a normal week, for 3 hours. 10 times at the peak of Black Friday | set |
| Events | 4,000,000 / 86,400 = 46/s on average, 185/s on the strong evening, 463/s at the peak of Black Friday | calc |
| Topic `orders` | 12 partitions, key = number of the order | set |
| Work per event | 20 ms on average | set |
| Order 7001 | *created* 15 ms, *paid* 30 ms, *canceled* 15 ms of work, the mean is 20 | set |
| One lane with one worker | 1 / 0.020 s = 50 events/s | calc |
| 12 partitions, one worker each | 12 × 50 = 600 events/s, at the peak 463 / 600 = 77 % busy | calc |
| Producer | up to 5 requests on their way at a time on one connection | Kafka's default [[1]](#r1) |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. An order that's canceled has only three events.

<a id="ko-05"></a>
## `KO-05` Seven Places Where Order Is Lost
<!-- Keeping Order | Where it breaks, and what holds it | From two threads in the shop to two owners of one lane -->
The pile was in order, and still the varnish came first. In a computer the same thing can happen before the pile, in it and behind it.

| # | Place | How two events change places | What helps |
|---:|---|---|---|
| 1 | Before sending | One thread saves version 2, another one version 3, and the second one sends first | the event is first written into a table of the same database, and one program sends from there in the order of the versions (an [outbox](../../transaction-protocols/transactional-outbox/README.md)) |
| 2 | On the way to the broker | The first of two requests fails and is sent again, behind the second | numbers that the broker checks ([SW-11](#sw-11)) |
| 3 | Between partitions | The two events have different keys, or none | the same key ([KO-06](#ko-06)) |
| 4 | When partitions are added | The hash sends the key to another partition, while the old one still has a backlog | empty the old ones first ([KL-15](#kl-15)) |
| 5 | In the consumer | Two threads take them from one pile | a lane per key ([KL-13](#kl-13)) |
| 6 | After a failure | One event is put aside, the next one isn't | the whole key waits ([KL-14](#kl-14)) |
| 7 | When a lane changes its owner | The old member is still at work on *paid* while the new one already does *canceled* | finish or stop the open work before the change ([KL-13](#kl-13)), and a version, checked in the database ([KO-08](#ko-08)) |

Places 1 and 7 are the ones that people forget. In 1 the order is wrong before any broker has seen the events, so no setting of the broker can repair it. In 7 the broker did everything right as well: it gave the partition to somebody else, but it can't stop a program that's still running. The bank Monzo takes a lock on each partition for this reason, before its programs accept any event. [[2]](#r2)

Two services that both write about order 7001, say the order service and the payment service, are place 1 again. Their events have no common order that a broker could keep: it stores them as they arrive. Either one of the two owns the order and numbers the events, or the reader must be able to live with any order.

<a id="ko-06"></a>
## `KO-06` The Partition Key
<!-- Keeping Order |  | Choose the thing whose events must not overtake each other -->
What's the "door" in your system? That's the key. The producer hands it over with the event, and all events with the same key land in the same partition, as long as the number of partitions stays the same.

| Key | In order | Side by side | Trouble |
|---|---|---|---|
| none | nothing | everything | two events of one order can lie anywhere |
| number of the order | the events of one order | a million orders a day | two orders of one customer can overtake each other |
| number of the customer | all orders of one customer | millions of customers | a customer who orders all day is limited to one lane |
| shop, in a market of many shops | all orders of one shop | as many as there are shops | the biggest shop fills its lane |
| the same constant for everybody | everything | nothing | the whole topic does 50 events/s |

- **Take the smallest thing that's still whole.** If the rule is "a canceled order isn't sent", the order is enough. If it's "the first order of a customer gets a discount", it has to be the customer.
- **Everybody who writes must use the same key and the same hash.** Kafka's clients in Java and in C don't use the same hash by default, so two services in two languages can send order 7001 to two partitions. [Hash Partitioning](../../sharding-strategies/hash-partitioning/README.md) shows it with real numbers.
- **One key is never faster than one worker.** At 20 ms per event that's 50 events/s. Say the key is the shop, and one shop has a tenth of all events. That's 46.3/s at the peak, and its partition also carries a twelfth of everybody else's, 417 / 12 = 35/s. So 81/s meet a worker that does 50, and the lane falls behind. With a lane per key inside the consumer ([KL-13](#kl-13)) the others move aside, and the shop alone still fills 93 % of its lane. With a fifth of the events, 93/s, nothing helps but a smaller key, for example shop *and* order.

<a id="ko-07"></a>
## `KO-07` Per Key, Causal & Total Order
<!-- Keeping Order |  | Three strengths, and what each one costs per second -->
Jette could demand that all nine hundred jobs are done exactly in the order in which she wrote them. It would be right, and it would take one painter 37 and a half days. There are three strengths of order, and the strongest is seldom needed.

| Order | What it promises | What waits for what | At 20 ms per event |
|---|---|---|---|
| **Per key** | the events of one order, one after the other | an event waits for its own order only | 50/s per order, 600/s with 12 lanes |
| **Causal** | whatever was caused by something comes after it, also across topics | a refund waits until the payment that it refunds has been seen | as per key, plus the waits |
| **Total** | everybody sees everything in one and the same order | every event waits for all before it | 50/s for the whole shop |

**One lane for everything** is worked out quickly. On an average day 46 of 50 events/s arrive, so the lane is 93 % busy. On the strong evening 185/s arrive and 50 are done, so 135 more lie there each second. After three hours that's 135 × 10,800 = 1,458,000 events. These three hours bring half of the day's 4 million events, so in the other 21 hours about 26/s arrive. That leaves 24/s to catch up with, and it takes about 17 hours. Whoever cancels at the end of the evening stands behind all of them and is heard after 1,458,000 / 50 = 29,160 s, about 8 hours. If the work took 0.5 ms instead of 20, one lane would do 2,000/s, and total order would be no problem at all. **So it isn't order that's expensive, but slow work in a single line.** The New York Times keeps everything in one partition for good reasons ([RC-18](#rc-18)).

**Causal order** is needed when two topics talk about the same thing. *Refund for 7001* in the topic `payments` can be read before *paid* in the topic `orders`, since a broker promises nothing between two topics. The usual cure is that the later event names what it depends on: "refund for order 7001, needs version 2". A reader that has only seen version 1 waits. [Causal Consistency](../../consistency-models/causal-consistency/README.md) has the general rule, and [Lamport Clocks](../../time-order/lamport-clocks/README.md) the numbers behind it.

```mermaid
flowchart TB
    A["Two events:<br/>may they change places?"] -->|yes| N["No order:<br/>any number of workers"]
    A -->|no| B["In one topic, and about<br/>the same thing?"]
    B -->|yes| K["That thing is the key:<br/>one lane per key"]
    B -->|"no, but one<br/>caused the other"| C["The later one names<br/>the earlier one"]
    B -->|"no, and everybody<br/>must see one order"| T["One lane for all:<br/>keep the work short"]
```
*Figure 8: Ask it for each pair of events, not for the system as a whole.*

<a id="ko-08"></a>
## `KO-08` Versions in Events
<!-- Keeping Order |  | Handlers that don't mind the order, because each event says how new it is -->
For events that say how things are, such as "is canceled", the note on the door helps against all seven places at once, and it costs one number. For events that say what to do, such as "take 50 points off", it only shows that something is missing. The event of order 7001 looks like this:

```json
{"order": 7001, "version": 3, "status": "canceled", "total_cents": 4900}
```

The warehouse stores the version next to the status, and takes an event only if its version is higher. In SQL, the language of most databases, that's one statement. It says: put in a new row for 7001. If there is one already, change it, but only if the new version is higher.

```sql
INSERT INTO orders VALUES (7001, 3, 'canceled')
ON CONFLICT (id) DO UPDATE SET version = excluded.version, status = excluded.status
WHERE excluded.version > orders.version;
```

If *paid* with version 2 comes afterwards, the last line is false, and nothing happens. [BY-20](#by-20) runs it with all six orders of the three events, and the result is always "canceled".

- **Who gives out the version?** The owner of the order, in the same transaction that changes it: `SET status = 'paid', version = version + 1`. A time stamp isn't a version, because the clocks of two servers disagree ([Clock Skew & NTP](../../time-order/clock-skew-ntp/README.md)).
- **Keep the row when the order is over.** If a clean-up deletes the row of 7001, its version is gone too, and a late *paid* is put in as a new row. Step 5 in [BY-20](#by-20) does it with the statement above, and the table says "paid" again. So mark the row as ended, and delete it only when no old event can arrive any more, not even from a dead-letter queue or a second reading of the log.
- **Skipping only works with states.** "The status is canceled" makes every older event needless. "Take 50 points off" doesn't: if it arrives first, "give 50 points" still has to be done. Such events mustn't be skipped but have to wait for each other ([KL-16](#kl-16)).
- **What was done can't be skipped any more.** If the parcel left when *paid* came, a late version number doesn't bring it back. Before such a step the warehouse claims the order at its owner. A claim is a change that only works while a condition is true, so check and change can't be separated: `UPDATE orders SET status = 'shipping', version = version + 1 WHERE id = 7001 AND status = 'paid'`. If one row has changed, the parcel may leave, and canceling is refused from then on and becomes a return. If none has changed, the customer was faster. Asking "is 7001 still paid?" isn't enough, because the answer can be old a moment later. Exercise 2 in [BY-22](#by-22) runs both.

| Situation | Take |
|---|---|
| The event holds the whole state, and only the last one counts | version, skip the older ones |
| The event holds a change | one lane per key, and wait when a number is missing |
| Something leaves the house: money, a parcel, a mail | one lane per key, version, and a claim at the owner |

<a id="ko-09"></a>
## `KO-09` Kafka, SQS FIFO, Pub/Sub & RabbitMQ
<!-- Keeping Order |  | The unit of order in each, and what breaks it -->
Every broker has its own word for the pile, and its own small print. The two cloud services have no version numbers, so their rows show the manuals of December 2026.

| Broker | Unit of order | What breaks it |
|---|---|---|
| **Kafka 4.4** | the partition | a retry with `enable.idempotence=false` [[1]](#r1), more partitions [[3]](#r3). In a *share group*, another kind of team, several consumers get events of one partition [[4]](#r4), "at the expense of record ordering" [[29]](#r29) |
| **Amazon SQS FIFO** | the message group: each message must name one | a dead-letter queue, says Amazon itself [[5]](#r5) |
| **Google Pub/Sub** | the ordering key, if ordering is switched on in the subscription | publishing one key in two regions (groups of data centers), and a dead-letter topic [[6]](#r6) |
| **RabbitMQ 4.4** | the queue, for messages that came the same way in: one connection's *channel* and one *exchange*, its entrance | several consumers on one queue, or a consumer that gives messages back in another order than it got them [[7]](#r7)[[27]](#r27) |

A **dead-letter queue** is where messages go that have failed too often ([Dead-Letter Queues](../dead-letter-queues/README.md)). Notes on each:

- **SQS FIFO** does the lanes for you. While a message of group 7001 is in work, it hands out no further message of this group, and others go on. [[8]](#r8) But one call can bring up to ten messages of the same group. [[8]](#r8) Your program has to work through them one after the other, and stop at the first that fails. Unless it's switched to its high-throughput mode, a queue accepts 300 calls per second for sending, 300 for receiving and 300 for deleting. With ten messages per call that's at most 3,000 messages/s. [[9]](#r9) A repeated send is recognized for 5 minutes. [[28]](#r28) If your program sends *paid* again after that, it's a new message, behind *canceled*.
- **Pub/Sub** delivers a message again if the reader doesn't report "done" in time. For a key it then sends that message and all later ones again, *also those that were already confirmed*. One key can take 1 MB/s. [[6]](#r6)
- **RabbitMQ** can be told to serve only one of several consumers, with *single active consumer*. The others stand by. [[10]](#r10) A message that's given back returns to its old place in the queue if possible. The manual adds two conditions: the consumer gives messages back in the order in which it got them, and a *quorum queue*, the kind with several copies, has a delivery limit, because only then do they come back at the front. [[27]](#r27) Since version 4.0 the limit is 20 failed deliveries by default. After that the message is thrown away or goes to a dead-letter queue, and the later ones go on without it. [[30]](#r30) One more follows from this, though the manual doesn't spell it out: what the consumer already holds doesn't go back with message 1. If it may hold more than one (the setting is called *prefetch*), it can finish message 2 before message 1 comes again. So set it to 1, or let the later ones of this key wait in your program.
- **Kafka** needs these four lines in the producer. *Idempotent* means that sending twice stores once: the producer numbers what it sends. `acks=all` means that the broker says "stored" only when all copies that are up to date have it, and with `acks=1` one copy is enough. The third line is the number of requests that may be on their way at a time, the fourth how often a failed one is sent again.

```properties
enable.idempotence=true
acks=all
max.in.flight.requests.per.connection=5
retries=2147483647
```

The Java client of Kafka 4.4 behaves like this even if you write none of them. [[1]](#r1) Write the first line down all the same. Say a colleague sets `acks=1` one day, which doesn't go together with the numbers. If the first line isn't there, the numbers are switched off without an error. If it is, the producer refuses to start. [[1]](#r1) Other clients have other defaults: librdkafka 2.16, the C library behind many other languages, has it switched off. [[11]](#r11)

Order 7001 has one key, one lane and a version now. How exactly does *canceled* get past *paid* if one of them is missing, and how often?

# Level 3: Under the hood
Two events, 1 ms or 1,000 places apart, and everything that can come between them.

| Object | Value | Origin |
|---|---|---|
| Kafka | 4.4.0, broker and Java client | [[12]](#r12)[[13]](#r13)[[14]](#r14) |
| One way from producer to broker | 0.3 ms | set |
| Copy to a follower and back | 0.6 ms | set |
| Wait before a retry | 100 ms (`retry.backoff.ms`) | Kafka's default [[1]](#r1) |
| Wait for company before sending | 0 ms (`linger.ms`), the default is 5 [[1]](#r1) | set |
| Copies of a partition | 3, and at least 2 must be in sync for a write | set |
| Machine of the measurement | Apple M1 Max, macOS 27.3, Python 3 | |

<a id="sw-10"></a>
## `SW-10` The Race in a Thread Pool
<!-- How Messages Swap | Slow motion, formula, bytes | Why it never happens in a test, and in every second case behind a backlog -->
Two workers take from one pile, and the faster job wins. Here is Figure 2 once more, with a program instead of the painters. A minute is a millisecond.

![Slow motion in six steps. Worker 1 takes created and then paid, which needs 30 ms. Worker 2 takes canceled at 20 ms and writes it at 35 ms. Worker 1 writes paid at 45 ms, over canceled](./figures/race.svg)
*Figure 9: Both events were taken in the right order, 5 ms apart. They were finished in the wrong one.*

| ms | Worker 1 (Cyril) | Worker 2 (Priya) | Status of 7001 |
|---:|---|---|---|
| 0 | takes 7001 *created*, 15 ms | | |
| 5 | | takes 7002 *created*, 15 ms | |
| 15 | writes it, takes 7001 *paid*, 30 ms | | created |
| 20 | | takes 7001 *canceled*, 15 ms | created |
| 35 | | writes it | **canceled** |
| 45 | writes it | | **paid** |

**The rule**: an event is overtaken if its work lasts longer than the head start plus the work of the next one. Here 30 > 5 + 15.

So how often? That depends on what lies between the two events. Take work that lasts 20 ms on average with an exponential distribution: many short jobs, a few long ones.

**Behind a backlog** all N workers are always busy. *paid* is in work. Before *canceled* is even taken, the other workers must finish as many events as the two are places apart, d. The next one to finish is one of the others with a chance of (N − 1)/N. Once both are in work, each is first in half of the cases:

> overtaken = ½ × ((N − 1)/N)^d

By hand for 16 workers and 10 places: (15/16)^10 = 0.524, half of it is 26.2 %. The simulation says 26.03 %.

```text
$ python3 pool.py
Backlog, the two events of an order stand side by side, 100,000 orders:
workers    wrong   simulated  formula
      1        0       0.0%     0.0%
      2   24,994      25.0%    25.0%
      4   37,466      37.5%    37.5%
     16   47,115      47.1%    46.9%

The same, further apart in the log (simulated with 50,000 orders):
places apart     4 workers  16 workers  64 workers
           1        37.49%      46.86%      48.72%
           3        21.28%      40.95%      48.09%
          10         2.88%      26.03%      42.19%
          30         0.01%       7.09%      31.12%
         100         0.00%       0.08%      10.50%
         300         0.00%       0.00%       0.40%

No backlog, there's always a free worker. The second event comes later by
    0 ms: 5.00e-01 are overtaken
   20 ms: 1.84e-01 are overtaken
  100 ms: 3.37e-03 are overtaken
  500 ms: 6.94e-12 are overtaken

1 event in 1,000 is tried again after 5 s, and `paid` follows `created` after 2 s:
1,000 of 1,000,000 orders a day are overtaken
```

![Three falling curves of the share of overtaken pairs against the distance in the log. At ten places 4 workers have 3 percent, 16 workers 26 and 64 workers 42](./figures/distance.svg)
*Figure 10: Two events that lie far apart are safe, and "far" grows with the number of workers. Lines from the formula, dots simulated by pool.py.*

Three things follow from the output:

- **One worker never swaps anything.** With 2 it's a quarter of the pairs that lie side by side, with 16 nearly half.
- **On a quiet day nothing happens.** If a worker is always free, only time counts. Somebody who tests by hand clicks "pay" and "cancel" at least half a second apart, and the chance is 7 in a million million. After an outage the same two events are read back to back.
- **The retry is what hurts on quiet days.** Work isn't always 20 ms. If one event in 1,000 has to be tried again after 5 s, and *paid* follows *created* after 2 s, then *created* is overtaken each time: 1,000 orders a day out of a million.

<a id="sw-11"></a>
## `SW-11` The Retry on One Connection
<!-- How Messages Swap |  | Two requests on their way, and the first one comes back -->
Now one step earlier: the slips haven't reached the pile yet. The producer doesn't wait for an answer before it sends the next request. Up to five may be on their way. That's fast, and it's enough for a swap.

A partition has three copies: one server, the leader, takes the writes, and two **followers** copy them. With `acks=all` the broker refuses a write if fewer than two copies are up to date, "in sync" (`min.insync.replicas=2`). Both followers were restarted some minutes ago and are still catching up. The first one has just made it at 0.7 ms, right after *paid* was refused.

![Slow motion in five steps, two logs side by side. Paid is refused in both. Without numbers canceled is stored at once and paid lands behind it. With numbers canceled is refused with error 45 until paid is there](./figures/retry.svg)
*Figure 11: The same bad luck twice. The numbers cost canceled about 100 ms, and keep it behind paid.*

This is a model of the exchange with the times of the table, and not a recording from a Kafka cluster:

```text
$ python3 retry.py
enable.idempotence=false
    0.0 ms  producer: sends paid
    0.3 ms  broker: paid refused, error 19, only 1 copy in sync
    1.0 ms  producer: sends canceled
    1.3 ms  broker: canceled stored at offset 4311
    2.2 ms  producer: canceled is confirmed
  100.6 ms  producer: sends paid again
  100.9 ms  broker: paid stored at offset 4312
  101.8 ms  producer: paid is confirmed
  the log:   4310 created, 4311 canceled, 4312 paid

enable.idempotence=true
    0.0 ms  producer: sends paid, number 1
    0.3 ms  broker: paid refused, error 19, only 1 copy in sync
    1.0 ms  producer: sends canceled, number 2
    1.3 ms  broker: canceled refused, error 45, number 2 came, 1 is next
  100.6 ms  producer: sends paid again, alone
  100.9 ms  broker: paid stored at offset 4311
  101.8 ms  producer: paid is confirmed
  101.8 ms  producer: sends canceled again
  102.1 ms  broker: canceled stored at offset 4312
  103.0 ms  producer: canceled is confirmed
  the log:   4310 created, 4311 paid, 4312 canceled
```

- **Without numbers** each request stands alone. The first is refused with error 19, `NOT_ENOUGH_REPLICAS`. 1 ms later all is well again, and the second is stored. The retry comes 100 ms later and goes to the end of the log. From then on every reader sees *canceled* before *paid*, today and at every replay. Kafka's manual warns of exactly this. [[1]](#r1)
- **With numbers** the producer counts its events per partition: 0, 1, 2. The broker takes only the next one, as long as it remembers this producer. *canceled* has number 2, but 1 is missing, so it's refused with error 45, `OUT_OF_ORDER_SEQUENCE_NUMBER`. [[13]](#r13) The client knows that this isn't a real failure and sends both again. A batch that's repeated waits until the one before it is through, so that for a moment only one request is on its way. [[14]](#r14)

**Two events in one batch can't swap**, because they're refused or stored together. By default the producer waits up to 5 ms for more events, so our two, 1 ms apart, would normally share one. That's why the table sets `linger.ms=0`. It's no cure: an event 10 ms after *paid* is in the next batch, and still 90 ms ahead of the retry.

`max.in.flight.requests.per.connection=1` keeps the order without numbers as well, as long as nothing else repeats. It costs throughput: with 0.3 ms each way and 0.6 ms for the copy, a connection does at most 1 / 0.0012 = 833 requests/s.

<a id="sw-12"></a>
## `SW-12` 14 Bytes That Keep the Order
<!-- How Messages Swap |  | Producer ID, epoch and sequence number in Kafka's batch header -->
What does the broker compare? Kafka stores events in batches, and each batch begins with a header of 61 bytes. [[15]](#r15) Here is the one with *paid*. wire.py builds it after the documented format, the way the broker would store it at offset 4311:

```text
$ python3 wire.py
  0  baseOffset            00 00 00 00 00 00 10 d7           4311
  8  batchLength           00 00 00 66                        102
 12  partitionLeaderEpoch  00 00 00 07                          7
 16  magic                 02                                   2
 17  crc                   07 85 b2 e3                  126202595
 21  attributes            00 00                                0
 23  lastOffsetDelta       00 00 00 00                          0
 27  baseTimestamp         00 00 01 a2 1c 49 5e 20  1795770900000
 35  maxTimestamp          00 00 01 a2 1c 49 5e 20  1795770900000
 43  producerId            00 00 00 00 00 00 0f a0           4000
 51  producerEpoch         00 00                                0
 53  baseSequence          00 00 00 01                          1
 57  recordsCount          00 00 00 01                          1
 61  the record, 53 bytes
114 bytes in all, 14 of them for the order: 8 + 2 + 4
answer for one partition: 00 00 00 02 00 2d ff ff ff ff ff ff ff ff ...
```

![The 114 bytes of the batch as a strip. Three blue parts in the middle of the header: producer ID with 8 bytes, epoch with 2, sequence number with 4](./figures/batch.svg)
*Figure 12: The blue bytes are all that the order costs, once per batch and not per event. Drawn to scale from the output of wire.py.*

- **producerId** is given out by the broker when the producer starts. **producerEpoch** grows when the same ID goes on with a new count.
- **baseSequence** is the number of the first event in the batch. The next batch has to begin with this number plus the number of events in it.
- **baseOffset** and **partitionLeaderEpoch** stand before the checksum. The broker fills them in, and the checksum of the producer still holds. [[15]](#r15)
- **The answer** is the one that *canceled* gets at 1.3 ms: partition 2 (`00 00 00 02`), then error 45 (`00 2d`), and −1 instead of an offset. [[16]](#r16)

The check in the broker is short, in `ProducerAppendInfo.java`: [[12]](#r12)

```java
if (!(currentEntry.producerEpoch() == RecordBatch.NO_PRODUCER_EPOCH || inSequence(currentLastSeq, appendFirstSeq))) {
    throw new OutOfOrderSequenceException(...);
}

private boolean inSequence(int lastSeq, int nextSeq) {
    return nextSeq == lastSeq + 1L || (nextSeq == 0 && lastSeq == Integer.MAX_VALUE);
}
```

The broker remembers the last five batches of each producer and partition, `NUM_BATCHES_TO_RETAIN = 5`. [[17]](#r17) That's how it recognizes a repeated batch, and it's the reason why at most five requests may be on their way. [[1]](#r1)

**What the numbers don't see:**

- **The very first batch.** If the broker knows nothing about this producer in this partition, the first half of the condition is true, and it accepts any number. [[12]](#r12) That's so before the first stored batch, and after the old ones were deleted. Only for producers with the second version of Kafka's transactions does it insist on 0 there. We read this in the code and didn't try it on a cluster. *paid* and *canceled* are safe here because *created* was stored before.
- **A second producer.** A server that restarts gets a new ID and begins at 0. The numbers compare a producer only with itself.
- **Your own retry.** After `delivery.timeout.ms`, 2 minutes by default, the client gives up and reports an error. [[1]](#r1) If your program then sends *paid* again, it's a new event with a new number, and *canceled* may already be there.
- **Anything behind the broker.** The pool of [SW-10](#sw-10) is untouched by all this.

How the ID survives a restart is told in [Idempotent & Transactional Producers](../../log-internals/idempotent-transactional-producers/README.md).

<a id="kl-13"></a>
## `KL-13` A Lane per Key in One Consumer
<!-- Keeping the Lane | From the reader to the table | Many threads on one partition, and a bookmark that waits -->
12 partitions allow 12 workers. If the work takes 200 ms instead of 20, the peak needs 463 × 0.2 = 93 of them. Must the topic get 93 partitions? No. Jette's two piles can also be made *behind* the partition, in the memory of the consumer: a lane for each key that has open events, and a pool of threads that take from any lane that's free.

![Eight events of a partition. Four are done. Orders 7001 and 7004 each have a lane with one event in work and one waiting. The third worker is free. The bookmark stands at 4312, the first unfinished event](./figures/lanes.svg)
*Figure 13: 4315 waits, although worker 3 is free: its order is in work. And the bookmark stays at 4312, although 4313 and 4316 are done.*

The structure is small: a table from key to lane, a list of the keys that are ready, and the set of finished offsets. [BY-20](#by-20) builds it in 60 lines. Two rules make it right:

1. A key is taken off the ready list when its first event is taken, and comes back when that event is **done**.
2. The bookmark moves only over events that are all done. After a crash the finished ones above it are done a second time: here 4313 and 4316. The consumer has to stand that anyway ([At-Least-Once Delivery](../at-least-once-delivery/README.md)).

Both rules need one line in the consumer's configuration: `enable.auto.commit=false`. By default Kafka's client moves the bookmark by itself every 5 s, [[24]](#r24) whether your threads are done or not. After a crash the unfinished events are then never read again. [[25]](#r25)

What does it cost? Real threads in Python on the Apple M1 Max of the table above, 600 orders with *paid* and *canceled* each, and a pause of 2 ms on average as the work. Each row ran three times with other random pauses, and shows the lowest and the highest result. The speeds belong to this machine. The shares of wrong orders follow the formula of [SW-10](#sw-10):

```text
$ python3 lanes.py
way       threads  apart   events/s (3 runs)   wrong of 600 (3 runs)
pool            1      1      335 to    344          0 to 0
pool            4      1    1,402 to  1,449        230 to 234
pool           16      1    5,547 to  5,910        274 to 294
lanes           4      1    1,181 to  1,431          0 to 0
lanes          16      1    5,570 to  5,842          0 to 0
versions        4      1    1,398 to  1,433          0 to 0
versions       16      1    5,478 to  5,979          0 to 0
door           16      1      644 to    673          0 to 0
door           16     50    5,120 to  5,310          0 to 0
```

- **pool** is the plain pool. 4 threads get about 38 % of the orders wrong and 16 threads about 47 %. The formula says 37.5 and 46.9 %.
- **lanes** and **versions** have none, at about the same speed as the pool.
- **door** is the simplest lane: the threads take events strictly in log order, and if the key of the next one is in work, everybody waits. With the pairs side by side it's hardly faster than two threads, however many there are. *canceled* waits for *paid*, then it runs next to the *paid* of the next order, whose *canceled* waits again: never more than two at a time. With 50 places between the two it's nearly as fast as the lanes.
- One thread should do 500/s with pauses of 2 ms and does about 340. The rest is lost between asking for a pause and getting back to work. We didn't split it further, and it's the same in every row.

Confluent's open library Parallel Consumer does lanes for Kafka, with a lane per key as one of three modes. It also stores which offsets above the bookmark are done, packed into the up to 4,096 bytes of text that Kafka allows with a commit. After a restart these aren't repeated. [[18]](#r18)

**When the partition is taken away.** Lanes make place 7 of [KO-05](#ko-05) worse, because there's more open work in memory. Kafka calls `onPartitionsRevoked` in the old member before the new one gets the partition. [[26]](#r26) There the consumer takes no new events of this partition, waits for those in work, commits the bookmark and only then returns. With a time limit, since the group is waiting. If the old member was too slow and has been thrown out, it only hears of it afterwards, through `onPartitionsLost`. [[26]](#r26) Then nothing but the version protects the table.

**When the lanes are full.** The program must not read on without end, and it must not stop asking either. A member that doesn't call `poll()` for 5 minutes (`max.poll.interval.ms`) counts as dead, and its partitions go to others while its threads still write. [[24]](#r24) So it calls `pause()` for the partitions and keeps calling `poll()`, which then brings nothing. [[25]](#r25) Our step 4 leaves both out: it reads a log that ends.

**When it doesn't help**: if one key has all the traffic. A lane is a lane.

<a id="kl-14"></a>
## `KL-14` Retry Queues & Parked Keys
<!-- Keeping the Lane |  | What waits when one event can't be done, and how much -->
The blue is empty. First ask how many doors need blue. If it's only this one, there are three things to do, and the popular one breaks the order. Say *paid* of 7001 holds a gift card that the program can't read, and it takes ten minutes until somebody has corrected that.

| Answer | What waits | In ten minutes on the strong evening | Order of 7001 |
|---|---|---|---|
| **Stop the partition**, try again until it works | everything behind it | 185 / 12 × 600 = 9,250 events | kept |
| **Put the event aside** in a retry topic, go on | only this event | 1 event | **broken**: *canceled* goes first |
| **Park the key**: this event and all later ones of the same order | the events of one order | 1 to 3 events | kept |

**If it's everybody's blue**, for example a bank that doesn't answer for ten minutes, parking is the wrong tool. On the strong evening 185 × 600 = 111,000 events arrive in that time, and a quarter of them are *paid*. That would be about 28,000 parked orders, each with its followers. With a plain retry topic their *canceled* would go first. Then it's better to stop reading, ask the bank now and then, and go on when it answers. The 111,000 events wait in the log, where they're in order.

Parking sounds simple and needs memory. The consumer has to know which keys are parked, also after a restart and also when the partition moves to another member. So the list belongs in a database, written before the offset is committed. When the first event is through, the parked ones go in their order, and only then is the key free again.

And if it never gets through? Then somebody has to decide. Moving the event into a dead-letter queue frees the lane and gives the order up for this key, and that can be right. Monzo does it on purpose: rather that for a single case than a whole queue that stands still until a person looks at it. [[2]](#r2) With a version in the event the damage stays small, since *canceled* is version 3, and a *paid* that's brought back days later is skipped.

<a id="kl-15"></a>
## `KL-15` More Partitions at Noon
<!-- Keeping the Lane |  | A change that's done in a second, and wrong orders for ten minutes -->
Joris comes on Wednesday. A topic gets more partitions with one command, and nothing reports an error.

It's a day on which the readers can't keep up. At noon they're ten minutes behind, so somebody doubles the partitions from 12 to 24. Order 7001 is lucky and stays in partition 2. Order 7005 was paid shortly before noon, is canceled shortly after, and moves.

```text
$ python3 noon.py
order 7001: partition 2 of 12, 10 of 16, 2 of 24
order 7005: partition 10 of 12, 6 of 16, 22 of 24
  11:58:40  paid      written to partition 10
  12:00:00  the topic gets 24 partitions
  12:03:10  canceled  written to partition 22, read at once
  12:08:40  paid      read from partition 10
readers behind by   wrong orders, computed   simulated, mean of 40 noons
            1 s                 0.0                   0.0   (0 to 0)
           60 s                 0.5                   0.6   (0 to 3)
          600 s                27.5                  27.6   (17 to 38)
         1800 s                83.4                  85.0   (65 to 102)
```

![A time line from 11:58 to 12:10 with three rows. In partition 10 paid waits from 11:58:40 to 12:08:40. Partition 22 exists since 12:00 and holds canceled at 12:03:10, which is read at once. The table of the warehouse has no entry at first, then says canceled from 12:03:10, then paid from 12:08:40](./figures/noon.svg)
*Figure 14: The new partition is empty, so it's fast. That's the trouble. Times of order 7005 from noon.py.*

**How one finds it.** The warehouse has sent out a kettle that was canceled. The log of the order service is right: *paid* 11:58:40, *canceled* 12:03:10. In the table of the warehouse the last change was at 12:08:40. So the consumer saw them the other way round. The next question is always the same: **which partition and which offset did each of the two have?** 10 and 22, for one key. That can only be a change of the partitions, or two producers with different hashes. A consumer that writes key, version, partition and offset into its log for each event makes this a search of a minute.

**How many?** A pair breaks if the key moves to a new partition, *paid* was written before noon, and *canceled* comes after noon while *paid* is still unread. With 3 % of the orders canceled, after ten minutes on average (both set), the program computes 27.5 orders. The table shows what makes it treacherous: with readers that are only 1 s behind there are none. The test passed because the test had no backlog, and one adds partitions exactly when there is one.

**Which keys move?** With Kafka's rule, hash modulo partitions:

| From 12 to | Keys that change their partition |
|---:|---:|
| 13 | 92.3 % |
| 16 | 75.0 % |
| 24 | 50.0 % |
| 36 | 66.7 % |

Kafka's manual says that adding partitions can break the order of existing keys, and that it doesn't move old data. [[3]](#r3) So there are three ways:

1. **Don't.** Begin with more partitions than you need, and use lanes in the consumer when the work gets slow ([KL-13](#kl-13)).
2. **Empty the old piles first.** Stop the producers, or let the events collect in the outbox. Wait until the group has read everything *and has finished the work*. Then add the partitions, wait until the members have them, and start the producers again. We ran this rule in [BY-21](#by-21), not on a Kafka cluster.
3. **Carry a version**, and the order of arrival no longer matters for states.

One more trap stands right next to it in the manual. `auto.offset.reset=latest` is the default, and with it a consumer begins a new partition at its end. It skips what was written before it noticed the partition, and with the classic group protocol that can take more than 5 minutes. Then *canceled* isn't early but gone, and no version repairs that. The manual's advice is to set `auto.offset.reset=by_duration:PT6M` before partitions are added, so that a new partition is read from six minutes back. [[3]](#r3)[[24]](#r24) Our order 7005 assumes that the members have found partition 22 by 12:03:10.

<a id="kl-16"></a>
## `KL-16` Gaps & Late Checks
<!-- Keeping the Lane |  | What to do when number 3 arrives and number 2 doesn't -->
Joris stands at door 11 with step 3, and the note says step 1. A missing number is a gap. The idea is older than any broker:

![A thick pack of punched cards with a rubber band. Across its top edge names are written in red, and a red line runs slantwise from one corner to the other. Here and there a piece of the writing is out of place](./figures/card-deck.jpg)
*Figure 15: A program from about 1969, one line per card. The markings on the edge show where cards were added, replaced or reordered. Photo: ArnoldReinhold, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Punched_card_program_deck.agr.jpg). Scaled down.*

A pen line across the edge is a version for each card: a card in the wrong place breaks the line, and a missing one leaves a step. For events the reader compares the number that comes with the last one:

| Number that arrives, after 1 | Meaning | A state ("is canceled") | A change ("minus 50 points") |
|---|---|---|---|
| 2 | the next one | take it | take it |
| 1 again | a copy | skip it | skip it |
| 3 | 2 is missing | take it, 2 will be skipped | **hold it** and wait for 2 |

Holding needs a limit, because 2 may never come: lost, expired or in a dead-letter queue. After the limit the reader asks the owner of the order for the whole state and goes on from there. Without a limit a single lost event stops this order for good, and nobody is told. Count the held events and how long the oldest has waited, and let that raise the alarm.

**The check belongs to the write.** "Look at the version, then write" are two steps, and somebody can come in between. `WHERE excluded.version > orders.version` does both in one. How badly it can go was seen in October 2025: AWS keeps the network addresses of its database DynamoDB up to date with lists that it calls plans, and several programs put them into force. One of them checked once, at the start, that its plan was newer than the one in force. Then it was held up, and at last it wrote its plan over a much newer one. Its check "was stale by this time", says the report. [[19]](#r19) Then the program that had written the newer plan cleaned up. It deleted the old plan because it was so old, although it was the one in use, and with it all addresses behind the regional name that DynamoDB's customers use there. The whole story is told in [AWS DynamoDB Outage (2025)](../../../reliability-performance/outage-case-studies/aws-dynamodb-outage/README.md).

<a id="rc-17"></a>
## `RC-17` Kafka's Default, 2021 to 2022
<!-- Real Cases | One default, one lane on purpose, many lanes in one | A protection that was announced, and wasn't on -->
**What was announced.** Until version 2.8 a Kafka producer didn't number its events unless it was told to. Version 3.0.0 was to change that. The plan, KIP-679, turned two defaults around: `enable.idempotence` from false to true, and `acks` from 1 to all. [[20]](#r20) The number check of [SW-11](#sw-11) would be on for everybody.

**What happened inside.** `acks` changed as planned. The numbers didn't. A mistake in the program part that checks the settings kept the new default from being applied, so idempotence stayed off unless somebody had written `enable.idempotence=true` themselves. [[21]](#r21)

| Date | Event |
|---|---|
| September 20, 2021 | 3.0.0 is released, the default doesn't take effect |
| January 18, 2022 | the ticket KAFKA-13598 is opened |
| January 24, 2022 | 3.1.0 is released with the same mistake |
| March 11, 2022 | 3.0.1, the default is on |
| May 12 and 17, 2022 | 3.1.1 and 3.2.0, the default is on |

So for 172 days, from 3.0.0 to 3.0.1, whoever trusted the news had a producer that could swap two batches after a retry. The ticket doesn't say whether anybody lost an order that way. [[21]](#r21)

**What people could see** was little: `acks` had changed as announced, and only somebody who looked for the numbers would have missed them. Four months after the release a ticket reported it.

**What was changed.** The default works since 3.0.1, 3.1.1 and 3.2.0. [[22]](#r22) A second ticket, KAFKA-13673, settled what happens if other settings don't fit: a default is switched off quietly, a written `true` stops the start with an error. [[21]](#r21)[[1]](#r1)

In the workshop: Jette announced that from Monday on every slip would carry a number. For almost half a year the slips stayed bare, except for painters who had asked for numbers themselves.

<a id="rc-18"></a>
## `RC-18` The New York Times' Single Partition
<!-- Real Cases |  | When one lane for everything is the right answer -->
**What they needed.** In 2017 the newspaper described how it publishes. Every article, image and list goes to the end of one log, the *Monolog*, and all other systems, such as the search, build their own data from it. [[23]](#r23) An article refers to its image. If a reader of the log saw the article first, the page would have a hole.

![One partition with image, article 1, image, article 2. A program joins each article with its image and writes them to a second log with many partitions](./figures/monolog.svg)
*Figure 16: First one lane, because things refer to each other. Then many lanes, because each article carries its image with it.*

**The decision.** The Monolog is a topic with a single partition, so everything in it has one order, and an image always stands before the article that uses it. The price is that one partition has to fit on one disk. All that the paper had published since 1851 was less than 100 GB, and disks grow faster than journalists can write. [[23]](#r23) About the speed of the one lane the report says little: a program that builds its data anew has to read it from the beginning, one event after the other.

**What came behind it.** A second program puts each article together with its images and writes the result into a second log. There each entry is whole, so nothing refers to anything any more. Only the versions of the same article have to stay in order, and this log is partitioned by article. The search is filled from it by many workers side by side. [[23]](#r23)

In the workshop: when every door depends on another one, there's one pile. It was cheaper to rebuild the slips so that each one stands alone.

<a id="rc-19"></a>
## `RC-19` Monzo's Lanes, 2024
<!-- Real Cases |  | A bank takes locks out of its network and into one program -->
**What they saw.** Most programs at the British bank Monzo don't need order. Some of the largest do: money that comes into an account has to be booked before a standing order takes money out. [[2]](#r2) For these there were two ways, and both hurt. More partitions meant more overhead, and didn't help with a backlog that was already written. A pool with a lock per account, held in a system that all servers ask over the network, was "extremely expensive". [[2]](#r2)

**What they built.** A consumer takes the events of a partition in log order and works on many at once, unless one with the same key is already in work. That question is answered inside the program, by a lock in its own memory. It can be, because all events of a key are in one partition, and a long-lived lock makes sure that only one program reads that partition. [[2]](#r2)

![Messages 2 and 4 are in work, with the keys acc_123 and acc_789. Message 3 is done, so worker 2 is free. Message 5 has the key acc_123 again, so worker 4 waits. Message 6 has a key of its own, and worker 2 may not take it](./figures/monzo.svg)
*Figure 17: Messages 2 to 5 are the example from Monzo's report, 6 is added here. Worker 2 is free, message 6 has a free key, and still they don't come together.*

**The price they name themselves.** While a worker waits for a key, no other worker takes a new message. They chose the simple form on purpose, since the same key seldom comes twice within a short time. [[2]](#r2) That's the row *door* in [KL-13](#kl-13): with the same keys side by side it fell to about a ninth of the speed of real lanes, with 50 places between them it was nearly as fast. And a message that keeps failing goes to a dead-letter queue, so its order is given up case by case.

In the workshop: Cyril, Priya and Joris share one pile again, and before anybody takes a slip they call "is somebody at door 7?" If the answer is yes, all of them wait.

# Build your own
A workshop in Python, with real threads. Any Python from 3.9 on will do, and nothing has to be installed. Save the steps as `step1.py`, `step2.py` and so on, all in one folder, because each one uses those before it.

<a id="by-20"></a>
## `BY-20` Six Steps from One Pile to Numbered Events
<!-- Build Your Own | Six steps | From a ruined door to a reader that notices a gap -->
**Step 1: one pile.** A slip is a pair of order and event, the pile is a `deque`, and a painter is a thread that takes the next slip and sleeps as long as the job lasts. Whoever finishes last writes the status.

```python
# Step 1: one pile of slips, and as many workers as you like. Say how many: 1 or 2.
import sys, threading, time
from collections import deque

TICK = 0.01                                            # a minute of the workshop lasts a hundredth of a second
WORK = {"created": 15, "paid": 30, "canceled": 15}     # minutes per job, like primer, color, varnish
EVENTS = [(7001, "created"), (7002, "created"), (7001, "paid"),
          (7001, "canceled"), (7002, "paid"), (7003, "created")]

class Shop:
    def __init__(self):
        self.status, self.lock = {}, threading.Lock()

    def handle(self, worker, order, event):
        time.sleep(WORK[event] * TICK)                 # the work: ask the bank, print a label ...
        with self.lock:
            self.status[order] = event                 # the last one who writes wins
            print(f"  {worker:<6} {order} {event}")

def work(name, pile, shop):
    while pile:
        try:
            order, event = pile.popleft()              # take the top slip
        except IndexError:
            return                                     # somebody else took the last one
        shop.handle(name, order, event)

def run(jobs):                                         # jobs: a function and its arguments per worker
    threads = [threading.Thread(target=f, args=a) for f, *a in jobs]
    for t in threads:
        t.start()
        time.sleep(5 * TICK)                           # the next one comes in five minutes later
    for t in threads:
        t.join()

if __name__ == "__main__":
    names = ["Cyril", "Priya"][:int(sys.argv[1])]
    shop, pile = Shop(), deque(EVENTS)
    run([(work, name, pile, shop) for name in names])
    print("order 7001 ends as:", shop.status[7001])
```

Cyril alone, and then both:

```text
$ python3 step1.py 1
  Cyril  7001 created
  Cyril  7002 created
  Cyril  7001 paid
  Cyril  7001 canceled
  Cyril  7002 paid
  Cyril  7003 created
order 7001 ends as: canceled
```
```text
$ python3 step1.py 2
  Cyril  7001 created
  Priya  7002 created
  Priya  7001 canceled
  Cyril  7001 paid
  Cyril  7003 created
  Priya  7002 paid
order 7001 ends as: paid
```

The third and the fourth line of the second run are door 7. The pile is the same in both runs.

**Step 2: a pile per worker.** One new function, and the remainder decides.

```python
# Step 2: a pile per worker. The number of the order decides which pile a slip goes to.
from collections import deque
from step1 import EVENTS, Shop, run, work

def deal(events, n):
    piles = [deque() for _ in range(n)]
    for order, event in events:
        piles[order % n].append((order, event))        # same order, same pile
    return piles

if __name__ == "__main__":
    shop, piles = Shop(), deal(EVENTS, 2)
    run([(work, "Cyril", piles[1], shop), (work, "Priya", piles[0], shop)])
    print("order 7001 ends as:", shop.status[7001])
    assert shop.status == {7001: "canceled", 7002: "paid", 7003: "created"}
```

```text
$ python3 step2.py
  Cyril  7001 created
  Priya  7002 created
  Cyril  7001 paid
  Priya  7002 paid
  Cyril  7001 canceled
  Cyril  7003 created
order 7001 ends as: canceled
```

7001 is odd, so all its events are Cyril's.

**Step 3: something fails.** The blue is empty, and *7001 paid* can't be done at first. `aside` puts only this slip away. `park` lets the whole order wait.

```python
# Step 3: the blue is empty, so "7001 paid" fails at first. Say what the worker does: aside or park.
import sys
from collections import deque
from step1 import EVENTS, Shop, run
from step2 import deal

def work(name, pile, shop, park):
    waiting, blocked = deque(), set()                  # slips put aside, and orders that must wait
    while pile:
        order, event = pile.popleft()
        if (order, event) == (7001, "paid") or order in blocked:
            print(f"  {name:<6} {order} {event}: put aside")
            waiting.append((order, event))
            if park:
                blocked.add(order)                     # from now on everything of this order waits too
        else:
            shop.handle(name, order, event)
    for order, event in waiting:                       # the blue is here
        shop.handle(name, order, event)

if __name__ == "__main__":
    shop, piles, park = Shop(), deal(EVENTS, 2), {"aside": False, "park": True}[sys.argv[1]]
    run([(work, "Cyril", piles[1], shop, park), (work, "Priya", piles[0], shop, park)])
    print("order 7001 ends as:", shop.status[7001])
    assert shop.status[7001] == ("canceled" if park else "paid")
```

```text
$ python3 step3.py aside
  Cyril  7001 created
  Cyril  7001 paid: put aside
  Priya  7002 created
  Cyril  7001 canceled
  Cyril  7003 created
  Priya  7002 paid
  Cyril  7001 paid
order 7001 ends as: paid
```
```text
$ python3 step3.py park
  Cyril  7001 created
  Cyril  7001 paid: put aside
  Cyril  7001 canceled: put aside
  Priya  7002 created
  Cyril  7003 created
  Priya  7002 paid
  Cyril  7001 paid
  Cyril  7001 canceled
order 7001 ends as: canceled
```

In the second run 7003 is still done in the meantime. Only 7001 waits.

**Step 4: lanes inside one program.** Four workers share one log. The table `lanes` holds the open events per order, and `ready` the orders that nobody works on.

```python
# Step 4: one pile, four workers, and a lane per order inside the program. Nobody works on an order that's in work.
import threading, time
from collections import deque
from step1 import TICK, WORK

LOG = [(order, event) for event in ("created", "paid", "canceled") for order in range(7001, 7009)]

class Lanes:
    def __init__(self):
        self.lanes, self.ready = {}, deque()           # order -> its open events, and orders that may be taken
        self.done, self.committed = set(), 0           # finished offsets above the bookmark, and the bookmark
        self.closed, self.cond, self.status = False, threading.Condition(), {}

    def add(self, offset, order, event):
        with self.cond:
            if order not in self.lanes:
                self.lanes[order] = deque()
                self.ready.append(order)
                self.cond.notify()
            self.lanes[order].append((offset, event))

    def work(self):
        while True:
            with self.cond:
                self.cond.wait_for(lambda: self.ready or (self.closed and not self.lanes))
                if not self.ready:
                    return
                order = self.ready.popleft()           # taken: it isn't in ready until this event is done
                offset, event = self.lanes[order][0]
            time.sleep(WORK[event] * TICK)
            with self.cond:
                self.status[order] = event
                self.lanes[order].popleft()
                if self.lanes[order]:
                    self.ready.append(order)
                else:
                    del self.lanes[order]
                self.done.add(offset)
                while self.committed in self.done:     # the bookmark stops at the first unfinished event
                    self.done.remove(self.committed)
                    self.committed += 1
                self.cond.notify_all()

def process(log, workers):
    pool = Lanes()
    threads = [threading.Thread(target=pool.work) for _ in range(workers)]
    start = time.monotonic()
    for t in threads:
        t.start()
    for offset, (order, event) in enumerate(log):
        pool.add(offset, order, event)
    with pool.cond:
        pool.closed = True
        pool.cond.notify_all()
    for t in threads:
        t.join()
    return pool, (time.monotonic() - start) / TICK

if __name__ == "__main__":
    alone = sum(WORK[event] for _, event in LOG)
    pool, minutes = process(LOG, 4)
    print(f"{len(LOG)} events of 8 orders, {alone} minutes for one worker alone")
    print("four workers took less than a third of that:", minutes < alone / 3)
    print("orders that end as canceled:", sum(s == "canceled" for s in pool.status.values()), "of 8")
    print("bookmark:", pool.committed)
    assert set(pool.status.values()) == {"canceled"} and pool.committed == len(LOG)
```

```text
$ python3 step4.py
24 events of 8 orders, 480 minutes for one worker alone
four workers took less than a third of that: True
orders that end as canceled: 8 of 8
bookmark: 24
```

The bookmark ends at 24, the number of events, because by then everything is done.

**Step 5: the note on the door.** SQLite comes with Python. The two statements differ only in the last line, the `WHERE`.

```python
# Step 5: a note on the door. Each event carries its number, and the table takes only a higher one.
import sqlite3
from itertools import permutations

EVENTS = [(7001, 1, "created"), (7001, 2, "paid"), (7001, 3, "canceled")]
PLAIN = """INSERT INTO orders VALUES (?, ?, ?)
           ON CONFLICT (id) DO UPDATE SET version = excluded.version, status = excluded.status"""
NEWER = PLAIN + " WHERE excluded.version > orders.version"

def table():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, version INTEGER NOT NULL, status TEXT NOT NULL)")
    return db

def play(sql, events):
    db = table()
    for event in events:
        db.execute(sql, event)
    return db.execute("SELECT status FROM orders").fetchone()[0]

if __name__ == "__main__":
    print("arrives as    last one wins   higher number wins")
    for events in permutations(EVENTS):
        numbers = " ".join(str(version) for _, version, _ in events)
        print(f"{numbers:<13} {play(PLAIN, events):<15} {play(NEWER, events)}")
        assert play(NEWER, events) == "canceled"
    db = table()                                       # the trap: a clean-up deletes the row of an order that's over
    db.execute(NEWER, EVENTS[2])
    db.execute("DELETE FROM orders WHERE id = 7001")
    db.execute(NEWER, EVENTS[1])                       # version 2 comes late and finds nothing to compare with
    print("3 stored, row deleted, then 2:", db.execute("SELECT status FROM orders").fetchone()[0])
```

```text
$ python3 step5.py
arrives as    last one wins   higher number wins
1 2 3         canceled        canceled
1 3 2         paid            canceled
2 1 3         canceled        canceled
2 3 1         created         canceled
3 1 2         paid            canceled
3 2 1         created         canceled
3 stored, row deleted, then 2: paid
```

Four of the six orders of arrival go wrong if the last one wins. With the number none does. The last line is the trap from [KO-08](#ko-08): with the row its version is gone too, and the late *paid* is a new order for the table. The same statements gave the same result in PostgreSQL 17.

**Step 6: notice a gap.** Here the events are changes of the customer's bonus points, so none may be skipped. Number 3 comes before number 2.

```python
# Step 6: a gap. The events say what to do, not how things are, so none may be left out. Say: late or lost.
import sys

LIMIT = 40                                             # wait this long for a missing number
ARRIVES = {"late": [(0, 1, "+0"), (15, 3, "-50"), (35, 2, "+50")],      # minute, number, change of the points
           "lost": [(0, 1, "+0"), (15, 3, "-50")]}

class Inbox:
    def __init__(self):
        self.next, self.held, self.since, self.points = 1, {}, None, 0

    def receive(self, minute, number, change):
        if number < self.next or number in self.held:
            return print(f"  {minute:>2}: number {number} again, ignored")
        self.held[number] = change
        while self.next in self.held:
            change = self.held.pop(self.next)
            self.points += int(change)
            print(f"  {minute:>2}: number {self.next} done, points {self.points}")
            self.next += 1
        self.since = minute if self.held else None     # something is waiting: a number is missing
        if self.held:
            print(f"  {minute:>2}: number {number} waits, {self.next} is missing")

    def tick(self, minute, ask):
        if self.since is not None and minute - self.since >= LIMIT:
            self.next, self.points = ask()             # the whole truth from the owner of the orders
            self.held = {n: c for n, c in self.held.items() if n >= self.next}
            self.since = None
            print(f"  {minute:>2}: {LIMIT} minutes are over, asked the owner: points {self.points}, next is {self.next}")

if __name__ == "__main__":
    inbox, events = Inbox(), dict((e[0], e) for e in ARRIVES[sys.argv[1]])
    for minute in range(61):
        if minute in events:
            inbox.receive(*events[minute])
        inbox.tick(minute, ask=lambda: (4, 0))
    assert (inbox.next, inbox.points) == (4, 0)
```

```text
$ python3 step6.py late
   0: number 1 done, points 0
  15: number 3 waits, 2 is missing
  35: number 2 done, points 50
  35: number 3 done, points 0
```
```text
$ python3 step6.py lost
   0: number 1 done, points 0
  15: number 3 waits, 2 is missing
  55: 40 minutes are over, asked the owner: points 0, next is 4
```

In the second run number 2 never comes. After 40 minutes the reader asks the owner instead of waiting forever.

<a id="by-21"></a>
## `BY-21` Break It
<!-- Build Your Own |  | A third pile, while slips are still waiting -->
Joris starts, and the doors are divided by three instead of two. 7001 changes from pile 1 to pile 2. Its *paid* still lies on the old pile, behind two others.

```python
# Break it: a third pile comes while slips are still waiting. Say how: now or drain.
import sys, threading, time
from step1 import TICK, Shop, run, work
from step2 import deal

BEFORE = [(7003, "created"), (7005, "created"), (7001, "paid")]        # still unread on the old pile
AFTER = [(7001, "canceled")]                                           # written after the change

def new_pile(name, pile, shop, wait_for):
    for thread in wait_for:                                            # drain: the old piles come first
        thread.join()
    work(name, pile, shop)

if __name__ == "__main__":
    drain = {"now": False, "drain": True}[sys.argv[1]]
    print("7001 % 2 =", 7001 % 2, "  7001 % 3 =", 7001 % 3)
    shop, old, new = Shop(), deal(BEFORE, 2), deal(AFTER, 3)
    cyril = threading.Thread(target=work, args=("Cyril", old[1], shop))
    cyril.start()
    time.sleep(5 * TICK)                               # five minutes later the customer cancels
    run([(new_pile, "Joris", new[2], shop, [cyril] if drain else [])])
    cyril.join()
    print("order 7001 ends as:", shop.status[7001])
    assert shop.status[7001] == ("canceled" if drain else "paid")
```

```text
$ python3 break1.py now
7001 % 2 = 1   7001 % 3 = 2
  Cyril  7003 created
  Joris  7001 canceled
  Cyril  7005 created
  Cyril  7001 paid
order 7001 ends as: paid
```
```text
$ python3 break1.py drain
7001 % 2 = 1   7001 % 3 = 2
  Cyril  7003 created
  Cyril  7005 created
  Cyril  7001 paid
  Joris  7001 canceled
order 7001 ends as: canceled
```

`drain` waits until the old worker has *finished*, not only until his pile is empty. An empty pile still leaves one slip in his hand.

<a id="by-22"></a>
## `BY-22` Exercises
<!-- Build Your Own |  | Four questions, from a sum to a race -->
**1. How many lanes?** The peak brings 463 events/s with 20 ms of work each. How many lanes does it need at least? How busy are 12? And how many pairs that lie 10 places apart does a plain pool of 16 swap behind a backlog?

<details><summary>Answer</summary>

```python
# Exercise 1: lanes for the biggest sale, and the chance of overtaking behind a backlog.
import math
rate, work = 463, 0.020                                # events per second, seconds per event
print("one lane does", round(1 / work), "events/s")
print("lanes that are never full on average:", math.ceil(rate * work))
print(f"load of 12 lanes: {rate * work / 12:.0%}")
overtaken = lambda n, d: ((n - 1) / n) ** d / 2
print(f"16 workers, 10 places apart: {overtaken(16, 10):.1%}")
```

```text
$ python3 ex1.py
one lane does 50 events/s
lanes that are never full on average: 10
load of 12 lanes: 77%
16 workers, 10 places apart: 26.2%
```

9.26 lanes would be busy all the time, so 10 is the least, and nothing is left for a bad minute. 12 lanes are 77 % busy.

</details>

**2. Look first, then write.** A colleague replaces the `WHERE` of step 5 by two steps: read the version, and if the own one is higher, write. Show how that goes wrong with two workers.

<details><summary>Answer</summary>

```python
# Exercise 2: the check and the write as two steps, with somebody in between. Then the last look before the parcel.
from step5 import NEWER, table
db = table()
db.execute(NEWER, (7001, 1, "created"))
version = lambda: db.execute("SELECT version FROM orders WHERE id = 7001").fetchone()[0]
write = lambda number, status: db.execute("UPDATE orders SET version = ?, status = ? WHERE id = 7001", (number, status))
slow_ok = 2 > version()                                # the slow worker has "paid" (2) and looks: 1 is stored, go
fast_ok = 3 > version()                                # the fast worker has "canceled" (3) and looks: go
if fast_ok:
    write(3, "canceled")
if slow_ok:
    write(2, "paid")                                   # what it saw is no longer true
print("two steps:", db.execute("SELECT version, status FROM orders").fetchone())
write(3, "canceled")
db.execute(NEWER, (7001, 2, "paid"))
print("one step: ", db.execute("SELECT version, status FROM orders").fetchone())

db.execute("UPDATE orders SET version = 2, status = 'paid' WHERE id = 7001")       # a paid order again
claim = "UPDATE orders SET status = 'shipping', version = version + 1 WHERE id = 7001 AND status = 'paid'"
cancel = "UPDATE orders SET status = 'canceled', version = version + 1 WHERE id = 7001 AND status IN ('created', 'paid')"
print("the warehouse claims it:", db.execute(claim).rowcount, "row, then the customer cancels:", db.execute(cancel).rowcount)
db.execute("UPDATE orders SET version = 2, status = 'paid' WHERE id = 7001")
print("the customer cancels:", db.execute(cancel).rowcount, "row, then the warehouse claims it:", db.execute(claim).rowcount)
```

```text
$ python3 ex2.py
two steps: (2, 'paid')
one step:  (3, 'canceled')
the warehouse claims it: 1 row, then the customer cancels: 0
the customer cancels: 1 row, then the warehouse claims it: 0
```

Both looked while version 1 was stored, and both were right at that moment. The slow one wrote last. Check and write have to be one statement, or the row has to be locked from the look to the write.

The last two lines are the claim from [KO-08](#ko-08). Whoever comes second changes 0 rows and knows it. If the warehouse crashes right after its claim, the order stands at "shipping" and no parcel has left. So it has to look for its own open claims after a restart, and hand the parcel over under the number of the order, so that a second try sends nothing twice.

</details>

**3. Which number of partitions moves the fewest keys?** The topic has 12 and has to grow. Compare 13, 16, 24 and 36.

<details><summary>Answer</summary>

```python
# Exercise 3: how many keys change their partition when 12 become more?
from math import lcm
for new in (13, 16, 24, 36):
    whole = lcm(12, new)
    moved = sum(h % 12 != h % new for h in range(whole))
    assert moved == whole - 12
    print(f"12 to {new}: {moved} of {whole} remainders move = {moved / whole:.1%}")
```

```text
$ python3 ex3.py
12 to 13: 144 of 156 remainders move = 92.3%
12 to 16: 36 of 48 remainders move = 75.0%
12 to 24: 12 of 24 remainders move = 50.0%
12 to 36: 24 of 36 remainders move = 66.7%
```

Doubling moves the fewest of these, one half. One partition more moves nearly all. But a single key that moves behind a backlog is enough for a wrong order, so the answer changes how many are hit, and not whether.

</details>

**4. Priya's shortcut.** In step 3 with `park`, Cyril works off the parked slips only when his pile is empty. What happens in a shop where the pile is never empty, and what would you change?

<details><summary>Answer</summary>

7001 would wait forever, although the blue came back long ago. Parked orders need a time at which they're tried again, for example after 1, 2 and 4 minutes. When the first event gets through, the others of this order follow in their order, and then the order leaves the set `blocked`. New events of 7001 that arrive during this time go to the end of its parked list, not to the worker, or they'd overtake the rest.

</details>

The tables of Level 3 come from `python3 pool.py`, `python3 retry.py`, `python3 wire.py`, `python3 noon.py` and `python3 lanes.py`.

# Reference
What sounds right and isn't, the words, the formulas and the sources.

<a id="rf-23"></a>
## `RF-23` What People Get Wrong
<!-- Reference | To look up | Eight sentences that sound right -->
| Sentence | Why it's wrong |
|---|---|
| "Kafka keeps the order." | Within a partition. Not between two partitions, and not in the pool of threads behind it |
| "We tested it, the order is right." | Without a backlog and without a failure it nearly always is. Behind a backlog 16 workers swap 47 % of the pairs that lie side by side |
| "We need total order." | Usually it's order per thing. Total order at 20 ms per event does 50 events/s for the whole company |
| "The producer is idempotent, so we're safe." | It protects the way from one producer to the broker. The pool, the retry queue and the second producer aren't covered |
| "The failed event goes to a retry topic, the rest goes on." | Then the later events of the same key go on too, and overtake it |
| "More partitions only make it faster." | Keys move, and their new events overtake the old backlog |
| "We sort by time stamp." | Two servers' clocks disagree, and two events can have the same millisecond. A version from the owner of the thing has neither problem |
| "A version check cures everything." | It cures states. Changes have to wait for each other, and a parcel that has left doesn't come back |

<a id="rf-24"></a>
## `RF-24` Glossary
<!-- Reference |  | The words of this page, with their picture -->
| Word | Meaning | In the workshop |
|---|---|---|
| Backlog | written and not yet read | the height of the pile |
| Causal order | what was caused by something comes after it | the varnish names the color that it needs |
| Dead-letter queue | a place for messages that failed too often | a box "ask Jette" |
| Gap | a number is missing between two events | step 3 after step 1 |
| Idempotent producer | numbers its batches, so that the broker refuses copies and gaps | numbered slips |
| Key | decides which events belong together | the number of the door |
| Lane | events that are done one after the other | one painter's pile |
| Partition | one of the logs that make up a topic | a pile |
| Parked key | a key whose events all wait for a failed one | door 9 without blue |
| Total order | everybody sees all events in the same order | one painter for all doors |
| Version | how far a thing has come, counted by its owner | the note on the door |

Formulas:

- One lane does 1 / (work per event). Lanes needed: at least events per second × work per event.
- Overtaken behind a backlog, exponential work: ½ × ((N − 1)/N)^d, with N workers and d places between the two events.
- Overtaken with free workers: ½ × e^(−gap / work).
- Keys that change their partition from a to b partitions: 1 − min(a, b) / lcm(a, b), where lcm is the least common multiple.

<a id="rf-25"></a>
## `RF-25` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Apache Kafka 4.4, Producer Configs [link](https://kafka.apache.org/44/configuration/producer-configs/) | `read` |
| <a id="r2"></a>2 | Monzo, "Vertically scaling ordered consumption using Kafka", October 29, 2024 [link](https://monzo.com/blog/vertically-scaling-ordered-consumption-using-kafka) | `read` |
| <a id="r3"></a>3 | Apache Kafka 4.4, Basic Kafka Operations, "Modifying topics" [link](https://kafka.apache.org/44/operations/basic-kafka-operations/) | `read` |
| <a id="r4"></a>4 | Apache Kafka 4.4, Design, share groups [link](https://kafka.apache.org/44/design/design/) | `read` |
| <a id="r5"></a>5 | Amazon SQS Developer Guide, Using dead-letter queues [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) | `read` |
| <a id="r6"></a>6 | Google Cloud, Pub/Sub, Order messages [link](https://docs.cloud.google.com/pubsub/docs/ordering) | `read` |
| <a id="r7"></a>7 | RabbitMQ 4.4, Broker Semantics, "Message ordering guarantees" [link](https://www.rabbitmq.com/docs/semantics) | `read` |
| <a id="r8"></a>8 | Amazon SQS Developer Guide, FIFO queue delivery logic [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-understanding-logic.html) | `read` |
| <a id="r9"></a>9 | Amazon SQS Developer Guide, Message quotas [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html) | `read` |
| <a id="r10"></a>10 | RabbitMQ 4.4, Consumers, "Single Active Consumer" [link](https://www.rabbitmq.com/docs/consumers) | `read` |
| <a id="r11"></a>11 | librdkafka 2.16.0, CONFIGURATION.md [link](https://raw.githubusercontent.com/confluentinc/librdkafka/v2.16.0/CONFIGURATION.md) | `read` |
| <a id="r12"></a>12 | Apache Kafka 4.4.0, ProducerAppendInfo.java [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/storage/src/main/java/org/apache/kafka/storage/internals/log/ProducerAppendInfo.java) | `read` |
| <a id="r13"></a>13 | Apache Kafka 4.4.0, Errors.java [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/common/protocol/Errors.java) | `read` |
| <a id="r14"></a>14 | Apache Kafka 4.4.0, RecordAccumulator.java, `shouldStopDrainBatchesForPartition` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/clients/producer/internals/RecordAccumulator.java) | `read` |
| <a id="r15"></a>15 | Apache Kafka 4.4, Message Format [link](https://kafka.apache.org/44/implementation/message-format/) | `read` |
| <a id="r16"></a>16 | Apache Kafka 4.4.0, ProduceResponse.json [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/resources/common/message/ProduceResponse.json) | `read` |
| <a id="r17"></a>17 | Apache Kafka 4.4.0, ProducerStateEntry.java [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/storage/src/main/java/org/apache/kafka/storage/internals/log/ProducerStateEntry.java) | `read` |
| <a id="r18"></a>18 | Confluent, Parallel Consumer, README [link](https://raw.githubusercontent.com/confluentinc/parallel-consumer/9b582c246259cf3e3b223ac4bb0894023eee46ca/README.adoc) | `read` |
| <a id="r19"></a>19 | AWS, "Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region", October 2025 [link](https://aws.amazon.com/message/101925/) | `read` |
| <a id="r20"></a>20 | Apache Kafka, KIP-679: Producer will enable the strongest delivery guarantee by default [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-679%3A+Producer+will+enable+the+strongest+delivery+guarantee+by+default) | `read` |
| <a id="r21"></a>21 | Apache Kafka, ticket KAFKA-13598, with its versions and dates [link](https://issues.apache.org/jira/rest/api/2/issue/KAFKA-13598) | `read` |
| <a id="r22"></a>22 | Apache Kafka 3.2, Upgrading, notes on 3.0.0, 3.1.1 and 3.2.0 [link](https://kafka.apache.org/32/getting-started/upgrade/) | `read` |
| <a id="r23"></a>23 | Boerge Svingen, "Publishing with Apache Kafka at The New York Times", September 6, 2017 [link](https://www.confluent.io/blog/publishing-apache-kafka-new-york-times/) | `read` |
| <a id="r24"></a>24 | Apache Kafka 4.4, Consumer Configs [link](https://kafka.apache.org/44/configuration/consumer-configs/) | `read` |
| <a id="r25"></a>25 | Apache Kafka 4.4, Javadoc of KafkaConsumer [link](https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html) | `read` |
| <a id="r26"></a>26 | Apache Kafka 4.4, Javadoc of ConsumerRebalanceListener [link](https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/ConsumerRebalanceListener.html) | `read` |
| <a id="r27"></a>27 | RabbitMQ 4.4, Queues, "Preserving message order" [link](https://www.rabbitmq.com/docs/queues) | `read` |
| <a id="r28"></a>28 | Amazon SQS Developer Guide, Exactly-once processing [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html) | `read` |
| <a id="r29"></a>29 | Apache Kafka 4.4, Javadoc of KafkaShareConsumer [link](https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/KafkaShareConsumer.html) | `read` |
| <a id="r30"></a>30 | RabbitMQ 4.4, Quorum Queues, "Poison message handling" [link](https://www.rabbitmq.com/docs/quorum-queues) | `read` |
