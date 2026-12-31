<!-- AD-08.77 | deep | S -->
# Publish/Subscribe
`AD-08.77` [Distributed Systems](../../README.md) › Messaging › Messaging Models · about 53 minutes

A program announces something once, under a name, and doesn't know who's listening. Somebody in the middle has the list and makes the copies. That's how a payment reaches five other programs, how a lamp hears from a switch, and how a sixth listener joins without a change to the sender. After this page you can build such a middleman, say what it does with the copy for somebody who's asleep, compute how long that can go well, and choose what happens when it no longer does.

The mean part: the sender gets the same friendly "thank you" whether five programs heard it or none.

**Needs**: [Message Queues](../message-queues/README.md) for Level 3. **Leads to**: [Event-Driven Architecture](../../../system-design/distributed-styles/event-driven-architecture/README.md), [Log-Based Streaming](../log-based-streaming/README.md), [Amazon SQS & SNS](../../brokers/amazon-sqs-sns/README.md), [NATS](../../brokers/nats/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Wall of Boxes</a></td><td>How a parcel without a name on it finds its readers</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Called Through the Shop</a></td><td>What somebody without a box gets</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Mr. Halloran's Full Box</a></td><td>Who pays when one reader is away for two months</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Shop to Computer</a></td><td>The sender, the list and the boxes as programs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Fan-Out -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Fan-Out</h3>
    <h8>One in, many out</h8></td>
    <td nowrap><code>FO-05</code></td><td><a href="#fo-05">Topic & Subscription</a></td><td>How a name takes the list of receivers out of the sender</td></tr>
    <tr><td nowrap><code>FO-06</code></td><td><a href="#fo-06">Who Keeps the Copy</a></td><td>What eight systems do for a subscriber who's away</td></tr>
    <tr><td nowrap><code>FO-07</code></td><td><a href="#fo-07">Patterns & Filters</a></td><td>One line on the list for a whole shelf, and four meanings of a star</td></tr>
    <tr><td nowrap><code>FO-08</code></td><td><a href="#fo-08">Nobody Listens, Somebody Comes Late</a></td><td>Why a publish succeeds with zero receivers, and what a newcomer can know</td></tr>
    <tr><td nowrap><code>FO-09</code></td><td><a href="#fo-09">Where It Loses</a></td><td>Four jobs for which another tool is better, and the dependency that no diagram shows</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 19 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>Order 7001</h8></td>
    <td nowrap><code>SM-10</code></td><td><a href="#sm-10">One Message, Five Boxes</a></td><td>When each of the five services has it, and when the last copy is gone</td></tr>
    <!-- On the Wire -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>On the Wire</h3>
    <h8>MQTT 5</h8></td>
    <td nowrap><code>WB-11</code></td><td><a href="#wb-11">PUBLISH Packet</a></td><td>What the sender really sends, byte by byte, and what isn't in it</td></tr>
    <!-- Matching -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Matching</h3>
    <h8>A list and a tree</h8></td>
    <td nowrap><code>MA-12</code></td><td><a href="#ma-12">Search for Boxes</a></td><td>How the time to find the subscribers grows with their number</td></tr>
    <tr><td nowrap><code>MA-13</code></td><td><a href="#ma-13">Boxes or One Log</a></td><td>Bytes stored and sent for 1, 5 and 50 subscribers</td></tr>
    <!-- Limits -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Limits</h3>
    <h8>Full boxes</h8></td>
    <td nowrap><code>LI-14</code></td><td><a href="#li-14">Slow Reader, Forgotten Box</a></td><td>How one bad reader loses everything, or stops every publisher</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two reports</h8></td>
    <td nowrap><code>RC-15</code></td><td><a href="#rc-15">Information Bus, 1993</a></td><td>How trading floors came to speak about subjects instead of addresses</td></tr>
    <tr><td nowrap><code>RC-16</code></td><td><a href="#rc-16">Sensu's Queues, 2012</a></td><td>How a queue without a reader filled a disk, and kept filling up after the repair</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A broker</h8></td>
    <td nowrap><code>BY-17</code></td><td><a href="#by-17">Shop in Four Steps</a></td><td>The list, the boxes, the shelf, a full box, and a shop that stands still</td></tr>
    <tr><td nowrap><code>BY-18</code></td><td><a href="#by-18">Exercises</a></td><td>A publisher who asks, a shop with bookmarks, a list that forgets</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-19</code></td><td><a href="#rf-19">What People Get Wrong</a></td><td>Seven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-20</code></td><td><a href="#rf-20">Glossary</a></td><td>Terms with an image from the shop</td></tr>
    <tr><td nowrap><code>RF-21</code></td><td><a href="#rf-21">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A comic shop with a wall of boxes. No computer needed.

<a id="id-01"></a>
## `ID-01` Wall of Boxes
<!-- The Idea | A scene | How a parcel without a name on it finds its readers -->
Rosalie has a comic shop. On the wall behind the counter hang small boxes, one for each regular customer, and next to the till lies a list: who wants which series. Kwame takes "Captain Moss" and "Night Train". June takes only "Night Train". Mr. Halloran takes everything on the crime shelf, whatever it is: "Night Train", "Inspector Fig", and any crime series that somebody may start next year.

On a Tuesday the publisher's driver brings number 17 of "Night Train". Kwame happens to be in the shop.

![Three pictures. Kwame asks the driver for whom number 17 is. The driver has no idea and says to ask Rosalie. Rosalie reads her list: Night Train is for Kwame, June and Mr. Halloran, and puts one copy into each of their boxes](./figures/parcel.svg)
*Figure 1: The publisher knows the name of the series. Only Rosalie knows the names of the people.*

The publisher has never heard of Kwame, June or Mr. Halloran, and doesn't need to. Three weeks later Tove comes in and wants "Night Train" too. Rosalie writes one more name on her list and hangs up one more box. At the publisher nothing changes, nobody even hears of it. From now on Tove gets every new number, and the first one is 18. What came out before she was on the list isn't in her box.

<a id="id-02"></a>
## `ID-02` Called Through the Shop
<!-- The Idea |  | What somebody without a box gets -->
Back to that Tuesday, when Tove had no box yet. For everybody without one Rosalie does something simpler. She fills the boxes, and then she calls through the shop: "17 is here!"

![Two pictures. On Tuesday Rosalie calls that 17 is here, and Nico, who stands in the shop, hears it. On Wednesday Tove asks for 17, and Rosalie says that she called it out yesterday](./figures/call.svg)
*Figure 2: A call costs nothing and needs no wall. It reaches exactly those who stand there.*

Nico happened to stand there. Tove was at work, and that's why she asked for a box later. Rosalie did nothing wrong, and she can't even say who missed it, because she never looked who was in the shop.

There's a second kind of silence. The publisher also prints "Potato King". In this shop nobody wants it: it isn't on Kwame's line, it isn't crime, and nobody else asked. The parcel comes all the same. Rosalie looks at her list, finds no name, and puts the comic away. The driver has long gone, and the publisher prints number 2.

<a id="id-03"></a>
## `ID-03` Mr. Halloran's Full Box
<!-- The Idea |  | Who pays when one reader is away for two months -->
Mr. Halloran goes on a journey for two months. He forgot to empty his box, so "Inspector Fig" number 5 still lies in it. The boxes are narrow. Three comics fit, and that's plenty for people who come every week.

![Four pictures of Mr. Halloran's box. He leaves with Inspector Fig 5 still in it. In week 1 Night Train 17 joins it, in week 3 Inspector Fig 6. In week 5 Night Train 18 arrives and the box is full](./figures/fullbox.svg)
*Figure 3: Nobody made a mistake, and in week 5 Rosalie has a comic in her hand that fits nowhere.*

She has three answers, and none of them is free.

![Three pictures. She throws the oldest away: Inspector Fig 5 is lost. She doesn't put the new one in: Night Train 18 is lost. She lets the driver wait: nothing is lost, but June and Tove wait for number 18 too](./figures/answers.svg)
*Figure 4: Mr. Halloran pays with an old comic, or with a new one, or everybody pays with their time.*

- **She throws away his oldest.** Then he comes back to the newest numbers and misses the beginning.
- **She stops filling the box.** Then he has the beginning and misses the rest, and nothing in the box says so.
- **She lets the publisher's driver wait at the counter until there's room.** Nothing is lost. But the driver stands there until week 9, and behind him stand all later parcels. June waits four weeks for number 18. Even Kwame's "Captain Moss" is late, and Mr. Halloran doesn't read that series at all.

When he's back in week 9, he reads what he finds from the oldest to the newest. So it takes a while until he's at the number that the others are talking about.

**There's another way to run the shop.** No boxes. One reading copy of each number lies on the counter, in the order in which it came, and each reader has a bookmark of their own. Then a sleeping reader costs no extra paper, only their bookmark falls behind. The question comes back in another form: how long do the old numbers stay on the counter?

![One row of six comics on the counter, from Inspector Fig 5 to Captain Moss 41. June's bookmark is at the end, Kwame's too, and Mr. Halloran's is at the very first one](./figures/counter.svg)
*Figure 5: One copy for everybody. Who's late has a bookmark far to the left.*

<a id="id-04"></a>
## `ID-04` From Shop to Computer
<!-- The Idea |  | The sender, the list and the boxes as programs -->
You buy shoes in a web shop and pay. In that moment five programs have something to do: one writes the invoice, one reserves the shoes, one sends you a mail, one updates the search page, one looks for fraud. The program that took your order could call all five, one after the other. It would have to know them all, and wait for each.

Instead it announces one sentence, "order 7001 is paid", under a name such as `order.paid`. A program in the middle, called a **broker**, has the list. It puts one copy into the box of each of the five.

![The order program says once: order 7001 is paid. The broker in the middle has the list. Five boxes hang behind it, for invoice, shoes, mail, search page and fraud, each with one copy](./figures/computer.svg)
*Figure 6: The same wall, with programs instead of people. The order program is the driver, and it knows none of the five.*

This way of working is called **publish/subscribe**, or pub/sub.

| Word | In the shop | In plain words |
|---|---|---|
| **Publisher** | the publisher and his driver | the program that announces something and doesn't know who listens |
| **Message** | number 17 | what's announced, once |
| **Topic** | "Night Train" | the name under which it's announced |
| **Broker** | Rosalie | the program in the middle, with the list |
| **Subscription** | a line on the list, with its box | somebody's wish to get everything of one topic |
| **Subscriber** | Kwame, June, Mr. Halloran, Tove | a program that wants to hear about it |
| **Backlog** | what lies in Mr. Halloran's box | messages that wait for their subscriber |

**Where the picture stops being true.** The publisher has to print enough comics for everybody. A program sends its message **once**, and the broker makes as many copies as there are lines on the list. And Rosalie is one person with one shop: a real broker usually runs on several computers, so that the list and the boxes survive when one of them breaks.

**Where you've met it.** A radio station is the call through the shop: if you switch on at five past, the news is over. A channel that you follow in a messenger is the wall of boxes: somebody writes once, and your copy waits until your phone is on again. A podcast is the reading copy: the episodes lie there for everybody, and your app remembers how far you've got.

**In one breath**: the sender says something once, under a name, and somebody in the middle has the list of those who want it. So new listeners can join and the sender never notices. The price is one question that somebody has to answer: who keeps the copy for the one who isn't there, and for how long?

Who answers it in a real system, and what does it answer if you never asked?

# Level 2: How it works
Now to the web shop that sells the shoes. In its busiest hours 116 orders are paid in a second, far too many for a person like Rosalie, so a program does her job. The order service is the driver. The regular customers are five other programs. One of them, `search`, sleeps for a long time like Mr. Halloran, and one, `audit`, joins later like Tove. A few words first:

- **Service**: a program that runs all the time and does one job for others, such as `billing` or `search`.
- **To publish**, **to subscribe**: to send a message to a topic, and to ask for all messages of a topic.
- **Queue**: a box in which messages wait in line, usually on disk. [Message Queues](../message-queues/README.md) explains what happens inside one.
- **Acknowledge**: a service tells the broker "done with this one", and only then the broker takes it out of the box.
- **Durable**: a subscription that keeps its box while its service is away. The opposite is a call through the shop.
- **Log**: the reading copies on the counter. One file that only grows at its end, with one copy of each message for everybody. A reader's **bookmark** is a number: up to here I've read. Reading takes nothing away.
- **Database**: the program that keeps the shop's orders safely on disk, in tables.
- **Cluster**: several computers that work together as one broker. Each of them is a **node**.
- **ms** is a thousandth of a second. **KB**, **MB** and **GB** are a thousand, a million and a billion bytes, and one letter of text takes about one byte.

![The order service sends order.paid once to the broker, which has the list. The broker has five boxes: billing, stock, email, search and fraud, each with its service behind it. A sixth box, audit, is drawn as new](./figures/parts.svg)
*Figure 7: One arrow goes in, five come out. `audit` is Tove: a new line on the list, and no change on the left side.*

1. **Subscribe.** Before anything happens, each service asks the broker for `order.paid`. The broker writes a line on its list and opens a box.
2. **Publish.** Order 7001 is paid. The order service sends one message with the name `order.paid`. There's no receiver in it.
3. **Match.** The broker looks up which lines of its list fit the name.
4. **Copy.** It puts one copy into each box that fits, and tells the order service: stored. (Not every broker says so without being asked, see below.)
5. **Deliver.** Each service gets the message from its own box, at its own pace.
6. **Acknowledge.** The service says "done", and its copy is deleted. The other four boxes don't notice.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| Topic | `order.paid`, one message for each paid order | set |
| Messages | 1,000,000 a day, 116/s in the busiest hours of Black Friday | set |
| Size | 1 KB = 1,000 bytes | set |
| Subscriptions | `billing`, `stock`, `email`, `search`, `fraud`, all durable | set |
| Way through the network, writing into the boxes | 0.5 ms each way, 2 ms | set |
| Work for one message | `stock` 5 ms, `billing` 10, `fraud` 25, `email` 40. A copy of a service does one message at a time | set |
| Copies of each service | `stock` 1, `billing` 2, `fraud` 5, `email` 8 | set |
| How busy they are at 116/s | 58 %, all four | calc |
| `search` | away for 2 hours, then handles 348/s, three times what arrives | set |
| Disk of the broker | 100 GB free | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

**Do they keep up?** One copy of `billing` needs 10 ms for a message, so it can do 100 a second, and 116 arrive. Alone it would fall behind by 16 messages every second. Two copies can do 200, and are busy for 116 / 200 = 58 % of the time. The same sum for the others: `stock` 116 / 200, `fraud` 116 / (5 × 40), `email` 116 / (8 × 25), each 58 %. All copies of one service take from the same box.

`search` is Mr. Halloran. His whole crime shelf comes back below as a pattern, but here `search` asks only for `order.paid`, and its box has room for everything.

<a id="fo-05"></a>
## `FO-05` Topic & Subscription
<!-- Fan-Out | One in, many out | How a name takes the list of receivers out of the sender -->
The driver reads "Night Train" on the parcel and is done. In code the difference is one line.

```python
# the order service knows everybody
for service in (billing, stock, email, search, fraud):
    service.order_paid(order)

# the order service knows a name
broker.publish("order.paid", order)
```

In the first form a sixth service means a change in the order service, a test and a new release, by a team that gets nothing out of it. In the second form the team of `audit` subscribes, and nobody else does anything. The other effect is in the waiting: if `email` hangs, the first form hangs with it. How much that saves is computed in [Event-Driven Architecture](../../../system-design/distributed-styles/event-driven-architecture/README.md).

**A subscription belongs to a service, not to a computer.** Say `email` runs on three computers. If all three take from **one** box, each message is sent by one of them, and you get one mail. If each opens a box of its own, every computer gets every message, and you get three mails. Both are right, for different jobs:

- One box, several computers: the work is shared. That's a queue behind a topic, and the usual form for services.
- One box per computer: everybody has to know. For example when each computer keeps prices in its memory and must throw an old one away.

This is the first thing to check when customers get things twice as soon as a service grows from one computer to two.

**Shared work loses the order** ([Message Ordering](../../delivery-guarantees/message-ordering/README.md))**.** One box with one reader usually hands the messages out as they came. With several readers they overtake each other. Order 7001 is paid, and 50 ms later it's canceled. Computer 1 takes "paid" and hangs for 100 ms before its 40 ms of work: its mail goes out after 140 ms. Computer 2 takes "canceled" and is done after 50 + 40 = 90 ms. The customer reads "canceled" first and "thank you for your order" second. A repeat has the same effect. At Google the order isn't promised unless you switch on the setting "message ordering" and give each message a key, for example its order number. Even then it holds only for messages of one key that are sent in the same region [[7]](#r7).

The cure is a version number in each message, 1 for paid and 2 for canceled: a service that has seen version 2 of an order ignores version 1. That's enough when each message carries the whole state of the order. If it carries only a change, nothing may be left out, and then all messages of one order must go to one reader, one after the other. That costs speed, because one slow message holds up those behind it.

**The publisher's own gap.** The order is saved in a database, and the message goes to a broker. If the program dies between the two, the order is paid and nobody hears of it. Pub/sub doesn't help here. A [Transactional Outbox](../../transaction-protocols/transactional-outbox/README.md) does: the message is first saved in the database together with the order, and a second program carries it to the broker, again and again until it hears "stored".

**Repeats.** If a service's "done" gets lost on the way, the box gives the message out a second time. So each service has to notice that it has already sent the mail for order 7001: [At-Least-Once Delivery](../../delivery-guarantees/at-least-once-delivery/README.md).

<a id="fo-06"></a>
## `FO-06` Who Keeps the Copy
<!-- Fan-Out |  | What eight systems do for a subscriber who's away -->
"Pub/sub" on a product says nothing about boxes. Some only call through the shop. The table answers for each system the question from Level 1, with the values it has if you set nothing.

| System | Who keeps the copy while the subscriber is away | Limit | What happens at the limit |
|---|---|---|---|
| Redis 8.12 Pub/Sub | nobody [[1]](#r1) | for one who's connected but slow: 32 MB waiting, or 8 MB for 60 s [[2]](#r2) | the connection is cut, what waited is gone |
| Core NATS, Go client | nobody | for one who's slow: 500,000 messages or 64 MB in the client [[3]](#r3) | messages are dropped. If the client doesn't even read from the network, the server cuts the connection [[3]](#r3) |
| PostgreSQL 17 `LISTEN` | nobody, once the session has ended | one queue of 8 GB for all [[4]](#r4) | `NOTIFY` fails when the transaction commits, for every sender |
| MQTT 5 | the broker, for as long as the client asked for when it connected. Without that: 0 s. That holds for messages that are confirmed (QoS 1 and 2). Those sent without any confirmation (QoS 0) it keeps only if it likes [[5]](#r5) | up to the broker | up to the broker |
| RabbitMQ 4.4, a queue per subscription | the queue | none of its own, until less than 50 MB of disk are free [[6]](#r6) | all publishers are blocked |
| Google Pub/Sub | the subscription | 7 days, up to 31 can be set [[7]](#r7) | the message may be thrown away, even if nobody has read it |
| Amazon SNS to an HTTP address of yours | SNS tries again 3 times, 20 s apart. A plan of your own can stretch that to one hour in all [[8]](#r8) | the last attempt |  thrown away, unless a [dead-letter queue](../../delivery-guarantees/dead-letter-queues/README.md), a box for what couldn't be delivered, is attached |
| Kafka 4.4 | the log, once for all, with a bookmark per group of readers | 7 days [[9]](#r9) | the oldest part of the log is deleted, read or not |

Read the last column as Rosalie's answers. Kafka and Google throw the oldest away. PostgreSQL and RabbitMQ make the publisher stop. Redis does a fourth thing: it takes the whole box off the wall.

Two words in it: a **transaction** in PostgreSQL is a group of changes that count together or not at all, and it *commits* when they count. A RabbitMQ queue with a maximum length throws its oldest messages away at that length. But the disk is safe only if **every** queue has one and all of them together fit on it.

**A trap in MQTT.** A client that comes back says in its first packet whether it wants its old box or a new one. The mark for a new one is called Clean Start. If it is set, the broker throws away what waited [[5]](#r5).

**How to choose.** Ask what the message is worth an hour later.

- **Worth nothing**: "Ana is typing", the current temperature, "throw this price out of your memory" if the price ends by itself soon. Use the call. It's the fastest, and stale messages would only be in the way.
- **Worth as much as before**: a payment, an order, a cancellation. Use a durable subscription, and set its limit yourself.
- **Several readers want to go back**, or a new one wants the past: use a [log](../log-based-streaming/README.md).

**What it looks like in RabbitMQ.** First the subscriber opens its box, then the publisher sends, both in Python with the library pika [[10]](#r10)[[26]](#r26). (There's no RabbitMQ on the computer that ran this page's programs, so nobody ran these lines for it, nor the command below.)

```python
channel.exchange_declare(exchange="shop", exchange_type="topic", durable=True)
channel.queue_declare(queue="search", durable=True)
channel.queue_bind(exchange="shop", queue="search", routing_key="order.paid")
```

```python
channel.confirm_delivery()
channel.basic_publish(exchange="shop", routing_key="order.paid", body=text, mandatory=True,
                      properties=pika.BasicProperties(delivery_mode=2))
```

Three settings in the second part aren't there by default. `confirm_delivery` makes the broker answer "stored". Without it a message can get lost on the way, and nobody hears of it. `delivery_mode=2` asks for the disk. Without it, a message in a classic queue, RabbitMQ's ordinary kind, is gone when the broker restarts. `mandatory` is explained in the next but one topic. The limit of the box is set on the broker:

```bash
rabbitmqctl set_policy search-limit "^search$" '{"max-length-bytes":20000000000}' --apply-to queues
```

In words: for every queue whose name is exactly `search`, keep at most 20,000,000,000 bytes. A *policy* is such a rule under a name, here `search-limit`. 20 GB are 20 ordinary days, or 20 billion / 116,000 bytes a second = 48 hours at the rate of Black Friday. Then the oldest messages are thrown away [[23]](#r23). Only messages that lie in the box count. Those that a reader has been handed and hasn't acknowledged don't [[23]](#r23), so limit with `basic_qos` how many a reader may hold at once. Without a limit a classic queue hands over all it has [[28]](#r28). The usual accident with policies: only **one** policy counts for each queue, the one with the highest priority. A second one that sets something else for `search` doesn't add to this one, it replaces it or has no effect [[27]](#r27).

The call loses in a case that's easy to forget: a restart. If a service that only listens is updated and is away for 5 seconds at 116 messages a second, 580 are gone each time.

<a id="fo-07"></a>
## `FO-07` Patterns & Filters
<!-- Fan-Out |  | One line on the list for a whole shelf, and four meanings of a star -->
Mr. Halloran didn't name his series. He said "the crime shelf". For that the names have to be built like shelves, from the general to the particular: `crime.night-train`, `order.paid`, `order.canceled`. Then `audit` can subscribe to `order.*` and gets each kind of order message, also those that nobody has thought of yet.

The signs differ between systems, and the same star isn't the same star. (In RabbitMQ the list is called an *exchange*, and patterns work in the kind named `topic`. In Redis the command for patterns is `PSUBSCRIBE`.)

| System | One word | The rest of the name | Does `order.*` get `order.paid.eu`? |
|---|---|---|---|
| RabbitMQ [[10]](#r10) | `*` | `#`: zero or more words | no |
| NATS [[11]](#r11) | `*` | `>`: one or more words, only at the end | no |
| MQTT 5, words separated by `/` [[5]](#r5) | `+` | `#`: the level above and all below it, only at the end | `order/+` doesn't get `order/paid/eu` |
| Redis [[12]](#r12) | none | `*`: any number of any letters, dots too | **yes** |

So `order.#` in RabbitMQ also gets a message that's named just `order`, and `order.>` in NATS doesn't.

**Two lines that both fit.** Mr. Halloran's list may say "crime shelf" and also "Night Train". One copy or two? A RabbitMQ queue gets one [[10]](#r10). Redis sends two to the same connection [[1]](#r1). MQTT leaves it to the broker [[5]](#r5). Whoever counts messages should know which.

**Filters look inside.** Some brokers can also compare the content: "only orders above 100 euros". Amazon SNS compares a message's attributes, small labels such as `total = 120` that the sender puts beside the text. If you say so, it reads the text itself, which then has to be JSON, a common way to write down fields and values: `{"total": 120}` [[13]](#r13). It saves the subscriber messages that it would throw away. But now the broker must read each message instead of its name only, and a field that's renamed makes a filter silently fit nothing. If a distinction matters to many, put it into the name.

<a id="fo-08"></a>
## `FO-08` Nobody Listens, Somebody Comes Late
<!-- Fan-Out |  | Why a publish succeeds with zero receivers, and what a newcomer can know -->
"Potato King" is printed, delivered and put away, and nobody complains. Programs do that with a typing mistake: `order.payed` instead of `order.paid`. The publisher gets "stored" or no answer at all, and all is quiet.

| System | How the publisher can notice |
|---|---|
| Redis | the command `PUBLISH` answers with a number: to how many connected programs the message was sent. In a cluster it counts only those on the same node [[14]](#r14) |
| RabbitMQ | the sender can mark a message as `mandatory`. Then it comes back if it fits no queue. Without the mark it's thrown away, unless the operator has named an *alternate exchange*, a second list that takes what the first can't place [[15]](#r15) |
| MQTT 5 | the broker **may** answer 0x10, "No matching subscribers", instead of 0x00, but only for messages that it confirms at all [[5]](#r5) |

A zero is only a hint. An `audit` that takes `order.*` hears `order.payed` too, so the count is 1 and the five that matter still get nothing. The better protection is a list of the allowed names, kept with the code, and a test that refuses others.

**Who comes late** gets what's published from then on, as Tove got 18 first. At Google that's written down as a rule: only messages published after the subscription was created. The exception has to be switched on beforehand: a topic that keeps its messages, so that a subscription can go back in time [[16]](#r16). There are three ways to the past:

- **The last value.** MQTT has a mark called RETAIN: the broker keeps the newest message of a topic and gives it to everybody who subscribes later [[5]](#r5). Good for "the door is open", useless for a list of payments.
- **The log.** A new reader puts the bookmark at the beginning, as far back as the log goes. Google's topic that keeps its messages is of this kind.
- **A copy of today's state**, for example a table, and then the messages from that moment on. The order matters: subscribe **first**, then copy the table, then work through the box. The other way round, what happens in between is missing. Some messages then tell what the table already knows, so they have to be harmless the second time, and an older one must never overwrite a newer state.

<a id="fo-09"></a>
## `FO-09` Where It Loses
<!-- Fan-Out |  | Four jobs for which another tool is better, and the dependency that no diagram shows -->
| You need | Better | Because |
|---|---|---|
| an answer: "is there one in size 42?" | a direct call | a publisher gets no answer from its subscribers |
| one worker, exactly this job | a [queue](../message-queues/README.md) | with a topic, everybody who subscribes gets it |
| to know that `billing` has done it | a call, or a message back | "stored" means that the copy is in the box, and no more |
| to reach companies outside | [Webhooks](../../../apis-backend/push-streaming-styles/webhooks/README.md) | they won't connect to your broker, so your program calls an address on their side |

**The sender doesn't know its readers, and still depends on them.** `email` reads the field `customer_id`. One day the order service renames it to `customer`. No test of the order service fails, because it has never heard of `email`. That evening no customer gets a mail. The arrow from sender to reader is gone from the diagram, and the dependency has moved into the shape of the message. Three rules keep it harmless:

1. Add fields, don't rename or remove them. [Backward Compatibility](../../../apis-backend/contract-design/backward-compatibility/README.md) shows which changes are safe.
2. Give each subscription the name of a service and a team. Then the broker's own list says whom to ask before a change. `queue-7f3a` says nothing.
3. Decide with each new subscription what happens when its box is full, and who gets the alarm. Nobody does it later.

So far the box had room for everything. What does it look like inside while somebody sleeps, and what if it doesn't end after two hours?

# Level 3: Under the hood
The box from the inside: one message with times and bytes, the search through the list, and three ways in which a sleeping subscriber ends.

<a id="sm-10"></a>
## `SM-10` One Message, Five Boxes
<!-- Slow Motion | Order 7001 | When each of the five services has it, and when the last copy is gone -->
Mr. Halloran came back in week 9 and read from the oldest number on. `search` does the same. It stops at 0:00:00, and an hour later order 7001 is paid.

![Order 7001 in eight steps. It is copied into five boxes. Four services are done after 43.5 ms. The box of search grows to 835,200 messages in two hours, 7001 has its turn after 2 hours and 20 minutes, and the box is empty after three hours](./figures/slowmo.svg)
*Figure 8: Four copies live for a few milliseconds, the fifth for 80 minutes. Times from boxes.py.*

```text
$ python3 boxes.py slow
0:00:00  search stops
1:00:00  order 7001 is paid, order.paid is sent once. Ahead of it in search's box: 417,600
      +  2.5 ms  it lies in five boxes
      +  3.0 ms  the sender knows that it's stored, four services have it
      +  8.5 ms  stock is done, its box forgets 7001
      + 13.5 ms  billing is done, its box forgets 7001
      + 28.5 ms  fraud is done, its box forgets 7001
      + 43.5 ms  email is done, its box forgets 7001
2:00:00  search is back: 835,200 messages wait = 835 MB
2:20:00  7001 has its turn, 80 minutes old
3:00:00  the box is empty again
```

| Time | What happens | Copies of 7001 |
|---|---|---:|
| 1:00:00 | the order service sends `order.paid` once | 0 |
| + 2.5 ms | 0.5 ms of way, 2 ms until all five copies are written | 5 |
| + 3 ms | the sender hears "stored", and four services have the message | 5 |
| + 8.5 to 43.5 ms | `stock`, `billing`, `fraud` and `email` are done and say so | 1 |
| 2:00:00 | `search` is back and begins with the oldest message | 1 |
| 2:20:00 | 7001 has its turn | 0 a moment later |
| 3:00:00 | the box is empty | 0 |

**By hand.** In two hours 7,200 × 116 = 835,200 messages pile up. When 7001 comes, 3,600 × 116 = 417,600 are ahead of it. `search` handles 348 a second, so 7001 has its turn 417,600 / 348 = 1,200 s = 20 minutes after the return. New ones keep coming, so the box shrinks by 348 - 116 = 232 a second only, and is empty after 835,200 / 232 = 3,600 s.

- **7001 finds a free copy of each service here.** That's not always so. Orders come at random, and the only copy of `stock` is busy 58 % of the time, so more than every second one waits a few milliseconds there for the one before it.
- **The end of the outage isn't the end of the trouble.** `search` is up again at 2:00:00, and the search page is right again at 3:00:00. A message that arrives just as `search` returns still waits 835,200 / 348 = 40 minutes.
- **Three times as fast is what makes it an hour.** A subscriber that's *k* times as fast as its messages arrive needs away / (*k* - 1). With a tenth of reserve, *k* = 1.1, the two hours become 20. With none, it never catches up.
- **The other four don't notice**, because each has its own box. What they share is the disk of the broker, and that's where the trouble comes from in the topic about the forgotten box.

<a id="wb-11"></a>
## `WB-11` PUBLISH Packet
<!-- On the Wire | MQTT 5 | What the sender really sends, byte by byte, and what isn't in it -->
On the parcel stands the name of the series and no name of a reader. Here is the parcel. `packet.py` builds an MQTT 5 message after the standard [[5]](#r5) and takes it apart again. MQTT is the pub/sub protocol of [small devices](../../../iot-edge/iot-protocols/mqtt/README.md), and its packets are short enough to read whole.

```text
$ python3 packet.py
00  32 2d 00 0a 6f 72 64 65 72 2f 70 61 69 64 00 11  2-..order/paid..
10  00 7b 22 6f 72 64 65 72 22 3a 37 30 30 31 2c 22  .{"order":7001,"
20  73 74 61 74 75 73 22 3a 22 70 61 69 64 22 7d     status":"paid"}
retain     False
qos        1
topic      order/paid
packet id  17
payload    b'{"order":7001,"status":"paid"}'
```

The numbers are hexadecimal: each pair of signs is one byte, `0a` is 10 and `2d` is 45.

| Bytes | Value | Meaning |
|---|---|---|
| `32` | 0011 0010 | the first four bits, 3, say PUBLISH. The rest: not a repeat, level 1 (the receiver confirms it), no RETAIN |
| `2d` | 45 | so many bytes follow: 2 + 10 + 2 + 1 + 30 |
| `00 0a` | 10 | length of the topic |
| `6f` ... `64` | `order/paid` | the topic |
| `00 11` | 17 | the packet's number, so that the answer "got 17" has something to refer to |
| `00` | 0 | no extra properties |
| `7b` ... `7d` | `{"order":7001,"status":"paid"}` | 30 bytes that the broker doesn't have to understand |

**What isn't there is the point.** No receiver, no number of receivers, and no question whether there's one. What the broker sends to a subscriber has the same form, so a subscriber can't see who else got it. The sender picks the packet number, and once "got 17" has arrived, 17 is free for another message. It says nothing about order 7001, so it's no help against doing an order twice.

Length is written with 7 bits per byte. The eighth bit says that another byte follows, so up to 127 fit into one byte, and four bytes reach 268,435,455. A message of 1,000 bytes needs two.

A broker reads what strangers send. The program refuses what's cut off or not allowed:

```text
$ python3 packet.py odd
empty             refused: cut off inside the first byte
one byte missing  refused: length says 45, 44 bytes follow
one byte more     refused: length says 45, 46 bytes follow
wildcard          refused: not a topic name: 'order/#'
no topic          refused: not a topic name: ''
endless length    refused: length has more than 4 bytes
QoS 3             refused: no such flags
another type      refused: type 8, PUBLISH is 3
bad UTF-8         refused: 'utf-8' codec can't decode byte 0xff in position 0: invalid start byte
```

The fourth line is the rule that keeps patterns on one side: subscribers may use `+` and `#`, publishers may not. Otherwise one message to `#` would reach everybody.

<a id="ma-12"></a>
## `MA-12` Search for Boxes
<!-- Matching | A list and a tree | How the time to find the subscribers grows with their number -->
Rosalie reads her list from top to bottom for every parcel. With three names that's quick. With 100,000 it isn't.

A plain name needs no search, because a table with the topic as its key gives the list at once. Patterns are the problem: `order.*` stands under no key that's equal to `order.paid`. The simple way is to try every pattern. The other way is a **tree of words**. All patterns that begin with `order` hang on one branch, and under it hang `paid`, `canceled` and `*`. For each word of the message the broker goes down at most two branches, the word itself and the star.

```text
$ python3 match.py
subscriptions   list, us   tree, us   nodes seen, most   boxes found, mean
            1       0.16       0.33                  3                0.00
           10       0.70       0.47                  4                0.00
          100       5.37       0.43                  4                0.00
        1,000      53.36       0.80                  8                0.04
       10,000     531.31       1.02                  9                0.38
      100,000   12944.60       1.30                 10                2.66
```

![Time to find the subscriptions of one message, with both axes in steps of ten. The list grows with every step to more than ten milliseconds, the tree stays at about one microsecond or below](./figures/match.svg)
*Figure 9: The list's time grows with the number of subscriptions, the tree's with the number of words in the name. Measured by match.py in Python on an Apple M1 Max, the fastest of five rounds. Another language is faster in both, the shape stays.*

Names have three words here, and one pattern in ten has a star. The list's last step costs more than ten times the one before: 15 to 27 times in repeated runs. Probably the list no longer fits into the fast memory next to the processor, but the program doesn't test that. So take from the last row its size, and not its digits. Now look at the fourth column: with 100,000 subscriptions the tree looks at no more than 10 places. More than 1 + 2 + 4 + 8 = 15 is impossible with three words, because each step at most doubles the branches. With seven words the limit is 255, and names with many words and many stars bring a tree closer to it.

- **At 116 messages a second** the list with 100,000 patterns needs 12,944 µs for each in this run. One processor core has 1,000,000 / 116 = 8,621 µs. So the search alone takes almost all that the core has, or more, depending on the run, and nothing has been sent yet. With 1,000 patterns nobody would notice.
- **With one subscription the list wins.** The tree is worth its code only when there are many patterns.
- **Finding isn't sending.** The last column says how many boxes fit on average. Each of them still costs a copy.

**In a real system.** Redis calls a topic a channel. It keeps plain names and patterns apart, in `pubsub.c` of version 8.12 [[17]](#r17). Plain channels are found with one look into a table. For the patterns it tries each one, for every message (shortened):

```c
while ((de = dictNext(&di)) != NULL) {
    robj *pattern = dictGetKey(de);
    dict *clients = dictGetVal(de);
    if (!stringmatchlen((char*)pattern->ptr, sdslen(pattern->ptr),
                        (char*)channel->ptr, sdslen(channel->ptr), 0)) continue;
    /* ... send to each of these clients, receivers++ ... */
}
```

That's Rosalie's list. So in Redis use patterns for a few watchers, not for one per user. NATS walks a tree, shown in [NATS](../../brokers/nats/README.md).

<a id="ma-13"></a>
## `MA-13` Boxes or One Log
<!-- Matching |  | Bytes stored and sent for 1, 5 and 50 subscribers -->
A box per reader, or one reading copy with bookmarks? The two differ in what they store, and not in what they send.

```text
$ python3 boxes.py store
subscribers  sent in a second   boxes, all away 2 h   log of 7 days
          1          0.116 MB                0.84 GB         7.00 GB
          5          0.580 MB                4.18 GB         7.00 GB
         50          5.800 MB               41.76 GB         7.00 GB
the boxes hold more than the log from 9 sleepers on (8.38)
```

![Gigabytes stored against the number of subscribers that sleep for two hours at once. The boxes grow in a straight line to 41.8 GB for 50, the log stays at 7 GB. They cross at 8.4](./figures/storage.svg)
*Figure 10: Boxes cost what the sleepers leave lying. A log costs its time, however many read it. Computed by boxes.py.*

**By hand, for five.** Sent: 5 × 116 × 1,000 bytes = 0.58 MB a second, in both designs, because each service gets the message over its own connection. Stored in boxes, if all five sleep for two hours: 5 × 835,200 × 1,000 bytes = 4.18 GB. In a log of 7 ordinary days: 7 × 1,000,000 × 1,000 bytes = 7 GB, plus one small number for each reader.

- **On a quiet day boxes store next to nothing.** Everybody is awake, and each copy lives for milliseconds. The log still has its 7 GB.
- **Boxes are cheap until many sleep at once.** From nine sleepers on the log is smaller. They do sleep at once: when the network between broker and services fails, or when all are updated in the same night.
- **The log forgets on schedule**, and doesn't ask who has read. A box forgets only what was acknowledged. The first loses for a reader who's away too long, the second fills up.
- **Real brokers mix the two.** A classic queue of RabbitMQ writes a message below 4,096 bytes into each queue's own store. A larger one is kept in a store that the queues share [[18]](#r18). So our messages of 1 KB are written five times, and messages of 100 KB aren't. All values here are for one copy on one computer. A broker that keeps three stores three times as much.

For the case with many readers of the same thing RabbitMQ has a log too, its streams, and gives this reason itself: a queue for each consumer is "potentially inefficient" when there are many [[19]](#r19).

<a id="li-14"></a>
## `LI-14` Slow Reader, Forgotten Box
<!-- Limits | Full boxes | How one bad reader loses everything, or stops every publisher -->
What happens to a box that nobody empties? Two real brokers, two opposite ends: Redis takes the box off the wall after two minutes, and RabbitMQ lets it grow until everybody stands still.

**Redis: cut off after 132 seconds.** This is Rosalie's fourth answer, and Redis Pub/Sub does it by default. It keeps nothing for who's away, but a reader who's connected and too slow still needs a place for what's on its way. That place is memory of the server, and the configuration limits it [[2]](#r2):

```text
client-output-buffer-limit pubsub 32mb 8mb 60
```

In words: cut the connection at once when 32 MB wait, or when 8 MB have been waiting for 60 seconds without a break. (Redis counts 1 MB as 1,048,576 bytes here.) Say `search` hangs, but its connection stays open:

```text
$ python3 boxes.py redis
8 MB waiting after 72.3 s, 60 s above it: cut off after 132.3 s
thrown away: 15,348 messages = 15.3 MB
32 MB would be reached after 289 s
32 MB before the 60 s are over: from 0.42 MB/s on
```

**By hand.** 116 messages of 1,000 bytes are 116,000 bytes a second, and 8 × 1,048,576 / 116,000 = 72.3 s. Sixty more make 132. The large limit never matters here. It's for a flood: only above 0.42 MB a second it comes first. The real moment is a little off, because Redis adds some bytes to each message, and because the network's own buffers fill before Redis' memory does.

| | What they see |
|---|---|
| `search`, when it wakes up | a closed connection. Its library connects again, subscribes again, and all looks well |
| the publisher | `PUBLISH` answers 4 instead of 5. Few programs look at it |
| the server's log | "scheduled to be closed ASAP for overcoming of output buffer limits" [[20]](#r20) |
| anybody | no count of what was lost: about 15,300 that waited, and everything until the new connection |

It's a sensible default. Without it one hanging reader would fill the memory of a server that others need too. A larger limit buys time and no safety: with 64 MB for 300 s the same flow would be cut after 64 × 1,048,576 / 116,000 + 300 = 879 s, a quarter of an hour. By then 102 MB wait, so the large limit has to go up too, or it cuts at 32 MB after 289 s. If a message mustn't be lost, it needs a box that stays. The manual itself names Redis Streams for this [[1]](#r1). They live in memory like everything in Redis. By default Redis only saves a picture of its whole memory now and then, every 1 to 60 minutes depending on how much has changed, and a crash costs what came since. Writing down each change has to be switched on (`appendonly`, off by default [[2]](#r2)).

**RabbitMQ: the forgotten box.** Mr. Halloran moves away and tells nobody. In the web shop that's a trial from spring: somebody subscribed `search-test` to `order.paid`, switched the program off, and left its queue. A durable subscription is made to survive that its reader is gone. It can't know that this one is gone for good.

```text
$ python3 boxes.py disk
one forgotten box: 1 GB a day, 100 GB of free disk last 99.95 days
at the rate of Black Friday: 9.97 days
```

**By hand.** 1,000,000 messages of 1,000 bytes are 1 GB a day. With 100 GB free that's a hundred days in which nothing hurts. Then RabbitMQ has less than 50 MB of free disk, its default limit, and does what the driver at the counter does: it **blocks all publishers**, and in a cluster on all nodes, even if only one is short of disk [[6]](#r6). The topic doesn't matter, and neither does the queue. The order service, which did nothing wrong, stands still in its call to `publish`, until that ends with an error or a time limit [[21]](#r21). If the program doesn't keep the message and send it again later, it's lost. Subscribers may go on reading [[21]](#r21). That helps nothing here, because the full box has none. And it holds only for connections that do nothing but read: a service that reads and publishes over the same one is stopped with the publishers. The 50 MB are also a thin cushion. RabbitMQ looks at the disk every 10 seconds, more often near the limit, and its documentation warns that the disk can fill up between two looks and take the broker down [[6]](#r6).

What makes it hard to find: nobody changed anything that day. The cause is a hundred days old, and the alarm says "disk".

| Protection in RabbitMQ | Limits | What it costs |
|---|---|---|
| `expires`: delete a queue that had no reader for this long [[22]](#r22) | forgotten boxes | a real service that's away for longer comes back to an empty new queue, without a warning |
| `max-length-bytes` | each box | from then on the oldest go, unless `overflow` says otherwise [[23]](#r23) |
| `overflow: reject-publish` | each box | the newest is refused. The other queues still get it, but the publisher hears "refused" if it asked for confirmation. If it sends again, those others have it twice [[23]](#r23) |
| an alarm on the age of the oldest message, per queue | nothing, it calls somebody | somebody has to know whose queue it is |

Use the alarm always, and a length for every queue, chosen so that all of them together fit on the disk. `expires` is right for queues that belong to one visitor or one test, with a time longer than your longest outage. Google's subscriptions are deleted by default after 31 days without activity [[7]](#r7). That removes the forgotten ones, and also the one that's needed once a year.

<a id="rc-15"></a>
## `RC-15` Information Bus, 1993
<!-- Real Cases | Two reports | How trading floors came to speak about subjects instead of addresses -->
![A trading floor seen from above: long rows of desks, with several screens at each place](./figures/trading-floor.jpg)
*Figure 11: Hundreds of places, each with screens that some program has to feed. A sender that lists them by address has to be changed with each new one. A floor of recent years, not one of Teknekron's. Trading floor in the Chicago Board of Trade Building. Photo: Fixedsun, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Trading_Floor_in_the_Chicago_Board_of_Trade_Building.png). Cropped and scaled down.*

**What people saw.** The company Teknekron built systems for chip factories and for the trading floors of banks and brokers, typically with a hundred to a thousand workstations. A chip factory has to run day and night. There was "no opportunity to 'reboot' the entire system", and still new programs had to be added often [[24]](#r24).

**What stood in the way.** In the systems of the time a name service knew where each program ran. For a new program its entry had to be updated, and every program that wanted to use it had to know that it exists, ask for its place and connect.

**What they decided.** Four principles, and the fourth is this page: data is sent and received by **subject**, independent of who produces it, who consumes it and where they are. They called it anonymous communication. A reader may leave part of the subject open, with a wildcard.

**What it gave them.** Their example is a trading floor. Adapters bring in stories from Dow Jones and Reuters and publish them under subjects. A monitor shows them on the trader's screen.

```mermaid
flowchart LR
    A["Dow Jones<br/>adapter"] --> B["Information Bus<br/>(subjects)"]
    C["Reuters<br/>adapter"] --> B
    B --> D["News Monitor<br/>(the screen)"]
    B --> E["Repository<br/>(stores stories)"]
    B <-. "added while<br/>all others run" .-> F["Keyword<br/>Generator"]
```
*Figure 12: The Keyword Generator listens to the stories and publishes keywords on the same subjects. The monitor receives them at once, because it already listens there. Drawn after figure 4 of the paper.*

When the paper appeared, the system ran at more than 150 sites and on more than 10,000 workstations.

**What's different today.** They had no broker. Each message went out once over the local network's broadcast, and a small program on every computer picked what its own programs wanted. So the time per message didn't depend on the number of readers, they write. The measurement that they print was made with 14. Today's brokers usually send to each reader separately, and that's the 0.58 MB a second for five.

And they already had two answers to the question what happens when somebody crashes. The usual form promised a message exactly once as long as nobody crashes and the network isn't cut in two for long, and at most once otherwise. The "guaranteed" form wrote it to disk first and repeated it until a reply came, so it could arrive twice. The copy waits at the sender there, and not in a box per reader. **In the language of the shop: there was the call, and there was a driver who writes down each parcel and comes again until somebody signs. The list of names was in nobody's hands at the publisher's, and that was the point.**

<a id="rc-16"></a>
## `RC-16` Sensu's Queues, 2012
<!-- Real Cases |  | How a queue without a reader filled a disk, and kept filling up after the repair -->
Sensu was a program that watches other computers. Its clients sent their results through RabbitMQ, and a server read them. One operator told the story in the project's list of issues [[25]](#r25).

| Date | What the operator reported |
|---|---|
| 26 September 2012 | a new version of Sensu is installed |
| 10 October | another monitoring service raises the alarm: no disk space left. RabbitMQ's folder fills up, because "one of the queues had no consumers". Stop the server, empty the queue, start again: solved |
| 12 October and every day after | once or twice a day the queue `results`, or `results` and `keepalives`, fills up again. Each time the same repair, "to get our alerts back" |
| 22 October | three days without trouble after an update of Erlang, RabbitMQ's language. The case is closed |
| 23 October | it's back, with a server process that looks healthy. Starting it again isn't enough: an hour later the queues still haven't drained, and they are emptied by hand |
| 24 October | a second server is added. Two days later the operator reports that it has been stable so far |
| 20 March 2013 | a developer writes that acknowledging results, new in the program, **seems** to slow the reading enough to stop the trouble. A user with four servers, still on version 0.9.9, answers that there was no such trouble for a while. The case is closed for good |

**What happened inside** was never proven. A process that ran no longer took messages, and the developer names suspicions: a pool of threads, a broker that pushes faster than one server can take, and "strange" behavior of the library that talks to RabbitMQ. Several things were changed in those months, so nobody can say which one helped. Whether publishers were blocked isn't said either.

**What it teaches** doesn't depend on that. "The process is running" and "somebody empties the box" are two different facts, and only the second one counts. So the alarm belongs on the box: its number of readers, and the age of its oldest message. Here the watcher itself was the sleeper, and the first time it was a second, independent service that noticed. In the discussion a user also asked whether results that are hours old should wait at all. That's the question to ask first. **In the language of the shop: Mr. Halloran stood at the counter every day, and his box still ran over.**

# Build your own
Rosalie's shop in four small files. The calendar is the one from Level 1, and time is counted in weeks, so nothing has to wait. Python 3.9 or later is enough. Save the files as `step1.py` to `step4.py` in one folder: each later one takes over the code of those before it with `import`.

<a id="by-17"></a>
## `BY-17` Shop in Four Steps
<!-- Build Your Own | A broker | The list, the boxes, the shelf, a full box, and a shop that stands still -->
**Step 1: the list, and the call through the shop.** The publisher's side is one line with a subject, a number and no name of a reader.

```python
# Step 1: a list of who wants what. The sender names a subject and never a receiver.
class Shop:
    def __init__(self):
        self.wants = {}                                  # subject -> the people who asked for it

    def subscribe(self, name, subject):
        people = self.wants.setdefault(subject, [])
        if name not in people:
            people.append(name)

    def who(self, subject):
        return list(self.wants.get(subject, []))

    def call_out(self, subject, issue, present):         # nothing is kept: who isn't there hears nothing
        return [name for name in self.who(subject) if name in present]

if __name__ == "__main__":
    shop = Shop()
    for name in ("Kwame", "June", "Tove"):
        shop.subscribe(name, "crime.night-train")
    shop.subscribe("Kwame", "sea.captain-moss")
    print("night-train 17 is heard by ", shop.call_out("crime.night-train", 17, present=["Kwame", "June"]))
    print("captain-moss 40 is heard by", shop.call_out("sea.captain-moss", 40, present=["Kwame", "June"]))
    print("potato-king 1 is heard by  ", shop.call_out("funny.potato-king", 1, present=["Kwame", "June"]))
```

```text
$ python3 step1.py
night-train 17 is heard by  ['Kwame', 'June']
captain-moss 40 is heard by ['Kwame']
potato-king 1 is heard by   []
```

Tove is on the list and hears nothing, because she isn't there. For "Potato King" the answer is an empty list, and that isn't an error.

**Step 2: a box for each customer.** The file takes over step 1 and adds the boxes.

```python
# Step 2: a box for each customer. Now the shop keeps the copy for the one who isn't there.
from collections import deque
from step1 import Shop

class BoxShop(Shop):
    def __init__(self):
        super().__init__()
        self.boxes = {}

    def subscribe(self, name, subject):
        super().subscribe(name, subject)
        self.boxes.setdefault(name, deque())             # empty: nothing from before this day

    def publish(self, subject, issue):
        names = self.who(subject)
        for name in names:
            self.boxes[name].append((subject, issue))    # one copy per box
        return len(names)

    def collect(self, name):                             # oldest first, then the box is empty
        box = self.boxes[name]
        return [box.popleft() for _ in range(len(box))]

def show(issues):
    return ", ".join(f"{subject.split('.')[-1]} {issue}" for subject, issue in issues) or "nothing"

if __name__ == "__main__":
    shop = BoxShop()
    for name in ("Kwame", "June", "Halloran"):
        shop.subscribe(name, "crime.night-train")
    print("17 goes into", shop.publish("crime.night-train", 17), "boxes")
    print("June takes  ", show(shop.collect("June")))
    shop.subscribe("Tove", "crime.night-train")
    print("18 goes into", shop.publish("crime.night-train", 18), "boxes")
    for name in ("June", "Tove", "Halloran"):
        print(f"{name:8} takes {show(shop.collect(name))}")
```

```text
$ python3 step2.py
17 goes into 3 boxes
June takes   night-train 17
18 goes into 4 boxes
June     takes night-train 18
Tove     takes night-train 18
Halloran takes night-train 17, night-train 18
```

Tove gets 18 and not 17. Mr. Halloran, who didn't come in between, finds both. `collect` hands out and forgets in one go. A real broker forgets only after "done", as in [Message Queues](../message-queues/README.md).

**Step 3: the crime shelf.** `who` now looks at every line of the list. A star stands for one whole word.

```python
# Step 3: "everything from the crime shelf". A star stands for exactly one word.
from step2 import BoxShop, show

def words(subject, stars=False):
    parts = subject.split(".")
    for word in parts:
        if not word or (word != "*" or not stars) and ("*" in word or word != word.strip()):
            raise ValueError(f"not a {'pattern' if stars else 'subject'}: {subject!r}")
    return parts

def fits(pattern, subject):
    p, s = words(pattern, stars=True), words(subject)
    return len(p) == len(s) and all(a in ("*", b) for a, b in zip(p, s))

class PatternShop(BoxShop):
    def subscribe(self, name, pattern):
        words(pattern, stars=True)
        super().subscribe(name, pattern)

    def who(self, subject):                              # looks at every line of the list
        words(subject)
        names = {}                                       # a dict keeps the order, and each name once
        for pattern, people in self.wants.items():
            if fits(pattern, subject):
                names.update(dict.fromkeys(people))
        return list(names)

if __name__ == "__main__":
    shop = PatternShop()
    shop.subscribe("Kwame", "crime.night-train")
    shop.subscribe("Kwame", "sea.captain-moss")
    shop.subscribe("June", "crime.night-train")
    shop.subscribe("Halloran", "crime.*")
    shop.subscribe("Halloran", "crime.night-train")      # asked for twice, still gets one copy
    for subject, issue in (("crime.inspector-fig", 5), ("crime.night-train", 17), ("crime.new-series", 1)):
        shop.publish(subject, issue)
        print(f"{subject:20} -> {', '.join(shop.who(subject))}")
    print("Halloran's box:", show(shop.collect("Halloran")))
    try:
        shop.publish("crime.*", 1)
    except ValueError as error:
        print("refused:", error)
```

```text
$ python3 step3.py
crime.inspector-fig  -> Halloran
crime.night-train    -> Kwame, June, Halloran
crime.new-series     -> Halloran
Halloran's box: inspector-fig 5, night-train 17, new-series 1
refused: not a subject: 'crime.*'
```

A crime series that began today reaches Mr. Halloran without a new line. He asked for "Night Train" twice and has it once, as in RabbitMQ. And a publisher can't use a star.

**Step 4: room for three.** This is the calendar of Level 1, played with each of the three answers. When the publisher has to wait, all later parcels wait behind the first.

```python
# Step 4: a box has room for three, and there are three answers to a full one. Time counts in weeks.
import sys
from step2 import show
from step3 import PatternShop

MAIL = [(1, "crime.night-train", 17), (2, "sea.captain-moss", 40), (3, "crime.inspector-fig", 6),
        (5, "crime.night-train", 18), (6, "sea.captain-moss", 41), (7, "crime.inspector-fig", 7)]

class SmallBoxShop(PatternShop):
    def __init__(self, answer, room=3):
        if answer not in ("oldest", "newest", "wait") or room < 1:
            raise ValueError("answer is oldest, newest or wait, and a box has room for at least 1")
        super().__init__()
        self.answer, self.room, self.lost = answer, room, []

    def publish(self, subject, issue):
        names = self.who(subject)
        full = [name for name in names if len(self.boxes[name]) >= self.room]
        if full and self.answer == "wait":
            return False                                 # nobody gets it before there's room for all
        for name in names:
            if name in full and self.answer == "newest":
                self.lost.append((subject, issue))
                continue
            if name in full:
                self.lost.append(self.boxes[name].popleft())
            self.boxes[name].append((subject, issue))
        return True

    def week_ends(self):
        pass

def play(answer, back=9, end=12, shop=None):
    shop = shop or SmallBoxShop(answer)
    for name, pattern in (("Kwame", "crime.night-train"), ("Kwame", "sea.captain-moss"),
                          ("June", "crime.night-train"), ("Halloran", "crime.*")):
        shop.subscribe(name, pattern)
    shop.publish("crime.inspector-fig", 5)               # in his box when he leaves
    parcels, got, sent = list(MAIL), {name: [] for name in ("Kwame", "June", "Tove", "Halloran")}, {}
    for week in range(1, end + 1):
        if week == 4:
            shop.subscribe("Tove", "crime.night-train")
        for turn in ("before the mail", "after the mail"):
            while turn == "after the mail" and parcels and parcels[0][0] <= week and shop.publish(*parcels[0][1:]):
                sent[parcels.pop(0)] = week
            for name in got:
                if name in shop.boxes and (name != "Halloran" or week >= back):
                    got[name] += [(issue, week) for issue in shop.collect(name)]
        shop.week_ends()
    return shop, got, sent, parcels

def report(answer, **options):
    shop, got, sent, parcels = play(answer, **options)
    late = [f"{show([p[1:]])} by {week - p[0]}" for p, week in sent.items() if week > p[0]]
    print(f"full box: {answer}")
    print("  Halloran finds  ", show(issue for issue, week in got["Halloran"]))
    print("  thrown away     ", show(shop.lost))
    print("  weeks too late  ", ", ".join(late) or "nothing")
    return shop, got, sent, parcels

if __name__ == "__main__":
    for answer in sys.argv[1:] or ("oldest", "newest", "wait"):
        report(answer)
    lost = lambda answer: [issue for subject, issue in play(answer)[0].lost]
    assert (lost("oldest"), lost("newest"), lost("wait")) == ([5, 17], [18, 7], [])
```

```text
$ python3 step4.py
full box: oldest
  Halloran finds   inspector-fig 6, night-train 18, inspector-fig 7
  thrown away      inspector-fig 5, night-train 17
  weeks too late   nothing
full box: newest
  Halloran finds   inspector-fig 5, night-train 17, inspector-fig 6
  thrown away      night-train 18, inspector-fig 7
  weeks too late   nothing
full box: wait
  Halloran finds   inspector-fig 5, night-train 17, inspector-fig 6, night-train 18, inspector-fig 7
  thrown away      nothing
  weeks too late   night-train 18 by 4, captain-moss 41 by 3, inspector-fig 7 by 2
```

The last line is the price of "nothing thrown away". Captain Moss 41 comes three weeks too late, and only Kwame reads it. His box was empty all the time.

**Break it.** Now Mr. Halloran doesn't return, and the shop's answer is "wait".

```python
# Break it: the publisher waits for room, and Mr. Halloran has moved away for good.
from step4 import play, show
shop, got, sent, parcels = play("wait", back=999, end=52)
print("a year later, still at the counter:", show(p[1:] for p in parcels))
for name in ("Kwame", "June", "Tove"):
    print(f"{name:5} got {show(issue for issue, week in got[name])}")
assert len(sent) == 3 and len(parcels) == 3
```

```text
$ python3 break1.py
a year later, still at the counter: night-train 18, captain-moss 41, inspector-fig 7
Kwame got night-train 17, captain-moss 40
June  got night-train 17
Tove  got nothing
```

This is RabbitMQ's full disk. A customer who has been gone for a year decides what everybody else can read, and Tove, who came in week 4, has never got anything. Nothing in the program is wrong. What's missing is a decision: after how long is a reader no longer one? You make it in exercise 3.

<a id="by-18"></a>
## `BY-18` Exercises
<!-- Build Your Own |  | A publisher who asks, a shop with bookmarks, a list that forgets -->
**1. Tell the publisher.** Change the shop so that the publisher hears when nobody takes a series. Then add a museum that collects everything, `*.*`. What does the publisher hear now?

<details><summary>Answer</summary>

```python
# Exercise 1: the publisher wants to hear when nobody takes a series.
from step3 import PatternShop

class TellingShop(PatternShop):
    def publish(self, subject, issue):
        copies = super().publish(subject, issue)
        if copies == 0:
            print(f"back to the publisher: nobody here takes {subject}")
        return copies

shop = TellingShop()
shop.subscribe("June", "crime.night-train")
shop.publish("funny.potato-king", 1)
shop.subscribe("museum", "*.*")
print("copies of potato-king 2:", shop.publish("funny.potato-king", 2))
```

```text
$ python3 ex1.py
back to the publisher: nobody here takes funny.potato-king
copies of potato-king 2: 1
```

The museum takes it, so the publisher hears nothing any more, although still no reader wants the series. One subscription that takes everything, for example for an archive, makes this check useless. Then compare the name with a list of allowed names before you send.
</details>

**2. One copy for all.** Build the counter from Level 1: one copy of each issue, a bookmark for each reader. There's room for five issues. Mr. Halloran reads before he leaves and comes back after "Captain Moss" 41. What can he know that he couldn't know with a box that throws the oldest away?

<details><summary>Answer</summary>

```python
# Exercise 2: one reading copy of each issue on the counter, and a bookmark for each reader.
from step3 import fits
from step2 import show

class Counter:
    def __init__(self, keep):
        self.keep, self.first, self.issues, self.marks = keep, 0, [], {}

    def publish(self, subject, issue):
        self.issues.append((subject, issue))
        if len(self.issues) > self.keep:                 # the shelf is short: the oldest goes, read or not
            self.issues.pop(0)
            self.first += 1

    def read(self, name, pattern, start=None):
        mark = self.marks.get(name, self.first if start is None else start)
        missed = max(0, self.first - mark)
        new = self.issues[max(0, mark - self.first):]
        self.marks[name] = self.first + len(self.issues)
        return [i for i in new if fits(pattern, i[0])], missed

counter = Counter(keep=5)
counter.read("June", "crime.night-train")
counter.read("Halloran", "crime.*")
for week, subject, issue in ((0, "crime.inspector-fig", 5), (1, "crime.night-train", 17), (2, "sea.captain-moss", 40),
                             (3, "crime.inspector-fig", 6), (5, "crime.night-train", 18), (6, "sea.captain-moss", 41)):
    counter.publish(subject, issue)
    counter.read("June", "crime.night-train")
print("on the counter:", show(counter.issues))
for name, pattern in (("Halloran", "crime.*"), ("Tove", "crime.night-train")):
    found, missed = counter.read(name, pattern)
    print(f"{name} reads {show(found)}. Gone before their bookmark got there: {missed}")
```

```text
$ python3 ex2.py
on the counter: night-train 17, captain-moss 40, inspector-fig 6, night-train 18, captain-moss 41
Halloran reads night-train 17, inspector-fig 6, night-train 18. Gone before their bookmark got there: 1
Tove reads night-train 17, night-train 18. Gone before their bookmark got there: 0
```

His bookmark is at place 0, and the counter begins at place 1. So he knows **that** one issue is gone. He can't know whether it was crime at all, because the count covers all series. And Tove, who's new, reads number 17. It came out in week 1, and she joined in week 4. A box could never give her that, because it begins empty.
</details>

**3. Forget the forgotten.** The publisher waits, as in "Break it". Cross out whoever hasn't emptied the box for more than a set number of weeks. Try a patience of 10 weeks and of 6. Who pays now?

<details><summary>Answer</summary>

```python
# Exercise 3: whoever hasn't emptied the box for some weeks is crossed off the list. The publisher waits for room.
from step2 import show
from step4 import SmallBoxShop, play

class ForgettingShop(SmallBoxShop):
    def __init__(self, patience):
        super().__init__("wait")
        self.patience, self.idle, self.crossed = patience, {}, {}

    def collect(self, name):
        self.idle[name] = 0
        return super().collect(name)

    def week_ends(self):
        for name in list(self.boxes):
            self.idle[name] = self.idle.get(name, 0) + 1
            if self.idle[name] > self.patience:
                self.crossed[name] = self.collect(name)
                del self.boxes[name], self.idle[name]
                for people in self.wants.values():
                    if name in people:
                        people.remove(name)

for patience in (10, 6):
    shop, got, sent, parcels = play("wait", shop=ForgettingShop(patience))
    late = max(week - parcel[0] for parcel, week in sent.items())
    print(f"patience of {patience} weeks: the longest wait at the counter is {late} weeks")
    print("  Halloran finds       ", show(issue for issue, week in got["Halloran"]))
    print("  thrown out with a box", show(shop.crossed.get("Halloran", [])))
```

```text
$ python3 ex3.py
patience of 10 weeks: the longest wait at the counter is 4 weeks
  Halloran finds        inspector-fig 5, night-train 17, inspector-fig 6, night-train 18, inspector-fig 7
  thrown out with a box nothing
patience of 6 weeks: the longest wait at the counter is 3 weeks
  Halloran finds        nothing
  thrown out with a box inspector-fig 5, night-train 17, inspector-fig 6
```

With 10 weeks nothing changes for a reader who comes back after 8, and the shop would survive one who never does. With 6 weeks the others wait 3 weeks instead of 4, and Mr. Halloran loses everything, also what lay safely in his box. He isn't told either: he's no longer on the list and gets nothing new. So the patience has to be longer than the longest absence you want to survive, and somebody should call him before it ends.
</details>

The page's other programs print the tables of Level 3: `boxes.py`, `packet.py` and `match.py`.

# Reference
Sentences to correct, words to look up, and the place where each number comes from.

<a id="rf-19"></a>
## `RF-19` What People Get Wrong
<!-- Reference | Look it up | Seven sentences that sound right -->
| Often said | In truth |
|---|---|
| "The publish succeeded, so the others have it." | The broker has it. Whether there was a box for it is another question, and whether the service did its work is a third |
| "Pub/sub loses messages." | The call does. With a box per subscription a message waits until its limit. Redis Pub/Sub is the one kind, Google Pub/Sub the other |
| "The services are independent now." | They no longer know each other's address. They still depend on the shape of the message, and on the same broker |
| "A slow subscriber only hurts itself." | Until the shared memory or disk is full. Then it's cut off, or everybody waits |
| "A durable subscription is always safer." | One that nobody reads fills the disk. It needs an owner, a limit and an alarm |
| "`order.*` means the same everywhere." | In Redis the star also covers dots, in RabbitMQ and NATS it's one word, and in MQTT it isn't a sign for that at all |
| "When the service is up again, all is well." | It still has the box to empty. In the example that takes another hour |

<a id="rf-20"></a>
## `RF-20` Glossary
<!-- Reference |  | Terms with an image from the shop -->
| Term | Meaning | In the shop |
|---|---|---|
| **Publisher** | program that sends messages to a topic | the publisher and his driver |
| **Topic**, subject, channel | the name under which a message is sent | "Night Train" |
| **Broker** | keeps the list, makes the copies, holds the boxes | Rosalie |
| **Subscription** | a topic or pattern, and the place for its copies | a line on the list with its box |
| **Durable** | the box stays while the reader is away | the wall |
| **At most once** | delivered or lost, never twice | the call through the shop |
| **At least once** | repeated until acknowledged, so sometimes twice | a box, emptied against a signature |
| **Backlog** | messages that wait in a box | Mr. Halloran's three comics |
| **Fan-out** | one message becomes many copies | one parcel, three boxes |
| **Wildcard** | a sign in a pattern for any word | "the crime shelf" |
| **Retained message** | the newest message of a topic, kept for those who come later | the current number in the window |
| **Overflow** | what happens to a full box | the three answers |
| **Log** | one ordered copy for all, with a bookmark per reader | the reading copies on the counter |

<a id="rf-21"></a>
## `RF-21` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Redis documentation, "Redis Pub/sub": at most once, patterns, two messages for two matches, Streams for more [link](https://redis.io/docs/latest/develop/pubsub/) | `read` |
| <a id="r2"></a>2 | Redis 8.12.0, `redis.conf`, `client-output-buffer-limit` [link](https://raw.githubusercontent.com/redis/redis/8.12.0/redis.conf) | `read` |
| <a id="r3"></a>3 | NATS documentation, "Slow Consumers" [link](https://docs.nats.io/running-a-nats-service/nats_admin/slow_consumers) | `read` |
| <a id="r4"></a>4 | PostgreSQL 17 documentation, `NOTIFY` [link](https://www.postgresql.org/docs/17/sql-notify.html) | `read` |
| <a id="r5"></a>5 | OASIS, "MQTT Version 5.0", 2019: sections 1.5.5, 3.1.2.11.2, 3.3, 3.4.2.1 and 4.7 [link](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html) | `read` |
| <a id="r6"></a>6 | RabbitMQ 4.4 documentation, "Free Disk Space Alarms" [link](https://www.rabbitmq.com/docs/disk-alarms) | `read` |
| <a id="r7"></a>7 | Google Cloud, "Subscription properties": retention and expiration [link](https://docs.cloud.google.com/pubsub/docs/subscription-properties) | `read` |
| <a id="r8"></a>8 | AWS, "Amazon SNS message delivery retries" [link](https://docs.aws.amazon.com/sns/latest/dg/sns-message-delivery-retries.html) | `read` |
| <a id="r9"></a>9 | Apache Kafka 4.4, topic configuration, `retention.ms` [link](https://kafka.apache.org/44/configuration/topic-configs/) | `read` |
| <a id="r10"></a>10 | RabbitMQ, tutorial 5, "Topics" [link](https://www.rabbitmq.com/tutorials/tutorial-five-python) | `read` |
| <a id="r11"></a>11 | NATS documentation, "Subjects" [link](https://docs.nats.io/nats-concepts/subjects) | `read` |
| <a id="r12"></a>12 | Redis documentation, `PSUBSCRIBE` [link](https://redis.io/docs/latest/commands/psubscribe/) | `read` |
| <a id="r13"></a>13 | AWS, "Amazon SNS message filtering" [link](https://docs.aws.amazon.com/sns/latest/dg/sns-message-filtering.html) | `read` |
| <a id="r14"></a>14 | Redis documentation, `PUBLISH` [link](https://redis.io/docs/latest/commands/publish/) | `read` |
| <a id="r15"></a>15 | RabbitMQ 4.4 documentation, "Publishers", unroutable messages [link](https://www.rabbitmq.com/docs/publishers) | `read` |
| <a id="r16"></a>16 | Google Cloud, "Subscription overview" [link](https://docs.cloud.google.com/pubsub/docs/subscription-overview) | `read` |
| <a id="r17"></a>17 | Redis 8.12.0, `src/pubsub.c`, `pubsubPublishMessageInternal` [link](https://raw.githubusercontent.com/redis/redis/8.12.0/src/pubsub.c) | `read` |
| <a id="r18"></a>18 | RabbitMQ 4.4 documentation, "Persistence Configuration" [link](https://www.rabbitmq.com/docs/persistence-conf) | `read` |
| <a id="r19"></a>19 | RabbitMQ 4.4 documentation, "Streams", use cases [link](https://www.rabbitmq.com/docs/streams) | `read` |
| <a id="r20"></a>20 | Redis 8.12.0, `src/networking.c`, `checkClientOutputBufferLimits` and its log line [link](https://raw.githubusercontent.com/redis/redis/8.12.0/src/networking.c) | `read` |
| <a id="r21"></a>21 | RabbitMQ 4.4 documentation, "Memory and Disk Alarms" [link](https://www.rabbitmq.com/docs/alarms) | `read` |
| <a id="r22"></a>22 | RabbitMQ 4.4 documentation, "Time-To-Live and Expiration", queue TTL [link](https://www.rabbitmq.com/docs/ttl) | `read` |
| <a id="r23"></a>23 | RabbitMQ 4.4 documentation, "Queue Length Limit" [link](https://www.rabbitmq.com/docs/maxlength) | `read` |
| <a id="r24"></a>24 | Oki, Pfluegl, Siegel, Skeen, "The Information Bus: An Architecture for Extensible Distributed Systems", SOSP 1993 [link](https://www.cs.cornell.edu/courses/cs614/2003sp/papers/OPS93.pdf) | `read` |
| <a id="r25"></a>25 | Sensu, issue 398, "runaway rabbitmq queues", October 2012 to March 2013 [link](https://github.com/sensu/sensu/issues/398) | `read` |
| <a id="r26"></a>26 | pika documentation, `BlockingChannel`: `confirm_delivery`, `basic_publish` [link](https://pika.readthedocs.io/en/stable/modules/adapters/blocking.html) | `read` |
| <a id="r27"></a>27 | RabbitMQ 4.4 documentation, "Policies" [link](https://www.rabbitmq.com/docs/policies) | `read` |
| <a id="r28"></a>28 | RabbitMQ 4.4 documentation, "Consumer Acknowledgements and Publisher Confirms", prefetch [link](https://www.rabbitmq.com/docs/confirms) | `read` |
