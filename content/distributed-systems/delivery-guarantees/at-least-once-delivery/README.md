<!-- AD-08.83 | deep | S -->
# At-Least-Once Delivery
`AD-08.83` [Distributed Systems](../../README.md) › Messaging › Delivery Guarantees · about 51 minutes

First do the work, then tick it off. If something goes wrong between the two, the work comes again. So nothing gets lost, and now and then something is done twice. Nearly every queue and log that passes messages between programs can work this way, many do it unless you say otherwise, and most teams meet the "twice" only when a customer writes to them. After this page you can say where the second copy comes from, compute how many you get in a day, and build the work so that twice is the same as once. A program at the end proves it by killing itself at the worst moments.

**Needs**: [Message Queues](../../messaging-models/message-queues/README.md) for Level 3. **Leads to**: [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md), [Transactional Inbox](../../transaction-protocols/transactional-inbox/README.md), [Exactly-Once Processing](../exactly-once-processing/README.md), [Acknowledgments & Visibility Timeouts](../acknowledgments-visibility-timeouts/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">List at the Door</a></td><td>How a plant drowns although everybody follows the rule</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Line, Flag & Slip Number</a></td><td>Three ways to make a second visit harmless</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Row of Twenty</a></td><td>How the habit of ticking decides how much is done twice</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Greenhouse to Web Shop</a></td><td>The list, the water and the tick as programs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Commit Order -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Commit Order</h3>
    <h8>The tick comes last</h8></td>
    <td nowrap><code>CP-05</code></td><td><a href="#cp-05">Commit After Processing</a></td><td>What the order of two lines decides, and what breaks the promise anyway</td></tr>
    <tr><td nowrap><code>CP-06</code></td><td><a href="#cp-06">Duplicate Sources</a></td><td>Four places where a copy is born, and who can see it</td></tr>
    <tr><td nowrap><code>CP-07</code></td><td><a href="#cp-07">Commit Interval</a></td><td>How many events a day are done twice, for each habit of ticking</td></tr>
    <!-- Safe Work -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Safe Work</h3>
    <h8>Twice is the same as once</h8></td>
    <td nowrap><code>SC-08</code></td><td><a href="#sc-08">Safe Consumers</a></td><td>Four ways to make a repeat harmless, and when to take which</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 16 minutes</td></tr>
    <!-- One Stop -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>One Stop</h3>
    <h8>From the kill to the wrong number</h8></td>
    <td nowrap><code>SM-09</code></td><td><a href="#sm-09">Lost Commit in Slow Motion</a></td><td>What each part knows, from the kill to the second delivery</td></tr>
    <tr><td nowrap><code>SM-10</code></td><td><a href="#sm-10">Processed ID in One Transaction</a></td><td>Why the flag and the work must be saved together, and what a good flag is called</td></tr>
    <!-- Late Copies -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Late Copies</h3>
    <h8>The old slip on the floor</h8></td>
    <td nowrap><code>LD-11</code></td><td><a href="#ld-11">Late Duplicates & Version Checks</a></td><td>Why a copy behind newer events does more harm than a repeat</td></tr>
    <tr><td nowrap><code>WI-12</code></td><td><a href="#wi-12">Delivery Counters</a></td><td>What a message says about its own past, and why that isn't enough</td></tr>
    <!-- Measured -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Measured</h3>
    <h8>180 kills</h8></td>
    <td nowrap><code>ME-13</code></td><td><a href="#me-13">Random Kills, Measured</a></td><td>Whether the formula for repeats survives real processes</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What it did to others</h8></td>
    <td nowrap><code>RC-14</code></td><td><a href="#rc-14">SourceLair's 87 Mails, 2015</a></td><td>How one reminder became 87, with no crash needed</td></tr>
    <tr><td nowrap><code>RC-15</code></td><td><a href="#rc-15">Mailgun's Restarted Senders, 2013</a></td><td>How a rescue script sent mails a second time</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Six steps</h8></td>
    <td nowrap><code>BY-16</code></td><td><a href="#by-16">Service That Dies on Command</a></td><td>From the lost tick to a flag that survives every kill</td></tr>
    <tr><td nowrap><code>BY-17</code></td><td><a href="#by-17">Break It</a></td><td>What a flag in a transaction of its own is worth</td></tr>
    <tr><td nowrap><code>BY-18</code></td><td><a href="#by-18">Exercises</a></td><td>Four questions with answers that ran</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-19</code></td><td><a href="#rf-19">What People Get Wrong</a></td><td>Seven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-20</code></td><td><a href="#rf-20">Glossary</a></td><td>The words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-21</code></td><td><a href="#rf-21">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A school greenhouse in the summer holidays. No computer needed.

<a id="id-01"></a>
## `ID-01` List at the Door
<!-- The Idea | A scene | How a plant drowns although everybody follows the rule -->
In August the school is empty, but the plants are thirsty. So students take turns. Every Friday each plant gets one cup of water. At the door of the greenhouse hangs a list with all plants, and Ms. Haugen, the biology teacher, wrote the rule above it: *first the water, then the tick. If there's no tick, the plant hasn't had its water.*

![A small greenhouse of glass with a white frame stands on a lawn. Vines grow out of its open roof hatch](./figures/greenhouse.jpg)
*Figure 1: A small greenhouse in Sweden. Plants can't call when they're thirsty or drowning, so the people who care for them need a list. Photo: W.carter, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Small_greenhouse_with_grapevines_escaping.jpg). Scaled down.*

On Friday, August 7, Marek comes at five. He waters the fern and ticks it off, and so on, plant after plant. The last one on his round is the orchid. It gets its cup. Before he's back at the list his phone rings, his mother needs him at home, and he runs. At half past six Odalys comes to see whether something is left. One line has no tick: the orchid.

![Three pictures. Marek has watered the orchid when his phone rings, and the list shows no tick. Odalys sees no tick, gives the orchid a second cup and ticks it off. At the end of August the orchid has drowned, and Marek says that they followed the list](./figures/twice.svg)
*Figure 2: Nobody was careless. Odalys can't tell "not watered" from "watered, but not ticked".*

His mother calls at that hour every Friday, and on all four Fridays of August it went the same way. An orchid hates wet feet. After eight cups instead of four it was dead.

Is the rule wrong? Turn it around and look: *first the tick, then the water.*

![Two pictures. Marek ticks the orchid, then his phone rings and he leaves without watering it. Odalys sees the tick and says that all is done. The orchid has had no water](./figures/dry.svg)
*Figure 3: Now the plant gets nothing, and the list says that all is well.*

That's worse. A plant without a tick gets another visit. A plant with a false tick is forgotten. So Ms. Haugen's order is the right one, with one honest addition: **each plant gets its water at least once.** Not "exactly once". The list can't promise that, because water and tick are two steps, and a phone can always ring in between.

<a id="id-02"></a>
## `ID-02` Line, Flag & Slip Number
<!-- The Idea |  | Three ways to make a second visit harmless -->
Nobody can stop phones from ringing. But the second visit can be made harmless. In September Ms. Haugen changes what the helpers do at a plant.

![Three pictures. The saucer has a line, and Odalys sees that the water is at the line. The pot holds a flag for August 7, so only the tick is missing. On the pot stands slip number 2, keep dry, and Marek throws away the old slip number 1, fill up](./figures/cures.svg)
*Figure 4: Three things that a second visitor can see at the plant itself, not at the list.*

- **The line.** "One cup more" becomes "fill the saucer up to the line". Do it once, do it five times: the water stands at the line. The words changed from *what to add* to *how it should be*.
- **The flag.** Some plants need a cup and have no saucer. Then a little paper flag goes into the pot, "August 7", with the same hand that pours the water. Whoever comes later sees the flag, leaves the water, and only makes up for the missing tick.
- **The number on the slip.** On each pot hangs a slip that says what the plant needs. The new orchid had slip No. 1, "fill up to the line". Its roots stayed too wet, so slip No. 2 says "keep dry". On a Thursday Marek finds an old No. 1 on the floor. If he obeys it, the saucer is full again. So slips have numbers, and a smaller number than the one on the pot goes into the bin. An order can come twice, and it can also come **late**.

<a id="id-03"></a>
## `ID-03` Row of Twenty
<!-- The Idea |  | How the habit of ticking decides how much is done twice -->
Walking to the list after each plant is tiring. One helper has an idea: water a whole row of twenty, then tick twenty lines at once. That saves nineteen walks.

Now the phone rings after the twelfth plant. There's no tick at all in this row, so twelve plants get a second cup. If it rings after the twentieth, all twenty do. **Whoever ticks after each plant repeats at most one. Whoever ticks after a row repeats up to a row.** With lines and flags in place, that costs a few minutes and no plant. Without them it's a dangerous habit.

