<!-- AD-08.73 | deep | M -->
# Transactional Outbox
`AD-08.73` [Distributed Systems](../../README.md) › Distributed Transactions › Transaction Protocols · about 75 minutes

A shop saves an order in its own database and has to tell the warehouse about it. These are two steps, and a program can die between them. This page shows how one saved row makes both happen, and where the trick still loses messages if it's built from memory. After it you can write the table, the program that empties it and the receiver, and you can find the two places in which real companies lost events without a single error message.

The mean part: the usual way to read such a table skips rows, and it does so most when the shop is busy.

**Needs**: [Atomicity (All or nothing)](../../../data-storage/acid/atomicity/README.md), [At-Least-Once Delivery](../../delivery-guarantees/at-least-once-delivery/README.md). **Leads to**: [Transactional Inbox](../transactional-inbox/README.md), [Change Data Capture (CDC)](../../../data-engineering/pipelines/change-data-capture/README.md), [Domain Events](../../../system-design/domain-driven-design/domain-events/README.md), [Live Data Migration (Dual Writes)](../../../system-design/system-evolution/live-data-migration/README.md).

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
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Two Duties After One Signature</a></td><td>Why there's always a gap, whichever duty comes first</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Carbon Paper</a></td><td>How two duties become one stroke of the pen</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Messenger Who Isn't Sure</a></td><td>Why a letter may come twice, and why that's fine</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">The Sheet That Came Later</a></td><td>How a careful messenger still loses a letter</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From the Registry to the Web Shop</a></td><td>The same four steps in a program, and the words for them</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Outbox -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Outbox</h3>
    <h8>One change, two systems</h8></td>
    <td nowrap><code>OB-06</code></td><td><a href="#ob-06">Dual Writes</a></td><td>What goes wrong in both orders, and how often</td></tr>
    <tr><td nowrap><code>OB-07</code></td><td><a href="#ob-07">Outbox Table</a></td><td>The table, the two inserts, and the reason for each column</td></tr>
    <tr><td nowrap><code>OB-08</code></td><td><a href="#ob-08">Relay Loop</a></td><td>Send, wait, delete: why this order and no other</td></tr>
    <tr><td nowrap><code>OB-09</code></td><td><a href="#ob-09">Receiver That Knows the Number</a></td><td>How a second copy does no harm, and how long numbers are kept</td></tr>
    <tr><td nowrap><code>OB-10</code></td><td><a href="#ob-10">Four Ways to Read the Outbox</a></td><td>Delete, mark, bookmark or log: what each loses, and how long an event waits</td></tr>
    <tr><td nowrap><code>OB-11</code></td><td><a href="#ob-11">Alternatives & Ready-Made Relays</a></td><td>When you don't need an outbox, and who writes the relay for you</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 38 minutes</td></tr>
    <!-- One Commit -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>One Commit</h3>
    <h8>Rain in milliseconds</h8></td>
    <td nowrap><code>CM-12</code></td><td><a href="#cm-12">One Commit, Two Rows</a></td><td>Order 7001 and a relay that dies between sending and deleting</td></tr>
    <!-- Late Numbers -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Late Numbers</h3>
    <h8>Fleur and Anand in milliseconds</h8></td>
    <td nowrap><code>NU-13</code></td><td><a href="#nu-13">Numbers That Come Late</a></td><td>How a query that's right on every line skips a row forever</td></tr>
    <tr><td nowrap><code>NU-14</code></td><td><a href="#nu-14">Waiting for Older Transactions</a></td><td>Basim's question in SQL, its trap, and who can stop the whole line</td></tr>
    <tr><td nowrap><code>NU-15</code></td><td><a href="#nu-15">Several Relays & Order per Key</a></td><td>Why a second relay can turn "paid" and "created" around</td></tr>
    <tr><td nowrap><code>NU-16</code></td><td><a href="#nu-16">Whole Recipe in SQL</a></td><td>Table, shop, both kinds of relay and the alarm, ready to copy</td></tr>
    <!-- Reading the Log -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reading the Log</h3>
    <h8>No table, no poll</h8></td>
    <td nowrap><code>LG-17</code></td><td><a href="#lg-17">Log Tailing</a></td><td>What the reader of a database log really gets, byte by byte</td></tr>
    <tr><td nowrap><code>LG-18</code></td><td><a href="#lg-18">Dropped & Forgotten Slots</a></td><td>How a log reader loses events in silence, and how it can fill the disk</td></tr>
    <!-- Operation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Operation</h3>
    <h8>A slow poison</h8></td>
    <td nowrap><code>OP-19</code></td><td><a href="#op-19">Outbox That Nobody Empties</a></td><td>Why the look gets slower every hour although the table is empty</td></tr>
    <tr><td nowrap><code>OP-20</code></td><td><a href="#op-20">Broker Outage & the One Alarm</a></td><td>How many events pile up in two hours, and how long the way back takes</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three outboxes</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">Precision Nutrition, 2020</a></td><td>Events 187 and 188 were in the table, and the reader never saw them</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">GitLab Geo, 2018</a></td><td>A reader that writes down the holes and comes back, for one hour</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">Zapier's Events API, 2026</a></td><td>15,000 events a second through SQLite files, and why they left it</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five steps</h8></td>
    <td nowrap><code>BY-24</code></td><td><a href="#by-24">Torn Apart</a></td><td>Step 1: two databases, a crash in between, and both kinds of damage</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Outbox, Relay & Receiver</a></td><td>Steps 2 and 3: one transaction, a messenger, and a list of numbers</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Late Number, and Real Kills</a></td><td>Steps 4 and 5 lose letter 7001 and find it again, then every line is killed once</td></tr>
    <tr><td nowrap><code>BY-27</code></td><td><a href="#by-27">Exercises</a></td><td>Four tasks from easy to hard, with answers that have run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-28</code></td><td><a href="#rf-28">What People Get Wrong</a></td><td>Nine sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Formulas</a></td><td>Six sums, each with its value on this page</td></tr>
    <tr><td nowrap><code>RF-30</code></td><td><a href="#rf-30">Glossary</a></td><td>Each term with its picture from the registry</td></tr>
    <tr><td nowrap><code>RF-31</code></td><td><a href="#rf-31">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A marriage register, a letter to the tax office, and a messenger. No computer needed.

<a id="id-01"></a>
## `ID-01` Two Duties After One Signature
<!-- The Idea | A scene | Why there's always a gap, whichever duty comes first -->
Henrike keeps the marriage register of a small town. When a couple has signed, she has two things to do: the entry in the book, and a letter to the tax office.

![Painting: a bride in white bends over a table and signs the register. The groom, the clergyman and the guests stand around her](./figures/register.jpg)
*Figure 1: The signature is the moment that counts. Everything that others must hear of it comes afterward. "Signing the Marriage Register", painting by James Charles (1851-1906), [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:James_Charles_%281851-1906%29_-_Signing_the_Marriage_Register_-_1896-001_-_Cartwright_Hall_Art_Gallery.jpg).*

On Friday Lotta and Per sign. Henrike makes the entry, number 7000. The telephone rings, it takes a while, and the letter is never written. For the town the two are married, for the tax office they aren't. Nobody notices, because nothing looks broken.

So a week later she writes the letter first. It's already in the mailbox when Nils, the groom of the day, says "no".

![Four pictures. Henrike enters Lotta and Per, then the telephone rings and the tax office never hears of it. A week later she sends the letter first, the groom Nils says no, and the tax office believes that he is married](./figures/torn.svg)
*Figure 2: Entry first loses a letter. Letter first announces a wedding that never was.*

**Whichever comes first, there's a gap in between, and something can happen in it.** Being quick makes the gap smaller. It doesn't close it.

<a id="id-02"></a>
## `ID-02` Carbon Paper
<!-- The Idea |  | How two duties become one stroke of the pen -->
The way out is an old one. Henrike gets sheets that come in sets: the page for the register on top, a sheet of carbon paper below it, and under that the letter. What the pen writes above appears below in the same stroke.

![A sheet with the handwritten word Karbonpapper. A hand lifts it together with the dark blue carbon paper, and the same word stands on the sheet below](./figures/carbon.jpg)
*Figure 3: One stroke, two texts. The dark sheet between them rubs off where the pen presses. Photo: Holger.Ellgaard, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Karbonkopia_2008.jpg). Scaled down.*

Play both days again with these sets. If Nils says "no", the whole set goes into the bin, page and letter together. If Lotta and Per sign, both exist. The letter doesn't have to leave the house at that moment. It goes into a **tray**, and Henrike can answer the telephone.

![Three pictures. Henrike writes sheet and copy 7000 in one stroke. Nils says no, and his sheet and its copy are torn up together. The telephone rings, and letter 7000 waits in the tray](./figures/carbon-stroke.svg)
*Figure 4: Both or none. The telephone can ring now.*

<a id="id-03"></a>
## `ID-03` The Messenger Who Isn't Sure
<!-- The Idea |  | Why a letter may come twice, and why that's fine -->
Basim, the messenger, comes at every full hour. He takes a copy of each letter along, and the letter stays in the tray until he's back with a receipt.

That Friday it pours. When he's back, the receipt is mush. Did he hand the letter in, or did he only mean to? He can't prove it, and the letter still lies in the tray. So at the next full hour he delivers it again.

![Four pictures. Basim takes a copy of letter 7000. In the rain his receipt turns to mush. He delivers it again, and the clerk says: 7000, we have that. With the new receipt the letter leaves the tray](./figures/again.svg)
*Figure 5: If he isn't sure, he goes again. The number on the letter tells the clerk that it's the same one.*

At the tax office the clerk compares the number, 7000, with her list. She has it already, puts the second one away and gives him a receipt. A letter that comes twice costs a minute. A letter that never comes costs Lotta and Per a year of wrong taxes.

<a id="id-04"></a>
## `ID-04` The Sheet That Came Later
<!-- The Idea |  | How a careful messenger still loses a letter -->
Now the town's statistician wants to read the letters too. So from now on they stay in the tray for a while, sorted by number, and each messenger keeps a note: "done up to 7000".

The next day is a busy Saturday. At 10:48 Fleur and Anand get sheet 7001. They'd like to think a little more, and sit down in the next room. Mette and Joris get sheet 7002 and sign at 10:57.

![Five pictures. 10:48 Fleur and Anand get sheet 7001 and think. 10:57 Mette and Joris have signed 7002. 11:00 Basim takes 7002 and notes: up to 7002. 11:06 Fleur and Anand sign 7001. 12:00 Basim looks for numbers after 7002 and finds nothing](./figures/late.svg)
*Figure 6: Letter 7001 lies in the tray, in plain sight. Basim's note says that he's past it.*

At 11:00 Basim takes 7002 and notes "up to 7002". At 11:06 Fleur and Anand say yes, and letter 7001 falls into the tray. At 12:00 Basim looks for everything after 7002. He'll never look for 7001 again. Nobody was careless, and nothing got torn.

The cure is a question. Henrike knows which sheets are still out. Before Basim takes anything he asks for the oldest of them, and takes only what's older than that one.

![Three pictures. 11:00: sheet 7001 is still out, so Basim leaves 7002 in the tray. 11:06 Fleur and Anand sign. 12:00 he takes 7001 and 7002](./figures/wait.svg)
*Figure 7: He doesn't step over an open sheet. When it's signed or torn up, he goes on.*

It has a price: letter 7002 arrives an hour later. If Fleur and Anand think until the evening, every letter of the day waits with them.

<a id="id-05"></a>
## `ID-05` From the Registry to the Web Shop
<!-- The Idea |  | The same four steps in a program, and the words for them -->
You order a kettle. The shop's program saves your order in its database, a program that keeps data safe. The warehouse has a computer of its own, and it has to hear of the order, or nobody packs the kettle. If the shop's program stops between the two, because it was just being replaced by a new version, you've paid for a parcel that nobody knows of.

So the shop doesn't send anything while you wait. It writes the message into its own database, next to the order, in one stroke. The table for these messages is called the **outbox**. A second program looks into it many times a second and carries on what it finds.

![Two rows. At the registry: Henrike writes register and tray in one stroke, Basim takes the letters, the clerk knows the numbers. In the shop: the order service writes orders and outbox in one stroke, the relay takes the events, the warehouse knows the numbers](./figures/both.svg)
*Figure 8: The same four stations. The first arrow is all or nothing, the last one may happen twice.*

| Word | At the registry | In plain words |
|---|---|---|
| **Transaction** | one stroke on the whole set | several changes that a database makes together or not at all |
| **Event** | the letter | a short message that says what has happened |
| **Outbox** | the tray | a table in the sender's own database, for events that must go out |
| **Relay** | Basim | the program that carries events from the outbox to the others |
| **At least once** | again, if he isn't sure | no event is lost, but one can come twice |
| **Event ID** | the number on the letter | how the receiver knows that it's the same event |
| **Bookmark** | the note "up to 7002" | how far a reader has come, if the events stay where they are |

**Where the picture stops being true.** In the registry one number stands for two things: when the sheet was handed out, and which letter it is. A big database has two numbers for that, and they can be in a different order. That makes Basim's question a little harder, and [Waiting for Older Transactions](#nu-14) shows how. And Henrike sees an open sheet lying on a table. A program sees nothing of an unfinished transaction, no gap and no warning.

