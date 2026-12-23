<!-- AD-07.29 | deep | M -->
# Event-Driven Architecture
`AD-07.29` [System Design](../../README.md) › Architecture Styles › Distributed Styles · about 70 minutes

You can phone five people one after the other, or you can say one sentence over a loudspeaker. Programs have the same choice. In an event-driven system a program doesn't tell the others what to do. It announces what has happened, and whoever cares reacts. That makes it easy to add something new, and hard to see the whole. After this page you can say when a fact is better than an order, build a small broker with six readers, compute how long a late reader needs to catch up, and find the reader that stopped nine days ago.

**Needs**: [Synchronous vs Asynchronous Communication](../../core-trade-offs/synchronous-vs-asynchronous-communication/README.md), [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md). **Leads to**: [Publish/Subscribe](../../../distributed-systems/messaging-models/publish-subscribe/README.md), [Event Notification vs State Transfer](../../event-patterns/event-notification-vs-state-transfer/README.md), [Orchestration vs Choreography](../../event-patterns/orchestration-vs-choreography/README.md), [Domain Events](../../domain-driven-design/domain-events/README.md), [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md), [Event Contracts (AsyncAPI, CloudEvents)](../../../apis-backend/contract-design/event-contracts/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A small airport</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Five Phone Calls</a></td><td>Why the fuel comes late when the café's line is busy</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">One Sentence over the Loudspeaker</a></td><td>How one sentence replaces five calls, and who else hears it</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Tape & Slips</a></td><td>How Dario hears an announcement that he missed</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Silent Radio, New Word, a Child's Question</a></td><td>Three things that nobody notices until late</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Airport to Web Shop</a></td><td>Which part of a shop is the tower, the tape and the slip</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Events -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Events</h3>
    <h8>Three kinds of message</h8></td>
    <td nowrap><code>EV-06</code></td><td><a href="#ev-06">Command, Event & Query</a></td><td>Who knows whom, and who may say no</td></tr>
    <tr><td nowrap><code>EV-07</code></td><td><a href="#ev-07">Event Structure</a></td><td>The fields of OrderPlaced, and why it speaks in the past tense</td></tr>
    <tr><td nowrap><code>EV-08</code></td><td><a href="#ev-08">Four Meanings of "Event-Driven"</a></td><td>Notification, state in the event, event sourcing and CQRS, side by side</td></tr>
    <!-- Gains -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Gains</h3>
    <h8>What it saves</h8></td>
    <td nowrap><code>GA-09</code></td><td><a href="#ga-09">Five Calls against One Event</a></td><td>Time, chance and work for both designs, computed</td></tr>
    <tr><td nowrap><code>GA-10</code></td><td><a href="#ga-10">Sixth Reader</a></td><td>Who has to change when a fraud check joins, and what it can't do</td></tr>
    <!-- Costs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Costs</h3>
    <h8>The other side</h8></td>
    <td nowrap><code>CO-11</code></td><td><a href="#co-11">What Every Reader Must Survive</a></td><td>Delays, repeats, wrong order and gaps, and which page has the cure</td></tr>
    <tr><td nowrap><code>CO-12</code></td><td><a href="#co-12">Call, Command or Event</a></td><td>When the phone is better than the loudspeaker</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 28 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>Order 907</h8></td>
    <td nowrap><code>SM-13</code></td><td><a href="#sm-13">One Event, Five Readers</a></td><td>What each part does in the first half second, and after 40 minutes</td></tr>
    <tr><td nowrap><code>SM-14</code></td><td><a href="#sm-14">Catching Up</a></td><td>How long 110,400 waiting events take with 3, 4 and 8 threads</td></tr>
    <!-- On the Disk -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>On the Disk</h3>
    <h8>What the broker stores</h8></td>
    <td nowrap><code>WB-15</code></td><td><a href="#wb-15">Event & Bookmark in Bytes</a></td><td>359 bytes for one event and 67 for a place in the log</td></tr>
    <!-- Contracts -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Contracts</h3>
    <h8>What may change</h8></td>
    <td nowrap><code>CT-16</code></td><td><a href="#ct-16">Version 2 & the Reader of Version 1</a></td><td>A field more, a new name, and a new meaning, tried on two readers</td></tr>
    <tr><td nowrap><code>CT-17</code></td><td><a href="#ct-17">Lost Event</a></td><td>The gap between commit and send, and why a table closes it</td></tr>
    <!-- Governance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Governance</h3>
    <h8>Who listens</h8></td>
    <td nowrap><code>GO-18</code></td><td><a href="#go-18">Nine Silent Days</a></td><td>What Kafka's defaults do to a reader that sleeps for nine days</td></tr>
    <tr><td nowrap><code>GO-19</code></td><td><a href="#go-19">Map of Readers</a></td><td>Who reads what, and why order 907 was not sent</td></tr>
    <tr><td nowrap><code>GO-20</code></td><td><a href="#go-20">Event Loops</a></td><td>When two readers answer each other forever</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What happened to others</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">PagerDuty, 28 August 2025</a></td><td>One new producer per request, and a broker that everybody shares</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">AWS Lambda's Loop Fuse, 2023</a></td><td>Why a platform counts to sixteen</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">Uber's Map of Readers, 2021</a></td><td>How a company made its list on the wall from bookmarks</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 12 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A broker and six readers</h8></td>
    <td nowrap><code>BY-24</code></td><td><a href="#by-24">Airport in Five Steps</a></td><td>From one file to a map of all readers</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Break It</a></td><td>A silent reader, a renamed event and two readers that never stop</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Exercises</a></td><td>Five tasks from sorting messages to stopping a parcel</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>For looking up</h8></td>
    <td nowrap><code>RF-27</code></td><td><a href="#rf-27">What People Get Wrong</a></td><td>Eight sentences that are heard often, and what's true</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Formulas & Glossary</a></td><td>Five sums, and the words of the page with their picture</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
An island with one small airport. No computer needed.

<a id="id-01"></a>
## `ID-01` Five Phone Calls
<!-- The Idea | A small airport | Why the fuel comes late when the café's line is busy -->
Three planes a day land on the island, all in the morning, twenty minutes apart. Tereza sits in the tower. When a plane is down, five people have work to do: Dario drives the taxi, Filipa makes breakfast in the café, Mateus cleans the cabin, the hotel gets the beds ready, and Otto brings the fuel. So Tereza has a list with five numbers.

![A gray airport tower with green windows and a railing, next to a low building. In front of it stands a blue shelter with a sign for the baggage](./figures/small-airport.jpg)
*Figure 1: The airport of Barra, an island in Scotland. The blue shelter is where the baggage is handed out. An airport like this one has a handful of people, and each of them waits for the same news. Photo: Rob Farrow, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Barra_-_The_Airport_-_Terminal_building_and_conning_tower_-_geograph.org.uk_-_6900193.jpg). Scaled down.*

One morning the ten o'clock plane lands, and Tereza starts to phone. Each call takes her two minutes.

![Three pictures. At 10:00 Tereza calls Dario. At 10:02 the line of the café is busy, and she tries for four minutes. At 10:12 she reaches Otto, the last of her list](./figures/phones.svg)
*Figure 2: The café's phone delays the fuel, although Filipa and Otto have nothing to do with each other.*

Four calls of two minutes, and four minutes of a busy line: Otto hears of the plane at 10:12. Filling the tank takes him 20 minutes, so he's done at 10:32. The plane should have left at 10:30.

Nobody did anything wrong. But Tereza's list has tied five people together who don't need each other. If one can't be reached, the next one waits. And if a sixth person wants to know about the planes, they have to ask Tereza for a place on her list.

<a id="id-02"></a>
## `ID-02` One Sentence over the Loudspeaker
<!-- The Idea |  | How one sentence replaces five calls, and who else hears it -->
The airport buys a loudspeaker. Now Tereza says one sentence: "The plane from the mainland has landed."

![Tereza speaks into a loudspeaker. Dario, Filipa, Mateus, Otto and the hotel hear the sentence at the same moment. At the edge stands Grandpa Anselm with flowers](./figures/loudspeaker.svg)
*Figure 3: Tereza says what has happened, and everybody knows what to do. Grandpa Anselm is on no list.*

Otto hears it at 10:00 and has filled the tank at 10:20. Whether Filipa is on the phone doesn't matter to him any more.

Look at the sentence. It isn't "Otto, bring the fuel". It doesn't tell anybody to do anything. It says **what has happened**, and nobody can refuse that, because it's already true. What follows from it is each person's own business.

And there's Grandpa Anselm. Since last week he stands at the door with flowers whenever a plane has landed, and sells them to people who are being picked up. He never asked Tereza, and she doesn't know that he listens. That's the best thing about the loudspeaker: something new begins, and nobody upstairs has to change anything.

One phone stays on Tereza's desk, the one to the fire brigade. If a wheel is burning, she doesn't announce it and hope that somebody listens. She phones, and she stays on the line until a voice says "we're coming".

<a id="id-03"></a>
## `ID-03` Tape & Slips
<!-- The Idea |  | How Dario hears an announcement that he missed -->
A loudspeaker has a weak point: whoever isn't there hears nothing. Dario is often away, because he's driving. So the airport puts a tape recorder next to the loudspeaker. It records every announcement and gives it a number. Each person keeps a slip of paper with the number that they heard last.