<a id="id-04"></a>
## `ID-04` From Greenhouse to Web Shop
<!-- The Idea |  | The list, the water and the tick as programs -->
You buy a kettle in a web shop. The program that takes your order writes a line on a list: "order 7001, one kettle". Another program reads the list. It lowers the number of kettles in stock from 42 to 41, and ticks the line off. If its computer dies between these two steps, a second program takes over, finds the line without a tick, and lowers the number again. Now the shop believes that it has 40 kettles. In the warehouse stand 41, and one of them will never be sold.

![A list with three orders. 7000 has a tick, 7001 and 7002 have none. Program 1, in Marek's color, reads order 7001, lowers the stock of 42 kettles, and then ticks the line. Program 2, in Odalys's color, waits](./figures/programs.svg)
*Figure 5: The same greenhouse as programs. Arrow 2 is the water, arrow 3 is the tick, and a crash fits between them.*

The cures move over too. **The flag** is a note, "order 7001 is taken off", which is saved together with the new number 41. **The line** is a message that says "41 kettles are left" instead of "one less". **The number on the slip** is a counter in that message, "this is change number 9", so that an older one can be thrown away.

| Word | In the greenhouse | In plain words |
|---|---|---|
| **Event** | a line on the list | a message that says what happened: order 7001 was placed |
| **Log** | the list at the door | the place where events stand in line, and stay for days after they were read |
| **Work** | the water | what the program does because of the event |
| **Commit** | the tick | "I'm done up to here" |
| **Crash** | Marek runs home | the program stops in the middle, without a word |
| **At least once** | first the water, then the tick | nothing is lost, some things are done twice |
| **At most once** | first the tick, then the water | nothing is done twice, some things are lost |
| **Idempotent** | up to the line | doing it twice leaves the same result as doing it once |

**Where the picture stops being true.** A phone can also ring between the water and the flag. A database can do better: it saves the new number and the flag together, both or neither. That's the reason why the flag works so well in Level 3. And you can see that a pot is wet, but the number 40 looks as healthy as 41.

**Where you've met it.** The same mail twice, one minute apart. A chat message that appears twice after your train left the tunnel. A reminder for a bill that you've already paid: whoever sent it had no tick yet.

**In one breath**: do the work first and tick it off second, then nothing is ever forgotten. The price is that some work comes twice, because the tick can get lost. So build the work in such a way that twice is the same as once.

How often does it come twice in a real shop, and how does a program put a flag into a stock count?

# Level 2: How it works
The shop has grown. A million orders come in on a day, and each of them writes four events: placed, paid, packed, sent. One helper with a can is no longer enough, so four copies of the same program share the list. A few words first:

- **Service**: a program that runs all the time and does one job. Here it's the stock service: it keeps count of the kettles. A service that reads events and acts on them is called a **consumer**.
- **Record**: one event as it's stored in the log. Its **offset** is its place there: order 7001 stands at 900, order 7002 at 901.
- **Bookmark**: the offset from which reading goes on. The list with a tick per line has become a list with one bookmark, and everything before it counts as ticked. To move the bookmark is to **commit**.
- **Broker**: the server that keeps the log and the bookmarks. In this page's example it runs [Apache Kafka](../../brokers/apache-kafka/README.md), a widely used program for exactly this job.
- **Member**: one of the four running copies of the stock service. The log is cut into pieces, **partitions**, and each partition belongs to one member at a time ([Consumer Groups](../../messaging-models/consumer-groups/README.md)). Each partition has its own bookmark.
- **Poll**: the call with which a member fetches the next records.
- **Heartbeat**: a short "I'm alive" that a member sends to the broker every few seconds.
- **Database**: the program that stores the stock safely on disk, in tables. A **transaction** is a group of changes in one database that are saved together or not at all.
- **Deploy**: putting a new version of a program into use. The old copies are stopped, the new ones started.
- **ms** is a thousandth of a second. **GB** is a billion bytes.

![The shop sends events to the broker. There lie four partitions, each with its own bookmark. Each of the four members polls one partition, works in the same stock database, and commits to its partition](./figures/parts.svg)
*Figure 6: Four lists instead of one, and four helpers. Work goes to the right, the commit goes back to the left, and they arrive at two different systems.*

This is the normal way of an event:

1. **Event.** Member 1 polls and gets the record at 900: order 7001, one kettle.
2. **Work.** It opens a transaction, changes 42 to 41, and saves.
3. **Commit.** It tells the broker "go on at 901". If member 1 stops now, somebody else starts at 901, and that's right.

And if member 1 stops between 2 and 3, the bookmark still says 900. The next member gets order 7001 again.