**Where you've met it.** Your phone does it when you press Send in an elevator: the mail goes into a folder that's even called Outbox, and leaves when there's a network again. A restaurant's order pad with carbon paper does it: one stroke for the bill, one for the kitchen.

**In one breath**: two separate systems can't be changed in one stroke, so you write the change and the message about it into one system, together. A messenger carries the message over later, and again if he isn't sure. So the receiver has to know the numbers it already has, and the messenger must never step over a number that's still open.

What does such a table look like, and what exactly does the program do that empties it?

# Level 2: How it works
The registry is a web shop now. An hour of Basim's is a tenth of a second here, so six minutes of the registry are 10 ms.

These words come up from here on:

- A **server** is a computer that answers others over a network, and also the program on it that answers. A **service** is one program of a company with a job of its own: orders, warehouse, mail.
- **ms** is a thousandth of a second.
- To **commit** is to make a transaction final. Before that nobody else sees its changes. To **roll back** is to take them all back. If the program dies before its commit, the database rolls back by itself.
- A **flush** makes the disk really write what was only in memory. A commit waits for it.
- A **broker** is a program that takes messages and hands them to their receivers. [Kafka](../../messaging-models/log-based-streaming/README.md) and [RabbitMQ](../../messaging-models/message-queues/README.md) are two. When it has a message safely, it says yes to the sender.
- To **poll** is to look again and again whether there's something new.
- A **key** says what an event is about, here the number of the order. Events with the same key should arrive in the order in which they happened.
- **SQL** is the language in which one asks a database. `INSERT` adds a row, `SELECT` reads, `DELETE` removes.