![A tape with three announcements: 41 at 9:40, 42 at 10:00, 43 at 10:20. Dario's slip says 41, because he was away for forty minutes. The other four have heard 43](./figures/tape.svg)
*Figure 4: The tape is the same for everybody, the slips differ. Dario goes on at 42.*

At ten Dario drives off with the guests of plane 41, to the far end of the island. After 40 minutes he's back. His slip says 41, so he plays 42 and 43, fetches the people who are waiting outside, and writes 43 on his slip.

Three things are worth noticing:

- Listening takes nothing away. Dario plays 42, and it stays on the tape for whoever comes next.
- Nobody waited for Dario, except the people who really needed a taxi.
- Tereza learned nothing of all this. That's comfortable for her, and the summer shows that it's dangerous too.

<a id="id-04"></a>
## `ID-04` Silent Radio, New Word, a Child's Question
<!-- The Idea |  | Three things that nobody notices until late -->
In the summer three things go wrong. None of them made a noise.

![Three pictures. The battery of Mateus's radio is empty, and a passenger asks if nobody has cleaned. The loudspeaker says "has arrived", and Filipa's helper goes on waiting for "landed". A child asks what happens after a landing, and each person knows only one part](./figures/failures.svg)
*Figure 5: Tereza did her work every time. All three failures lie behind the loudspeaker, where she can't see.*

- **The silent radio.** Mateus hears the announcements over a small radio, and its battery was empty. For nine days, 27 planes, no cabin was cleaned. With the phone, Tereza would have known at the first call that he doesn't answer. Now it was a passenger who noticed.
- **The new word.** Somebody found that "has arrived" sounds nicer than "has landed". But Filipa had told her helper: "When you hear *landed*, put the croissants into the oven."
- **The child's question.** "What happens after a landing?" On Tereza's old list one could have read it. Now each of the six knows one part, and nobody knows them all.

The cure isn't to throw the loudspeaker away. It's a list on the wall, which everybody fills in for themselves.

![A list on the wall with three columns: who listens, the number they heard last, and what they've done today. All have 343, only Mateus has 316 and no cabin. Tereza asks him whether his radio is on. Below stands the rule: you may add words, but "has landed" stays](./figures/wall.svg)
*Figure 6: Two numbers for each person. The first shows who doesn't hear any more, the second who hears but does nothing. The rule is for whoever writes the sentence.*

The list answers all three. On the first evening it would have said 316 for Mateus and 319 for everybody else, and nobody would have had to wait for a passenger. Filipa's helper had heard every number, but the last column would have said "0 breakfasts". And whoever reads the list from top to bottom knows what happens after a landing. And the rule below it protects the croissants: **you may add words to the sentence, but "has landed" stays.**

<a id="id-05"></a>
## `ID-05` From Airport to Web Shop
<!-- The Idea |  | Which part of a shop is the tower, the tape and the slip -->
A web shop has the same day. A customer buys a teapot. Five programs want to know: one mails the receipt, one has the parcel packed, one adds loyalty points, one keeps the list of bestsellers, one counts for the statistics. The program that takes the order can call all five and wait each time. Or it can say one sentence: "Order 907 has been placed."

![Ten pairs of the airport and the shop: Tereza is checkout, her sentence is the event, the tape is the broker, the slip is the bookmark, Dario is the warehouse, Filipa the receipts, Mateus the loyalty points, Otto the bestsellers, the hotel analytics, and Anselm the fraud check](./figures/pairs.svg)
*Figure 7: The people of the airport come back as programs, and they keep their colors through all figures.*

| Word | At the airport | In plain words |
|---|---|---|
| **Command** | "Otto, bring the fuel!" | an order to one receiver, who can say no |
| **Event** | "The plane has landed." | something that has happened. It has no address and wants no answer |
| **Query** | "Has it landed yet?" | a question that changes nothing |
| **Producer** | Tereza | whoever announces the event |
| **Consumer**, or reader | Dario, Filipa, Anselm | whoever reacts to it |
| **Broker** | the tape recorder | the program that stores events and hands them to each reader. It keeps them for a set time, often some days, read or not |
| **Bookmark** | the slip with 41 | how far one reader has come |
| **Contract** | "has landed" stays | what readers may rely on |

**Where the picture stops being true.** At the airport only one person at a time can play the tape. A broker plays it to many readers at once, each at a different place. A tape at the airport can lie there for years, and a broker usually deletes what's older than some days. The slip holds the number that was heard last, and a broker's bookmark holds the one to read *next*, so 42 instead of 41. Tereza gets no answer at all, but a program does get one: the broker confirms that the event is stored, though not that anybody has read it. And people who miss something ask each other in the evening. Programs don't, unless somebody has built the list on the wall.

**Where you've met it.** A phone that shows "your parcel has left the warehouse" reacts to an event. A calendar that tells everybody "the meeting has moved" announces one. In a restaurant the bell in the kitchen says "table four is ready", and doesn't say who has to run.

**In one breath**: instead of telling five others what to do, a program announces what has happened, and each of them reacts at its own pace. So new ones can join without asking, and one that's asleep holds nobody up. In return nobody sees by themselves who listens, who has stopped listening, and what happens as a whole, so somebody has to keep a list of that.

What exactly is in such a sentence, what does it save, and when is the phone still better?

# Level 2: How it works
The web shop is called Maré. On the strongest evening of a week, 46 people a second click on "Buy", and the sentence over the loudspeaker is called `OrderPlaced`.

These words come up from here on:

- A **server** is a computer, or a program on it, that answers others over a network. A **call** is a request from one program to another, and the caller waits for the answer.
- A **service** is a program with one job and its own data, looked after by one team. `checkout` is the service that takes orders.
- A **database** keeps data in tables on a disk. A **transaction** is a group of changes that count all together or not at all, and the **commit** is its end: from then on they're safe.
- A **thread** is one pair of hands of a program: it works on one event at a time.
- A **log** is a file to which new entries are only added at the end. Each entry has a number. The brokers on this page keep their events in logs. [Log-Based Streaming](../../../distributed-systems/messaging-models/log-based-streaming/README.md) has the details.
- A log can be split into **partitions**, parts that are read side by side. All events of one order go into the same part, so they stay in order.
- A **queue** is a list of jobs. A **worker** is a program that takes one job from it, does it, and crosses it out. In a log an event stays, in a queue a finished job is gone.
- A **topic** is a named log for events that belong together, here `orders`. All running copies of one reader together are a **consumer group**: they share the work and one bookmark in each partition.
- **JSON** is a way to write data as text: `{"order": 8412907}`. **ms** is a millisecond, **B** is a byte, about one letter of such a text.

![The parts. The customer talks to checkout. checkout writes the order and its event into its database. A relay carries the event into the log of the broker. Five readers, each with its own bookmark, read it from there](./figures/parts.svg)
*Figure 8: 907 is short for order 8412907. Its event is entry number 525,310 in one of the log's 16 parts. The customer waits only for the left column. What stands to the right of the log can be slow, asleep, or new.*

The way of order 8412907, one teapot and two tea tins for 79.00 euros:

1. **Ask.** `checkout` calls the stock and the payment, and waits, because these two can say no.
2. **Write.** It stores the order *and* the event `OrderPlaced` in one transaction. The customer gets her answer.
3. **Carry.** A small program, the **relay**, takes new events out of the database and sends them to the broker. The broker confirms each one.
4. **Read.** Each reader fetches the events from its own bookmark on.
5. **React.** It does its work: mail, parcel, points, list, statistics.
6. **Mark.** Then it moves its bookmark. If it falls asleep, the bookmark stays where it is.

## Reference shop
Maré is invented. The page uses these values everywhere:

| Parameter | Value | Origin |
|---|---|---|
| Orders | 1,000,000 a day, 46/s on the strongest evening of a week, 116/s on Black Friday, 30 M in 30 days | set |
| The part that the customer waits for | own work 20 ms, stock 20, payment 160, commit 5 | set, from [Synchronous vs Asynchronous Communication](../../core-trade-offs/synchronous-vs-asynchronous-communication/README.md) |
| Event `OrderPlaced` | 240 B | calc, shown below |
| Readers, work for one order | `receipts` 190 ms, `warehouse` 60, `loyalty` 30, `analytics` 20, `bestsellers` 10 | set |
| Teams | 5 readers in 4 teams: Messages, Logistics, Customers, Data (the last two readers) | set |
| Each service answers | 99.9 % of the calls | set |
| Relay | looks for new events every 50 ms, so 25 ms on average | set |
| Way to the broker, way to a reader | 1 ms each | set |
| One hop in a circle of events | 11 ms: 1 ms of way, 10 ms of work | set |
| Log | topic `orders`, 16 partitions, events are kept for 7 days, on 3 machines | set |
| Threads of `warehouse` | 4, each needs 60 ms for an order = 66.7 orders/s | set, calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. `receipts` puts every event into a [queue](../../../distributed-systems/messaging-models/message-queues/README.md) of its own with 32 workers, because drawing a PDF is slow. Its bookmark moves as soon as the job is in that queue, and from there the queue watches over it. On Black Friday `warehouse` needs more than its 4 threads, because 116 × 0.060 = 7 are busy all the time.

<a id="ev-06"></a>
## `EV-06` Command, Event & Query
<!-- Events | Three kinds of message | Who knows whom, and who may say no -->
"Bring the fuel", "has landed" and "has it landed?" are three kinds of message. What separates them is who has to know whom.

| | Command | Event | Query |
|---|---|---|---|
| Example | `ReserveStock` | `OrderPlaced` | `GetOrder` |
| Form | do this | this has happened | how is it? |
| Receivers | exactly one | none, five or fifty | exactly one |
| Can it be refused? | yes, "sold out" | no, it's already true | no, but "not found" is an answer |
| Who knows whom | the sender knows the receiver | the reader knows the event | the asker knows the owner |
| If nobody is there | in a call the sender finds out at once, in a queue only by watching it | the sender doesn't find out | the asker finds out |
| Who decides its shape | the receiver | the sender | the owner of the data |

**The test for an event**: would the sender be in trouble if nobody listened? Tereza isn't, when Anselm stays at home. For the fire brigade she is. `checkout` can't sell without a payment, so "take 79.00 from this card" is a command, and it needs an answer.

Some events fail this test. `PaymentRequested` sounds like a fact, but it has one intended reader, and the sender waits for that reader to act. Martin Fowler calls this a passive-aggressive command, like the person who says "the trash is full" and means "take it out": the source expects an action and styles the message as an event [[1]](#r1). It isn't only a question of style. If the payment service is down, a call fails at once, and the sender can tell the customer. A command in a queue waits, and the sender knows that something is owed: it watches the queue and expects a reply. With such an "event" nobody on the sending side thinks that anything is owed, and the order never moves on.

Command and event can both travel through a broker. A command goes into a queue with one receiver. What makes it a command is that somebody expects it to be done.

Sources: [[1]](#r1)

<a id="ev-07"></a>
## `EV-07` Event Structure
<!-- Events |  | The fields of OrderPlaced, and why it speaks in the past tense -->
A good announcement can be understood by somebody who has just come in: what has landed, when, and which flight. An event needs the same, because its reader may see it 40 minutes or six days later and can't ask back.

This is `OrderPlaced` for order 8412907, in the format of **CloudEvents** [[2]](#r2). That's a public standard which says how the fields on the outside are called (`id`, `type`, `source` and so on), so that programs of different companies can sort and forward each other's events. What's in `data` is up to the shop:

```json
{
  "specversion": "1.0",
  "type": "shop.mare.OrderPlaced",
  "source": "/mare/checkout",
  "id": "9310442",
  "time": "2026-12-16T20:14:03.2Z",
  "data": {
    "order": 8412907,
    "customer": 88213,
    "total_cents": 7900,
    "currency": "EUR",
    "lines": [[31007, 1, 4900], [88, 2, 1500]]
  }
}
```

Without the spaces and line breaks these are 240 B (**calc**).

| Field | What it's for | What goes wrong without care |
|---|---|---|
| `specversion` | the version of CloudEvents, required | |
| `type` | what has happened. Required, and the standard recommends to begin with a domain name turned round | two teams have an `OrderPlaced` each |
| `source` and `id` | both required, and **together** they must be unique. Two events with the same pair may be treated as the same one. The `id` names the event, `data.order` names the order | the order's number as `id`: then `OrderPlaced` and `OrderCanceled` have the same one, and readers skip the second. Or a new `id` for each attempt to send: then they don't recognize a repeat |
| `time` | when it happened, not when it was sent. Optional | a late reader books the order on the wrong day |
| `data` | the fact itself: numbers of things, amounts with their currency, all as they were at that moment | "the price is in the product table", where it's another one by tomorrow |

Three habits make events last:

- **Past tense, and a word of the business.** `OrderPlaced`, not `OrderRowUpdated`. Whoever packs parcels doesn't care about rows.
- **One event for one fact.** `OrderChanged` forces every reader to find out what changed.
- **Only what others may see.** An event is copied into every reader's database. A card number or a home address in it is in six places by tonight, and has to be deleted in six places too.

Sources: [[2]](#r2)

<a id="ev-08"></a>
## `EV-08` Four Meanings of "Event-Driven"
<!-- Events |  | Notification, state in the event, event sourcing and CQRS, side by side -->
Two people can agree on "let's use events" and mean different things. Fowler sorted them after a workshop with colleagues into four patterns, in an article of February 2017 [[1]](#r1). At the airport: "something has landed", "flight 12 has landed with 31 guests, 8 of them for the hotel", a diary from which one can work out where every plane stands, and a board for guests that's kept apart from the tower's own book.

| | Event notification | Event-carried state transfer | Event sourcing | CQRS |
|---|---|---|---|---|
| Idea | says only that something happened | brings along what readers need | the events *are* the data, the current state is computed from them | one model for writing, another for reading |
| For order 8412907 | 145 B, only the number of the order | 240 B, with customer, total and lines | placed, paid, packed, sent, delivered: 5 events that are kept for good | a table "my orders", filled from events |
| Reader has to ask back | yes, all five: 5 × 46 = 230 calls/s to `checkout` | no | no | no |
| What breaks | the reader asks later and gets a *newer* state: the order is canceled by now. And if `checkout` is down, all readers stop | copies in many places that are older than the original | old events have to be understood for years | the read side is behind the write side |
| More | [Event Notification vs State Transfer](../../event-patterns/event-notification-vs-state-transfer/README.md) | the same page | [Event Sourcing](../../event-patterns/event-sourcing/README.md) | [CQRS](../../event-patterns/cqrs/README.md) |

The first two are ways of telling others. The last two are ways of building one service on the inside, and they work without telling anybody anything. Maré uses the second: 240 B a time, 240 MB a day in one copy (**calc**), and no calls back.

Ask "which of the four?" before the discussion begins. It's the cheapest question on this page.

Sources: [[1]](#r1)

<a id="ga-09"></a>
## `GA-09` Five Calls against One Event
<!-- Gains | What it saves | Time, chance and work for both designs, computed -->
Tereza's phone list costs time, and every person on it can hold up the rest. For an order both can be computed.

```text
$ python3 shop_math.py compare
                                    five calls   one event
answer to the customer, ms                 515         205
services that have to answer                 7           2
orders that work, %                     99.302      99.800
orders that fail in 30 days            209,371      59,970
a sixth reader: checkout changes           yes          no
```

**Time, by hand.** The customer always waits for 20 + 20 + 160 + 5 = 205 ms. Five calls one after the other add 190 + 60 + 30 + 20 + 10 = 310 ms, together 515. (The page on [waiting and handing over](../../core-trade-offs/synchronous-vs-asynchronous-communication/README.md) counts 500 ms for the same order, because it leaves out the bestsellers, 10 ms, and the commit, 5 ms.) If `checkout` makes the five calls at the same time, they cost only as much as the slowest, 190 ms. So time alone isn't the strongest reason.

**Chance, by hand.** If every service answers 99.9 % of its calls, and the order needs all seven, the shares are multiplied: 0.999⁷ = 0.99302. With one event only stock and payment have to answer: 0.999² = 0.99800. That's 149,401 orders a month that no longer fail because one of the five readers didn't answer. About 30,000 of them would have failed only because of the list of bestsellers (30,000,000 × 0.999⁶ × 0.001).

![A falling line: with 2 services 99.800 % of the orders work, with 7 services 99.302 %, with 12 fewer than 99 %](./figures/chance.svg)
*Figure 9: Each service that has to answer takes away 0.1 points. The vertical axis begins at 98.5 %. Computed by shop_math.py for services that fail independently of each other.*

**The honest other side.** The failures haven't disappeared. Each of the five still fails in 1 of 1,000 attempts. But a reader can try again, because its bookmark hasn't moved, and no customer stands next to it. One could catch a failed call in `checkout` as well, and go on without the bestsellers. Then somebody has to remember what's still to be done, and a written list of open work is an event log by another name.

What comes on top: a broker that somebody has to run, a relay, and all of Level 3.

<a id="ga-10"></a>
## `GA-10` Sixth Reader
<!-- Gains |  | Who has to change when a fraud check joins, and what it can't do -->
Anselm needed no permission. In a program that's the largest gain, and it doesn't show in any measurement of speed: **the direction of knowing is turned round.**

![Two drawings. On the left checkout has arrows to receipts, warehouse, loyalty and the new fraud check. On the right checkout and the four readers each point to the event OrderPlaced](./figures/knows.svg)
*Figure 10: An arrow means "knows, and breaks if the other one changes". On the left, checkout gets an arrow for every wish of the company. On the right it keeps one. Two of the readers are left out.*

With calls, the Payments team asks the checkout team for a new line. That line has to be planned, tested, released, and gets a time limit and a plan for failures. With events, Payments writes a reader, gives it a bookmark, and starts it. It can even begin with last week's orders, because they're still in the log. That has to be switched on: in Apache Kafka, a broker that many companies use, a new reader begins at the end if nobody says otherwise.

The dependency hasn't gone, it has moved: from six services to one event. That's good, because an event changes less often than six services. It's also why a change of that event is a matter for all of them ([Version 2](#ct-16)).

**What the sixth reader can't do** is say no. When `fraud` reads the event, the order has been placed, and the warehouse may be packing. If the check has to stop a parcel, there are two honest ways. Either `checkout` calls `fraud` and waits, like for the payment. Or the warehouse no longer starts at `OrderPlaced` but at a later event, `OrderCleared`, which `fraud` announces. The second one changes the warehouse, so it isn't free any more.

Inside one program the same trick exists: the important part doesn't know its helpers, both know only a shape on which they've agreed. There it's called [Dependency Inversion](../../../low-level-design/solid/dependency-inversion/README.md).

<a id="co-11"></a>
## `CO-11` What Every Reader Must Survive
<!-- Costs | The other side | Delays, repeats, wrong order and gaps, and which page has the cure -->
Whoever works from a tape hears things late, sometimes twice, and sometimes in an odd order. Each reader has to expect that. None of these is a bug of the broker.

| What happens | Why | At Maré | The cure |
|---|---|---|---|
| **Late** | the reader was away or is slow | points appear a second after the order, or 40 minutes | show it: "your points are on their way". The order itself comes from `orders-db` and is there at once. That copies are right a little later, and not at once, is called [Eventual Consistency](../../../distributed-systems/base/eventual-consistency/README.md) |
| **Twice** | the reader stopped after its work and before it moved its bookmark, or the relay sent twice | 158 points instead of 79 | write down the `id` together with the points, in one transaction. When the event comes again, its `id` is there already, and the reader skips it. A mail can't be part of a transaction: there the reader notes the `id` after sending (now and then two mails) or before (now and then none), or the mail service itself recognizes the `id`. Work that can come twice and counts once is called [idempotent](../../../apis-backend/correctness-patterns/idempotency/README.md), and step 5 of [Build your own](#by-24) |
| **In the wrong order** | two events of one order lie in two partitions | `OrderCanceled` before `OrderPlaced` | the order's number decides the partition. Between different orders there's no order to rely on |
| **Never** | `checkout` stopped between commit and sending, or the reader slept longer than the log keeps | an order without a parcel | [Lost Event](#ct-17) and [Nine Silent Days](#go-18) |
| **Impossible to handle** | the reader has a bug, or the event is broken | the reader fails, tries again, fails, and everything behind it waits | after some attempts put the event aside and call a person: [Dead-Letter Queues](../../../distributed-systems/delivery-guarantees/dead-letter-queues/README.md). That breaks the order of the row above: if `OrderPlaced` is put aside, `OrderCanceled` comes first, and later a canceled order is packed. So put later events of the same order aside too, or look at the order's state before acting on an old event |

The first line has a trap on the screen. A customer pays, opens "my points", sees the old number, and writes to support. She isn't wrong, the page is: it shows an old value without saying so.

<a id="co-12"></a>
## `CO-12` Call, Command or Event
<!-- Costs |  | When the phone is better than the loudspeaker -->
The fire brigade still gets a phone call. The first question is always what the sender needs to know before it goes on.

```mermaid
flowchart TB
  A{"Does the answer decide<br/>what happens next?"} -->|yes| B["Call:<br/>stock, payment"]
  A -->|no| C{"Would the sender be in<br/>trouble if nobody did it?"}
  C -->|"yes, one certain service"| D["Command in a queue:<br/>refund this order"]
  C -->|no| E{"Do several teams care,<br/>or could they soon?"}
  E -->|yes| F["Event:<br/>OrderPlaced"]
  E -->|no| G["Call or command.<br/>Keep it simple"]
```
*Figure 11: An event is the last answer, not the first.*

But isn't the shop in trouble if nobody packs the parcel? Yes, and here sensible people disagree. One can let the warehouse react to `OrderPlaced`, and watch the reader closely. Or one service, the **orchestrator**, sends commands ("pack", "send"), waits for the results, and always knows where an order stands. As a rule of thumb: side effects that don't depend on each other (receipt, points, statistics) are good events. A chain of steps with undoing in the middle (reserve, charge, pack, and refund if the last one fails) is easier to run from one place. The first way, in which everybody reacts by themselves, is called **choreography**. [Orchestration vs Choreography](../../event-patterns/orchestration-vs-choreography/README.md) compares the two.

Three signs that a team took events too early:

- one producer, one reader, and the same team owns both
- the producer waits in a loop until the answering event arrives. That's a call, with more parts that can fail
- nobody can say who gets woken when a reader stops

What does all this look like inside: the bytes in the log, the bookmark, the 40 minutes, and the nine days?

# Level 3: Under the hood
From here on it's about order 8412907, which we call 907 for short, and about programs that somebody has to run at night.

<a id="sm-13"></a>
## `SM-13` One Event, Five Readers
<!-- Slow Motion | Order 907 | What each part does in the first half second, and after 40 minutes -->
At ten o'clock Dario had just driven off when the next plane landed. Here the same happens in the shop: at 20:14:03 a customer clicks, and a moment before, the warehouse program has stopped.

![Order 907 in nine steps. After 205 ms order and event are committed. After 231 ms the event is in the log, at place 525,310 of part 5. Four readers are done after 422 ms. The warehouse stays away for 40 minutes while 110,400 events come in, then goes on at its own bookmark](./figures/slow-motion.svg)
*Figure 12: Five bookmarks move, each at its own time. No reader ever waits for another one. Times from shop_math.py.*

```text
$ python3 shop_math.py slow
           0 ms  the customer clicks
         205 ms  order and event are committed, the customer has her answer
         231 ms  the relay has carried the event to the broker
         242 ms  bestsellers is done
         252 ms  analytics is done
         262 ms  loyalty is done
         422 ms  receipts is done
   2,400,061 ms  warehouse is done, after 40 minutes away
```

| Time | What happens | Who knows that the warehouse is away |
|---|---|---|
| 0 ms | the customer clicks | nobody |
| 205 ms | order and event are committed in one transaction, the answer goes out | nobody |
| 231 ms | 25 ms until the relay looks again (its mean), 1 ms to the broker | nobody |
| 242 to 262 ms | `bestsellers`, `analytics`, `loyalty`: 1 ms of way, then 10, 20 or 30 ms of work. `receipts` puts the job into its queue | nobody |
| 422 ms | a worker of that queue has drawn the receipt and mailed it: 1 + 190 ms | nobody |
| until 40 min | 46 events a second join the log behind 907 | whoever looks at the bookmarks |
| 40 min | the warehouse starts and reads its bookmark for part 5: 525,310 | |
| 40 min + 0.06 s | 1 ms of way and 60 ms of work: order 907 is packed, the bookmark says 525,311 | |

**The order's number isn't its place.** The log has 16 parts, and each counts for itself. Order 907 lies in part 5 at place 525,310, and the next place there belongs to some other order, about sixteen orders later. So a reader has 16 bookmarks, one for each part. Of the 110,400 events that wait, about 6,900 lie in part 5.

The right column is the price of this design. The customer has a perfect answer after 205 ms, and it was written while nobody was there to pack.

The bookmark moves **after** the work. If the reader stops in between, it does order 907 a second time. The other way round, bookmark first, it would never do it at all. A second time can be recognized and skipped, a gap can't. That's why careful readers work this way, and why all of them must stand a repeat.

**A default to know.** The Java client of Kafka moves the bookmark by itself, every 5 seconds (`enable.auto.commit`, on by default) [[4]](#r4). That's fine if one thread fetches events and finishes them before it fetches more. If it only hands them to other threads, the bookmark can pass work that nobody has done yet, and a crash turns that into a gap. Then switch it off, and move the bookmark only up to the last event before which nothing is missing.

Sources: [[4]](#r4)

<a id="sm-14"></a>
## `SM-14` Catching Up
<!-- Slow Motion |  | How long 110,400 waiting events take with 3, 4 and 8 threads -->
Dario comes back, and the guests of two planes are waiting. He has to drive them away faster than new ones arrive, or the line never gets shorter.

```text
$ python3 shop_math.py catchup
waiting after 40 minutes: 110,400 events = 26.5 MB, 6,900 in each part
threads  parts of the busiest  arrive for it  it can do  caught up after
      3                     6        17.25/s    16.67/s  never
      4                     4        11.50/s    16.67/s  89 min
      5                     4        11.50/s    16.67/s  89 min
      8                     2         5.75/s    16.67/s  21 min
3 threads, three hours after the stop: 76,800 events still wait
```

**By hand, for 4 threads.** In 40 minutes 40 × 60 × 46 = 110,400 events pile up. Each thread reads 4 of the 16 parts, so a quarter of them, 27,600, wait for it. It needs 60 ms for one, which makes 1 / 0.060 = 16.67 a second. But 46 / 4 = 11.5 new ones arrive for it in the same second, so its line gets shorter by 5.17. And 27,600 / 5.17 = 5,342 s = **89 minutes**.

There's a shorter form without the number of events. A thread that's *k* times as fast as its arrivals has caught up after

> time away / (k − 1)

With k = 16.67 / 11.5 = 1.45 that's 40 / 0.45 = 89 minutes. With 8 threads each has only two parts, k is 2.90, and it takes 21.

![The number of waiting events. It climbs to 110,400 in 40 minutes. With 8 threads it's back at zero 21 minutes after the return, with 4 threads after 89 minutes. With 3 threads 76,800 still wait when the graph ends](./figures/backlog.svg)
*Figure 13: The same 40 minutes, three very different evenings. The minutes in the labels count from the return. Computed by shop_math.py, with 46 orders a second all the time.*

- **Three threads look fine and aren't.** Together they do 50 a second, and only 46 arrive. But 16 parts don't divide by 3. One thread gets 6 parts, and for it 17.25 events arrive in a second, more than the 16.67 it can do. On such an evening it falls behind by 2,100 events an hour, without any outage. The other two are busy 86 % of the time and can't help it, because a part belongs to one thread. The average of a reader hides this, so look at each part.
- **A fifth thread changes nothing.** The busiest one still has 4 parts. The time gets shorter only when the *largest* share does. Six threads bring it to 3 parts and 43 minutes, and a seventh again changes nothing. With 1, 2, 4, 8 or 16 threads all have the same share.
- **More threads have a ceiling.** Within one reader each partition is read by one thread at a time, so that the events of an order stay in order ([Consumer Groups](../../../distributed-systems/messaging-models/consumer-groups/README.md)). Sixteen partitions, sixteen threads, not more. Choose the number of partitions for the worst return, not for the ordinary day.
- **The last one of the 40 minutes waits less than the whole time.** With 4 threads it's packed 27,600 / 16.67 = 1,656 s = 28 minutes after the return. The other hour goes into those that came later.
- **Black Friday is another matter.** At 116 a second even 4 threads don't keep pace, see [exercise 2](#by-26).
- **The space is no problem.** 110,400 events of 240 B are 26.5 MB. What runs out is the customers' patience, and after 7 days the log.

More about this number and its alarms: [Consumer Lag](../../../distributed-systems/delivery-guarantees/consumer-lag/README.md).

<a id="wb-15"></a>
## `WB-15` Event & Bookmark in Bytes
<!-- On the Disk | What the broker stores | 359 bytes for one event and 67 for a place in the log -->
On the tape an announcement has a number, a time, and the words. In a broker it's hardly more. This is order 907 the way [Apache Kafka](../../../distributed-systems/brokers/apache-kafka/README.md), a widely used log broker, writes it to its disk [[6]](#r6)[[7]](#r7):

```text
$ python3 wire.py
bytes what
   8  number of the event (offset)                    00 00 00 00 00 08 03 fe
   9  length, epoch, format 2                         00 00 01 5b 00 00 00 00 02
   4  checksum of all that follows                    b8 be 5d 9e
  40  flags, times, producer, count                   00 00 00 00 00 00 00 00 ...
   2  length of the record                            d0 04
   3  attributes, time and number inside the batch    00 00 00
   8  length and key                                  0e 38 34 31 32 39 30 37
 242  length and event                                e0 03 7b 22 73 70 65 63 ...
  43  one header: content-type                        02 18 63 6f 6e 74 65 6e ...
 359  in all, 119 more than the event

the bookmark of warehouse in part 5 of the log
  25  key: kind of entry, reader, topic, part         00 01 00 09 77 61 72 65 ...
  42  value: version, next, epoch, note, time, topic  00 04 00 00 00 00 00 08 03 ff ...
```

The left column counts bytes, the right one shows them in **hex**: two characters from `0` to `f` for each byte. Three lines are worth reading closely:

- **The number.** `08 03 fe` is 8 × 65,536 + 3 × 256 + 254 = 525,310. The broker gives it out, not the sender, one after the other in each partition. Such a number is called an **offset**.
- **The key** `38 34 31 32 39 30 37` is the text "8412907". Kafka's client computes the partition from the key, so `OrderPlaced` and a later `OrderCanceled` of the same order lie in the same part and stay in order.
- **The event** begins with `7b 22`, which is `{"`. The broker never looks inside. It compares the checksum, a number computed from all the bytes, which comes out differently if a single one was damaged. But it doesn't know what an order is. If somebody sends nonsense, the readers find out.

One event alone costs 119 B extra. In reality the sender puts many into one batch, and they share the first 61 bytes. The 7 days of the log take 7 × 1,000,000 × 240 B = 1.68 GB without the extras, and 5.04 GB in three copies (**calc**).

**What "stored" means.** The broker's confirm in step 3 is worth as much as the number of machines behind it. Three settings of Kafka 4.3 belong together: the topic has 3 copies (default 1) [[18]](#r18), the sender waits until all copies that are up to date have the event (`acks=all`, the default) [[19]](#r19), and at least two must be up to date (`min.insync.replicas=2`, default 1) [[20]](#r20). With the default of 1, "all copies" may be a single machine, and an event that was confirmed can be lost with it. The relay marks an event as sent only after this confirm.

**The bookmark** is the last part of the output, and it's an event itself. Kafka keeps all bookmarks in a log of its own, named `__consumer_offsets` [[8]](#r8). Who: `warehouse`, topic `orders`, partition 5. How far: `08 03 ff` = 525,311, the number to read *next*. A whole reader fits into 25 + 42 = 67 bytes per partition, not counting the wrapping. That's why a sixth one costs the broker so little, and why the seventh joins without anybody noticing.

![The front of a tape drive from close by. On the left a blue reel with brown tape wound on it, on the right a white reel, and between them metal rollers and a small box with colored wires](./figures/tape-drive.jpg)
*Figure 14: Part of an IBM 729, a tape drive for early computers. The brown band on the blue reel is the tape. On its way from one reel to the other it runs over rollers and past a head, the part that writes and reads it. New data goes behind the old, and reading removes nothing. A log on a disk keeps these habits. Photo: Marcin Wichary, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:729_tape_drive_detail_%283369655852%29.jpg). Scaled down.*

This example puts the whole CloudEvent into the value and says so in a header. The standard also allows the other way: only `data` as the value, and the fields around it as headers with the names `ce_id`, `ce_type` and so on [[9]](#r9).

Sources: [[6]](#r6)[[7]](#r7)[[8]](#r8)[[9]](#r9)[[18]](#r18)[[19]](#r19)[[20]](#r20)

<a id="ct-16"></a>
## `CT-16` Version 2 & the Reader of Version 1
<!-- Contracts | What may change | A field more, a new name, and a new meaning, tried on two readers -->
"Has arrived" sounded nicer than "has landed", and the croissants stayed cold. In a shop the sentence has fields, and there are three ways to change them. The receipt program below was written for version 1.

```text
$ python3 versions.py
                             takes what it needs   refuses unknown fields
version 1                    79.00 EUR             79.00 EUR
a field more                 79.00 EUR             stops, ValueError
a field renamed              stops, KeyError       stops, ValueError
same field, now without tax  66.39 EUR             66.39 EUR
```

```python
def receipt(data):                         # takes what it needs, ignores what it doesn't know
    return f"{data['total_cents'] / 100:.2f} {data['currency']}"

def strict(data):                          # refuses everything that it doesn't know
    unknown = set(data) - set(v1)
    if unknown:
        raise ValueError(f"unknown: {', '.join(unknown)}")
    return receipt(data)
```

- **A field more** is harmless for a reader that takes what it needs and ignores the rest. The strict reader stops, although nothing it uses has changed. So write readers that ignore what they don't know.
- **A field renamed** stops both. That's bad, and it's visible: the reader fails, its bookmark stands still, somebody is called.
- **The same field with a new meaning** is the worst. 66.39 instead of 79.00, no error, and 1,000,000 wrong receipts a day. A check of names and types doesn't find it, because `total_cents` is still a whole number.

The rule on the wall of the airport is enough for all three: **add, never rename, never change a meaning.** If the total without tax is needed, it gets its own field, `net_cents`.

**When an old field has to go**, both live side by side: announce the new one, fill both, wait until every reader has moved, then remove the old one. "Every reader" is the hard part, because `checkout` doesn't know them. That's what the [map](#go-19) is for. And events of version 1 lie in the log for at least 7 days longer, so new readers have to understand them too.

**Who may change it?** The team that announces it owns the event: name, fields, meaning, and the promise to keep them. Many companies keep the shape of each event in a **schema registry**, a service that refuses a sender whose change would break readers. [Event Contracts](../../../apis-backend/contract-design/event-contracts/README.md) shows the formats.

<a id="ct-17"></a>
## `CT-17` Lost Event
<!-- Contracts |  | The gap between commit and send, and why a table closes it -->
Imagine that Tereza writes the landing into her book, then the phone rings, and she forgets the loudspeaker. The book is right, and nobody downstairs moves. A program can stop between any two of its lines too.

| `checkout` does | and stops in between | Result |
|---|---|---|
| commit the order, then send the event | after the commit | an order that nobody packs. No error anywhere |
| send the event, then commit the order | after sending | a parcel for an order that doesn't exist |
| write order and event in one transaction, a relay sends | anywhere | the event is sent later, or twice |

The database and the broker are two systems on two machines, and no ordinary commit covers both. The third line gets around that. It writes only to *one* system, and carrying becomes a job that can be repeated:

```mermaid
sequenceDiagram
  autonumber
  participant C as checkout
  participant D as orders-db
  participant R as relay
  participant B as broker
  C->>D: one transaction:<br/>order + event
  D-->>C: committed
  R->>D: what hasn't been sent?
  D-->>R: event 9310442
  R->>B: send
  B-->>R: stored
  Note over R: stops here
  R->>D: started again:<br/>what hasn't been sent?
  D-->>R: event 9310442
  R->>B: send again,<br/>same id
```
*Figure 15: The relay can stop anywhere. The worst that happens is an event with the same `id` a second time, and readers have to stand that anyway.*

This table of events waiting to be sent is called an **outbox**. [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md) shows its SQL and its limits, and in [PagerDuty's outage](#rc-21) it kept the messages that couldn't be sent until the broker was back.

<a id="go-18"></a>
## `GO-18` Nine Silent Days
<!-- Governance | Who listens | What Kafka's defaults do to a reader that sleeps for nine days -->
Mateus puts a new battery into his radio on day ten. Can he at least hear what he missed? Not if the tape is kept for a week. In a broker three clocks run at once, and these are the defaults of Kafka 4.3:

| Setting | Default | Meaning |
|---|---|---|
| `log.retention.hours` | 168 = 7 days [[5]](#r5) | how long events are kept |
| `offsets.retention.minutes` | 10,080 = 7 days [[3]](#r3) | how long a bookmark is kept after the last program of this reader has gone |
| `auto.offset.reset` | `latest` [[4]](#r4) | where to begin if there's no bookmark, or if it points to something that has been deleted: at the end |

![Nine days in a row. The log certainly holds the last seven, the first two may be deleted. The bookmark of loyalty was kept for seven days and is gone. The program starts again without a bookmark, at the end](./figures/nine-days.svg)
*Figure 16: Seven days of events are certainly there, and loyalty skips them too. It has no bookmark any more, so it starts at the end.*

Each of the three defaults is reasonable alone. Together they turn a sleeping reader into a gap, and afterwards every number looks healthy: the reader runs, and it's 0 events behind. This table tries other settings, with nine days of 1,000,000 orders:

```text
$ python3 shop_math.py nine
log  7 days, bookmark  7 days, else start at the end    : 9 days = 9,000,000 orders never read
log  7 days, bookmark  7 days, else start at the oldest : 2 days = 2,000,000 orders never read, at worst
log  7 days, bookmark 30 days, else start at the end    : 9 days = 9,000,000 orders never read, at worst
log 14 days, bookmark  7 days, else start at the end    : 9 days = 9,000,000 orders never read
log 14 days, bookmark 14 days, else start at the end    : 0 days =         0 orders never read
```

Three rows can lose everything, two of them with one better setting. **Log and bookmark both have to live longer than the longest time that a stopped reader can go unnoticed.** Starting at the oldest event is the safer choice for readers whose work must not be missing. It has its own accident: a bookmark that's lost for another reason means that at least seven days are done again. For `loyalty` that's harmless if it remembers the `id`s. For `receipts` without that memory it's 7,000,000 mails.

**A setting that isn't silent.** With `auto.offset.reset=none`, a reader without a usable bookmark stops with an error [[4]](#r4). Then a person decides where it goes on, and nobody learns of the gap from a customer. The price: its very first start needs that decision too.

**The way back.** The bookmark is gone, but the orders are in `orders-db`. A one-time program reads the nine days from there and adds the points. That's 9,000,000 × 30 ms = 270,000 s, so 75 hours with one thread and about 5 with sixteen (**calc**), on top of the daily work. The events and this program may meet the same order twice, and the table `orders` doesn't know the `id` of the event. So here `loyalty` has to recognize an order by its own number: points for order 8412907 are given once, whoever asks for them.

**Noticing it** needs the two columns of the list on the wall:

- **Age**: how old is the event that this reader reads next? `loyalty` should be under a minute. An alarm at 10 minutes would have rung nine days earlier. An age tells more than a count: 5,000 events are 109 s of arrivals on a strong evening, and 7 minutes on an average day.
- **Work done**: how many customers got points in the last hour, compared with the orders? This finds the reader that hears everything and does nothing. An age can't, as [Break It](#by-25) shows.

And each alarm needs a team that it wakes. An event has an owner, but a missed event belongs to the reader.

**Seven days is the least, not the exact age.** Kafka deletes whole files, not single events, and a file goes when its *newest* event is older than 7 days [[21]](#r21). A new file begins after 7 days or 1 GiB [[5]](#r5). One part gets only 1,000,000 / 16 × 240 B = 15 MB a day, so a file lives for a week, and its first event can become almost 14 days old. The two lost days of the second row are therefore the worst case. The third row has one too: its bookmark is still there, and if the file with the next event is still there as well, the reader simply goes on and nothing is lost. For a stop at a random moment that's so in 5 of 7 cases (**calc**: after nine days, the newest event of a file that lives a week must be at least two days younger than the stop). In the first and the fourth row a longer life of the file doesn't help, because the reader starts at the end anyway. Nobody should plan with that luck, because it shrinks as the shop grows.

Sources: [[3]](#r3)[[4]](#r4)[[5]](#r5)[[21]](#r21)

<a id="go-19"></a>
## `GO-19` Map of Readers
<!-- Governance |  | Who reads what, and why order 907 was not sent -->
"What happens after a landing?" In a shop with five calls one can read the answer in the code of `checkout`, from top to bottom. With events it's written nowhere. Fowler describes the same trap: such a flow isn't explicit in any program text, and often one can find it out only from watching the running system [[1]](#r1).

But the broker does know something: every reader has left a bookmark. The program in [Build your own](#by-24) makes a map from them:

```text
$ python3 step4.py
Who reads what?
   reader       team       reads        next  behind
   analytics    Data       OrderPlaced     6       0
   bestsellers  Data       OrderPlaced     6       0
   fraud        Payments   OrderPlaced     6       0
   loyalty      Customers  OrderPlaced     6       0
   receipts     Messages   OrderPlaced     6       0
   warehouse    Logistics  OrderPlaced     2       4
Why was order 8412907 not sent?
   order 8412907 is event 2
   receipts     has passed it
   warehouse    NOT YET, stands at 2
   loyalty      has passed it
   analytics    has passed it
   bestsellers  has passed it
   fraud        has passed it
```

The upper half answers "who reads what", the lower one the question of a customer: **why was my order not sent?**

| | Five calls | One event |
|---|---|---|
| Where to look | one log file of `checkout`: "warehouse: no answer after 3 attempts" | the bookmark and the log file of each reader |
| Who can answer | the checkout team | whoever has the map, then the team of the reader |
| What has to be prepared | nothing | the order's number in every event and every log line, a map, an owner per reader |

What a map of bookmarks doesn't show, and what has to be added by hand or by a rule:

- **Whoever has been away too long.** After 7 days Kafka deletes the bookmark of a reader that's gone. Then `loyalty` isn't far behind on the map, it isn't on it any more, and its alarm falls silent too. So keep a list of the readers that *must* be there, and ring the bell when one of them has no bookmark or no value.
- **The next step.** The warehouse announces `ParcelSent`, and others react to that. For the whole chain each event carries the `id` of the event that caused it. Then the way of one order can be put together afterwards, the way a [trace](../microservices/README.md) does it for calls.
- **Which fields a reader uses.** The map says that five read `OrderPlaced`, not that two of them need `currency`.
- **Readers without a bookmark.** A program can read a log and keep its place itself, or not at all. A rule helps: whoever reads needs a name and a team, or gets no access.
- **Producers.** Who writes, and how much? PagerDuty was missing exactly that.

Sources: [[1]](#r1)

<a id="go-20"></a>
## `GO-20` Event Loops
<!-- Governance |  | When two readers answer each other forever -->
Suppose Filipa announces "coffee is ready" whenever the hotel announces "guests are coming", and the hotel sends guests whenever coffee is ready. One plane is enough, and the two never stop.

In programs this happens most easily when two of them keep the same data. `loyalty` changes the points and announces `PointsChanged`. The program for customer cards writes them on the card and announces `CardChanged`. `loyalty` reads that, stores it, and announces `PointsChanged`:

```mermaid
flowchart LR
  A["OrderPlaced"] --> L["loyalty"]
  L -->|"PointsChanged, hop 1"| C["card"]
  C -->|"CardChanged, hop 2"| L
  L -->|"PointsChanged, hop 3"| C
```
*Figure 17: Each program does the right thing. The mistake is only in the picture of both, and nobody has drawn it.*

```text
$ python3 shop_math.py loop
with a limit of 16 hops: 46 orders a second make 736 events a second, for good
without one: after an hour 165,600 circles turn. At 11 ms a hop they want 15 million events a second
```

A hop is one event that caused another. No reader reaches 15 million events a second, of course. Long before that both are full, and real orders stand in line behind the circles. If a reader answers one event with *two*, it doesn't take an hour: after 20 hops it's 2²⁰, a million.

Three cures, best first:

1. **Announce only real changes.** The points on the card are the same as before? Then nothing has happened, and there's nothing to announce. The circle ends after one round.
2. **One owner per fact.** Points belong to `loyalty`. The card copies them and never announces them.
3. **Count the hops**, as a fuse. Every event carries its number of hops, and whoever sees more than 16 puts it aside and rings the bell. It doesn't repair anything: 46 orders a second still make 736 events a second. But it's 736 and not millions. If each event makes two, the fuse is weak: 2 + 4 + 8 and so on up to 2¹⁶ are 131,070 events for one order (**calc**). AWS has built such a fuse into its platform, see [below](#rc-22).

<a id="rc-21"></a>
## `RC-21` PagerDuty, 28 August 2025
<!-- Real Cases | What happened to others | One new producer per request, and a broker that everybody shares -->
**What people saw.** PagerDuty wakes engineers when their systems fail. On 28 August 2025 some customers in its US regions got alerts late, some webhooks came late, twice or not at all, and events sent to its interface were refused for 38 minutes, at the worst moment about 95 % of them [[10]](#r10). (A webhook is a call by which one company tells another that something has happened.)

**What happened inside**, from the company's report, times in UTC:

| Time | Event |
|---|---|
| 21 to 27 August | a new feature records the use of API keys and announces it as events. It's switched on for 1 %, then 5 %, then 25 % of the traffic |
| 28 August, 3:53 | a Kafka broker fails, and the trouble spreads to the whole cluster. At first the team suspects the hardware |
| later | when more brokers run out of memory, they see that it's software. They double the memory and restart one broker after the other |
| 10:10 | everything works again. The trigger isn't known |
| later that day | the feature goes from 25 % to 75 %. Its team doesn't know that it caused the first outage |
| 16:38 | the same again, about two hours after that step |
| 20:24 | the feature is off, everything is restored. This time customers felt it for about 50 minutes |

**The cause** was a mistake in how the feature sent its events: it made a new Kafka **producer** for every request, instead of using one for all. The broker remembers each producer for a while. At the peak there were nearly 4.2 million new ones an hour, 84 times the usual number. That's 1,167 a second, where 14 are normal (**calc**). In the code it wasn't visible: a library made the producer, and there was no `new` to be seen.

**What saved them.** Users could still act on their incidents, although some requests failed, and the messages about it were waiting in an outbox. The report says that these weren't lost: they were sent when Kafka was back. An outbox helps only behind the door. An event that the interface refuses never gets that far, and its sender has to try again. The report doesn't quite agree with itself here. Its summary says that no accepted events or data were lost. Its details name dropped webhooks, dropped events for Jira and other partners, and data of ksqlDB, a tool that computes on the stream of events, which had to be filled in again with scripts.

**What was changed** by the time of the report: what had kept the public status page from updating itself was removed. **What they announced**: more monitoring of producers, readers and memory, a better map of which service depends on which, slower steps for large rollouts, and readiness checks.

**What it teaches here.** Readers don't disturb each other, that's true. But they all share the broker, and so does every producer. A feature that only records the use of [API keys](../../../security/authentication/api-keys/README.md) delayed the alarms of other companies: about 23 % of the notifications came five minutes late or more. So the map needs producers too, each with a team and a limit, and the broker is the one part of this design that nobody can do without.

At the airport: somebody who only wanted to count suitcases set up a new loudspeaker for every suitcase, until the tape recorder choked. And Otto and Filipa heard of their planes late.

<a id="rc-22"></a>
## `RC-22` AWS Lambda's Loop Fuse, 2023
<!-- Real Cases |  | Why a platform counts to sixteen -->
**What people saw.** Lambda runs a small program, a function, whenever an event comes in, and starts as many copies as needed. If the function sends its result to the place where its events come from, it wakes itself. AWS describes this with a shop: a function should put a finished order into a second queue, a wrong setting names the first one, and the order goes round and round [[11]](#r11). Each round is billed. How often it happened to customers, and what it cost them, isn't in the announcement.

**What happened inside** is Figure 17 with one box. Nothing fails, so no alarm for errors rings. The function works perfectly, thousands of times.

**What was changed**, step by step:

| Date | Change |
|---|---|
| 13 July 2023 | Lambda stops loops through the services SQS (queues) and SNS (topics), and between functions that call each other, after 16 rounds [[11]](#r11)[[12]](#r12) |
| 9 October 2024 | also through S3, its storage for files [[13]](#r13) |
| 25 September 2026 | also through EventBridge, its event bus, if the bus is a custom one [[14]](#r14) |

**How it counts.** Each event carries a line of text from call to call, and one part of it is a counter:

```text
X-Amzn-Trace-Id: Root=1-645f7998-4b1e232810b0bb733dba2eab;Parent=5be88d12eefc1fc0;Sampled=1;Lineage=43e12f0f:5
```

This is the example of AWS. `43e12f0f` stands for the function, and `5` says that this chain has already woken it five times. After about 16 the next start is refused, and a metric named `RecursiveInvocationsDropped` goes up at once. The mail to the owner can take up to 3.5 hours [[15]](#r15), so put an alarm on the metric.

**Where the fuse doesn't help**: the counter has to be passed on, so it works only with a recent version of the AWS libraries, and only through the services in the list. Through DynamoDB, a database, a loop isn't seen, says the documentation [[15]](#r15). It counts rounds, not money: if a function answers each event with two, the sixteenth round alone is 2¹⁶ = 65,536 events (**calc**). That holds if each branch is counted for itself. The documentation doesn't say so, but the counter travels inside each event, and it describes no place where branches are added up. AWS itself recommends an alarm on unusual use and on the bill.

At the airport: after sixteen times "coffee is ready" within a few minutes, somebody pulls the plug. The letter that tells Filipa about it may come hours later.

<a id="rc-23"></a>
## `RC-23` Uber's Map of Readers, 2021
<!-- Real Cases |  | How a company made its list on the wall from bookmarks -->
**What people saw.** Uber's Kafka grew from a few machines in 2015 to large clusters in several regions. The team that runs it names one of its most common problems: how to watch the state of a great many readers that belong to other teams [[16]](#r16).

**What happened inside.** At first each reader reported about itself. The report names what's wrong with that: a reader that has trouble reaching Kafka may report nonsense, every library and framework needs its own way of reporting, and so there's no single standard. In the language of this page: asking Mateus whether his radio works is no use if he can't hear the question.

**What was changed.** Uber built uGroup, a service that reads `__consumer_offsets`, the log of all bookmarks. From it uGroup computes for every reader how far it's behind, whether a partition is stuck, and how many readers a topic has. It warns the owners of a reader, and it keeps the history, so that a team can ask "which consumer groups read my topics". The bookmark is written anyway, whatever library a reader uses.

```mermaid
flowchart LR
  R["readers of<br/>all teams"] -->|"bookmarks"| O[("__consumer_offsets")]
  O --> U["uGroup"]
  U --> A["alarm to the owner:<br/>behind or stuck"]
  U --> W["who reads<br/>my topic?"]
```
*Figure 18: The map is made from what the readers write for themselves. A reader that has fallen silent is found only if it's on the watchlist.*

One gap is in the report too: a reader that's offline writes no bookmark, so it doesn't show up in that log. For those, uGroup asks the brokers, but only if somebody has entered the reader and its topic in a watchlist beforehand. Silence has to be looked for. And the report describes a design, not a result: it doesn't say how many readers uGroup watches, or how much sooner a failure is noticed.

**The size at which nobody can keep the list by hand** was public for another company: in October 2019 LinkedIn had over 100,000 topics on more than 4,000 brokers, and over 7 trillion messages a day [[17]](#r17).

At the airport: the list on the wall fills itself in, from the slips. But who must never fall silent has to be written down by a person.

# Build your own
A broker is a file, a reader is a bookmark. You need Python 3.9 or later and nothing else, no Kafka either. Put all files into one folder, open a terminal there, and type what stands behind the `$`. Every start makes a new, empty folder for the tape, so you can't break anything.

<a id="by-24"></a>
## `BY-24` Airport in Five Steps
<!-- Build Your Own | A broker and six readers | From one file to a map of all readers -->
**Step 1: the tape.** Announcing means adding a line. Reading means taking everything from a number on.

```python
# Step 1: a broker is a file. One line per event, and no line is ever taken out.
import json, os, tempfile

FOLDER = tempfile.mkdtemp(prefix="airport-")
TAPE = os.path.join(FOLDER, "tape.jsonl")

def publish(kind, order, **more):
    name = more.pop("id", f"{kind}-{order}")         # the same event always has the same id
    event = {"id": name, "type": kind, "data": {"order": order, **more}}
    with open(TAPE, "a") as tape:
        tape.write(json.dumps(event) + "\n")
        tape.flush()
        os.fsync(tape.fileno())                # ask for it to be on the disk before we say "done"

def read(start):
    """Every event from number `start` on, each with its number."""
    with open(TAPE) as tape:
        return [(n, json.loads(line)) for n, line in enumerate(tape) if n >= start]

if __name__ == "__main__":
    publish("OrderPlaced", 8412907, customer=88213, cents=7900)
    publish("OrderPlaced", 8412908, customer=4711, cents=2500)
    for n, event in read(0):
        print(n, event)
    print("from number 1 on:", len(read(1)), "event")
```

```text
$ python3 step1.py
0 {'id': 'OrderPlaced-8412907', 'type': 'OrderPlaced', 'data': {'order': 8412907, 'customer': 88213, 'cents': 7900}}
1 {'id': 'OrderPlaced-8412908', 'type': 'OrderPlaced', 'data': {'order': 8412908, 'customer': 4711, 'cents': 2500}}
from number 1 on: 1 event
```

Reading has changed nothing. That's the difference from a queue, where a finished message is gone.

**Step 2: five readers.** Each one has a file with one number in it. Look at the last lines of `run`: first the work, then the bookmark.

```python
# Step 2: five readers. Each has its own bookmark, and none knows the others.
import json, os
import step1
from step1 import publish, read

class Reader:
    def __init__(self, name, team, work, wants=("OrderPlaced",)):
        self.name, self.team, self.work, self.wants = name, team, work, wants
        self.file = os.path.join(step1.FOLDER, name + ".bookmark")

    def bookmark(self):
        if not os.path.exists(self.file):
            return 0                       # our choice: a new reader starts at the beginning
        with open(self.file) as f:
            return json.load(f)["next"]

    def move(self, number):
        with open(self.file + ".new", "w") as f:
            json.dump({"next": number, "team": self.team, "wants": self.wants}, f)
        os.replace(self.file + ".new", self.file)      # the old bookmark or the new one, never half of it

    def run(self):
        for number, event in read(self.bookmark()):
            if event["type"] in self.wants:
                self.work(event)           # first the work ...
            self.move(number + 1)          # ... then the bookmark

def says(name, words):
    return lambda event: print(f"   {name:<12}{words} {event['data']['order']}")

readers = [Reader("receipts", "Messages", says("receipts", "mails the receipt of")),
           Reader("warehouse", "Logistics", says("warehouse", "packs")),
           Reader("loyalty", "Customers", says("loyalty", "adds points for")),
           Reader("analytics", "Data", says("analytics", "counts")),
           Reader("bestsellers", "Data", says("bestsellers", "updates the list with"))]

if __name__ == "__main__":
    for order in (8412907, 8412908):
        publish("OrderPlaced", order, customer=88213, cents=7900)
        print(order, "is published. The warehouse is away.")
        for reader in readers:
            if reader.name != "warehouse":
                reader.run()
    print("The warehouse is back, its bookmark says", readers[1].bookmark())
    readers[1].run()
```

```text
$ python3 step2.py
8412907 is published. The warehouse is away.
   receipts    mails the receipt of 8412907
   loyalty     adds points for 8412907
   analytics   counts 8412907
   bestsellers updates the list with 8412907
8412908 is published. The warehouse is away.
   receipts    mails the receipt of 8412908
   loyalty     adds points for 8412908
   analytics   counts 8412908
   bestsellers updates the list with 8412908
The warehouse is back, its bookmark says 0
   warehouse   packs 8412907
   warehouse   packs 8412908
```

The warehouse was away for both orders. `publish` didn't notice, the other four didn't either, and nothing is lost.

**Step 3: Anselm.** Another team wants to look for fraud.

```python
# Step 3: a sixth reader. checkout, the tape and the five others stay as they are.
from step2 import Reader, publish, readers, says

fraud = Reader("fraud", "Payments", says("fraud", "looks at"))

if __name__ == "__main__":
    for order in (8412907, 8412908, 8412909):
        publish("OrderPlaced", order, customer=88213, cents=7900)
    print("Three orders later somebody has an idea. The new reader begins at", fraud.bookmark())
    fraud.run()
    print("Lines changed in publish() and in the five readers: 0")
```

```text
$ python3 step3.py
Three orders later somebody has an idea. The new reader begins at 0
   fraud       looks at 8412907
   fraud       looks at 8412908
   fraud       looks at 8412909
Lines changed in publish() and in the five readers: 0
```

The new reader has no bookmark, so it begins at 0 and also sees orders from the time before it existed. That's the choice of `return 0` in step 2. Kafka chooses the other end by default. There a new reader needs `auto.offset.reset=earliest` before its first start, or it sees nothing of the past and reports nothing.

**Step 4: the list on the wall.** The program doesn't ask the readers. It looks for their bookmarks.

```python
# Step 4: a map of all readers, made from the bookmarks. Nobody has to be asked.
import glob, json, os
import step1
from step2 import publish, read, readers
from step3 import fraud

def the_map():
    end = len(read(0))
    print(f"   {'reader':<13}{'team':<11}{'reads':<13}{'next':>4}{'behind':>8}")
    for path in sorted(glob.glob(os.path.join(step1.FOLDER, "*.bookmark"))):
        with open(path) as f:
            mark = json.load(f)
        name = os.path.basename(path)[:-len(".bookmark")]
        print(f"   {name:<13}{mark['team']:<11}{mark['wants'][0]:<13}{mark['next']:>4}{end - mark['next']:>8}")

def why(order):
    number = next(n for n, event in read(0) if event["data"]["order"] == order)
    print(f"   order {order} is event {number}")
    for reader in readers + [fraud]:
        print(f"   {reader.name:<13}{'has passed it' if reader.bookmark() > number else 'NOT YET, stands at ' + str(reader.bookmark())}")

if __name__ == "__main__":
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()):       # the readers work quietly here
        for order in range(8412905, 8412911):
            publish("OrderPlaced", order, customer=88213, cents=7900)
            for reader in readers + [fraud]:
                if reader.name != "warehouse" or order < 8412907:
                    reader.run()
    print("Who reads what?")
    the_map()
    print("Why was order 8412907 not sent?")
    why(8412907)
```

You've seen its output in [Map of Readers](#go-19): the warehouse stands at 2, and order 8412907 is event 2.

**Step 5: once, although it comes twice.** `loyalty` keeps its points in SQLite, a small database that comes with Python. The program lets it stop at the worst moment, after the work and before the bookmark. For that, `crash_before_the_bookmark` puts a function in the place of `move` that fails once.

```python
# Step 5: a reader that can see an event twice and still adds the points once.
import os, sqlite3, sys
import step1
from step2 import Reader, publish

class PowerCut(Exception):
    pass

db = sqlite3.connect(os.path.join(step1.FOLDER, "loyalty.db"), isolation_level=None)
db.execute("CREATE TABLE points (customer INTEGER PRIMARY KEY, total INTEGER)")
db.execute("CREATE TABLE done (event TEXT PRIMARY KEY)")

def add_points(event):
    who, points = event["data"]["customer"], event["data"]["cents"] // 100
    db.execute("INSERT INTO points VALUES (?, ?) ON CONFLICT (customer) DO UPDATE SET total = total + ?", (who, points, points))

def careless(event):
    add_points(event)

def careful(event):
    db.execute("BEGIN IMMEDIATE")
    new = db.execute("INSERT OR IGNORE INTO done VALUES (?)", (event["id"],)).rowcount
    if new:
        add_points(event)
    db.execute("COMMIT")                   # the number of the event and the points: both or none
    if not new:
        print("   loyalty: seen before, nothing added:", event["id"])

def crash_before_the_bookmark(reader):
    move = reader.move
    def cut(number):
        reader.move = move                 # only once
        raise PowerCut
    reader.move = cut

if __name__ == "__main__":
    work = careless if sys.argv[1:] == ["careless"] else careful
    loyalty = Reader("loyalty", "Customers", work)
    publish("OrderPlaced", 8412907, customer=88213, cents=7900)
    crash_before_the_bookmark(loyalty)
    try:
        loyalty.run()
    except PowerCut:
        print("   loyalty stops after the work and before the bookmark, which says", loyalty.bookmark())
    loyalty.run()                          # started again, it reads the same event again
    print("   points of customer 88213 for 79.00:", db.execute("SELECT total FROM points").fetchone()[0])
```

First the careless reader, then the careful one:

```text
$ python3 step5.py careless
   loyalty stops after the work and before the bookmark, which says 0
   points of customer 88213 for 79.00: 158
```

```text
$ python3 step5.py
   loyalty stops after the work and before the bookmark, which says 0
   loyalty: seen before, nothing added: OrderPlaced-8412907
   points of customer 88213 for 79.00: 79
```

158 points for 79 euros, and then 79. The careful one writes the `id` of the event and the points in *one* transaction. If it stops before the commit, neither exists. If it stops afterwards, both do, and the second time it sees the `id`.

**What this toy leaves out**: copies of the tape on other machines, deleting old events, partitions, and several programs that write at once. If the computer loses its power while a line is being written, half a line can stay at the end, and `read` would stop there. Real brokers have the length and the checksum of [the bytes above](#wb-15) for this.

<a id="by-25"></a>
## `BY-25` Break It
<!-- Build Your Own |  | A silent reader, a renamed event and two readers that never stop -->
All three failures of the summer, with one program:

```python
# Break it: python3 break_it.py silent | renamed | loop
import os, sys
from step2 import Reader, publish, read, readers, says
from step4 import the_map

def silent():
    """One order a day. loyalty stops after day 1, and nobody looks. On day 10 it's started again, the way Kafka does it."""
    loyalty = Reader("loyalty", "Customers", says("loyalty", "adds points for"))
    publish("OrderPlaced", 8412901)
    loyalty.run()
    for order in range(8412902, 8412911):
        publish("OrderPlaced", order)
    print("   day 10, before the start:")
    the_map()
    os.remove(loyalty.file)                # the broker has forgotten the bookmark after 7 days
    print("   the broker has forgotten the bookmark:")
    the_map()
    loyalty.move(len(read(0)))             # no bookmark: begin at the end
    loyalty.run()
    print("   loyalty has been started again:")
    the_map()

def renamed():
    """Someone finds a better word."""
    publish("OrderPlaced", 8412907)
    publish("OrderConfirmed", 8412908)
    for reader in readers:
        reader.run()
    the_map()

def loop(limit):
    """loyalty and the customer card tell each other about every change."""
    def answer(kind):
        def work(event):
            hops = event["data"].get("hops", 0) + 1
            if limit and hops > limit:
                print(f"   stopped: {event['id']} has made {hops - 1} hops")
            else:
                order = event["data"]["order"]
                publish(kind, order, id=f"{kind}-{order}-{hops}", hops=hops)
        return work
    loyalty = Reader("loyalty", "Customers", answer("PointsChanged"), wants=("OrderPlaced", "CardChanged"))
    card = Reader("card", "Customers", answer("CardChanged"), wants=("PointsChanged",))
    publish("OrderPlaced", 8412907)
    for round_ in range(500):
        loyalty.run()
        card.run()
    print(f"   one order, {limit or 'no'} limit, 500 rounds: {len(read(0)) - 1} events more on the tape")

if __name__ == "__main__":
    what = sys.argv[1]
    loop(int(sys.argv[2])) if what == "loop" else {"silent": silent, "renamed": renamed}[what]()
```

**The silent radio.** One order a day, and `loyalty` stops after the first.

```text
$ python3 break_it.py silent
   loyalty     adds points for 8412901
   day 10, before the start:
   reader       team       reads        next  behind
   loyalty      Customers  OrderPlaced     1       9
   the broker has forgotten the bookmark:
   reader       team       reads        next  behind
   loyalty has been started again:
   reader       team       reads        next  behind
   loyalty      Customers  OrderPlaced    10       0
```

Three maps, and only the first one shows the trouble: 9 behind. In the second `loyalty` is missing, and a map can't show what isn't there. In the third it's "behind 0", and it has added points for one order of ten. Both events that Kafka does by itself, forgetting the bookmark and beginning at the end, are one line each in the program. Our tape still has all ten orders, and it doesn't help.

**The new word.** The second order is announced as `OrderConfirmed`.

```text
$ python3 break_it.py renamed
   receipts    mails the receipt of 8412907
   warehouse   packs 8412907
   loyalty     adds points for 8412907
   analytics   counts 8412907
   bestsellers updates the list with 8412907
   reader       team       reads        next  behind
   analytics    Data       OrderPlaced     2       0
   bestsellers  Data       OrderPlaced     2       0
   loyalty      Customers  OrderPlaced     2       0
   receipts     Messages   OrderPlaced     2       0
   warehouse    Logistics  OrderPlaced     2       0
```

Five readers did their work for 8412907, and none for 8412908. But the map says "behind 0" for all of them. They've read the event, found that it isn't meant for them, and moved on. This is the failure that a check of bookmarks can never find.

**The circle.** `loyalty` and `card` answer each other, first without a limit, then with one:

```text
$ python3 break_it.py loop 0
   one order, no limit, 500 rounds: 1000 events more on the tape
```

```text
$ python3 break_it.py loop 16
   stopped: CardChanged-8412907-16 has made 16 hops
   one order, 16 limit, 500 rounds: 16 events more on the tape
```

The first run ends only because the program stops after 500 rounds.

<a id="by-26"></a>
## `BY-26` Exercises
<!-- Build Your Own |  | Five tasks from sorting messages to stopping a parcel -->
**1. Order, fact or question?** Sort: `SendWelcomeMail`, `CustomerRegistered`, `IsSeatFree`, `RefundRequested` (sent by the support page, and only the payment service reads it), `PriceChanged`.

<details><summary>Answer</summary>

| Message | Kind | Why |
|---|---|---|
| `SendWelcomeMail` | command | says what to do. One receiver |
| `CustomerRegistered` | event | has happened, and several may care |
| `IsSeatFree` | query | changes nothing, wants an answer. It may be wrong a second later |
| `RefundRequested` | a command that looks like an event | one intended reader, and the customer is in trouble if it does nothing. Call it `RefundPayment` and wait for a yes, or send it to a queue that somebody watches |
| `PriceChanged` | event | search, cache and bestsellers may care, and pricing doesn't depend on them |

</details>

**2. Black Friday.** 116 orders a second, and the warehouse is away for 40 minutes. How long does it need to catch up with 6, 8 and 16 threads? Use the formula first.

<details><summary>Answer</summary>

All answers go into one file, `answers.py`. It begins with these lines:

```python
# Answers to the exercises. Run: python3 answers.py friday | alarm | replay | cleared
import sys
from step2 import Reader, publish, read, says
```

Then come the functions, one from each answer, and at the end the line that runs the one you name:

```python
if __name__ == "__main__":
    globals()[sys.argv[1]]()
```

The first function is for this exercise. One thread does 1 / 0.060 = 16.7 a second. With 8 threads k = 133.3 / 116 = 1.149, and 40 / 0.149 = 268 minutes.

```python
def friday():
    arrive, away = 116, 40 * 60
    for threads in (6, 8, 16):
        speed = threads / 0.060
        if speed <= arrive:
            print(f"{threads:>2} threads: {speed:.0f}/s against {arrive}/s, never")
        else:
            print(f"{threads:>2} threads: {speed:.0f}/s against {arrive}/s, {away / (speed / arrive - 1) / 60:.0f} min")
```

```text
$ python3 answers.py friday
 6 threads: 100/s against 116/s, never
 8 threads: 133/s against 116/s, 268 min
16 threads: 267/s against 116/s, 31 min
```

The formula may use all threads together here, because 8 and 16 divide the 16 parts evenly. Six threads never catch up, they can't even keep pace. Eight were comfortable in [Catching Up](#sm-14), with 21 minutes. The same eight need four and a half hours on the day on which it matters most.

</details>

**3. The second column.** Write the list on the wall with both numbers, so that it finds the sleeping reader *and* the renamed event.

<details><summary>Answer</summary>

```python
def alarm():
    done = {}
    def note(name):
        return lambda event: done.setdefault(name, set()).add(event["data"]["order"])
    crew = [Reader(name, "", note(name)) for name in ("receipts", "warehouse", "loyalty")]
    def evening(kind, orders, awake):
        for order in orders:
            publish(kind, order)
        for reader in awake:
            reader.run()
        end = len(read(0))
        for reader in crew:
            behind, worked = end - reader.bookmark(), len(set(orders) & done.get(reader.name, set()))
            verdict = "ASLEEP" if behind else "MISSES TODAY'S ORDERS" if worked < len(orders) else "fine"
            print(f"   {reader.name:<11}behind {behind}   done of today's {len(orders)}: {worked}   {verdict}")
    print("loyalty is asleep:")
    evening("OrderPlaced", range(1, 4), crew[:2])
    print("loyalty is back, and the event has a new name:")
    evening("OrderConfirmed", range(4, 7), crew)
```

```text
$ python3 answers.py alarm
loyalty is asleep:
   receipts   behind 0   done of today's 3: 3   fine
   warehouse  behind 0   done of today's 3: 3   fine
   loyalty    behind 3   done of today's 3: 0   ASLEEP
loyalty is back, and the event has a new name:
   receipts   behind 0   done of today's 3: 0   MISSES TODAY'S ORDERS
   warehouse  behind 0   done of today's 3: 0   MISSES TODAY'S ORDERS
   loyalty    behind 0   done of today's 3: 0   MISSES TODAY'S ORDERS
```

Look at the last line. On the second evening `loyalty` did work, on the three *old* orders. A program that only counts would see three done and three placed, and say "fine". That's why this one compares the order numbers: of today's three, none is done.

</details>

**4. A new rule for old orders.** The Customers team decides: two points per euro from 50 euros on, also for last week. Don't change the old reader. Build the new points next to it, and switch over when both are at the same place.

<details><summary>Answer</summary>

```python
def replay():
    points = {"loyalty": 0, "loyalty-2": 0}
    def add(name, rule):
        def work(event):
            points[name] += rule(event["data"]["cents"])
        return work
    old = Reader("loyalty", "Customers", add("loyalty", lambda cents: cents // 100))
    for order, cents in ((8412907, 7900), (8412908, 2500), (8412909, 12000)):
        publish("OrderPlaced", order, cents=cents)
        old.run()
    new = Reader("loyalty-2", "Customers", add("loyalty-2", lambda cents: cents // 100 * (2 if cents >= 5000 else 1)))
    print("before:", points, "the new reader's bookmark:", new.bookmark())
    new.run()
    print("after: ", points, "both at", old.bookmark(), new.bookmark())
```

```text
$ python3 answers.py replay
before: {'loyalty': 224, 'loyalty-2': 0} the new reader's bookmark: 0
after:  {'loyalty': 224, 'loyalty-2': 423} both at 3 3
```

By hand: 2 × 79 + 25 + 2 × 120 = 423. A new name means a new bookmark, and in our broker it begins at 0. (In Kafka it begins at the end, unless `auto.offset.reset` says `earliest`.) This is called a **replay**, and it works because reading removes nothing. Don't do it with `receipts`: everybody would get their mails again. Only work that builds up data can be replayed like this, not work that goes out into the world.

**Where this answer loses.** Our tape holds every order since the first day. Maré's log holds a week or two. If the new reader took over there, all older points would be gone. At Maré the new rule is computed from `orders-db`, which has all orders, or the old totals are kept and only the extra points of last week are added, once per order.

</details>

**5. Stop the parcel.** An order of 900 euros has to wait until a person has looked at it. Without a call from `checkout` to `fraud`.

<details><summary>Answer</summary>

```python
def cleared():
    def check(event):
        order = event["data"]["order"]
        if event["data"]["cents"] > 50000:
            print("   fraud       holds", order, "for a person")
        else:
            publish("OrderCleared", order)
    fraud = Reader("fraud", "Payments", check)
    warehouse = Reader("warehouse", "Logistics", says("warehouse", "packs"), wants=("OrderCleared",))
    for order, cents in ((8412907, 7900), (8412908, 90000), (8412909, 2500)):
        publish("OrderPlaced", order, cents=cents)
    fraud.run()
    warehouse.run()
```

```text
$ python3 answers.py cleared
   fraud       holds 8412908 for a person
   warehouse   packs 8412907
   warehouse   packs 8412909
```

The warehouse now listens for `OrderCleared`. It costs two things. The warehouse had to be changed, and `fraud` has turned from a listener at the edge into a part that every order goes through: when it sleeps, no parcel leaves. It needs the care of `checkout` from now on.

</details>

All answers together are `build/answers.py`. The other programs of this page: `shop_math.py` (compare, sizes, slow, catchup, nine, loop), `versions.py` and `wire.py`.

# Reference
What's often said and isn't true, the sums in one table, every word with its picture, and the sources.

<a id="rf-27"></a>
## `RF-27` What People Get Wrong
<!-- Reference | For looking up | Eight sentences that are heard often, and what's true -->
| Heard | True |
|---|---|
| "Events make services independent." | They're independent in time, and in who's awake. They still depend on the shape and the meaning of the event, all of them on the same one |
| "It's faster." | The customer's answer is. The whole work takes a little longer: relay, broker, and way |
| "The broker makes sure that it's done." | It keeps the event for some days. Whether anybody has read it, and has done something, is for you to watch |
| "All readers are 0 events behind, so all is well." | A renamed event is read and ignored, and a reader that began again at the end is also 0 behind |
| "We use exactly-once, so nothing comes twice." | In Kafka that covers the way from one topic to another: the results and the bookmark are committed in one transaction, and the next reader has to be set to see only what's committed (`read_committed`). Any other target has to cooperate [[22]](#r22). A mail that has left can leave again. For your own database, store the `id` with the work. For a mail or a card, the other side has to recognize the `id` |
| "An event can be refused by a reader." | It has already happened. Who has to be able to say no needs a call, or an event before the final one |
| "Then everything should be an event." | Stock and payment decide what the customer is told. They stay calls |
| "`checkout` doesn't have to care who reads." | Not for its work. But before it takes a field away, it needs the list |

<a id="rf-28"></a>
## `RF-28` Formulas & Glossary
<!-- Reference |  | Five sums, and the words of the page with their picture -->
| Sum | Formula | At Maré |
|---|---|---|
| Chance that an order works | (share of each service) ^ number | 0.999⁷ = 99.302 % |
| Threads that are busy | arrivals × time for one | 46 × 0.060 = 2.76 for the warehouse |
| Events that wait | time away × arrivals | 2,400 × 46 = 110,400 |
| Time to catch up | time away / (k − 1), k = speed / arrivals of the busiest thread | 40 / 0.45 = 89 min |
| How long to keep log and bookmark | more than the time until somebody notices, and repairs | more than 9 days for Mateus |

| Word | Picture | Meaning |
|---|---|---|
| Event | "The plane has landed" | a fact that's announced |
| Command | "Otto, bring the fuel" | an order to one receiver |
| Producer, consumer | Tereza, Dario | who announces, who reads |
| Broker | the tape recorder | keeps events and gives them to readers |
| Topic | "landings" on one tape, "weather" on another | a named log for events that belong together |
| Offset | the number of the announcement | place of an event in its partition |
| Bookmark (committed offset) | the slip | what a reader reads next |
| Consumer group | the café, whoever works there | several programs that share one bookmark per partition |
| Lag | 27 planes behind | distance between bookmark and end |
| Outbox | the landing and the announcement in one line of the book | table of events that still have to be sent |
| Choreography | everybody reacts to the loudspeaker | a process without a conductor |
| Orchestration | one person with a list | a process that one service runs |
| Replay | hearing the old tape again | reading events once more from an earlier place |

<a id="rf-29"></a>
## `RF-29` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Martin Fowler, "What do you mean by 'Event-Driven'?", 7 February 2017 [link](https://martinfowler.com/articles/201701-event-driven.html) | `read` |
| <a id="r2"></a>2 | CloudEvents specification, version 1.0.2 [link](https://raw.githubusercontent.com/cloudevents/spec/v1.0.2/cloudevents/spec.md) | `read` |
| <a id="r3"></a>3 | Apache Kafka 4.3.0, GroupCoordinatorConfig.java [link](https://raw.githubusercontent.com/apache/kafka/4.3.0/group-coordinator/src/main/java/org/apache/kafka/coordinator/group/GroupCoordinatorConfig.java) | `read` |
| <a id="r4"></a>4 | Apache Kafka 4.3.0, ConsumerConfig.java [link](https://raw.githubusercontent.com/apache/kafka/4.3.0/clients/src/main/java/org/apache/kafka/clients/consumer/ConsumerConfig.java) | `read` |
| <a id="r5"></a>5 | Apache Kafka 4.3.0, LogConfig.java [link](https://raw.githubusercontent.com/apache/kafka/4.3.0/storage/src/main/java/org/apache/kafka/storage/internals/log/LogConfig.java) | `read` |
| <a id="r6"></a>6 | Apache Kafka 4.3.0, DefaultRecordBatch.java, layout of a batch [link](https://raw.githubusercontent.com/apache/kafka/4.3.0/clients/src/main/java/org/apache/kafka/common/record/internal/DefaultRecordBatch.java) | `read` |
| <a id="r7"></a>7 | Apache Kafka 4.3.0, DefaultRecord.java, layout of a record [link](https://raw.githubusercontent.com/apache/kafka/4.3.0/clients/src/main/java/org/apache/kafka/common/record/internal/DefaultRecord.java) | `read` |
| <a id="r8"></a>8 | Apache Kafka 4.3.0, OffsetCommitValue.json, layout of a bookmark [link](https://raw.githubusercontent.com/apache/kafka/4.3.0/group-coordinator/src/main/resources/common/message/OffsetCommitValue.json), and GroupCoordinatorRecordHelpers.java, which writes version 4 of it [link](https://raw.githubusercontent.com/apache/kafka/4.3.0/group-coordinator/src/main/java/org/apache/kafka/coordinator/group/GroupCoordinatorRecordHelpers.java) | `read` |
| <a id="r9"></a>9 | CloudEvents, Kafka protocol binding, version 1.0.2 [link](https://raw.githubusercontent.com/cloudevents/spec/v1.0.2/cloudevents/bindings/kafka-protocol-binding.md) | `read` |
| <a id="r10"></a>10 | PagerDuty, "August 28 Kafka Outages: What Happened and How We're Improving", 4 September 2025 [link](https://www.pagerduty.com/eng/august-28-kafka-outages-what-happened-and-how-were-improving/) | `read` |
| <a id="r11"></a>11 | AWS Compute Blog, "Detecting and stopping recursive loops in AWS Lambda functions" [link](https://aws.amazon.com/blogs/compute/detecting-and-stopping-recursive-loops-in-aws-lambda-functions/) | `read` |
| <a id="r12"></a>12 | AWS, "AWS Lambda now detects and stops recursive loops in Lambda functions", 13 July 2023 [link](https://aws.amazon.com/about-aws/whats-new/2023/07/aws-lambda-detects-recursive-loops-lambda-functions) | `read` |
| <a id="r13"></a>13 | AWS, "AWS Lambda now detects and stops recursive loops between Lambda and Amazon S3", 9 October 2024 [link](https://aws.amazon.com/about-aws/whats-new/2024/10/aws-lambda-detects-stops-recursive-loops-lambda-s3) | `read` |
| <a id="r14"></a>14 | AWS Lambda, Document history [link](https://docs.aws.amazon.com/lambda/latest/dg/lambda-releases.html) | `read` |
| <a id="r15"></a>15 | AWS Lambda Developer Guide, "Use Lambda recursive loop detection to prevent infinite loops", opened December 2026 [link](https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html) | `read` |
| <a id="r16"></a>16 | Uber, "Introducing uGroup: Uber's Consumer Management Framework", 21 October 2021 [link](https://www.uber.com/blog/introducing-ugroup-ubers-consumer-management-framework/) | `read` |
| <a id="r17"></a>17 | LinkedIn, "How LinkedIn customizes Apache Kafka for 7 trillion messages per day", 8 October 2019 [link](https://engineering.linkedin.com/blog/2019/apache-kafka-trillion-messages) | `read` |
| <a id="r18"></a>18 | Apache Kafka 4.3.0, ReplicationConfigs.java [link](https://raw.githubusercontent.com/apache/kafka/4.3.0/server/src/main/java/org/apache/kafka/server/config/ReplicationConfigs.java) | `read` |
| <a id="r19"></a>19 | Apache Kafka 4.3.0, ProducerConfig.java [link](https://raw.githubusercontent.com/apache/kafka/4.3.0/clients/src/main/java/org/apache/kafka/clients/producer/ProducerConfig.java) | `read` |
| <a id="r20"></a>20 | Apache Kafka 4.3.0, ServerLogConfigs.java [link](https://raw.githubusercontent.com/apache/kafka/4.3.0/server-common/src/main/java/org/apache/kafka/server/config/ServerLogConfigs.java) | `read` |
| <a id="r21"></a>21 | Apache Kafka 4.3.0, UnifiedLog.java, deletion by age [link](https://raw.githubusercontent.com/apache/kafka/4.3.0/storage/src/main/java/org/apache/kafka/storage/internals/log/UnifiedLog.java) | `read` |
| <a id="r22"></a>22 | Apache Kafka 4.3, Design, "Message Delivery Semantics" and "Using Transactions" [link](https://kafka.apache.org/43/design/design/) | `read` |