## Reference consumer
| Parameter | Value | Origin |
|---|---|---|
| Events | 4 per order, 4 million a day = 46.3/s | set, calc |
| Group | 4 members, each gets 11.57 events/s | set, calc |
| Work | 20 ms per event. One event in four, "order placed", lowers a stock count | set |
| Commit | 5 ms, and the member waits for the answer | set |
| How busy a member is | 23 % with the work alone, 29 % with a commit after each event | calc |
| Stops | 2 crashes a day, and 1 deploy that stops all 4 members = 6 | set |
| A silent member is taken out | after 45 s without a heartbeat [[1]](#r1) | Kafka's default |
| A member that doesn't poll is taken out | after 5 minutes [[1]](#r1) | Kafka's default |
| Change of members after that | 1.5 s until the next member reads | set |
| One poll returns | up to 500 records [[1]](#r1) | Kafka's default |
| Flags | kept for 15 days | set |
| Size of a flag | about 100 bytes with its index: 100 to 113 with one million of them | measured with [`flags.sql`](flags.sql), PostgreSQL 17 |

**set** is a value chosen for this page, **calc** is computed here (by [`arithmetic.py`](arithmetic.py)). The Kafka values are those of version 4.4 and its Java client, with the default group protocol, `classic`.

<a id="cp-05"></a>
## `CP-05` Commit After Processing
<!-- Commit Order | The tick comes last | What the order of two lines decides, and what breaks the promise anyway -->
Ms. Haugen's rule is the order of two lines of code.

```python
for record in poll():
    lower_stock(record)          # the water
    commit(record.offset + 1)    # the tick
```

| Order | A stop between the lines | Name | Fits |
|---|---|---|---|
| work, commit | the work is done again | at least once | orders, payments, stock |
| commit, work | the work is never done | [at most once](../at-most-once-delivery/README.md) | the position of a taxi, which is outdated a second later |

Kafka's own client doesn't do it like that unless you say so. By default it moves the bookmark by itself, every 5 seconds [[1]](#r1). Two settings make the code above true. They have these names in Kafka's own client, the one for Java:

```properties
# commit yourself, after the work
enable.auto.commit=false
# no bookmark, or its record is deleted: stop with an error, and let a person decide
auto.offset.reset=none
```

The guarantee is easy to lose, also without touching the two lines:

- **The event never got onto the list.** The shop saves order 7001 in its database and dies before it sends the event. No consumer can repair that. The sender too has to repeat until the broker says "stored", and it has to remember what it still owes: [Transactional Outbox](../../transaction-protocols/transactional-outbox/README.md). And "stored" is only as good as the number of copies behind it. By default one server is enough. With three copies and `min.insync.replicas=2`, two of them have to confirm, and the order survives the loss of one [[4]](#r4).
- **Work that's handed on.** The automatic commit takes for granted that everything from one poll is done when you poll again. A program can do several things side by side, in so-called **threads**. If your loop only deals the records out to threads and polls again, the bookmark moves past work that has only begun. A crash now loses it [[2]](#r2). That's a tick for a plant that somebody has *promised* to water. The clients for Python and Go that are built on the library librdkafka go even further. They note a record as finished the moment they hand it to you, before you've done anything with it, unless `enable.auto.offset.store` is false. There, too, the setting `none` from above is called `error` [[3]](#r3).
- **An error that's caught and written to a file.** The loop goes on, the next commit covers the failed record too, and it's gone. Try it again, or put it aside in a [dead-letter queue](../dead-letter-queues/README.md), a separate list for events that nobody could handle, and only then commit.
- **A log that forgets.** Kafka keeps records for 7 days by default [[4]](#r4). If a service stands still for longer, the record at its bookmark is deleted. With the default `auto.offset.reset=latest` it then jumps to the *end* of the log and skips everything that's still there, without an error [[1]](#r1). That's why the setting above says `none`. A new group has no bookmark at all, so there a person sets the first one.

And the reverse: an event that kills the service each time comes back each time. In Kafka that goes on forever, so your code has to count the attempts. RabbitMQ's quorum queues count for you and give up after 20 failed deliveries by default. Then the message is deleted, if you haven't named a dead-letter queue [[5]](#r5).

<a id="cp-06"></a>
## `CP-06` Duplicate Sources
<!-- Commit Order |  | Four places where a copy is born, and who can see it -->
Marek's lost tick is only one of four ways. In all of them the work was done, the news of it didn't arrive, and the one who waited for the news can't tell that from "nothing happened". More messages don't help: a confirmation of the confirmation can get lost too, and that's the [Two Generals Problem](../../fundamental-limits/two-generals-problem/README.md).

| | What happens | What the consumer sees | What helps |
|---|---|---|---|
| **1. The sender repeats** | the broker stored order 7001, its "stored" got lost, the shop sends it again | two records with two offsets | Kafka's Java client numbers the records that it sends, so that its own repeats are stored once. That's on by default [[6]](#r6). With librdkafka you switch it on: `enable.idempotence=true` [[3]](#r3). A shop program that restarts and sends again gets a new record |
| **2. The commit is missing** | a member stops after the work | the same offset twice | nothing on the broker's side |
| **3. The member is too slow** | it works for longer than 5 minutes, and the broker gives its partition to another. RabbitMQ's quorum queues do the same with a message after 30 minutes without a "done" [[19]](#r19) | the same offset twice, **at the same time** | shorter batches, or a longer limit |
| **4. The queue forgets the "done"** | Amazon SQS, a queue that you rent, stores each message on several servers. In its standard queues, one of them may be out of reach while the message is deleted, and hand out its copy later [[7]](#r7) | the same message again, without any crash | nothing on the queue's side |

For all four, the last word is a consumer that can bear a copy. The third is the nasty one, because nobody has died:

```mermaid
sequenceDiagram
    participant B as Broker
    participant M1 as Member 1 (Marek)
    participant M2 as Member 2 (Odalys)
    participant S as Stock
    B->>M1: records 900 to 1399
    Note over M1: hangs for 6 minutes<br/>at order 7001
    Note over B: after 5 minutes:<br/>member 1 is out
    B->>M2: records 900 to 1399
    M2->>S: order 7001, minus 1
    M1->>S: order 7001, minus 1
    M1-xB: commit refused
```
*Figure 7: The broker refuses the slow member's commit. It can't refuse its work, because the stock isn't the broker's.*

Marek didn't run home. He's still standing at the orchid, can in hand, when Odalys begins. If he had only been slow, he would have finished some plants before, and she would do those again. So a check that says "is somebody else at work?" isn't enough. The protection has to stand where the work is saved.

<a id="cp-07"></a>
## `CP-07` Commit Interval
<!-- Commit Order |  | How many events a day are done twice, for each habit of ticking -->
How much is done twice depends on two things: how often a member stops, and how much it has done since its last tick. The answers differ by a factor of a thousand and more.

| Habit | Done, not ticked, at most | On average | Done twice a day, 6 stops | Per million events |
|---|---:|---:|---:|---:|
| **A** a commit after each poll. In calm hours a poll brings 1 record | 1 | 0.06 | 0.35 = one in three days | 0.09 |
| **B** automatic, every 5 s | 58 | 29 | 174 | 43 |
| **C** the code counts to 500 records, then commits | 500 | 250 | 1,500 | 375 |
| **D** a commit after each record, in calm hours | 1 | 0.06 | 0.35 | 0.09 |
| **D** if it worked off a pile of waiting records all day | 1 | 0.2 | 1.2 | 0.3 |
| A, B or C while it works off a **backlog**, a pile of waiting records | 500 | | up to 3,000 | up to 750 |

All values are **calc**. Two rows by hand:

- **A.** A stop before the work is saved does no harm, and neither does one after the tick. Only the 5 ms in between count. A member goes through them 11.57 times in each second, so they fill 11.57 × 5 ms = 58 ms of 1,000, or 5.8 % of all moments. 6 stops × 0.058 = 0.35 a day.
- **C.** 500 records are 500 / 11.57 = 43 s of traffic. A stop falls anywhere in this time, so on average half of the row is open: 250 × 6 = 1,500.

**What it costs.** With habit C and "minus 1", one event in four takes a kettle: 1,500 / 4 = 375 pieces a day vanish from the shop and stay in the warehouse. After a year that's 136,875 pieces, and no error was ever reported.

**A backlog makes A, B and C alike.** When records have piled up, each poll returns 500 of them, and habit A too ticks once per 500. B doesn't help either: the automatic commit happens inside the poll, and the next poll comes after 500 × 20 ms = 10 s of work. That's also when members die most easily, for example because 500 large records take more of the computer's memory than there is. Such a member starts again, takes the same 500, and dies again. Only D, the loop shown above, stays at 1: 5 of every 25 ms lie in the gap, so 0.2 per stop.

**What a rare tick buys.** Little, if the work is much longer than the tick:

| Records per commit | Speed at 20 ms of work | Speed at 0.1 ms of work |
|---:|---:|---:|
| 1 | 40/s | 196/s |
| 10 | 49/s | 1,667/s |
| 100 | 50/s | 6,667/s |
| 500 | 50/s | 9,091/s |
| 10,000 | 50/s | 9,950/s |

One cell by hand: 500 × 0.1 ms + 5 ms = 55 ms, and 500 / 0.055 s = 9,091/s. The stock service needs 11.57/s and gets 40/s with a tick after each record, so it has no reason to wait. For a stream of clicks with 0.1 ms each, 500 is sensible, and 10,000 buys another 9 % for twenty times as many copies. If you count, set a time limit too, or the last 499 records of a quiet night stay open until morning.

**A deploy doesn't have to count.** A member that's asked to stop can finish its record, commit, and leave the group. Then only the 2 crashes remain, and habit C falls from 1,500 to 500. The same care is due whenever a partition changes hands without anybody dying: a member joins or leaves, or partitions are added. This is called a **rebalance**. Before it gives a partition away, Kafka's client calls a function of yours, `onPartitionsRevoked` [[2]](#r2). Commit there what's done, or habit C repeats up to 500 records for each partition that moves. A member that was already taken out for being slow or silent can't commit any more: for that there's a second function, `onPartitionsLost`, and only the flag helps [[18]](#r18).

<a id="sc-08"></a>
## `SC-08` Safe Consumers
<!-- Safe Work | Twice is the same as once | Four ways to make a repeat harmless, and when to take which -->
The number of copies can be made small, never zero. So the work itself has to bear them. Go through this table from the top and take the first row that fits.

| | In the greenhouse | Fits when | Doesn't help against |
|---|---|---|---|
| **1. Say how it is** | fill up to the line | the service only copies a value that somebody else has counted: a price, an address, the stock shown on the product page | a late copy, so take row 2 too |
| **2. ... with a version** | the number on the slip | the same, and the owner of the value counts its changes | it's no use for "minus 1": a skipped instruction is lost |
| **3. Save the event's name with the work** | the flag | the work is a change in your own database: minus 1, a new line in a list | work outside of this database |
| **4. Send a name along** | "this is the cup for August 7" | the work happens at somebody else's: a payment, a parcel, a mail | a partner that ignores the name |

```sql
-- 1 and 2: the product page copies the stock. An old or repeated event changes 0 rows
INSERT INTO product_page (product, left_in_stock, version) VALUES ('kettle', 41, 9)
ON CONFLICT (product) DO UPDATE
   SET left_in_stock = excluded.left_in_stock, version = excluded.version
 WHERE product_page.version < excluded.version;

-- 3: the stock service itself counts. The table of flags stores each name only once
CREATE TABLE done (event text PRIMARY KEY, saved_at timestamptz NOT NULL DEFAULT now());

-- one statement: put in the flag, and take the kettle only if the flag is new
WITH new AS (
  INSERT INTO done (event) VALUES ('order 7001 placed') ON CONFLICT DO NOTHING RETURNING 1
), taken AS (
  UPDATE stock SET qty = qty - 1
   WHERE product = 'kettle' AND EXISTS (SELECT 1 FROM new) RETURNING 1
)
SELECT (SELECT count(*) FROM new) AS flag, (SELECT count(*) FROM taken) AS kettle;
```

The first statement writes the value if the product is new or the stored version is older, and otherwise nothing. The last one is flag and kettle in a single command, so that nobody can forget the "only if". "On conflict do nothing" means: if this name is already there, skip the insert. Its answer has three forms (tried on PostgreSQL 17):

| flag | kettle | What it means | What to do |
|---:|---:|---|---|
| 1 | 1 | new event, 42 becomes 41 | commit |
| 0 | 0 | a copy, the stock stays | commit |
| 1 | 0 | the flag is new, but the shop has no such product | **roll back**, or the event counts as done although nothing happened. Put it aside in a dead-letter queue |

`PRIMARY KEY` is the part that matters. It creates a **unique index**, a rule that the same name can't be stored twice. Without it there's never a conflict, and the flag is worthless.

Row 4 is [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md), with a page of its own. There's a fifth way: do nothing. If the work is "delete the old copy of this page from memory", a second time costs a moment. But decide it, and write it next to the code.

Both sides of the line now stand: the bookmark repeats, and the flag makes the repeat harmless. What exactly happens between Marek's crash and Odalys's first look, and why does the flag have to be in the same transaction?

# Level 3: Under the hood
Here everything happens again with times, bytes and real processes that are killed.

<a id="sm-09"></a>
## `SM-09` Lost Commit in Slow Motion
<!-- One Stop | From the kill to the wrong number | What each part knows, from the kill to the second delivery -->
Marek leaves at five, Odalys comes at half past six. In the computer these 90 minutes are 45 seconds, so two minutes there are one second here. Two services get the same events and die at the same moment. One only says "minus 1". The other saves a flag with it.

![Slow motion in eight steps. Member 1 does order 7001 and is killed before the commit. After 45 seconds the broker takes it out, member 2 gets order 7001 again. The stock without a flag ends at 39, the one with a flag at 40](./figures/slowmo.svg)
*Figure 8: The bookmark says 900 for 46.5 seconds, although the work was done after 20 ms. Times from [`timeline.py`](timeline.py).*

```text
$ python3 timeline.py
      ms  what happens                                   minus 1   with flag  flags       bookmark
       0  member 1 reads event 900, order 7001               42         42   -           900
      20  its work is saved in the database                  41         41   7001        900
      21  member 1 is killed, no commit was sent             41         41   7001        900
  45,000  45 s without a heartbeat: member 1 is out          41         41   7001        900
  46,500  member 2 has the partition, reads 900 again        41         41   7001        900
  46,520  the same work, a second time                       40         41   7001        900
  46,525  commit: the bookmark stands at 901                 40         41   7001        901
  46,550  order 7002 is done and committed                   39         40   7001 7002   902
```

- **21 ms.** Everything that will go wrong is decided here. The database is right, the bookmark is wrong, and nobody compares them.
- **45 s.** A killed process sends no goodbye, and Kafka waits for heartbeats. With one every 3 seconds, the last came up to 3 seconds before the kill, so the broker notices after 42 to 45 s. Meanwhile new orders of this partition wait. RabbitMQ is faster in this case: when a process dies, its connection closes, and the broker puts the message back at once [[8]](#r8). If the whole machine loses power, nobody closes the connection. Then RabbitMQ too has to notice that heartbeats are missing. The time limit that it suggests to its clients is 60 s [[17]](#r17).
- **46.5 s.** Member 2 reads the bookmark, and the bookmark says 900.
- **46,520 ms.** Without a flag the stock is wrong now. It isn't wrong enough for anybody to notice.

What if the kill had come at another moment? There are four to choose from:

| Killed ... | In the database | Bookmark | "minus 1" ends at | With a flag |
|---|---|---:|---:|---:|
| before the work | nothing | 900 | 40 | 40 |
| inside the transaction | nothing, it's rolled back | 900 | 40 | 40 |
| **between work and commit** | 41 | 900 | **39** | 40 |
| after the commit | 41 | 901 | 40 | 40 |

Three of four moments do no harm. That's why the mistake survives so many tests: you have to hit 5 ms. The program in [Build your own](#by-16) kills itself at all four and prints these two columns.

<a id="sm-10"></a>
## `SM-10` Processed ID in One Transaction
<!-- One Stop |  | Why the flag and the work must be saved together, and what a good flag is called -->
The flag is worth exactly as much as its bond with the work. The database saves a transaction with one last record in its own log. Before that record is on disk, neither the flag nor the 41 exists. After it, both do. There's no moment in between in which a kill could separate them.

Give the flag a transaction of its own, and the old gap is back:

| Order | A kill in the gap | Result |
|---|---|---|
| flag saved, then the work | the flag stands, the kettle was never taken | lost: 41 |
| work saved, then the flag | the kettle was taken, no flag | twice: 39 |

Four details decide whether it works in practice.

- **Two members at the same moment.** In Figure 7 both have order 7001 in their hands. "Look whether there's a flag, then insert it" fails, because both look before either has inserted. With the unique index the second `INSERT` waits until the first transaction ends. If that was rolled back, the second goes ahead. If it was saved, the second gets 0 rows, at least in PostgreSQL's default mode, Read Committed [[9]](#r9). In the stricter modes, Repeatable Read and Serializable, it gets an error instead ("could not serialize access"). Then run the whole transaction again, and it finds the flag. We tried both on PostgreSQL 17: 41 each time. [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md) plays this race through.
- **The name comes from the event, not from its transport.** "order 7001 placed" is the same in both copies when the sender repeats. The offset isn't: 900 and 904. A number that the broker gives (SQS's `MessageId`) isn't either. And "order 7001" alone is too short, because "order 7001 canceled" would find a flag and be thrown away.
- **Flags pile up.** They have to stay for as long as a copy can still arrive. For a log that's its whole memory, because somebody may set the bookmark back. And that memory is longer than the 7 days of `retention.ms`: Kafka deletes whole files, a file may stay open for another 7 days (`segment.ms`), and it goes only when its newest record is old enough [[4]](#r4). So a record can live for 14 days, and we keep flags for 15. The extra day is for a sender that repeats up to a day late: its copy is a new record, with 14 days of its own. The time runs from the moment the flag was saved, and that's never before the record was written. One event in four changes the stock: 1 million flags a day, 15 million in all, 1.5 GB at 100 bytes each (**calc**). A daily `DELETE FROM done WHERE saved_at < now() - interval '15 days'` clears them away.
- **What outlives the flags.** A dead-letter queue that's played back after a month, a sender that repeats after a week, or a log that's kept forever (`retention.ms=-1`): the flag is gone, and an event that was already done is done again. Either the flags stay for as long as the slowest of these ways, or somebody compares such events with the stock by hand before they're sent again. Setting the bookmark back to the start of the log is safe, as long as the times above hold. The [Transactional Inbox](../../transaction-protocols/transactional-inbox/README.md) is the table of flags, grown up.

And if the bookmark itself were in the database, in the same transaction as the stock? Then the kill can't separate them any more. The slow member of Figure 7 still can: it saves its old work and sets the bookmark to 901 a second time. So the bookmark is moved only from where this member found it, `UPDATE bookmark SET next = 901 WHERE next = 900`, and if that changes 0 rows, the whole transaction is rolled back, the kettle included. After that, a flag is needed only against the sender's repeats. That's one of the ways in [Exactly-Once Processing](../exactly-once-processing/README.md).

<a id="ld-11"></a>
## `LD-11` Late Duplicates & Version Checks
<!-- Late Copies | The old slip on the floor | Why a copy behind newer events does more harm than a repeat -->
A copy right behind its original is the easy case. The slip that Marek found on Thursday is the hard one. Order 7001 sells a kettle, so the stock service announces "41, version 9". Order 7002 sells the next: "40, version 10". Then the first message comes once more.

![Stairs of three services over three deliveries. All go from 42 to 41 to 40. At the late copy of order 7001, minus 1 falls to 39, is 41 jumps back to 41, and is 41 with version 9 stays at 40](./figures/late.svg)
*Figure 9: "Is 41" was safe against a repeat. Against a late copy it takes back somebody else's sale. Values from [`build/step3.py`](build/step3.py).*

The orange service would sell a kettle that isn't there. The green one compares first and leaves the old value out. In detail:

1. **Compare and write in one statement**, like the first one in [Safe Consumers](#sc-08). A `SELECT` before it leaves a gap in which another member writes version 10.
2. **Zero rows is a success**, here: the statement inserts a product that's missing, so 0 can only mean "old or repeated". Commit and go on. A service that takes it for an error tries again forever. With a bare `UPDATE`, 0 rows could also mean that there's no such product.
3. **Count the zero rows.** That's your real rate of copies, for free. Compare it with the table in [Commit Interval](#cp-07).
4. **The version comes from the owner of the value**, as a counter in the same row. A time isn't a version: two computers can give the newer change the older time ([Clock Skew & NTP](../../time-order/clock-skew-ntp/README.md)).
5. **A deleted row has no version.** If the kettle is taken out of the shop at version 11 and its row is gone, a late "41, version 9" may create it again. Keep a row that says "deleted, version 11" for as long as copies can come.

How late can a copy be?

| Where it comes from | How late | Do the newer events come again too? |
|---|---|---|
| a log that's read again from the bookmark | seconds to days | yes, in the same order. After an old 41 the 40 comes again, so the value heals by itself |
| a queue whose "done" got lost | as a rule after its time limit, 30 s by default in SQS. Its standard queues don't rule out an earlier copy [[10]](#r10). At most as long as the queue keeps messages | no. Nothing repairs the old value |
| a sender that repeats, a queue for second attempts | seconds to days | no |

So a log heals only what it plays again from the bookmark. A sender that repeats puts the old 41 *behind* the 40. And a slow member, as in Figure 7, can write its old 41 after the new member has written 40. Both stay wrong until the next kettle is sold. A copied value needs a version with a log too.

<a id="wi-12"></a>
## `WI-12` Delivery Counters
<!-- Late Copies |  | What a message says about its own past, and why that isn't enough -->
Some brokers write on the message that it has been handed out before. This is order 7001 as Amazon SQS gives it to the second worker:

```text
$ python3 message.py
{
  "MessageId": "219f8380-5770-4cc2-8c3e-5c715e145f5e",
  "ReceiptHandle": "AQEBaZ+j5qUo...",
  "MD5OfBody": "8c430058e8fc0126d55e32523e3be522",
  "Body": "{\"event\":\"order 7001 placed\",\"product\":\"kettle\",\"pieces\":1}",
  "Attributes": {
    "SentTimestamp": "1786114800000",
    "ApproximateFirstReceiveTimestamp": "1786114800012",
    "ApproximateReceiveCount": "2"
  }
}
```

The fields are those of the API reference [[11]](#r11), the values are ours, and the `ReceiptHandle` is shortened.

| Field | Says | Doesn't say |
|---|---|---|
| `MessageId` | which message this is, the same at each delivery | that the sender has sent the same event twice: then there are two messages with two IDs |
| `MD5OfBody` | a checksum of the body: did it arrive whole? | which event it is |
| `ApproximateReceiveCount` | how often it was handed out and not deleted: here twice | whether the first worker did its work before it fell silent. And it's *approximate*, says its name |
| `event` in the `Body` | the name for the flag, given by the sender | |

| System | What it tells | Read it as |
|---|---|---|
| Amazon SQS | a count | 5 and more: something is wrong with this message, not with the workers |
| RabbitMQ | `redelivered`: true or false [[8]](#r8). Its quorum queues also count the failed attempts in `x-delivery-count` [[5]](#r5) | true: *maybe* already done |
| Kafka, consumer group | nothing. `deliveryCount()` is filled only for share groups, Kafka's newer way of reading a topic like a queue [[12]](#r12) | the offset is all you have |

It's tempting to look for a flag only if `redelivered` is true. It saves a lookup and brings back the first of the four sources: a sender that repeats makes a *new* message, and that one says false. The counter is good for giving up after the tenth attempt. It's no proof that something is new.

<a id="me-13"></a>
## `ME-13` Random Kills, Measured
<!-- Measured | 180 kills | Whether the formula for repeats survives real processes -->
The table in [Commit Interval](#cp-07) says "on average half a row". Does a real process that's killed at a random moment agree? [`kills.py`](kills.py) starts one, lets it work, sends `kill -9` at a random moment, and compares what's done with what's ticked. Work takes 0.1 ms and a commit 5 ms, like the clicks above. Expected: a little more than half a row, because a member that's waiting for its commit has the whole row open.

```text
$ python3 kills.py
records per commit   kills   done twice per kill: mean   most   by formula   records/s by formula
                 1      40                         0.9      1          1.0                    196
                10      40                         9.2     10          9.1                  1,667
               100      40                        68.9    100         66.3                  6,667
               500      40                       238.4    500        272.3                  9,091
            10,000      20                     5,183.1  9,547      5,024.4                  9,950
```

One row by hand, 500 records: the work takes 50 ms, and 0 to 499 events are open, 249.5 on average. The commit takes 5 ms, and all 500 are open. So (50 × 249.5 + 5 × 500) / 55 = 272.3. With 40 kills a mean is off by some 10 %, so the measured column needn't hit it exactly. Measured on an Apple M1 Max with macOS. Work and commit are waiting loops, so the speeds in the last column are arithmetic and no benchmark of a broker.

![Two lines over the number of records per commit, both axes in steps of ten. The number of repeats rises without end, from 1 to 5,000. The speed rises to 50 times and is flat from about 500 on. Dots of the measurement lie on the first line](./figures/rows.svg)
*Figure 10: Up to about 10 records per commit, speed and copies grow together. From 500 on only the copies grow. Dots measured by `kills.py`, lines computed.*

- **Look at the first row**: about one repeat per kill. With 0.1 ms of work and 5 ms of commit, a member spends 98 % of its time in the gap. The same habit cost the stock service 0.06, because it's mostly idle. "A commit after each record" limits the damage to one, it doesn't make it rare.
- **Most isn't mean.** With 10,000 records the unluckiest of 20 kills repeated 9,547. Whoever plans the work after a crash plans with the whole row.

<a id="rc-14"></a>
## `RC-14` SourceLair's 87 Mails, 2015
<!-- Real Cases | What it did to others | How one reminder became 87, with no crash needed -->
**What people saw.** SourceLair, an editor for programs that runs in the browser, sends each new user a mail four days after they sign up. In April 2015 it reported that several users had received this mail many times. The most that one user got was 87 [[13]](#r13).

**What happened inside.** The mail was a task in Celery, a Python library that hands tasks to workers. SourceLair had recently moved the queue behind it to Redis. The task was handed out at sign-up with the note "in 96 hours", and a worker held it until then. With Redis, Celery waits for a "done" for a set time, 1 hour by default [[14]](#r14). Then it gives the task to another worker. Each hour, one more copy was waiting for the same moment.

![Stairs that climb from 1 to 96 copies over 96 hours. After a day there are 25. A dashed line at hour 96 says that all are due](./figures/sourcelair.svg)
*Figure 11: This needs no crash. The "done" simply couldn't come within an hour. Computed by [`build/ex3.py`](build/ex3.py) for a deadline of 1 h.*

**The cause** is number 3 of the [four sources](#cp-06), stretched to four days: a deadline of 1 hour for work that takes 96. The company names a theoretical limit of 95 mails: one more copy after each of the hours 1 to 95. Our own count is 96, because it includes the first hand-out at hour 0. The 87 lie below both. Its frequent deploys kept the number down, it writes, because the duplicates were "rescheduled only once after each deployment". The 87 came on a weekend, when, as we read it, nobody deployed.

**What was changed.** It canceled the waiting mails, and replaced the 96-hour tasks by one job a day that looks up who signed up four days ago. A limit on mails per user was an idea for later. How many users were hit isn't in the report.

**What to take from it.** The guarantee worked as described: Celery's manual says today that such a task is executed "again, and again in a loop", and advises against long delays of this kind [[14]](#r14). A longer deadline isn't a clean cure either, because then a task whose worker has died lies there for just as long. A flag needs care here: all copies woke up in the same hour, so each would have to insert its flag *before* it sends, and a crash after that loses the mail. For a reminder that's the better choice: one lost mail is cheaper than 87.

*In the greenhouse: Marek promises to water on Tuesday. Every hour somebody else reads the line without a tick and promises the same. On Tuesday they all come.*

<a id="rc-15"></a>
## `RC-15` Mailgun's Restarted Senders, 2013
<!-- Real Cases |  | How a rescue script sent mails a second time -->
**What people saw.** Mailgun sends mails for other companies. On September 18, 2013, from about 20:40 to 04:40 UTC, mails were late by a lot, and a small number of customers had some of theirs sent twice [[15]](#r15).

**What happened inside.** A sudden rise in messages set off a bug that flooded the company's database cluster with unnecessary requests. The programs that deliver the mails became slow. Watchdog scripts, made for such emergencies, killed the slow programs and started them again. The company also restarted several processes itself, and that too doubled mails in some cases.

**The cause of the copies**, in the company's words: some messages "were sent but not marked as delivered in our system and were retried after the process restarted". That's row three of the four moments.

```mermaid
sequenceDiagram
    participant W as Watchdog
    participant D as Delivery program
    participant R as Receiver's mail server
    D->>R: mail
    Note over D: slow, "delivered"<br/>isn't saved yet
    W-xD: kill
    W->>D: start again
    Note over D: no tick<br/>at this mail
    D->>R: the same mail
```
*Figure 12: The missing tick at Mailgun. The order of the steps follows the report, which gives no times for them.*

**What was changed.** The bug was fixed. A more robust storage and routing was announced as work in progress. The report doesn't say how many mails were doubled, or whether the watchdog changed.

**What to take from it.** Our reading: where a program is slow, it also spends more time between the work and the tick, and there the kills hit. So copies come in bursts, on the worst day, and a watchdog adds to them. It should ask a program to finish first and kill it only after that. A mail that has left can't be rolled back, so no transaction covers it. A third case, in which a balance couldn't be saved and credit cards were charged again and again, is Twilio's of 2013, told in [Design a Communications API](../../../system-design/infrastructure-platform-problems/design-a-communications-api/README.md).

*In the greenhouse: the list is stuck behind a jammed door. Ticks come late, and a well-meaning caretaker sends slow helpers home and calls new ones, who see a line without a tick.*

# Build your own
A log, a bookmark, a stock, and a service that dies on command. Python 3.9 or later on macOS or Linux is enough. (Windows has no `SIGKILL`: use the Linux inside it, WSL.) The log is a list in the program, the bookmark is a file, and the stock is a small SQLite database, a database in a single file that comes with Python. So work and tick lie in two places, as in real life.

<a id="by-16"></a>
## `BY-16` Service That Dies on Command
<!-- Build Your Own | Six steps | From the lost tick to a flag that survives every kill -->
Make a folder, save each step in it under its name (`step0.py`, `step1.py` and so on), and start it there, for example with `python3 step1.py`. From step 2 on, each uses the ones before it.

**Step 0: the gap in a few lines.** No files, no database, and the crash is only an exception.

```python
# Step 0: a list, a bookmark and a stock. The crash is an exception between the work and the tick.
log = [7001, 7002]
shop = {"bookmark": 0, "kettles": 42}

def member(dies_at=None):
    for order in log[shop["bookmark"]:]:
        shop["kettles"] -= 1                         # the work
        if order == dies_at:
            raise RuntimeError(f"dead after the work for {order}")
        shop["bookmark"] += 1                        # the tick

try:
    member(dies_at=7001)
except RuntimeError as crash:
    print(crash, shop)
member()                                             # somebody else goes on at the bookmark
print("two orders later:", shop)
```

```text
$ python3 step0.py
dead after the work for 7001 {'bookmark': 0, 'kettles': 41}
two orders later: {'bookmark': 2, 'kettles': 39}
```

Two orders, and three kettles are gone. The rest of this section makes each piece real, and then repairs it.

**Step 1: real processes.** `Service` works first and ticks second, `TickFirst` the other way around. A running program is called a **process**. `play` starts each member as a process of its own, because it has to die alone. At the chosen moment it sends itself the signal `SIGKILL`, known as `kill -9`: the operating system ends it on the spot, and it can't save or say anything more.

```python
# Step 1: a log, a bookmark, a stock, and a service that can die at a chosen moment.
import os, signal, sqlite3, subprocess, sys, tempfile

LOG = [(900, 7001), (901, 7002)]                     # offset, order. Each order takes one kettle

class Service:
    def __init__(self, folder, name="member", dies=""):
        self.path, self.name, self.dies = os.path.join(folder, "bookmark"), name, dies
        self.db = sqlite3.connect(os.path.join(folder, "shop.db"), isolation_level=None)
        self.db.execute("CREATE TABLE IF NOT EXISTS stock (product TEXT PRIMARY KEY, qty INT)")
        self.db.execute("INSERT OR IGNORE INTO stock VALUES ('kettle', 42)")

    def here(self, order, moment):                   # kill -9, if this is the chosen moment
        if self.dies == f"{order}:{moment}":
            print(f"  {self.name}: killed at {order}, moment '{moment}'", flush=True)
            os.kill(os.getpid(), signal.SIGKILL)

    def bookmark(self, offset=None):                 # a file of its own: not in the shop's database
        if offset is not None:
            with open(self.path + ".new", "w") as f:
                f.write(str(offset))
            os.replace(self.path + ".new", self.path)
        return int(open(self.path).read()) if os.path.exists(self.path) else LOG[0][0]

    def stock(self):
        return self.db.execute("SELECT qty FROM stock").fetchone()[0]

    def work(self, offset, order):
        self.db.execute("BEGIN IMMEDIATE")
        self.db.execute("UPDATE stock SET qty = qty - 1 WHERE product = 'kettle'")
        self.here(order, "inside")
        self.db.execute("COMMIT")

    def run(self):
        start = self.bookmark()
        for offset, order in LOG:
            if offset >= start:
                self.here(order, "before")
                self.work(offset, order)             # first the work ...
                print(f"  {self.name}: order {order} done, stock {self.stock()}", flush=True)
                self.here(order, "between")
                self.bookmark(offset + 1)            # ... then the tick
                self.here(order, "after")

class TickFirst(Service):
    def run(self):
        start = self.bookmark()
        for offset, order in LOG:
            if offset >= start:
                self.bookmark(offset + 1)            # first the tick, then the work
                self.here(order, "between")
                self.work(offset, order)
                print(f"  {self.name}: order {order} done, stock {self.stock()}", flush=True)

def play(service, dies="", show=True):
    """Member 1 runs as a process of its own and is killed. Member 2 goes on at the bookmark."""
    with tempfile.TemporaryDirectory() as folder:
        for name, moment in (("member 1", dies), ("member 2", "")):
            out = subprocess.run([sys.executable, sys.argv[0], "member", service.__name__, folder, name, moment],
                                 capture_output=True, text=True, timeout=20)
            if out.returncode not in (0, -signal.SIGKILL):
                raise SystemExit(out.stderr)
            if show:
                print(out.stdout, end="")
        return service(folder).stock()

def main(names, story):
    if sys.argv[1:2] == ["member"]:
        kind, folder, name, dies = sys.argv[2:6]
        names[kind](folder, name, dies).run()
    else:
        story()

def story():
    for service in (Service, TickFirst):
        print(f"{service.__name__}, killed between the two lines")
        print("  42 kettles, 2 orders, so 40 is right. The stock says", play(service, "7001:between"))

if __name__ == "__main__":
    main(globals(), story)
```

```text
$ python3 step1.py
Service, killed between the two lines
  member 1: order 7001 done, stock 41
  member 1: killed at 7001, moment 'between'
  member 2: order 7001 done, stock 40
  member 2: order 7002 done, stock 39
  42 kettles, 2 orders, so 40 is right. The stock says 39
TickFirst, killed between the two lines
  member 1: killed at 7001, moment 'between'
  member 2: order 7002 done, stock 41
  42 kettles, 2 orders, so 40 is right. The stock says 41
```

Marek and Odalys, twice: the first run ends at 39, one kettle too few. The second ends at 41, one sale forgotten.

**Step 2: the flag.** The name of the event is saved in the same transaction as the work.

```python
# Step 2: the flag. The event's name is saved in the same transaction as the work.
from step1 import *

class Flagged(Service):
    def __init__(self, *args):
        super().__init__(*args)
        self.db.execute("CREATE TABLE IF NOT EXISTS done (event TEXT PRIMARY KEY)")

    def work(self, offset, order):
        self.db.execute("BEGIN IMMEDIATE")
        new = self.db.execute("INSERT INTO done VALUES (?) ON CONFLICT DO NOTHING", (f"order {order} placed",)).rowcount
        if new:                                      # 0 = the flag is already in the pot
            self.db.execute("UPDATE stock SET qty = qty - 1 WHERE product = 'kettle'")
        self.here(order, "inside")
        self.db.execute("COMMIT")

def story():
    print("Flagged, killed between the two lines")
    print("  42 kettles, 2 orders, so 40 is right. The stock says", play(Flagged, "7001:between"))
    print("\nkilled at 7001 ...   Service   Flagged")
    for moment in ("before", "inside", "between", "after"):
        print(f"  {moment:17}{play(Service, '7001:' + moment, show=False):8}{play(Flagged, '7001:' + moment, show=False):10}")

if __name__ == "__main__":
    main(globals(), story)
```

```text
$ python3 step2.py
Flagged, killed between the two lines
  member 1: order 7001 done, stock 41
  member 1: killed at 7001, moment 'between'
  member 2: order 7001 done, stock 41
  member 2: order 7002 done, stock 40
  42 kettles, 2 orders, so 40 is right. The stock says 40

killed at 7001 ...   Service   Flagged
  before                 40        40
  inside                 40        40
  between                39        40
  after                  40        40
```

Member 2 did order 7001 again and changed nothing. The small table is the one from [Lost Commit in Slow Motion](#sm-09).

**Step 3: the line and the number.** Now a service that copies the stock for the product page. `feed` hands it the events in any sequence, so a copy can come late.

```python
# Step 3: the line on the saucer. The product page copies a number that the stock service has counted.
from step2 import *

SAYS = {7001: (41, 9), 7002: (40, 10)}               # what the stock service announces: pieces left, version

class State(Service):                                # "it is 41"
    def work(self, offset, order):
        self.db.execute("UPDATE stock SET qty = ?", (SAYS[order][0],))

class Versioned(Service):                            # "it is 41 as of version 9"
    def __init__(self, *args):
        super().__init__(*args)
        self.db.execute("CREATE TABLE IF NOT EXISTS seen (product TEXT PRIMARY KEY, version INT)")
        self.db.execute("INSERT OR IGNORE INTO seen VALUES ('kettle', 8)")

    def work(self, offset, order):
        left, version = SAYS[order]
        self.db.execute("BEGIN IMMEDIATE")
        newer = self.db.execute("UPDATE seen SET version = ? WHERE version < ?", (version, version)).rowcount
        if newer:                                    # 0 = an old slip
            self.db.execute("UPDATE stock SET qty = ?", (left,))
        self.here(order, "inside")
        self.db.execute("COMMIT")

def feed(service, orders):
    """Hand these orders to one member, in this sequence, and note the stock after each."""
    with tempfile.TemporaryDirectory() as folder:
        member, stocks = service(folder), []
        for order in orders:
            member.work(None, order)
            stocks.append(member.stock())
        member.db.close()
        return stocks

def story():
    print("            7001  7002  7001 again, late")
    for service in (Service, State, Versioned):
        print(f"{service.__name__:10}" + "".join(f"{stock:6}" for stock in feed(service, (7001, 7002, 7001))))

if __name__ == "__main__":
    main(globals(), story)
```

```text
$ python3 step3.py
            7001  7002  7001 again, late
Service       41    40    39
State         41    40    41
Versioned     41    40    40
```

The last column is Figure 9.

**Step 4: a row of twenty.** Forty orders, and a tick after 1, 5 or 20 of them.

```python
# Step 4: a tick after a whole row. How many plants are watered twice?
import step1
from step1 import *

step1.LOG[:] = [(900 + i, 7001 + i) for i in range(40)]   # forty orders now

class Row(Service):
    size = 1
    def run(self):
        start = self.bookmark()
        for offset, order in LOG:
            if offset >= start:
                self.work(offset, order)
                self.here(order, "between")
                if (offset + 1 - LOG[0][0]) % self.size == 0:
                    self.bookmark(offset + 1)

class Row5(Row): size = 5
class Row20(Row): size = 20

def story():
    print("a tick after ...   killed at 7032   killed at 7040")
    for service in (Row, Row5, Row20):
        twice = [2 - play(service, f"{order}:between", show=False) for order in (7032, 7040)]   # 42 - 40 = 2 is right
        print(f"{service.size:3} orders      {twice[0]:6} twice {twice[1]:9} twice")

if __name__ == "__main__":
    main(globals(), story)
```

```text
$ python3 step4.py
a tick after ...   killed at 7032   killed at 7040
  1 orders           1 twice         1 twice
  5 orders           2 twice         5 twice
 20 orders          12 twice        20 twice
```

7032 is the twelfth plant of the second row, 7040 is the last. In the row of twenty, 12 and 20 orders are done twice, as in the greenhouse.

**Step 5: the test.** Copies are rare, so a service that can't bear them passes every ordinary test. This one sends each event twice on purpose, before a crash does.

```python
# Step 5: the test. Every service gets each event twice, late, and with a kill at each moment.
from step3 import *

RIGHT = 40                                           # 42 kettles, two orders. Typed by hand, not computed
RUNS = {"once": (7001, 7002), "in a row": (7001, 7001, 7002, 7002), "all again": (7001, 7002, 7001, 7002), "old one": (7001, 7002, 7001)}
MOMENTS = ("before", "inside", "between", "after")

def test(*services):
    print(" " * 12 + "".join(f"{name:>11}" for name in RUNS) + "     killed")
    for service in services:
        ends = [feed(service, orders)[-1] for orders in RUNS.values()]
        kills = {play(service, f"7001:{moment}", show=False) for moment in MOMENTS}
        ends.append(min(kills, key=lambda stock: (stock == RIGHT, stock)))        # the wrong one, if there is one
        print(f"{service.__name__:12}" + "".join(f"{stock:7} {'ok ' if stock == RIGHT else 'BAD'}" for stock in ends))

if __name__ == "__main__":
    main(globals(), lambda: test(Service, State, Versioned, Flagged))
```

```text
$ python3 step5.py
                   once   in a row  all again    old one     killed
Service          40 ok      38 BAD     38 BAD     39 BAD     39 BAD
State            40 ok      40 ok      40 ok      41 BAD     40 ok
Versioned        40 ok      40 ok      40 ok      40 ok      40 ok
Flagged          40 ok      40 ok      40 ok      40 ok      40 ok
```

- **"old one" is the run that's usually missing.** "All again" doesn't replace it, because the second 7002 repairs the damage: `State` passes there and fails here.
- **Compare everything that the service touches**: tables, mails, and the events that it sends on.
- **The 40 is typed by hand.** If the test computed it with the service's own code, it would be wrong together with it.

<a id="by-17"></a>
## `BY-17` Break It
<!-- Build Your Own |  | What a flag in a transaction of its own is worth -->
Take the flag out of the transaction. Save this as `break1.py`. `FlagBefore` saves it before the work, `FlagAfter` after it. Both still have the flag, the unique name and the check.

```python
# Break it: the flag gets a transaction of its own, once before the work and once after it.
from step5 import *

class FlagBefore(Flagged):
    def work(self, offset, order):
        if self.db.execute("INSERT INTO done VALUES (?) ON CONFLICT DO NOTHING", (f"order {order} placed",)).rowcount:
            self.here(order, "inside")
            self.db.execute("UPDATE stock SET qty = qty - 1 WHERE product = 'kettle'")

class FlagAfter(Flagged):
    def work(self, offset, order):
        if not self.db.execute("SELECT 1 FROM done WHERE event = ?", (f"order {order} placed",)).fetchone():
            self.db.execute("UPDATE stock SET qty = qty - 1 WHERE product = 'kettle'")
            self.here(order, "inside")
            self.db.execute("INSERT INTO done VALUES (?)", (f"order {order} placed",))

if __name__ == "__main__":
    main(globals(), lambda: test(FlagBefore, FlagAfter))
```

```text
$ python3 break1.py
                   once   in a row  all again    old one     killed
FlagBefore       40 ok      40 ok      40 ok      40 ok      41 BAD
FlagAfter        40 ok      40 ok      40 ok      40 ok      39 BAD
```

Four green columns, and both are broken. No sequence of copies finds this mistake. A kill at the right moment does, and that's the reason for the last column of the test. `FlagAfter` has a second hole that even this test doesn't show: exercise 4.

<a id="by-18"></a>
## `BY-18` Exercises
<!-- Build Your Own |  | Four questions with answers that ran -->
**1. A version for "minus 1".** Somebody wants to do without the table of flags and writes: "do the minus 1 only if the event's version is newer than the last one". Orders 7001 and 7002 arrive in the wrong sequence. What's the stock?

<details><summary>Answer</summary>

`ex1.py`:

```python
# Exercise 1: "minus 1" with a version check. The two orders arrive in the wrong sequence.
from step5 import *

class MinusVersion(Versioned):
    def work(self, offset, order):
        version = SAYS[order][1]
        if self.db.execute("UPDATE seen SET version = ? WHERE version < ?", (version, version)).rowcount:
            self.db.execute("UPDATE stock SET qty = qty - 1")

if __name__ == "__main__":
    for service in (MinusVersion, Flagged):
        print(f"{service.__name__:13} 7001, 7002: {feed(service, (7001, 7002))[-1]}   7002, 7001: {feed(service, (7002, 7001))[-1]}")
```

```text
$ python3 ex1.py
MinusVersion  7001, 7002: 40   7002, 7001: 41
Flagged       7001, 7002: 40   7002, 7001: 40
```

41: a sale is lost. Version 9 comes after version 10 and is thrown away, although its kettle was never taken. An old *state* may be skipped, because the newer one contains it. An old *instruction* may not. Here the flag is the right tool, and it doesn't care about the sequence.
</details>

**2. A short memory.** To save space, the service keeps only the last three flags. When does a copy get through?

<details><summary>Answer</summary>

`ex2.py`:

```python
# Exercise 2: only the last three flags are kept. A copy comes after two, three and four other orders.
from step5 import *

class ShortMemory(Flagged):
    keep = 3
    def work(self, offset, order):
        super().work(offset, order)
        self.db.execute("DELETE FROM done WHERE rowid NOT IN (SELECT rowid FROM done ORDER BY rowid DESC LIMIT ?)", (self.keep,))

if __name__ == "__main__":
    for others in (1, 2, 3, 4):
        orders = [7001] + [7002 + i for i in range(others)]
        for service in (ShortMemory, Flagged):
            wrong = 42 - len(orders) - feed(service, orders + [7001])[-1]
            print(f"{service.__name__:12} copy {others} orders later: {'taken off twice' if wrong else 'ignored'}")
```

```text
$ python3 ex2.py
ShortMemory  copy 1 orders later: ignored
Flagged      copy 1 orders later: ignored
ShortMemory  copy 2 orders later: ignored
Flagged      copy 2 orders later: ignored
ShortMemory  copy 3 orders later: taken off twice
Flagged      copy 3 orders later: ignored
ShortMemory  copy 4 orders later: taken off twice
Flagged      copy 4 orders later: ignored
```

As soon as three other orders have come in between. Real systems have the same edge, measured in time: the FIFO queues of SQS, which keep messages in the sequence in which they came, recognize a sender's repeat for 5 minutes [[16]](#r16), and a sender that comes back after 6 gets through. The memory has to be longer than the longest delay of a copy, as computed in [Processed ID in One Transaction](#sm-10).
</details>

**3. SourceLair in ten lines.** A mail is due in 96 hours. How many go out if the queue waits 1, 12, 48 or 97 hours for a "done"? And what's the price of 97?

<details><summary>Answer</summary>

`ex3.py`:

```python
# Exercise 3: a mail that should go out in 96 hours lies in a queue that waits 1 hour for "done".
def mails(wait, patience):
    """A worker takes the task and holds it until its time has come. It says "done" only when it starts to send."""
    holders, hour = 1, patience
    while hour < wait:                               # no "done" yet, so the queue hands out one more copy
        holders, hour = holders + 1, hour + patience
    return holders                                   # each holder sends a mail at hour 96

if __name__ == "__main__":
    for patience in (1, 12, 48, 97):
        print(f"deadline {patience:2} h: {mails(96, patience):2} mails, and the work of a dead worker lies for up to {patience} h")
```

```text
$ python3 ex3.py
deadline  1 h: 96 mails, and the work of a dead worker lies for up to 1 h
deadline 12 h:  8 mails, and the work of a dead worker lies for up to 12 h
deadline 48 h:  2 mails, and the work of a dead worker lies for up to 48 h
deadline 97 h:  1 mails, and the work of a dead worker lies for up to 97 h
```

96 hand-outs at 1 hour, the first one included. At 97 it's one mail, at the price named in [the case](#rc-14): the task of a dead worker lies there for four days. A deadline says how long the work takes. Waiting isn't work, so it doesn't belong into the hands of a worker. A table with a due date and a job that looks into it needs neither.
</details>

**4. Two helpers at one plant.** Nobody is killed. Member 1 is slow, and member 2 gets order 7001 while member 1 is in the middle of it. Which of the three flags holds?

<details><summary>Answer</summary>

`ex4.py`:

```python
# Exercise 4: member 2 gets order 7001 while member 1 is still at work on it. Nobody is killed.
import threading
from break1 import *

def both(service):
    with tempfile.TemporaryDirectory() as folder:
        member1, others = service(folder, "member 1"), []
        def here(order, moment):                     # member 1 is in the middle: now member 2 begins
            if moment == "inside" and not others:
                others.append(threading.Thread(target=lambda: service(folder, "member 2").work(900, order)))
                others[0].start()
                others[0].join(1)                    # it either finishes, or it has to wait for member 1
        member1.here, error = here, "no error"
        try:
            member1.work(900, 7001)
        except sqlite3.IntegrityError as e:
            error = f"member 1 stops: {e}"
        others[0].join()
        return member1.stock(), error

if __name__ == "__main__":
    for service in (FlagBefore, FlagAfter, Flagged):
        print(f"{service.__name__:11} one order, 41 is right: {both(service)}")
```

```text
$ python3 ex4.py
FlagBefore  one order, 41 is right: (41, 'no error')
FlagAfter   one order, 41 is right: (40, 'member 1 stops: UNIQUE constraint failed: done.event')
Flagged     one order, 41 is right: (41, 'no error')
```

`FlagAfter` looked before the other had put in its flag, so both took a kettle, and the unique index complains only after the harm is done. `FlagBefore` gets this one right, and loses a sale when it's killed. Only `Flagged` bears both: member 2 has to wait until member 1's transaction ends, and then finds the flag.
</details>

The page's other programs print its tables: `python3 arithmetic.py`, `python3 timeline.py`, `python3 message.py`, and `python3 kills.py`, which needs half a minute. `flags.sql` holds the statements for PostgreSQL.

# Reference
To look something up, or to win an argument at the coffee machine.

<a id="rf-19"></a>
## `RF-19` What People Get Wrong
<!-- Reference | Look it up | Seven sentences that sound right -->
| People say | In fact |
|---|---|
| "We've never had a duplicate" | Nobody counted. With "minus 1" the only trace is a number that's a little too small. Count the flags that were already there |
| "Then we'll commit first" | Then a stop loses the event, and nothing shows it |
| "At least once means it can't get lost" | It can: when the event never reached the log, when an error is swallowed, when the commit runs ahead of the work, when the log's memory ends, when a queue gives up after 20 attempts, when the only server with a copy breaks |
| "The broker guarantees exactly once" | It can store a record once and hand it out carefully. What your service does with a mail or a foreign database isn't the broker's to guarantee |
| "Our update is absolute, so it's idempotent" | Against a repeat, yes. Against a late copy it needs a version |
| "We check `redelivered`" | It says "maybe seen before". When the sender repeats, it says false |
| "A smaller batch solves it" | It makes the copies fewer. The last one stays |

<a id="rf-20"></a>
## `RF-20` Glossary
<!-- Reference |  | The words of this page in one line each -->
Event, log, commit, crash, at least once, at most once and idempotent stand in the table of [From Greenhouse to Web Shop](#id-04).

| Term | Meaning | In the greenhouse |
|---|---|---|
| Commit interval | how much is done between two commits | plant by plant, or a row of twenty |
| Duplicate | the same event, delivered or stored again | the second visit |
| Late duplicate | a copy that arrives behind newer events | the old slip on the floor |
| Processed ID | the event's name, saved with the work | the flag |
| Version check | write only if the stored version is older | the number on the slip |
| Heartbeat, session timeout | "I'm alive", and how long the broker waits for the next one | half past six |

<a id="rf-21"></a>
## `RF-21` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Apache Kafka 4.4 documentation, Consumer Configs: `session.timeout.ms`, `heartbeat.interval.ms`, `max.poll.interval.ms`, `max.poll.records`, `enable.auto.commit`, `auto.commit.interval.ms` [link](https://kafka.apache.org/44/configuration/consumer-configs/) | `read` |
| <a id="r2"></a>2 | Apache Kafka 4.4 API documentation, KafkaConsumer, automatic and manual offset control [link](https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html) | `read` |
| <a id="r3"></a>3 | librdkafka 2.16.0, CONFIGURATION.md: `enable.auto.offset.store`, `auto.offset.reset`, `enable.idempotence` [link](https://raw.githubusercontent.com/confluentinc/librdkafka/v2.16.0/CONFIGURATION.md) | `read` |
| <a id="r4"></a>4 | Apache Kafka 4.4 documentation, Topic Configs: `retention.ms`, `segment.ms`, `min.insync.replicas` [link](https://kafka.apache.org/44/configuration/topic-configs/) | `read` |
| <a id="r5"></a>5 | RabbitMQ documentation, Quorum Queues, read in December 2026 [link](https://www.rabbitmq.com/docs/quorum-queues) | `read` |
| <a id="r6"></a>6 | Apache Kafka 4.4 documentation, Producer Configs: `enable.idempotence` [link](https://kafka.apache.org/44/configuration/producer-configs/) | `read` |
| <a id="r7"></a>7 | Amazon SQS Developer Guide, At-least-once delivery, read in December 2026 [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html) | `read` |
| <a id="r8"></a>8 | RabbitMQ documentation, Consumer Acknowledgements and Publisher Confirms, read in December 2026 [link](https://www.rabbitmq.com/docs/confirms) | `read` |
| <a id="r9"></a>9 | PostgreSQL 17 documentation, 13.2 Transaction Isolation [link](https://www.postgresql.org/docs/17/transaction-iso.html) | `read` |
| <a id="r10"></a>10 | Amazon SQS Developer Guide, Visibility timeout, read in December 2026 [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html) | `read` |
| <a id="r11"></a>11 | Amazon SQS API Reference, ReceiveMessage, read in December 2026 [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_ReceiveMessage.html) | `read` |
| <a id="r12"></a>12 | Apache Kafka 4.4 API documentation, ConsumerRecord [link](https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/ConsumerRecord.html) | `read` |
| <a id="r13"></a>13 | SourceLair, "Post-mortem: Why several users got spammed with emails", April 14, 2015 [link](https://www.sourcelair.com/blog/articles/66/post-mortem-why-several-users-got-spammed-with-emails) | `read` |
| <a id="r14"></a>14 | Celery 5.7 documentation, Using Redis: visibility timeout and caveats [link](https://docs.celeryq.dev/en/stable/getting-started/backends-and-brokers/redis.html) | `read` |
| <a id="r15"></a>15 | Mailgun, "What Happened Yesterday And What We Are Doing About It", reported on September 19, 2013 [link](https://www.mailgun.com/?p=4687) | `read` |
| <a id="r16"></a>16 | Amazon SQS Developer Guide, Using the message deduplication ID, read in December 2026 [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/using-messagededuplicationid-property.html) | `read` |
| <a id="r17"></a>17 | RabbitMQ 4.4 documentation, Detecting Dead TCP Connections with Heartbeats, read in December 2026 [link](https://www.rabbitmq.com/docs/heartbeats) | `read` |
| <a id="r18"></a>18 | Apache Kafka 4.4 API documentation, ConsumerRebalanceListener [link](https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/ConsumerRebalanceListener.html) | `read` |
| <a id="r19"></a>19 | RabbitMQ 4.4 documentation, Consumers: Delivery Acknowledgement Timeout (since 4.3 for quorum queues only), read in December 2026 [link](https://www.rabbitmq.com/docs/consumers) | `read` |