![An order service writes into two tables of the shop's database, orders and outbox. A relay reads the outbox and sends to a broker, which hands the events to warehouse, mail and statistics](./figures/parts.svg)
*Figure 9: The order service knows nothing of the broker. Only the relay talks to both.*

The way of one order:

1. The order service opens a transaction and writes order 7001.
2. In the same transaction it writes the event `order.created` into the outbox, and commits.
3. The customer reads "thank you". The broker hasn't heard anything yet.
4. The relay polls the outbox and finds the event.
5. It sends the event to the broker and waits for the yes.
6. Only then does it delete the row, or move its bookmark.
7. The warehouse gets the event, looks whether it knows the ID, and prints a label.

## Reference outbox
| Parameter | Value | Origin |
|---|---|---|
| Orders | 1 M a day: 11.6/s on average, 30/s on an ordinary evening, 116/s on Black Friday | set |
| Events | 4 per order: 4 M a day, 46/s on average, 120/s in the evening, 463/s on Black Friday | calc |
| Size of an event | 1 KB, and 1,195 bytes as a row with its key in the index | set, measured by `growth.py` |
| Call from a program to the database | 0.5 ms there and back | set |
| Flush of a commit | 0.9 ms | set |
| Broker's yes | 3 ms after sending | set |
| Relay polls | takes up to 100 events. If it got 100, it looks again at once, otherwise after 100 ms | set |
| A dead relay is started again | after 500 ms | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. In the example each order sends only its first event, so that event 7001 belongs to order 7001. In the real shop events have numbers of their own.

<a id="ob-06"></a>
## `OB-06` Dual Writes
<!-- Outbox | One change, two systems | What goes wrong in both orders, and how often -->
This is Henrike with book and mailbox. A program that changes its database and then calls a second system does a **dual write**. No transaction spans the two: the database can take back a row, but not a message that has left.

| The program does | And then | The result |
|---|---|---|
| commits the order, then sends | dies in between | an order that the warehouse never hears of |
| commits the order, then sends | the broker is down | the same, for every order until it's back |
| sends, then commits the order | dies, or the commit fails | a parcel for an order that doesn't exist |
| sends, then commits the order | nothing goes wrong | the warehouse asks for order 7001 before it can be seen |

How often is that? The gap lasts as long as the broker's yes, 3 ms. On Black Friday 116 × 0.003 = 0.35 orders are in it at any moment (**calc**). So if all servers of the shop stop dead at once, three such crashes lose about one order. That sounds like nothing, and it's why the fault survives every test. A broker that's away is the bigger loss: ten minutes on an ordinary evening are 30 × 600 = 18,000 orders (**calc**).

**Three repairs that don't close the gap:**

- **"Catch the error and try again."** Helps while the program lives. The list of what's still to send is in its memory, and dies with it.
- **"Send inside the transaction, before the commit."** That's the third row of the table. The commit can still fail, and the open transaction now waits for a network call.
- **"Take the message back if the commit fails."** That's one more message, sent by a program that may just have died.

When the second system is another database and the data moves over for good, it's told in [Live Data Migration](../../../system-design/system-evolution/live-data-migration/README.md).

<a id="ob-07"></a>
## `OB-07` Outbox Table
<!-- Outbox |  | The table, the two inserts, and the reason for each column -->
The set of sheets, in SQL. A `bigint` is a whole number, a `text` is what it says. What stands behind `--` is a comment.

```sql
CREATE TABLE orders (id bigint PRIMARY KEY, total_cents bigint);   -- PRIMARY KEY: no two orders with one number
CREATE TABLE outbox (
  number     bigint GENERATED ALWAYS AS IDENTITY,       -- 1, 2, 3 ... the database counts by itself
  event_id   uuid DEFAULT gen_random_uuid(),            -- a long random number, no two are the same
  order_id   bigint,                                    -- 7001: what the event is about
  type       text,                                      -- order.created
  payload    text                                       -- everything the receiver needs
);

BEGIN;                                                  -- one stroke begins
INSERT INTO orders (id, total_cents) VALUES (7001, 5990);
INSERT INTO outbox (order_id, type, payload)
       VALUES (7001, 'order.created', '{"order": 7001, "total_cents": 5990}');
COMMIT;                                                 -- and ends: both or none
```

- **`event_id`** is made once, when the row is written, and travels with every copy. If the relay made it while sending, two copies would have two IDs, and nobody could tell.
- **`order_id`** becomes the key at the broker, so that the events of one order stay in line.
- **`payload`** is what the receiver needs, as it was at that moment. If it holds only the number and the receiver asks for the rest, it may get a later state.

**It was run**, and then the same order was sent a second time:

```text
$ python3 recipe.py
simple.sql: ['1', '7001', 'order.created']
the same order again: ERROR:  duplicate key value violates unique constraint "orders_pkey" | events: 1
...
```

The database refuses the second order 7001, because two orders can't have one number. Its event is gone with it: there's still one. No code had to clean up. The table for a real shop has a few columns more. It stands in [Whole Recipe in SQL](#nu-16), when all its parts are explained.

**What must be true**: orders and outbox lie in the *same database*, on the same server. An outbox in another database is a dual write again.

**And the promise lasts as long as the commit does.** If the database has a copy that follows a little behind, and the copy takes over after a crash, the last orders can be gone, each together with its event. But a quick relay may have sent that event already, and the warehouse packs an order that the shop no longer has. The cures are a commit that waits for the copy ([Synchronous vs Asynchronous Replication](../../replication-mechanics/synchronous-vs-asynchronous-replication/README.md)), or a comparison of both sides after each takeover.

<a id="ob-08"></a>
## `OB-08` Relay Loop
<!-- Outbox |  | Send, wait, delete: why this order and no other -->
Basim's rule: the letter leaves the tray when he has the receipt. In the relay that's the order of three lines.

```mermaid
sequenceDiagram
    participant O as outbox
    participant R as relay
    participant B as broker
    R->>O: SELECT the next 100
    O-->>R: event 7001
    R->>B: send 7001
    B-->>R: yes, stored
    R->>O: DELETE 7001, COMMIT
```
*Figure 10: The row goes only after the broker's yes. Everything on this page follows from that order.*

| The relay dies | What's in the outbox | What the broker has | After the restart |
|---|---|---|---|
| before it sends | 7001 | nothing | sent once |
| after sending, before the yes | 7001 | 7001, or nothing | sent again |
| after the yes, before the delete | 7001 | 7001 | sent again |
| after the delete | nothing | 7001 | nothing to do |

If the relay deleted first and sent afterward, the first two rows would lose the event. That's the dual write again, moved by one station. **So copies aren't a fault of the relay. They're the price for losing nothing**, and there's no order of the lines without one or the other.

Three settings belong to this loop.

- **After a full hundred, look again at once.** A relay that always pauses for 100 ms moves at most 100 / 0.1 s = 1,000 events a second (**calc**), however fast the broker is.
- **The broker's yes has to mean "stored on several machines"**, or the delete comes too early. In Kafka that takes two settings: `acks=all`, and `min.insync.replicas=2` for a topic with three copies. The second one is 1 by default, and then a single machine can be "all" [[22]](#r22).
- **Sending needs a time limit**, because a relay that waits forever for its yes looks healthy and does nothing.

<a id="ob-09"></a>
## `OB-09` Receiver That Knows the Number
<!-- Outbox |  | How a second copy does no harm, and how long numbers are kept -->
The clerk with her list. The receiver writes the event's ID into a table of its own, in the same transaction as its work. If the ID is there already, the work is skipped.

It has to be the same transaction. If the warehouse printed first and noted afterward, it would have the gap of Henrike's telephone on its side. The full mechanism, with its table and its limits, is the [Transactional Inbox](../transactional-inbox/README.md). From outside, relay and list together look as if each event came exactly once. How far that carries is told in [Exactly-Once Processing](../../delivery-guarantees/exactly-once-processing/README.md).

- **Some work needs no list.** "Set the status of order 7001 to paid" can run twice. "Take 59.90 off" can't.
- **Keep IDs longer than the oldest copy can be late.** A relay that restarts repeats seconds. Somebody who replays last week's events from the broker repeats a week. [Exercise 3](#by-27) tries three lengths.
- **Work outside the database can still happen twice**: a mail, a printed label, a call to a bank. There the ID has to travel along, so that the bank can recognize the copy: that's [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).

<a id="ob-10"></a>
## `OB-10` Four Ways to Read the Outbox
<!-- Outbox |  | Delete, mark, bookmark or log: what each loses, and how long an event waits -->
Basim began by emptying the tray, and later kept a note. Programs have two more ways.

| The relay | Steps over a late number | Several readers | Writes per event | Take it when |
|---|---|---|---|---|
| **deletes** what it has sent | no | no | insert + delete | one relay, any database. The usual start |
| **marks** it (`sent_at`) | no | no | insert + update | you want to look back for a few days |
| keeps a **bookmark** | **yes, unless it waits for older transactions** | yes | insert, and one bookmark per look | several systems read the same events |
| reads the database's **log** | no | yes, one position each | insert | high rates, or a delay of a few ms |

The first two ask "what's still here?" and find a late row whenever it appears. The third asks "what comes after 7002?", and that's the question with the hole. The fourth doesn't touch the table. Every database keeps a **log**, a file into which it writes each change first, so that it can repair itself after a crash. This relay reads along there, in the order of the commits: [Log Tailing](#lg-17).

**How long an event waits.** A relay that looks every 100 ms finds an event after 50 ms on average. The program puts 116 events a second in front of four relays:

```text
$ python3 waiting.py
1,413 events in 12 s
look every   mean wait   half of it    longest   looks/s   in vain   computed
      1 ms      0.9 ms       0.5 ms      62 ms       935      91 %       89 %
     10 ms      5.9 ms       5.0 ms      56 ms        98      39 %       31 %
    100 ms     52.1 ms      50.0 ms     161 ms        10       0 %        0 %
  1,000 ms    498.5 ms     500.0 ms    1005 ms         1       0 %        0 %
```

Measured on an Apple M1 Max with PostgreSQL 17, everything on one machine.

- **The mean wait is half the time between two looks**, plus the look itself. To the 52 ms come 3 ms for the broker.
- **"In vain" is the price of looking often.** With one look every millisecond, nine in ten find nothing. "Computed" is the share that one expects if events come at random. At 10 ms the run has a few more than that. We didn't look for the reason.
- **The longest wait is the one to promise**, and it's longer than one interval, because a look can come late. A quick relay on a busy machine is only as quick as its processor time.

PostgreSQL can also ring a bell. The shop's transaction says `NOTIFY`, and a relay that's connected gets a short signal at the commit, so it needn't look. The signal isn't stored: a relay that was just restarting has missed it, so it still has to look now and then. And it isn't free. Every transaction that says `NOTIFY` takes one lock for the whole server at its commit and keeps it until the commit is done. So these commits stand in one line, and in an outbox that's every order. With a flush of 0.9 ms at most 1 / 0.0009 = 1,111 of them fit into a second (**calc**). Recall.ai had three outages in March 2025 because of this lock. A later note at the top of its report says that the bottleneck is fixed in PostgreSQL's code [[1]](#r1). What PostgreSQL 19 changed is whom a signal wakes: only those who listen for it, and no longer nearly everybody [[25]](#r25). The lock is still in the code of version 19 [[24]](#r24). So measure it with your own number of writers before you ring at every order.

<a id="ob-11"></a>
## `OB-11` Alternatives & Ready-Made Relays
<!-- Outbox |  | When you don't need an outbox, and who writes the relay for you -->
Henrike could also have had a telephone line to the tax office and entered nothing until both said yes. That exists, and so do four other ways.

| Way | How it closes the gap | What it costs | Take it when |
|---|---|---|---|
| **Outbox** | order and event in one commit | a table, a relay, a receiver that knows IDs | the default for a service with its own database |
| **Queue in the same database** | the job is a row next to the order | the receiver has to reach this database | sender and receiver are one team |
| [Two-phase commit](../two-phase-commit/README.md) | both systems vote, then commit | locks are held until all have answered, and both systems must support it | seldom, inside one data center |
| [Change data capture](../../../data-engineering/pipelines/change-data-capture/README.md) on the orders table | the log tells of every changed row | receivers see your columns, and a rename breaks them. "Paid" has to be guessed from a changed number | copies of tables, not messages between teams |
| **Listen to yourself** | send only the event, and write your own order when it comes back | the customer's next page may not know the order | the broker is your source of truth |
| **A nightly comparison** | finds what's missing and sends it | up to a day late | a loss is cheap, or as a safety net for all the others |

**No outbox is needed** if losing a message does no harm: a click for statistics, a cache that expires anyway.

The relay doesn't have to be yours. Debezium is a program that reads the logs of databases and sends what it finds to a broker. The other three are libraries, which you build into your own program:

| Tool | How it reads | Worth knowing |
|---|---|---|
| Debezium 3.8, outbox event router | the log | takes `aggregatetype`, `aggregateid`, `type`, `payload` and `id` as columns, sends to a topic (a named channel at the broker) called `outbox.event.` and the value of `aggregatetype`, such as `outbox.event.order`, and puts the ID into a header [[2]](#r2) |
| MassTransit (.NET) | a delivery service queries the table | a second table keeps the order and locks, so that several instances can run [[3]](#r3) |
| Spring Modulith (Java) | a log of publications, written in the same transaction | what was left behind by a crash isn't repeated by itself: sending it again after a restart is a property to switch on, or a job of yours [[4]](#r4) |
| Marten (.NET, PostgreSQL) | by number, up to a "high water mark" | a little agent looks for gaps and holds the mark back [[5]](#r5) |

Before you pick one, ask it two questions: what does it do with a number that commits late, and what happens to an event that was half sent when it died?

The relay looks simple: one query, one send, one delete. What does the database do underneath, and how can a query that's right on every line lose an order?

# Level 3: Under the hood
Now with times, bytes and other people's lost events. New words:

- A **process** is a running program.
- A **snapshot** is what a database lets one query see: everything that was committed at that moment, and nothing else.
- An **xid** is the number of a transaction in PostgreSQL. It's given out at the first write. A transaction that only reads has none.
- A **sequence** is a counter in the database that hands out numbers for new rows.
- An **index** is a sorted list that finds rows without reading the whole table.
- The **log** ([write-ahead log](../../../data-storage/engine-internals/write-ahead-log/README.md), WAL) is the file into which the database writes each change first. After a crash it's read again. An **LSN** is a position in it.
- **Vacuum** is the cleaner that frees the space of deleted rows.
- **p50** and **p99**: half of all values are below the first, 99 of 100 below the second.

All measuring programs of this level start a PostgreSQL 17 of their own in a temporary folder, through [`pg.py`](pg.py), and were run on an Apple M1 Max with macOS.

<a id="cm-12"></a>
## `CM-12` One Commit, Two Rows
<!-- One Commit | Rain in milliseconds | Order 7001 and a relay that dies between sending and deleting -->
This is Basim in the rain, as a program. The shop saves order 7001, relay A sends the event and dies before it gets the yes, and relay B does it again.

![Slow motion in twelve steps. Order and event become visible together at 2.4 ms. Relay A sends the event and dies at 42.5 ms, before the yes. The row stays. Relay B finds it at 542.5 ms and sends it again. The warehouse gets it twice and prints one label](./figures/crash.svg)
*Figure 11: Watch the outbox. The row is there until somebody holds a yes for it. Times from `slow.py`, the two arrivals at the warehouse are set.*

| ms | At the registry | What happens | Outbox | Broker | Labels |
|---:|---|---|---|---|---:|
| 0.5 | the pen writes the page | the order is written, invisible to others | empty | empty | 0 |
| 1.0 | and the letter below | the event is written, invisible too | empty | empty | 0 |
| 2.4 | signed | commit: one flush, both are there | 7001 | empty | 0 |
| 40.5 | Basim takes a copy | relay A has read 7001 and sends it | 7001 | empty | 0 |
| 42.0 | he hands it in | the broker has it | 7001 | 7001 | 0 |
| 42.5 | the receipt gets wet | relay A dies, 1 ms before the yes would have come | 7001 | 7001 | 0 |
| 45 | the clerk files it | the warehouse prints, and notes the ID | 7001 | 7001 | 1 |
| 542.5 | a later hour | relay B is started and finds 7001 | 7001 | 7001 | 1 |
| 543.0 | he goes again | it sends 7001 | 7001 | 7001 | 1 |
| 546.0 | a dry receipt | the broker has two, B has its yes | 7001 | 7001, 7001 | 1 |
| 547.4 | the letter leaves the tray | delete and commit | empty | 7001, 7001 | 1 |
| 549 | "we have that" | the warehouse knows the ID | empty | 7001, 7001 | 1 |

**Why the two rows can't come apart.** The database writes both changes and then one commit record into its log. After a crash it reads the log again, and what has no commit record doesn't count. There's one record for both rows, so there's no moment at which one counts and the other doesn't. How that works inside is told in [Atomicity](../../../data-storage/acid/atomicity/README.md).

**What the second row costs the customer:**

```text
$ python3 cost.py
One order, one event of 1,000 bytes     log per order   flushes   time (median of 200)
the order alone                              188 bytes         1        4.3 ms
order + outbox row                         1,338 bytes         1        4.9 ms
order + message in the log only            1,259 bytes         1        5.0 ms
order, then event, two commits             1,382 bytes         2        8.6 ms

16 writers, each transaction goes on for 2 ms after it has its number (commits without a flush)
numbers from a sequence, with gaps         4,780 orders/s
numbers from a counter row, no gaps          321 orders/s
```

- **The number of flushes stays at one**, and the flush is nearly all of the time. (On this Mac it takes some milliseconds, because the program demands that the drive itself has the data. The reference shop has 0.9 ms.) The two commits of a naive program take about twice as long.
- **The log grows by the event and about 150 bytes more**: headers, the key, the entry in the index. At 4 M events a day that's 4.6 GB of additional log (**calc**: 4 M × 1,150 bytes), and it goes to every copy of the database too. Pages that change for the first time after a checkpoint go into the log whole. The program switches that off, so a real server writes more.
- The second part of the output belongs to [Waiting for Older Transactions](#nu-14).

![A mechanical card imprinter. A credit card lies in it under a payment slip that copies itself](./figures/imprinter.jpg)
*Figure 12: The outbox in steel. The machine presses the raised numbers of the card through a slip that copies itself: one movement, the same sale on every layer. Photo: My another account, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Credit_card_imprinter.JPG). Scaled down.*

<a id="nu-13"></a>
## `NU-13` Numbers That Come Late
<!-- Late Numbers | Fleur and Anand in milliseconds | How a query that's right on every line skips a row forever -->
Now the Saturday with sheet 7001. A sequence hands out its number when a row is *written*. The row can be seen when its transaction is *committed*. Between the two, others can overtake.

![Slow motion in six steps. A draws 7001 and stays open. B draws 7002 and commits. A reader with a bookmark takes 7002, a second one sees that A is open and takes nothing. A commits, 7001 appears before the first bookmark. At the next look the first reader gets nothing, the second gets both](./figures/gap.svg)
*Figure 13: The hole at place 2 looks like nothing. The left reader steps over it, the right one asks who's still open.*

| ms | At the registry | What happens | `id > bookmark` | Waits for older ones |
|---:|---|---|---|---|
| -20 | 10:48 | A draws 7001 and stays open | 7000 | 7000 |
| -10 | 10:54 | B draws 7002 | 7000 | 7000 |
| -5 | 10:57 | B commits | 7000 | 7000 |
| 0 | 11:00 | both look | takes 7002 | takes nothing |
| 10 | 11:06 | A commits | 7002 | 7000 |
| 100 | 12:00 | both look | finds nothing, 7001 is lost | takes 7001 and 7002 |

**Why the database doesn't warn.** It can't hold back 7002 until 7001 is committed, or every writer would wait for the one before. So a sequence isn't part of the transaction: a number is used up for good, even if the transaction is rolled back. The manual says it plainly, sequences can't be used to get numbers without gaps [[6]](#r6). MySQL's `AUTO_INCREMENT` loses the numbers of a rolled-back transaction as well [[7]](#r7). And a reader sees no difference between "7001 comes later" and "7001 never comes".

How often does it happen? Here 116 quick orders a second run next to slow transactions that stay open for a chosen time. Half of the slow ones pause after they've drawn their number, like A. The other half write the order first, pause, and draw the number at the end. Four readers look every 100 ms:

```text
$ python3 gap.py
6,162 events in 40 s, four readers, one look every 100 ms

rule of the reader                    lost   wait p50   p99    longest
id > last                               394      51 ms  105 ms   117 ms
id > last, older ones finished        2,920     194 ms  475 ms   506 ms
(xid, id) > last, older ones finished     0     278 ms  487 ms   510 ms
take all rows and delete them             0      49 ms  101 ms   110 ms

open after the number   events   lost with id > last   computed
     under 1 ms          4,762        0 =  0.0 %           0.0 %
           5 ms            109        2 =  1.8 %           0.8 %
          10 ms             83        4 =  4.8 %           3.4 %
          20 ms             94       12 = 12.8 %          11.3 %
          50 ms            110       54 = 49.1 %          40.4 %
         100 ms            115      109 = 94.8 %          90.4 %
         200 ms            123      123 = 100.0 %         100.0 %
         400 ms             90       90 = 100.0 %         100.0 %
```

About one transaction in four is slow here, far more than in a real shop, so that there's something to count. The upper table depends on that. The lower one lists the quick ones and those that pause like A, and says what a single slow transaction risks, and that depends mostly on the quick ones around it.

![Two rising curves over the time that a transaction stays open. With 116 orders a second the share of lost events reaches 90 percent at 100 ms, with 12 orders a second 41 percent. The measured points lie close to the upper curve](./figures/lost.svg)
*Figure 14: Whoever stays open longer than the time between two looks is nearly always skipped, if the shop is busy. Curves and points from `gap.py`.*

**One point by hand.** A transaction is open for 50 ms after it has its number, and a neighbor needs 1 ms, which leaves 49. A look falls into these 49 ms with a chance of 49 %. It does harm if a later number was committed before it. At 116 orders a second the first one comes after 1/0.116 = 8.6 ms on average. So the share is about (49 − 8.6) / 100 = 40 % (**calc**, the program uses the exact form). At 12 orders a second a neighbor is rarer, and the same transaction gets away more often.

- **It gets worse with success.** A quiet shop hides the fault, Black Friday shows it.
- **An ordinary test finds nothing**, because there one transaction runs after the other.
- **It isn't about the outbox.** A reader that remembers the highest number or the latest time can have it anywhere: exports, search indexes, [lists that are read page by page](../../../apis-backend/contract-design/pagination/README.md).

Sources: [[6]](#r6)[[7]](#r7)

<a id="nu-14"></a>
## `NU-14` Waiting for Older Transactions
<!-- Late Numbers |  | Basim's question in SQL, its trap, and who can stop the whole line -->
Basim asks which sheet is the oldest that's still out. PostgreSQL can answer that: `pg_snapshot_xmin(pg_current_snapshot())` is the lowest xid that's still running. Everything below it is over, committed or rolled back [[8]](#r8). So the reader takes only rows that were written by a transaction below that number.

**The trap: there are two numbers now.** It's tempting to add this condition to the old query and keep the bookmark on `id`. Look at the second line of the upper table above. This rule lost 2,920 events, more than the plain one. The half that draws its number at the end does that.

![Two transactions as bars. X with xid 830 begins first and draws id 7002 late. Y with xid 831 begins later, draws id 7001 early and is still open when the reader looks](./figures/two-numbers.svg)
*Figure 15: X is older as a transaction and younger as a row. At the first look X is over, and Y is the oldest one open.*

X has written something else first, so it has the lower xid. Its event comes last, so it has the higher id. At the first look the condition lets X's row pass, 7002, and the bookmark on `id` jumps over 7001. The bookmark has to follow the same number as the condition: **`(xid, id)`, compared as a pair and sorted as a pair.** Here is the same play on a real database, in part 4:

```text
$ python3 relays.py
...
4  Three bookmarks. X writes something early and its event late, Y the other way around
   first look: 7002 created | second look, id > last: nothing | (xid, id) > last: 7001 created
   paid, then canceled. By (xid, id): 7001 canceled, 7001 paid
5  Who holds back a reader that waits for older transactions?
   a report that only reads     the event is read at once
   an import that writes        the event waits
   a write in another database  the event waits
   a prepared transaction       the event waits
```

**Both halves are needed.** The pair without the condition steps over Fleur and Anand just as the first rule did: their transaction is the older one, so when it commits late, its pair lies behind the bookmark.

**Why the pair with the condition loses nothing.** Below the lowest running xid nothing can change any more, and a new transaction gets a higher one. So whatever appears later has an xid that's at least as high as the limit of the last look, and stands behind the bookmark.

**What it costs**, from the third line of the measurement: the median wait rises from about 50 ms to 278 ms, because in this run a slow transaction is nearly always open. One transaction holds back *all* events, also those of other orders. Part 5 shows who can do that:

- **A report that only reads doesn't.** It has no xid.
- **Any transaction that has written does**, in any database of the same server, and also one that was prepared for a two-phase commit and forgotten.
- **A limit ends the shop's own forgotten transactions**: `idle_in_transaction_session_timeout`, and since PostgreSQL 17 `transaction_timeout`. Both are off by default, and the manual advises against setting them for the whole server [[9]](#r9). Set them for the role of the shop.
- **The import under another role goes on holding everything up.** Let it commit in small portions, or give it another server. Put an alarm on the oldest transaction that has an xid (`backend_xid IS NOT NULL` in `pg_stat_activity`, by its `xact_start`), and one on `pg_prepared_xacts`, because no time limit ends a prepared one.

**The order can change.** The last line of part 4: order 7001 is paid, then canceled. The canceling transaction had written something else before, so it has the lower xid, and a reader that sorts by xid gets "canceled" first. That's what the column `version` is for.

**It doesn't survive every move.** The bookmark is a number of this one server. In this run 7001 and 7002 are sent, 7003 and 7004 wait. Then the database moves, and 7005 comes on the new server:

```text
$ python3 move.py
dump and restore: the reader gets [], behind the bookmark [7005]
pg_upgrade:       the reader gets [7003, 7004, 7005], behind the bookmark []
```

- **After a dump** the counter of the new server starts low. The old rows carry numbers that it hasn't reached yet, so 7003 and 7004 look as if they were still open, for as long as the counter needs to get there. The new row has a low number and lies behind the bookmark: 7005 is never read. No line reports an error. Logical replication also fills a server that has a counter of its own, so expect the same there (we didn't run it).
- **`pg_upgrade`** takes the counter along, and the bookmark stays right.
- **The way out**: stop the shop's writes, let every reader finish, move, empty the outbox, and set each bookmark to `('0', 0)`.
- **Keep the bookmark in the same database**, as the recipe does. If a copy takes over that lags a little, it gives out some transaction numbers a second time. A bookmark in the same database goes back together with them. One that's kept elsewhere is ahead, and steps over the new events.

**The other cure: numbers without gaps.** Take the number from a row that every writer has to update, `UPDATE counter SET last = last + 1`. The row stays locked until the commit, so numbers and commits have the same order, and `id > bookmark` is right again. The price is that all writers stand in one line, and how fast it moves depends on what comes after the number. The second part of [the cost measurement](#cm-12) lets each transaction go on for 2 ms: 321 orders a second instead of 4,780. The 463 events of Black Friday, each in a transaction of its own, wouldn't fit through. If the number is drawn in the last statement, the lock lasts only for the commit: 0.5 + 0.9 = 1.4 ms, so at most 1 / 0.0014 = 714 a second (**calc**). Then they fit, at two thirds of the limit.

Sources: [[8]](#r8)[[9]](#r9)

<a id="nu-15"></a>
## `NU-15` Several Relays & Order per Key
<!-- Late Numbers |  | Why a second relay can turn "paid" and "created" around -->
If one Basim isn't enough, a second one comes. They shouldn't both take the same letter, and they mustn't bring two letters about one couple in the wrong order.

The usual tool against the first is `FOR UPDATE SKIP LOCKED`: a query that locks the rows it reads and passes over those that somebody else has locked. It's a fine tool for [independent jobs](../../messaging-models/message-queues/README.md). For events with an order it isn't:

```text
$ python3 relays.py
1  Two relays, three rows each
   relay A holds   7001 created, 7002 created, 7003 created
   relay B holds   7001 paid, 7002 paid, 7003 paid
   B sends first: 'paid' arrives before 'created'
2  A dies. Its rows are free again: 7001 created, 7002 created, 7003 created
   One lane per relay, by order number
   relay A, lane 0: 7002 created, 7002 paid
   relay B, lane 1: 7001 created, 7003 created, 7001 paid
3  Two programs change order 7001 at the same time
   event first, order second:  order is paid, events say 7001 paid, 7001 canceled
   order first, event second:  order is paid, events say 7001 canceled, 7001 paid
...
```

![Six events in the outbox. Relay A takes the first three, all "created". Relay B takes the next three, all "paid"](./figures/skip.svg)
*Figure 16: Nobody takes a row twice, and B is simply quicker. The warehouse hears that 7001 is paid before it has heard of 7001.*

- **One relay is enough for longer than one thinks.** In hundreds, it moves about 20,000 events a second by the values of the reference ([Broker Outage](#op-20)).
- **If you need more, give each relay a lane**: a part of the keys, such as `order_id % 2`, and one lock per lane. All events of an order are in one lane. If a relay dies, its lock ends with its connection, and the next one takes over the lane.
- **Two relays in one lane can still happen**, if the network cuts one off and the database frees its lock while it's still sending. Then copies come, and possibly an old event after a new one. The `version` in the event is the last line of defense. What the receiver does with it depends on the event. If each one carries the *whole* order, it puts away what's older than what it has. If each one only says what happened, such as "created" and "paid", it must not throw anything away: it keeps version 2 aside until version 1 is there, and calls for help if that takes too long.
- **The broker has lanes too.** Kafka puts all events with one key into one *partition*, and only within a partition is there an order. If the number of partitions is changed, keys move. When a relay sends a hundred at a time, the later ones are already on their way if one fails. Kafka's sender keeps the order over its own retries as long as `enable.idempotence` stays on, which is the default [[23]](#r23). If one event fails for good, delete neither it nor the later ones of its key.
- **A failing event stops its lane.** Skipping it breaks the order of its key, waiting for it stops all others. Move it aside together with the later events of the *same key*, and raise the alarm.

**Order begins in the shop.** Part 3 of the output: two programs change order 7001 at the same time. If each writes its event first and the order second, the order ends as "paid" and the events end with "canceled". Everything was committed properly, and the warehouse believes the opposite of the shop. If each changes the *order* first, the second program waits at the locked row until the first has committed, and draws its number after it. So the rule is: **first the row that everybody fights for, then the event.** For a reader that sorts by `(xid, id)` that isn't enough: there the contested row has to be the very first write of the transaction, because that's when the xid is given. If you can't promise this in every program, only `version` protects the receiver. A new order has no such rival.

Sources: [[23]](#r23)

<a id="nu-16"></a>
## `NU-16` Whole Recipe in SQL
<!-- Late Numbers |  | Table, shop, both kinds of relay and the alarm, ready to copy -->
All of Henrike's rules on one page. It has two readers: `take` deletes, `follow` has a bookmark. **Use one kind.** If you have several readers, each of them, the relay to the broker too, is a `follow` with its own row in `bookmarks`, and nobody deletes single rows. Old days are dropped whole, as in [Outbox That Nobody Empties](#op-19).

```sql
-- table: PostgreSQL 13 or newer
CREATE TABLE orders (id bigint PRIMARY KEY, total_cents bigint, version int NOT NULL);
CREATE TABLE outbox (
  id             bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,   -- the order of drawing, not of committing
  xid            xid8        NOT NULL DEFAULT pg_current_xact_id(), -- which transaction wrote it
  event_id       uuid        NOT NULL DEFAULT gen_random_uuid(),    -- the receiver recognizes a copy by it
  aggregate_type text        NOT NULL,                              -- 'order': which topic it goes to
  aggregate_id   text        NOT NULL,                              -- '7001': the key, for the order of its events
  version        int         NOT NULL,                              -- 1, 2, 3 ... for this one order
  type           text        NOT NULL,                              -- 'order.created'
  payload        jsonb       NOT NULL,
  trace          text,                                              -- which request it came from
  created_at     timestamptz NOT NULL DEFAULT now()                 -- start of the transaction
);
CREATE INDEX ON outbox (xid, id);                                   -- only for readers with a bookmark
CREATE TABLE bookmarks (reader text PRIMARY KEY, xid xid8 NOT NULL, id bigint NOT NULL);
INSERT INTO bookmarks VALUES ('statistics', '0', 0);                -- one row per reader, or it reads nothing

-- shop: first the order's own row, then the event
BEGIN;
INSERT INTO orders (id, total_cents, version) VALUES (7001, 5990, 1);
INSERT INTO outbox (aggregate_type, aggregate_id, version, type, payload)
VALUES ('order', '7001', 1, 'order.created', '{"order": 7001, "total_cents": 5990}');
COMMIT;

-- take: a relay that deletes, for lane 0 of 2. The other one writes 1 in both places
BEGIN;
SELECT pg_try_advisory_xact_lock(73, 0);                            -- 'f': this lane has a relay already, ROLLBACK
SELECT id, event_id, aggregate_type, aggregate_id, version, type, payload, trace FROM outbox
WHERE abs(mod(hashtext(aggregate_id), 2)) = 0 ORDER BY id LIMIT 100;
-- send: hand all rows to the broker here and wait for its yes to every one of them
DELETE FROM outbox WHERE id = ANY ($1);                             -- exactly the ids that were sent
COMMIT;                                                             -- 100 rows? Look again at once. Fewer? Wait 100 ms

-- follow: a reader with a bookmark. The rows stay for others
SELECT xid, id, event_id, aggregate_type, aggregate_id, version, type, payload, trace FROM outbox
WHERE (xid, id) > ((SELECT xid FROM bookmarks WHERE reader = 'statistics'), (SELECT id FROM bookmarks WHERE reader = 'statistics'))
  AND xid < pg_snapshot_xmin(pg_current_snapshot())                 -- nothing older is still open
ORDER BY xid, id LIMIT 100;
-- keep: after the work, xid and id of the last row
UPDATE bookmarks SET xid = $1, id = $2 WHERE reader = 'statistics';

-- alarm: for the relay that deletes. Seconds that the oldest event has been waiting, 0 if there's none
SELECT coalesce(round(extract(epoch FROM clock_timestamp() - min(created_at))), 0) FROM outbox;
-- behind: the same for the reader with a bookmark
SELECT coalesce(round(extract(epoch FROM clock_timestamp() - min(created_at))), 0) FROM outbox
WHERE (xid, id) > ((SELECT xid FROM bookmarks WHERE reader = 'statistics'), (SELECT id FROM bookmarks WHERE reader = 'statistics'));
```

For Debezium the names of three columns have to be set, or it takes the counter for the ID: `table.field.event.id=event_id`, `table.field.event.key=aggregate_id`, `route.by.field=aggregate_type` [[2]](#r2).

An `aggregate` is a thing that's changed as a whole, here an order with its lines. `created_at` is the start of the transaction, because that's what `now()` means in PostgreSQL, so an event of a long transaction is born old. The lock in `take` belongs to the transaction and to no row. It's asked for with "try", so a second relay for the same lane hears `f` and goes away instead of waiting. The lane comes from `hashtext`, a function that turns any text into a number. The manual doesn't describe it, so a column `lane` that the shop fills is the safer way for years. All relays must agree on the number of lanes: stop them all before you change it. The transaction is open while the relay waits for the broker, so that wait needs a time limit.

The column `xid` has the type `xid8`, with 64 bits, and it can be compared. Every row also has a hidden `xmin` with the number of its writer, but that one has only 32 bits, starts again after about 4 billion transactions, and PostgreSQL refuses to compare two of them with `<` [[8]](#r8).

Tried with two orders and three relays:

```text
$ python3 recipe.py
simple.sql: ['1', '7001', 'order.created']
the same order again: ERROR:  duplicate key value violates unique constraint "orders_pkey" | events: 1
outbox.sql
the reader with a bookmark gets ['7001 order.created', '7002 order.created'] and then [] | behind by 0 s
relay 1, lane 0: t ['7001'] | relay 2, lane 1: t ['7002'] | relay 3, lane 0: f
rows left: 0 | the alarm says 0 s
...
```

Sources: [[2]](#r2)[[8]](#r8)

<a id="lg-17"></a>
## `LG-17` Log Tailing
<!-- Reading the Log | No table, no poll | What the reader of a database log really gets, byte by byte -->
There's a book in which everything stands in the right order already: the database's own log. A reader of the log gets each transaction when it's committed, in the order of the commits [[10]](#r10). Fleur and Anand come after Mette and Joris there, and nobody needs to ask who's still out.

PostgreSQL calls it *logical decoding*. It translates the log back into rows and sends them down a connection. This program writes two orders and shows the messages of `pgoutput`, the translator that's built in:

```text
$ python3 wire.py
B  Begin       21 bytes
R  Relation   109 bytes
I  Insert     127 bytes   5 columns
   0000  49 00 00 40 05 4e 00 05 74 00 00 00 24 30 31 61  I..@.N..t...$01a
   0010  32 63 36 62 35 2d 37 30 30 31 2d 37 30 30 30 2d  2c6b5-7001-7000-
   0020  38 30 30 30 2d 30 30 30 30 30 30 30 30 37 30 30  8000-00000000700
   0030  31 74 00 00 00 05 6f 72 64 65 72 74 00 00 00 04  1t....ordert....
   0040  37 30 30 31 74 00 00 00 0d 6f 72 64 65 72 2e 63  7001t....order.c
   0050  72 65 61 74 65 64 74 00 00 00 24 7b 22 6f 72 64  reatedt...${"ord
   0060  65 72 22 3a 20 37 30 30 31 2c 20 22 74 6f 74 61  er": 7001, "tota
   0070  6c 5f 63 65 6e 74 73 22 3a 20 35 39 39 30 7d     l_cents": 5990}
   read back: ['01a2c6b5-7001-7000-8000-000000007001', 'order', '7001', 'order.created', '{"order": 7001, "total_cents": 5990}']
D  Delete      53 bytes
C  Commit      26 bytes
B  Begin       21 bytes
M  Message     57 bytes   flags 1 (part of a transaction), prefix 'outbox', 36 bytes: {"order": 7002, "total_cents": 1990}
C  Commit      26 bytes

rows in the table outbox: 0
```

![The first 8 bytes: type I, table 16389, new row N, 5 columns. Then per column: kind t, length, value. The id has 36 bytes, the aggregatetype 5, the aggregateid 4](./figures/bytes.svg)
*Figure 17: The insert from the output. Eight bytes in front, then the same three parts for each column. The numbers on the left are the places in the output. The first three of five columns are drawn, and the id is cut short.*

| Bytes | Field | Here |
|---|---|---|
| `49` | type | `I`, an insert |
| `00 00 40 05` | number of the table | 16,389 |
| `4e` | a new row follows | `N` |
| `00 05` | columns | 5 |
| `74` `00 00 00 24` | text, length | 36 bytes: the ID |
| `74` `00 00 00 05` `6f 72 64 65 72` | text, length, value | `order`, which names the topic |
| `74` `00 00 00 04` `37 30 30 31` | text, length, value | `7001`, which becomes the key at the broker |

The layout is in the manual [[11]](#r11). Two things in this run are worth a second look:

- **The table is empty.** The program wrote the row and deleted it in the same transaction. The log has both, so the reader gets the event, and no row stays behind. The dead rows still have to be cleaned. The price: once the reader has confirmed the event, there's no second copy to compare with.
- **The second order has no table at all.** `pg_logical_emit_message(true, 'outbox', ...)` writes a message straight into the log. `true` means that it's part of this transaction [[12]](#r12). It has no columns, so the key and the ID have to stand in the text.

Debezium reads such a stream and brings it to Kafka. From the row above, its outbox router makes this message [[2]](#r2). It's put together from the documentation, not captured:

```text
topic    outbox.event.order
key      7001
headers  id=01a2c6b5-7001-7000-8000-000000007001
value    {"order": 7001, "total_cents": 5990}
```

**The log gives order, not "once".** The position of a reader is saved only at checkpoints, so after a crash of the server recent changes can be sent again [[10]](#r10). The receiver still needs its list.

Sources: [[2]](#r2)[[10]](#r10)[[11]](#r11)[[12]](#r12)

<a id="lg-18"></a>
## `LG-18` Dropped & Forgotten Slots
<!-- Reading the Log |  | How a log reader loses events in silence, and how it can fill the disk -->
The database has to know how far each reader has come, or it would throw away log that's still needed. This bookmark on the server is called a **replication slot**. It can go wrong in two opposite ways.

```text
$ python3 slots.py
The relay reads [7001]
The slot is dropped. Order 7002 comes. Somebody makes a new slot with the same name
The relay has read [7001, 7003] and no error was reported
The table still knows better: [7002] is missing

A relay that stands still, with max_slot_wal_keep_size = 64 MB, segments of 16 MB
   1 segments later: reserved   -
   2 segments later: reserved   -
   3 segments later: reserved   -
   4 segments later: reserved   -
   5 segments later: lost       wal_removed
   6 segments later: lost       wal_removed
   7 segments later: lost       wal_removed
   ERROR:  can no longer get changes from replication slot "relay"
```

![A strip of log with 7001, 7002 and 7003 among other changes. The old slot ends after 7001. The new slot starts just before 7003. The relay has 7001 and 7003](./figures/slot.svg)
*Figure 18: A new slot starts at "now". What was committed between the two belongs to nobody.*

**Dropped.** Somebody tidies up, or the server moves. The relay finds no slot, makes a new one, and all is green. Three doors lead there:

- **A takeover by the standby.** By default it doesn't have the logical slots. Since PostgreSQL 17 it can, if everything on this list is there: a slot made with `failover`, and on the standby `sync_replication_slots`, `hot_standby_feedback`, a slot of its own at the first server (`primary_slot_name`) and a `dbname` in `primary_conninfo`. The manual strongly recommends `synchronized_standby_slots` on the first server too, so that no reader gets ahead of the standby. Then a standby that's down also stops the relay. [[9]](#r9)[[10]](#r10)
- **A major upgrade** that removes the slots. Debezium's manual warns that a new slot can't go back to the old position [[13]](#r13).
- **A stored position that doesn't fit the slot.** Debezium also keeps a position of its own. By default it doesn't compare the two when it starts, and since PostgreSQL 15 the stream then simply begins at the slot's position. The setting `offset.mismatch.strategy=trust_offset` makes it stop with an error instead, if the slot is ahead [[13]](#r13).

**Forgotten.** A slot whose reader is gone keeps the log until the disk is full. `max_slot_wal_keep_size` sets a limit. It's −1 by default, which means none [[9]](#r9). With the limit, the server lives and the slot is `lost`, and the events with it. In the run the relay at least gets an error. So the limit decides *which* damage you get: a full disk stops the shop, a lost slot stops the relay.

**A reader can hold the log although it's awake.** At Zalando, hundreds of event streams come out of PostgreSQL. Some watch a table that's hardly ever written, on a server where others write a lot. Their slot moved only when an event of their own came, so the log of all the others piled up, at times until the disk was full. A widespread cure was a scheduled fake write. In 2023 Zalando repaired the Java driver instead: if nothing of its own is open, it now confirms the position that the server sends along with its regular sign of life [[14]](#r14).

**The way back**: as long as the rows are still in the table, the difference can be found, as in the last line of the first play. So keep sent events for some days, or be ready to announce every open order again.

Sources: [[9]](#r9)[[10]](#r10)[[13]](#r13)[[14]](#r14)

<a id="op-19"></a>
## `OP-19` Outbox That Nobody Empties
<!-- Operation | A slow poison | Why the look gets slower every hour although the table is empty -->
A tray that's emptied all the time should stay small. In a database, a deleted row is only crossed out. The cleaner removes it later, and only if no old transaction could still want to see it. ([Vacuum & Dead Rows](../../../data-storage/day-to-day-operations/vacuum-dead-rows/README.md) tells how.)

So a report that somebody started this morning is enough. It never touches the outbox, but its snapshot is older than all the letters since. The relay wants the oldest 100 rows and has to step over every crossed-out one on the way:

```text
$ python3 growth.py
One look for the next 100 events, in ms (median of 9), after so many were sent
way                                        0   50,000  100,000  150,000  200,000     table
delete    cleaner can work              0.43     0.39     0.38     0.39     0.39     61 MB
mark      cleaner can work              0.28     0.35     0.33     0.47     0.37    304 MB
bookmark  cleaner can work              0.39     0.31     0.29     0.28     0.29    245 MB
delete    old transaction open          0.26    11.08    22.84    30.42    40.82    239 MB
mark      old transaction open          0.25     7.74    22.03    32.72    42.08    482 MB
bookmark  old transaction open          0.33     0.36     0.44     0.53     0.60    245 MB

Getting rid of 200,000 sent events
DELETE                        1315.5 ms  219.852 MB of log
DROP TABLE of the partition     14.8 ms    0.034 MB of log
```

![Four lines over the number of events sent. With an old transaction open, deleting and marking rise to over 40 ms per look. The bookmark, and deleting with a cleaner that can work, stay flat near zero](./figures/growth.svg)
*Figure 19: The same 100 events, after more and more sent ones. Medians from `growth.py`.*

- **200,000 events are 72 minutes** of an average day (200,000 / 46 per second), or 7 minutes of Black Friday (**calc**). A look then takes about 40 ms instead of a fraction of one. Ten looks a second keep a processor core busy for four tenths of its time, with nothing to show for it.
- **Marking is no better than deleting.** The index on unsent rows has a dead entry for each sent one, and the table is twice as large, because an update writes the row anew.
- **The bookmark stays below a millisecond**, because it starts behind the sent rows. It rises a little, and we didn't look for the reason. The program asks the query of [the recipe](#nu-16), with the bookmark in a table and moved 2,500 times per step. If you join that table instead of asking it in brackets, PostgreSQL reads all kept rows each time.
- **The cleaner of a real server comes less often than here.** By default it looks at each database once a minute [[26]](#r26). On Black Friday that leaves up to 463 × 60 = 27,780 crossed-out rows. At 40 ms for 200,000 they cost a look at most 40 × 27,780 / 200,000 = 5.6 ms (**calc**). That's bearable. Hours without a cleaner aren't.
- **The cure is to end the old transaction.** Watch the age of the oldest one (`xact_start` in `pg_stat_activity`), and give long reports a copy of the database to read from.
- The program keeps PostgreSQL from reading the whole table in one go. In a first try it did that, because it took the table for nearly empty, and it also got slower with every dead row.

This wait and the one of [the bookmark reader](#nu-14) have different culprits. A report that only reads holds up the *cleaner*, not the reader. An import that writes can hold up both.

**If rows are kept for some days**, for a look back or a second reader, the outbox grows by 4 M × 1,195 bytes = 4.8 GB a day (**calc**). Don't delete them one by one. Make one partition per day, a table in the table, and drop it whole. The last lines of the output compare the two for 200,000 rows: the delete writes about 220 MB into the log, the drop next to nothing. (The pages went into the log whole, because a checkpoint had just been made.)

```sql
-- days: the same table in days, if the rows are to stay for a while. PostgreSQL 17 or newer
CREATE TABLE outbox_days (LIKE outbox INCLUDING DEFAULTS INCLUDING IDENTITY, PRIMARY KEY (id, created_at)) PARTITION BY RANGE (created_at);
CREATE INDEX ON outbox_days (xid, id);
CREATE TABLE outbox_1230 PARTITION OF outbox_days FOR VALUES FROM ('2026-12-30') TO ('2026-12-31');
CREATE TABLE outbox_1231 PARTITION OF outbox_days FOR VALUES FROM ('2026-12-31') TO ('2027-01-01');
-- drop: lock first, look second, drop third
BEGIN;
SET LOCAL lock_timeout = '1s';                                      -- the shop waits behind this lock: give up soon, try later
LOCK TABLE outbox_days IN ACCESS EXCLUSIVE MODE;                    -- from here on nobody has an unfinished row in it
SELECT count(*) FROM bookmarks b WHERE EXISTS
  (SELECT 1 FROM outbox_1230 o WHERE (o.xid, o.id) > (b.xid, b.id)); -- readers that still need this day. Not 0? ROLLBACK
DROP TABLE outbox_1230;
COMMIT;
```

Two accidents belong to this, and `recipe.py` causes both:

```text
$ python3 recipe.py
...
days.sql
the reader gets ['7003 order.created'] while 7004 is open
drop the 30th: ERROR:  canceling statement due to lock timeout
7004 is committed. Drop the 30th: 1 reader still needs it
the reader gets ['7004 order.created', '7005 order.created'] | drop the 30th: done
an event on January 1: ERROR:  no partition of relation "outbox_days" found for row
```

- **A late row in an old day.** 7004 was written on the 30th, and its transaction is still open. No bookmark and no query can see it. Whoever looks first and drops second waits for that transaction and then throws its event away. So: lock, look, drop. The look asks only the readers that have a row in `bookmarks`. One that's missing there isn't asked, and an empty table says 0, so give each reader its row before its first day. While the lock is waited for, the shop's orders wait behind it, hence the limit of one second.
- **No partition for tomorrow.** The insert of the event fails, and takes the order with it. Make the partitions some days ahead, and set an alarm on tomorrow's.

GitLab has built this into a table of the same kind. When a project is deleted, a trigger writes its number into `loose_foreign_keys_deleted_records`, and a worker cleans up in other tables later. A new partition is made when the current one holds a record older than 24 hours, and an old one can go when none of its records is waiting [[15]](#r15).

Sources: [[15]](#r15)[[26]](#r26)

<a id="op-20"></a>
## `OP-20` Broker Outage & the One Alarm
<!-- Operation |  | How many events pile up in two hours, and how long the way back takes -->
If the tax office is closed, Henrike can go on marrying people. That's the quiet strength of the tray: the shop sells while the broker is down. The bill comes afterward.

```text
$ python3 backlog.py
one by one: 227 events/s, a hundred at a time: 20,408/s

evening        events/s   waiting after 2 h      one by one   limit 2,000/s   100 at a time
ordinary            120      864,000 = 1.0 GB         2.2 h         7.7 min            43 s
Black Friday        463    3,333,600 = 4.0 GB         never        36.1 min         2.8 min
```

![The number of waiting events rises for two hours to 864,000. One by one it takes until past the fourth hour to work it off, with 2,000 a second under eight minutes](./figures/backlog.svg)
*Figure 20: Two hours of outage on an ordinary evening. New events keep coming while the relay catches up. Computed by `backlog.py`.*

**One row by hand.** 120 events a second × 7,200 s = 864,000. One by one, an event takes 3 ms for the yes and 1.4 ms for its own delete and commit, so 1 / 0.0044 = 227 a second. New ones still come, so 107 a second are left for the pile: 864,000 / 107 = 8,075 s, or 2.2 hours (**calc**).

- **One by one can be too slow even without an outage.** On Black Friday 463 events a second come and 227 go. The relay falls behind from the first minute.
- **A hundred at a time** share one wait and one commit. If the relay dies in between, up to a hundred come twice. The two columns on the right hold only for a relay that looks again at once after a full look. With a pause of 100 ms after each, it stays below 1,000 a second.
- **Put a limit on the way back.** 20,000 events a second would hit receivers that are used to 120. With 2,000 a second it takes 7.7 minutes, if the receivers can take that much.
- **Look at the disk of the shop's database.** That's where the pile lies. 4 GB is little, a week of outage is something else.

**The one alarm is the age of the oldest event that hasn't left**, `alarm` in [the recipe](#nu-16). The *number* of waiting events is high on a good evening and low when the shop stands still. The age means the same at every hour. With a look every 100 ms it's normally below a second, so ring at 60 seconds. For a reader with a bookmark take `behind`, or the alarm rings forever, because its rows stay. For a log reader, take the distance between the slot's `confirmed_flush_lsn` and the end of the log.

**What it can't see:** an event that was skipped, one that was never written because a new piece of code forgot it, and a relay that deletes without waiting for the yes. For those there's the comparison: once a day count yesterday's orders here and at the receiver.

<a id="rc-21"></a>
## `RC-21` Precision Nutrition, 2020
<!-- Real Cases | Three outboxes | Events 187 and 188 were in the table, and the reader never saw them -->
**What people saw.** Precision Nutrition runs a platform for coaching. Part of it stores changes as events in a table of PostgreSQL, and separate programs read them with `WHERE id > last_seen ORDER BY id`. After a few weeks in production many errors came: events were applied to a state to which they couldn't apply. The log of one reader said 185, 186, 189. In the table, 187 and 188 were there. [[16]](#r16)

![Two transactions as bars. 10679 draws 187 and 188 and stays open for long. 10680 draws 189 in between and commits first. The reader looks while 10679 is still open](./figures/pn.svg)
*Figure 21: The moment it broke. The numbers are from the report, the lengths of the bars are drawn freely.*

**The cause.** 187 and 188 came from transaction 10679, 189 from 10680. The later one committed first. The report shows it with a query that you can run on any table: `SELECT id, xmin FROM events`, where `xmin` is the xid of the writer.

**What didn't help.** Waiting for 187 before going on: some numbers never come. In this table 0.6 % of the numbers were missing for good, although no row was ever deleted.

**What was changed.** Two months later the team described its solution: a second table that gives each event a number without gaps, drawn from a single counter row, in the order of the commits. The readers follow that table. The post warns of the price: if a trigger does it, inserts that run at the same time wait for each other. It had been stable for some months. [[17]](#r17)

**The rule that prevents it**: [the bookmark on `(xid, id)`, or a counter row](#nu-14).

**At the registry**: a second book, in which each signed sheet gets the next number at the moment when it's laid into the tray.

Sources: [[16]](#r16)[[17]](#r17)

<a id="rc-22"></a>
## `RC-22` GitLab Geo, 2018
<!-- Real Cases |  | A reader that writes down the holes and comes back, for one hour -->
**What people saw.** GitLab Geo keeps a second site as a copy of the first. When something changes, the first site writes a row into an event log. A program on the second site, the log cursor, reads this table there by `id` and has the changed things fetched. In 2018 the team noticed gaps: the cursor sometimes passed over events, mostly updates of repositories, which are the most frequent kind [[18]](#r18). How many were missed isn't in the issue.

**The cause**, in the words of the repair: because of the way PostgreSQL replication works, events can be replicated after the cursor has already tried to read them [[19]](#r19). It isn't said more exactly. Our reading: a replica makes transactions visible in the order of their commits, so a number that commits late on the first site also appears late on the second.

**What was changed**, in July 2018: the cursor writes each hole it meets into Redis, with the time, and looks again later. The code of version 17.6 still does so [[20]](#r20):

![A time axis in minutes. For ten minutes a gap only waits. From 10 to 60 minutes it's looked for, and replayed if it's there. After 60 minutes it's struck off](./figures/gitlab.svg)
*Figure 22: What happens to one hole. A number that was rolled back is looked for in vain, and costs nothing but that.*

**What to think of it.** It's a good repair for a reader that doesn't want to hold up everything for one late transaction. In return, events come out of order, and the hour is a bet: what appears after 61 minutes is lost as before. [Exercise 2](#by-27) plays it.

**The rule that prevents it**: [a reader with a bookmark waits for older transactions](#nu-14), or, as here, remembers every hole it steps over.

**At the registry**: Basim goes on, but writes "7001 is missing" on his arm, and looks for it until the evening.

Sources: [[18]](#r18)[[19]](#r19)[[20]](#r20)

<a id="rc-23"></a>
## `RC-23` Zapier's Events API, 2026
<!-- Real Cases |  | 15,000 events a second through SQLite files, and why they left it -->
**What they wanted.** Zapier has a service that takes events from its other services and sends them to Kafka. When Kafka got slow, during updates for instance, the service ran into its time limits. It should go on accepting events even if Kafka was away altogether. [[21]](#r21)

**What they built.** Each copy of the service writes the event into a SQLite file on its own disk. A poller sends the rows to Kafka and deletes them. One file wasn't enough, because SQLite lets one writer in at a time. So there were 50 files per copy, each with a lock in the program. At the peak about 15,000 events a second went through, and the service kept accepting them through Kafka's failures.

**What went wrong with time.** They report no lost events, but a list of costs:

- **Deleted rows left the files large**, so each start rebuilt them first. After an outage, with a large backlog, that made the recovery slow.
- **The disk belongs to one copy of the service.** New copies couldn't be added quickly, and the number of files couldn't be changed without moving events.
- **The local disk** was one of the main points of failure, although it hadn't caused trouble so far.

**What was changed.** In March 2026 they wrote that they've decided to move away from it. In the new design a failed event goes into cloud storage, with a note in a queue, and can be replayed from there.

**What to learn.** The authors say themselves that this isn't the textbook pattern: the event is saved alone, without the change it speaks of. Our reading: it protects against Kafka's outage, the bigger loss in [Dual Writes](#ob-06). The gap between a calling service's own database and this API stays open, and that service would need an outbox of its own.

**At the registry**: a tray in the messenger's office. It helps when the tax office is closed, and not when Henrike's telephone rings.

Sources: [[21]](#r21)

# Build your own
The registry in five small programs, then a real killing. You need Python 3.9 or newer and nothing else. The database is SQLite, which comes with Python. Save the files of [`build`](build/) side by side. Each step imports what it needs from those before it.

<a id="by-24"></a>
## `BY-24` Torn Apart
<!-- Build Your Own | Five steps | Step 1: two databases, a crash in between, and both kinds of damage -->
A shop and a broker, each with a file of its own. The program can stop between the two steps.

```python
# Step 1: an order goes into one database, its message into another. The program dies between the two.
import os, sqlite3, tempfile

folder = tempfile.TemporaryDirectory()

def database(name, tables):                     # every call is a connection of its own, as from another program
    db = sqlite3.connect(os.path.join(folder.name, name), isolation_level=None)
    db.executescript(tables)
    return db

class Dies(Exception):                          # stands for a crash: nothing after this line happens
    pass

def save_order(shop, order):
    shop.execute("INSERT INTO orders VALUES (?)", (order,))

def send(broker, number, what):
    broker.execute("INSERT INTO messages VALUES (?, ?)", (number, what))

def new_world(name):
    shop = database(name + "-shop.db", "CREATE TABLE orders (id INTEGER PRIMARY KEY)")
    broker = database(name + "-broker.db", "CREATE TABLE messages (number INTEGER, what TEXT)")
    return shop, broker

def show(title, shop, broker):
    orders = [n for (n,) in shop.execute("SELECT id FROM orders")]
    messages = [n for (n,) in broker.execute("SELECT number FROM messages")]
    print(f"{title:30} orders {str(orders):7} messages {str(messages):13}",
          "fine" if set(orders) == set(messages) else "TORN APART")

if __name__ == "__main__":
    steps = {"order": lambda s, b: save_order(s, 7001), "message": lambda s, b: send(b, 7001, "order.created")}
    for first, second in (("order", "message"), ("message", "order")):
        for dies in (False, True):
            shop, broker = new_world(f"{first}-{dies}")
            try:
                steps[first](shop, broker)
                if dies:
                    raise Dies
                steps[second](shop, broker)
            except Dies:
                pass
            show(f"{first} first{', then it dies' if dies else ''}", shop, broker)
```

```text
$ python3 step1.py
order first                    orders [7001]  messages [7001]        fine
order first, then it dies      orders [7001]  messages []            TORN APART
message first                  orders [7001]  messages [7001]        fine
message first, then it dies    orders []      messages [7001]        TORN APART
```

Without a crash both orders of the steps look the same. That's why the fault passes every test in which nobody dies.

<a id="by-25"></a>
## `BY-25` Outbox, Relay & Receiver
<!-- Build Your Own |  | Steps 2 and 3: one transaction, a messenger, and a list of numbers -->
Now order and event go into the same file, in one transaction. A second function carries the event over.

```python
# Step 2: order and event in one transaction. A second program, the relay, carries the event to the broker.
from step1 import Dies, database, send, show

SHOP = """CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY);
          CREATE TABLE IF NOT EXISTS outbox (number INTEGER PRIMARY KEY, what TEXT)"""

def place_order(shop, order, dies=None):
    shop.execute("BEGIN IMMEDIATE")
    try:
        shop.execute("INSERT INTO orders VALUES (?)", (order,))
        if dies == "between order and event":
            raise Dies
        shop.execute("INSERT INTO outbox VALUES (?, 'order.created')", (order,))
        shop.execute("COMMIT")
    except BaseException:
        shop.execute("ROLLBACK")                # what a database does with an open transaction when its client is gone
        raise

def relay(shop, broker, dies=None, limit=100):
    rows = shop.execute("SELECT number, what FROM outbox ORDER BY number LIMIT ?", (limit,)).fetchall()
    for number, what in rows:
        if dies == "before it sends":
            raise Dies
        send(broker, number, what)
        if dies == "after it has sent":
            raise Dies
        shop.execute("DELETE FROM outbox WHERE number = ?", (number,))     # only now: the broker has it
    return len(rows)

def new_world(name):
    return (database(name + "-shop.db", SHOP),
            database(name + "-broker.db", "CREATE TABLE messages (number INTEGER, what TEXT)"))

if __name__ == "__main__":
    for moment in ("never", "between order and event", "before it sends", "after it has sent"):
        shop, broker = new_world(moment.replace(" ", "-"))
        for part in (lambda: place_order(shop, 7001, moment), lambda: relay(shop, broker, moment)):
            try:
                part()
            except Dies:
                pass
        relay(shop, broker)                     # the relay is started again
        assert shop.execute("SELECT count(*) FROM outbox").fetchone() == (0,)
        show(f"dies {moment}", shop, broker)
```

```text
$ python3 step2.py
dies never                     orders [7001]  messages [7001]        fine
dies between order and event   orders []      messages []            fine
dies before it sends           orders [7001]  messages [7001]        fine
dies after it has sent         orders [7001]  messages [7001, 7001]  fine
```

Look at the last line. The broker has 7001 twice, and the program calls it fine: nothing is missing, and nothing was made up. What to do with the copy is the receiver's business:

```python
# Step 3: the receiver writes the number down in the same transaction as its work.
from step1 import Dies, database
from step2 import new_world, place_order, relay

WAREHOUSE = """CREATE TABLE IF NOT EXISTS labels (order_id INTEGER);
               CREATE TABLE IF NOT EXISTS seen (number INTEGER PRIMARY KEY)"""

def receive(warehouse, number, careful=True):
    warehouse.execute("BEGIN IMMEDIATE")
    if careful:
        new = warehouse.execute("INSERT OR IGNORE INTO seen VALUES (?)", (number,)).rowcount
        if not new:
            warehouse.execute("COMMIT")
            return "known, nothing to do"
    warehouse.execute("INSERT INTO labels VALUES (?)", (number,))
    warehouse.execute("COMMIT")
    return "label printed"

if __name__ == "__main__":
    shop, broker = new_world("receiver")
    place_order(shop, 7001)
    try:
        relay(shop, broker, "after it has sent")
    except Dies:
        print("the relay died after it had sent 7001, and is started again")
    relay(shop, broker)
    copies = [n for (n,) in broker.execute("SELECT number FROM messages")]
    for careful in (False, True):
        warehouse = database(f"warehouse-{careful}.db", WAREHOUSE)
        for number in copies:
            print(f"  {'careful' if careful else 'careless'} receiver gets {number}:", receive(warehouse, number, careful))
        print("  labels in the end:", warehouse.execute("SELECT count(*) FROM labels").fetchone()[0])
```

```text
$ python3 step3.py
the relay died after it had sent 7001, and is started again
  careless receiver gets 7001: label printed
  careless receiver gets 7001: label printed
  labels in the end: 2
  careful receiver gets 7001: label printed
  careful receiver gets 7001: known, nothing to do
  labels in the end: 1
```

`INSERT OR IGNORE` is the clerk's look at her list. It writes the number, or says that it was there. In PostgreSQL it's `INSERT ... ON CONFLICT DO NOTHING`.

<a id="by-26"></a>
## `BY-26` Late Number, and Real Kills
<!-- Build Your Own |  | Steps 4 and 5 lose letter 7001 and find it again, then every line is killed once -->
Fleur and Anand. The events stay in the outbox now, and the reader has a bookmark.

```python
# Step 4: readers with a bookmark, a number that comes late, and the cure.
# SQLite lets one transaction write at a time. PostgreSQL doesn't, and hands out its numbers before the commit.
# So this step draws its numbers from a small counter that does the same.
import sys
from step2 import new_world, place_order

class Numbers:
    def __init__(self, last):
        self.last, self.open = last, set()      # open: drawn, and not yet committed or given up

    def draw(self):
        self.last += 1
        self.open.add(self.last)
        return self.last

    def done(self, number):
        self.open.remove(number)

def read(shop, bookmark, below=None):           # the events stay, so that several readers can come
    rows = shop.execute("SELECT number FROM outbox WHERE number > ? AND number < ? ORDER BY number",
                        (bookmark, below if below is not None else 10**9)).fetchall()
    return [n for (n,) in rows]

def morning(wait_for_older, gives_up=False):
    shop, _ = new_world(f"{wait_for_older}-{gives_up}")
    numbers, bookmark, got = Numbers(7000), 7000, []

    def look(time):
        nonlocal bookmark
        below = min(numbers.open, default=None) if wait_for_older else None      # the oldest number that's still open
        new = read(shop, bookmark, below)
        bookmark = max(new, default=bookmark)
        got.extend(new)
        print(f"  {time}  the relay takes {new}, bookmark {bookmark}")

    fleur = numbers.draw();  print(f"  10:48  number {fleur} is drawn, its transaction stays open")
    lotta = numbers.draw();  place_order(shop, lotta);  numbers.done(lotta);  print(f"  10:57  {lotta} is committed")
    look("11:00")
    if not gives_up:
        place_order(shop, fleur)
    numbers.done(fleur);  print(f"  11:06  {fleur} is", "rolled back" if gives_up else "committed")
    look("12:00")
    look("13:00")
    return got

if __name__ == "__main__":
    ways = {"plain": (False, False), "wait": (True, False), "rollback": (True, True)}
    way = sys.argv[1] if len(sys.argv) > 1 else "plain"
    if way not in ways:
        sys.exit("one of: " + ", ".join(ways))
    got = morning(*ways[way])
    assert got == {"plain": [7002], "wait": [7001, 7002], "rollback": [7002]}[way]
    print("  read in the end:", got)
```

```text
$ python3 step4.py plain
  10:48  number 7001 is drawn, its transaction stays open
  10:57  7002 is committed
  11:00  the relay takes [7002], bookmark 7002
  11:06  7001 is committed
  12:00  the relay takes [], bookmark 7002
  13:00  the relay takes [], bookmark 7002
  read in the end: [7002]
```

```text
$ python3 step4.py wait
  10:48  number 7001 is drawn, its transaction stays open
  10:57  7002 is committed
  11:00  the relay takes [], bookmark 7000
  11:06  7001 is committed
  12:00  the relay takes [7001, 7002], bookmark 7002
  13:00  the relay takes [], bookmark 7002
  read in the end: [7001, 7002]
```

And if the two change their minds, the number never comes. The reader mustn't wait forever:

```text
$ python3 step4.py rollback
  10:48  number 7001 is drawn, its transaction stays open
  10:57  7002 is committed
  11:00  the relay takes [], bookmark 7000
  11:06  7001 is rolled back
  12:00  the relay takes [7002], bookmark 7002
  13:00  the relay takes [], bookmark 7002
  read in the end: [7002]
```

**What a real database can't tell.** This step asks for the open *numbers*. PostgreSQL doesn't know them. It only knows its oldest open *transaction*, and that's a second counter. Step 5 has both, and plays X and Y from [Waiting for Older Transactions](#nu-14):

```python
# Step 5: a real database doesn't tell which numbers are open, only which is the oldest open transaction.
import sys

class Database:                                 # what PostgreSQL does with its two counters, in memory
    def __init__(self):
        self.next_xid, self.next_id, self.open, self.outbox = 830, 7001, {}, []

    def begin(self):                            # the first write gives a transaction its xid
        xid, self.next_xid = self.next_xid, self.next_xid + 1
        self.open[xid] = []
        return xid

    def write_event(self, xid):                 # the number is drawn now, the row can be seen after the commit
        self.open[xid].append((xid, self.next_id))
        self.next_id += 1

    def commit(self, xid):
        self.outbox += self.open.pop(xid)

    def finished(self):                         # the rows of all transactions below the oldest open one
        oldest = min(self.open, default=self.next_xid)
        return [row for row in self.outbox if row[0] < oldest]

def look(db, way, bookmark):
    if way == "id":
        rows = sorted((r for r in db.finished() if r[1] > bookmark[1]), key=lambda r: r[1])
    else:
        rows = sorted(r for r in db.finished() if r > bookmark)
    return rows, (rows[-1] if rows else bookmark)

if __name__ == "__main__":
    way = sys.argv[1] if len(sys.argv) > 1 else "id"
    if way not in ("id", "pair"):
        sys.exit("one of: id, pair")
    db, bookmark, got = Database(), (0, 7000), []
    x = db.begin()                              # X writes something else first
    y = db.begin(); db.write_event(y)           # Y draws 7001 and stays open
    db.write_event(x); db.commit(x)             # X draws 7002 and commits
    for time in ("first look ", "second look"):
        rows, bookmark = look(db, way, bookmark)
        got += [i for _, i in rows]
        print(f"  {time}: (xid, id) = {rows}")
        if y in db.open:
            db.commit(y)
    assert sorted(got) == {"id": [7002], "pair": [7001, 7002]}[way]
    print("  read in the end:", got)
```

First with a bookmark on the number, as one would write it, then with the pair:

```text
$ python3 step5.py id
  first look : (xid, id) = [(830, 7002)]
  second look: (xid, id) = []
  read in the end: [7002]
```

```text
$ python3 step5.py pair
  first look : (xid, id) = [(830, 7002)]
  second look: (xid, id) = [(831, 7001)]
  read in the end: [7002, 7001]
```

The first reader does wait for older transactions, and still loses 7001. The second gets both, 7002 first: complete, but not in the order of the numbers.

**Break it.** Until now a crash was a jump out of a function. This program starts shop and relay as real processes and kills each at every point, without warning. Then it starts the relay once more and counts.

```python
# Break it: the shop and the relay as real programs. Each is killed at every point where it could stop.
import sqlite3, subprocess, sys, tempfile

SHOP = "CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY); CREATE TABLE IF NOT EXISTS outbox (number INTEGER PRIMARY KEY, what TEXT)"

def point(name):                                # tells the parent where we are, and waits for its word
    print(name, flush=True)
    sys.stdin.readline()

def child(role, folder):
    shop = sqlite3.connect(folder + "/shop.db", isolation_level=None, timeout=5)
    if role == "shop":
        point("start");           shop.execute("BEGIN IMMEDIATE")
        point("begun");           shop.execute("INSERT INTO orders VALUES (7001)")
        point("order written");   shop.execute("INSERT INTO outbox VALUES (7001, 'order.created')")
        point("event written");   shop.execute("COMMIT")
        point("committed")
    else:
        broker = sqlite3.connect(folder + "/broker.db", isolation_level=None, timeout=5)
        point("start");           rows = shop.execute("SELECT number, what FROM outbox ORDER BY number").fetchall()
        for number, what in rows:
            point("read");        broker.execute("INSERT INTO messages VALUES (?, ?)", (number, what))
            point("sent");        shop.execute("DELETE FROM outbox WHERE number = ?", (number,))
            point("deleted")
    print("end", flush=True)

def run(role, folder, kill_at=None):
    p = subprocess.Popen([sys.executable, __file__, role, folder], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    try:
        for line in p.stdout:
            if line.strip() == kill_at:
                p.kill()                        # no goodbye, no clean-up
                break
            if line.strip() == "end":
                break
            p.stdin.write("go\n"); p.stdin.flush()
    finally:
        p.kill() if p.poll() is None and kill_at else None
        p.wait(); p.stdout.close()
        try: p.stdin.close()
        except BrokenPipeError: pass

def play(role, at):
    with tempfile.TemporaryDirectory() as folder:
        shop, broker = sqlite3.connect(folder + "/shop.db"), sqlite3.connect(folder + "/broker.db")
        shop.executescript(SHOP); broker.executescript("CREATE TABLE messages (number INTEGER, what TEXT)")
        run("shop", folder, at if role == "shop" else None)
        run("relay", folder, at if role == "relay" else None)
        run("relay", folder)                    # somebody starts the relay again
        orders = shop.execute("SELECT count(*) FROM orders").fetchone()[0]
        copies = broker.execute("SELECT count(*) FROM messages").fetchone()[0]
        left = shop.execute("SELECT count(*) FROM outbox").fetchone()[0]
        shop.close(); broker.close()
        assert left == 0 and (copies >= 1) == (orders == 1)      # never one without the other
        return orders, copies

if __name__ == "__main__":
    if len(sys.argv) == 3:
        child(*sys.argv[1:])
    else:
        print("killed at                 orders   messages")
        for role, points in (("shop", ("start", "begun", "order written", "event written", "committed")),
                             ("relay", ("start", "read", "sent", "deleted"))):
            for at in points:
                orders, copies = play(role, at)
                print(f"{role + ': ' + at:25} {orders:6} {copies:10}")
```

```text
$ python3 kill.py
killed at                 orders   messages
shop: start                    0          0
shop: begun                    0          0
shop: order written            0          0
shop: event written            0          0
shop: committed                1          1
relay: start                   1          1
relay: read                    1          1
relay: sent                    1          2
relay: deleted                 1          1
```

Before the commit there's neither order nor message, and after it there are both. One line has two messages: killed after sending, before deleting. An `assert` in the program checks that no line has one without the other.

<a id="by-27"></a>
## `BY-27` Exercises
<!-- Build Your Own |  | Four tasks from easy to hard, with answers that have run -->
**1. The broker is away.** Orders must go on. When it's back, the events must arrive in the old order. What does the relay do at the first error?

<details><summary>Answer</summary>

It stops at once and tries later, with longer and longer pauses. If it went on with the next event, that one could overtake.

```python
# Exercise 1: the broker is away for a while. The shop must not notice, and nothing may change places.
from step2 import new_world, place_order, relay
import step2

def careful_relay(shop, broker, tries):
    try:
        return relay(shop, broker)
    except ConnectionError:                     # stop at the first failure: whoever goes on changes the order
        return min(2 ** tries, 30)              # seconds until the next try: 1, 2, 4 ... at most 30

if __name__ == "__main__":
    shop, broker = new_world("outage")
    really_send, away = step2.send, True
    def send(broker, number, what):
        if away:
            raise ConnectionError
        really_send(broker, number, what)
    step2.send = send
    for minute in range(3):
        place_order(shop, 7001 + minute)
        print(f"order {7001 + minute} is saved. The relay waits {careful_relay(shop, broker, minute)} s")
    print("waiting in the outbox:", shop.execute("SELECT count(*) FROM outbox").fetchone()[0])
    away = False
    careful_relay(shop, broker, 0)
    print("the broker is back:", [n for (n,) in broker.execute("SELECT number FROM messages")])
```

```text
$ python3 ex1.py
order 7001 is saved. The relay waits 1 s
order 7002 is saved. The relay waits 2 s
order 7003 is saved. The relay waits 4 s
waiting in the outbox: 3
the broker is back: [7001, 7002, 7003]
```

The shop doesn't notice anything. In a real shop, add a little chance to each pause, so that many relays don't come back in the same second.
</details>

**2. GitLab's reader.** Write a reader that doesn't wait: it notes the holes, looks for them at each round, and forgets a hole after 60 minutes. Which transactions does it lose?

<details><summary>Answer</summary>

Those that commit after the time is up. Everything else arrives, but possibly out of order.

```python
# Exercise 2: a relay that notes gaps and comes back to them, but not forever. Times in minutes.
def reader(commits, looks, forget_after):       # commits: number -> minute in which it becomes visible, None = never
    bookmark, gaps, got = 7000, {}, []
    for now in looks:
        visible = {n for n, at in commits.items() if at is not None and at <= now}
        for n in sorted(gaps):
            if now - gaps[n] >= forget_after:
                del gaps[n]                     # from here on nobody will ever look for it
            elif n in visible:
                got.append(n); del gaps[n]
        for n in sorted(v for v in visible if v > bookmark):
            gaps.update({g: now for g in range(bookmark + 1, n)})
            got.append(n); bookmark = n
    return got, sorted(gaps)

if __name__ == "__main__":
    for name, commits in (("7001 comes after 40 minutes", {7001: 40, 7002: 1}), ("7001 comes after 80 minutes", {7001: 80, 7002: 1}),
                          ("7001 was rolled back", {7001: None, 7002: 1})):
        got, gaps = reader(commits, range(0, 121, 10), forget_after=60)
        print(f"{name}: read {got}, still looking for {gaps}")
```

```text
$ python3 ex2.py
7001 comes after 40 minutes: read [7002, 7001], still looking for []
7001 comes after 80 minutes: read [7002], still looking for []
7001 was rolled back: read [7002], still looking for []
```

In the first line 7001 comes after 7002. In the second it's lost, and "still looking for" is empty: the reader believes that all is well. The third looks the same as the second. The reader can't tell them apart, which was the whole problem. (GitLab also waits 10 minutes before the first look. This one doesn't.)
</details>

**3. A list that forgets.** The warehouse deletes the numbers it has seen after some days. Copies of 7001 come on the same day, on day 3 and on day 9. How long must it keep them?

<details><summary>Answer</summary>

Longer than the oldest copy that can still come.

```python
# Exercise 3: the receiver forgets numbers after some days. Which copies does it take for new?
def receiver(arrivals, keep):                   # arrivals: (day, number)
    seen, done = {}, []
    for day, number in arrivals:
        seen = {n: d for n, d in seen.items() if day - d <= keep}
        if number not in seen:
            done.append((day, number))
        seen.setdefault(number, day)
    return done

if __name__ == "__main__":
    copies = [(0, 7001), (0, 7001), (3, 7001), (9, 7001)]     # a restart, a slow weekend, a replay of last week
    for keep in (1, 7, 30):
        done = receiver(copies, keep)
        print(f"numbers kept {keep:2} days: the work is done on day", ", ".join(str(d) for d, _ in done))
```

```text
$ python3 ex3.py
numbers kept  1 days: the work is done on day 0, 3, 9
numbers kept  7 days: the work is done on day 0, 9
numbers kept 30 days: the work is done on day 0
```

With 7 days, the replay on day 9 prints a second label. So the time to keep numbers follows from how long the broker keeps events, not from how long a relay is down. If the broker keeps them for 7 days and somebody replays all of them on the last day, 7 days are too tight: the copy may arrive a little later than that. Take a margin.
</details>

**4. By hand.** The relay of the reference shop sends in tens instead of hundreds: one read, one wait for ten answers, one delete with commit. Is that enough for Black Friday, and how long does it need after two hours of outage there?

<details><summary>Answer</summary>

One round is 0.5 + 3.0 + 0.5 + 0.9 = 4.9 ms for ten events, so 10 / 0.0049 = 2,041 a second. That's more than 463. After two hours 463 × 7,200 = 3,333,600 events wait, and 2,041 − 463 = 1,578 a second go toward them: 3,333,600 / 1,578 = 2,113 s, about 35 minutes (**calc**). The table in [Broker Outage](#op-20) has nearly the same for a limit of 2,000 a second.
</details>

The other programs print the measurements of this page and need PostgreSQL: [`waiting.py`](waiting.py), [`cost.py`](cost.py), [`gap.py`](gap.py), [`relays.py`](relays.py), [`wire.py`](wire.py), [`slots.py`](slots.py), [`move.py`](move.py), [`growth.py`](growth.py) and [`recipe.py`](recipe.py), which runs [`simple.sql`](simple.sql), [`outbox.sql`](outbox.sql) and [`days.sql`](days.sql). [`slow.py`](slow.py) and [`backlog.py`](backlog.py) need only Python.

# Reference
The wrong sentences, the sums, the words and the sources in one place.

<a id="rf-28"></a>
## `RF-28` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that sound right, and what's true instead -->
| People say | What's true |
|---|---|
| "We send right after the commit, that's safe enough" | A crash in these 3 ms loses little. A broker that's away for ten minutes loses 18,000 orders |
| "Then we send inside the transaction" | The message can't be taken back when the commit fails |
| "The outbox gives exactly once" | It gives at least once. The receiver makes one out of two |
| "The numbers go up, so I read what's above the last one" | They go up in the order of drawing. Rows appear in the order of the commits |
| "Add `xid < pg_snapshot_xmin(...)` and it's safe" | Only if the bookmark is `(xid, id)` too. With a bookmark on `id` our run lost more than before |
| "More relays with `SKIP LOCKED` make it faster" | And they can turn the events of one order around. Use lanes |
| "Reading the log can't lose anything" | It can, when the slot is dropped or left behind |
| "The rows are deleted, so the table is small" | One old transaction keeps them all, and each look steps over them |
| "Every message needs an outbox" | Not if losing one does no harm, or if the queue is in the same database |

<a id="rf-29"></a>
## `RF-29` Formulas
<!-- Reference |  | Six sums, each with its value on this page -->
| Question | Formula | On this page |
|---|---|---|
| Orders in the gap of a dual write | orders per second × time until the yes | 116 × 0.003 = 0.35 |
| Mean wait of an event | half the time between looks + the way to the broker | 50 + 3 = 53 ms |
| Share of looks in vain | e^(−events per second × time between looks) | e^(−116 × 0.001) = 89 % |
| Lost events of a slow transaction, t ms open after the first ms, for less than one look of T ms, with r orders per ms | (t − (1 − e^(−rt)) / r) / T | (49 − (1 − e^(−5.7)) / 0.116) / 100 = 40 % |
| Pace of a relay | events per round / (read + yes + delete and commit) | 100 / 4.9 ms = 20,408/s |
| Catching up | events waiting / (pace − new ones) | 864,000 / (227 − 120) = 2.2 h |

All **calc**, from the reference outbox.

<a id="rf-30"></a>
## `RF-30` Glossary
<!-- Reference |  | Each term with its picture from the registry -->
| Term | Meaning | At the registry |
|---|---|---|
| Aggregate | a thing that's changed as a whole, such as an order with its lines | one marriage |
| At least once | nothing is lost, copies are possible | Basim goes again if he isn't sure |
| Bookmark | how far a reader has come | "up to 7002" |
| Dual write | changing two systems without a common transaction | book, then mailbox |
| Event | a message about something that has happened | the letter |
| Inbox | the receiver's table of known IDs | the clerk's list |
| Lane | the part of the keys that one relay serves | the streets of one messenger |
| Logical decoding | reading the database's log as rows | reading the register itself instead of the tray |
| Outbox | table for events, next to the data | the tray |
| Relay | program that carries events to the broker | Basim |
| Replication slot | a log reader's bookmark on the server | a note that Henrike keeps for him |
| Sequence | counter for new rows, outside of the transaction | the numbers printed on the sheets |
| xid | number of a transaction | when the sheet was handed out |
| xmin of a snapshot | lowest transaction that's still running | the oldest sheet that's still out |

<a id="rf-31"></a>
## `RF-31` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Recall.ai, "Postgres LISTEN/NOTIFY does not scale", 2025, with a later note at the top [link](https://www.recall.ai/blog/postgres-listen-notify-does-not-scale) | `read` |
| <a id="r2"></a>2 | Debezium 3.8 documentation, "Outbox Event Router" [link](https://debezium.io/documentation/reference/3.8/transformations/outbox-event-router.html) | `read` |
| <a id="r3"></a>3 | MassTransit documentation, "Outbox", opened December 2026 [link](https://masstransit.io/documentation/patterns/transactional-outbox) | `read` |
| <a id="r4"></a>4 | Spring Modulith reference, "Working with Application Events", opened December 2026 [link](https://docs.spring.io/spring-modulith/reference/events.html) | `read` |
| <a id="r5"></a>5 | Marten documentation, "Async Projections Daemon", opened December 2026 [link](https://martendb.io/events/projections/async-daemon.html) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17 manual, "Sequence Manipulation Functions" [link](https://www.postgresql.org/docs/17/functions-sequence.html) | `read` |
| <a id="r7"></a>7 | MySQL 8.4 manual, "AUTO_INCREMENT Handling in InnoDB" [link](https://dev.mysql.com/doc/refman/8.4/en/innodb-auto-increment-handling.html) | `lit` |
| <a id="r8"></a>8 | PostgreSQL 17 manual, "System Information Functions", `pg_snapshot_xmin` [link](https://www.postgresql.org/docs/17/functions-info.html) | `read` |
| <a id="r9"></a>9 | PostgreSQL 17 manual, "Replication" and "Client Connection Defaults" [link](https://www.postgresql.org/docs/17/runtime-config-replication.html), [link](https://www.postgresql.org/docs/17/runtime-config-client.html) | `read` |
| <a id="r10"></a>10 | PostgreSQL 17 manual, "Logical Decoding Concepts" and "Output Plugins" [link](https://www.postgresql.org/docs/17/logicaldecoding-explanation.html), [link](https://www.postgresql.org/docs/17/logicaldecoding-output-plugin.html) | `read` |
| <a id="r11"></a>11 | PostgreSQL 17 manual, "Logical Replication Message Formats" [link](https://www.postgresql.org/docs/17/protocol-logicalrep-message-formats.html) | `read` |
| <a id="r12"></a>12 | PostgreSQL 17 manual, "System Administration Functions", `pg_logical_emit_message` [link](https://www.postgresql.org/docs/17/functions-admin.html) | `read` |
| <a id="r13"></a>13 | Debezium 3.8 documentation, "Connector for PostgreSQL" [link](https://debezium.io/documentation/reference/3.8/connectors/postgresql.html) | `read` |
| <a id="r14"></a>14 | D. Murphy, "Patching the PostgreSQL JDBC Driver", Zalando Engineering, 2023 [link](https://engineering.zalando.com/posts/2023/11/patching-pgjdbc.html) | `read` |
| <a id="r15"></a>15 | GitLab documentation, "Loose foreign keys", opened December 2026 [link](https://docs.gitlab.com/development/database/loose_foreign_keys/) | `read` |
| <a id="r16"></a>16 | J. Giancola, "Fun with Multiversion Concurrency Control", Precision Nutrition, March 2020 [link](https://tech.precisionnutrition.com/postgres/databases/2020/03/06/fun-with-mvcc) | `read` |
| <a id="r17"></a>17 | J. Giancola, "Fun with Multiversion Concurrency Control, Part 2", Precision Nutrition, May 2020 [link](https://tech.precisionnutrition.com/postgres/databases/2020/05/15/fun-with-mvcc-2) | `read` |
| <a id="r18"></a>18 | GitLab issue 6956, "Geo: Add gap handling in Log Cursor", 2018 [link](https://gitlab.com/gitlab-org/gitlab/-/issues/6956) | `read` |
| <a id="r19"></a>19 | T. Claes, "Track the Geo event log gaps in redis and handle them later", GitLab merge request 6640, July 2018 [link](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/6640) | `read` |
| <a id="r20"></a>20 | GitLab 17.6.5, `event_gap_tracking.rb` and `event_logs.rb` [link](https://gitlab.com/gitlab-org/gitlab/-/raw/v17.6.5-ee/ee/lib/gitlab/geo/event_gap_tracking.rb), [link](https://gitlab.com/gitlab-org/gitlab/-/raw/v17.6.5-ee/ee/lib/gitlab/geo/log_cursor/event_logs.rb) | `read` |
| <a id="r21"></a>21 | S. Mahanti, "Lessons from using the outbox pattern at scale", Zapier, March 2026 [link](https://zapier.com/blog/lessons-from-using-outbox-pattern-at-scale) | `read` |
| <a id="r22"></a>22 | Apache Kafka 4.3 documentation, "Topic Configs", `min.insync.replicas` [link](https://kafka.apache.org/43/configuration/topic-configs/) | `read` |
| <a id="r23"></a>23 | Apache Kafka 4.3 documentation, "Producer Configs", `enable.idempotence` [link](https://kafka.apache.org/43/configuration/producer-configs/) | `read` |
| <a id="r24"></a>24 | PostgreSQL 19, `async.c`, function `PreCommit_Notify` [link](https://raw.githubusercontent.com/postgres/postgres/0651a364904a21553afe6a6d249710e07b68e62d/src/backend/commands/async.c) | `read` |
| <a id="r25"></a>25 | PostgreSQL 19 release notes [link](https://www.postgresql.org/docs/19/release-19.html) | `read` |
| <a id="r26"></a>26 | PostgreSQL 17 manual, "Automatic Vacuuming", `autovacuum_naptime` [link](https://www.postgresql.org/docs/17/runtime-config-autovacuum.html) | `read` |
