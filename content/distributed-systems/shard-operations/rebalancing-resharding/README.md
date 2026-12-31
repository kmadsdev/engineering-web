<!-- AD-08.64 | deep | L -->
# Rebalancing & Resharding
`AD-08.64` [Distributed Systems](../../README.md) › Sharding › Shard Operations · about 80 minutes

A database that lies on sixteen computers grows, and one day it has to lie on thirty-two. Nobody may notice: people go on paying, writing and buying while a trillion bytes change their place. Copying them is easy. What somebody changes while you copy is the whole problem. After this page you can move a piece of data between two servers without losing a write, say what happens if the program that moves it dies at any step, compute how long it takes and when it never ends, and keep an automatic balancer from bringing down the system it should help.

**Needs**: [Hash Partitioning](../../sharding-strategies/hash-partitioning/README.md) for the slots of Level 2. **Leads to**: [Hot Partitions](../hot-partitions/README.md), [Shard Routing](../shard-routing/README.md), [Live Data Migration (Dual Writes)](../../../system-design/system-evolution/live-data-migration/README.md), [Online Schema Changes](../../../data-storage/day-to-day-operations/online-schema-changes/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Two Classes in One Room</a></td><td>Why a school moves whole classes, and never a child at a time</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Celeste's Mark</a></td><td>How a mark disappears although everybody did their job</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Box of Slips</a></td><td>Five steps after which nothing is lost, and what a teacher with an old plan sees</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Gustav's Monday</a></td><td>Why moving everything at once stops the school</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Classes to Slots</a></td><td>The same move, for the balances of millions of people</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 19 minutes</td></tr>
    <!-- Move Protocol -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Move Protocol</h3>
    <h8>Who has the slot</h8></td>
    <td nowrap><code>MP-06</code></td><td><a href="#mp-06">Five Phases of a Move</a></td><td>Who answers in each phase, and how one goes back</td></tr>
    <tr><td nowrap><code>MP-07</code></td><td><a href="#mp-07">What a Client Notices</a></td><td>Three kinds of answers during a cutover, and what the client does with each</td></tr>
    <!-- Split Strategies -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Split Strategies</h3>
    <h8>What moves</h8></td>
    <td nowrap><code>SS-08</code></td><td><a href="#ss-08">Logical Shards</a></td><td>Why 1,024 small parts on 16 servers beat 16 large ones</td></tr>
    <tr><td nowrap><code>SS-09</code></td><td><a href="#ss-09">Shard Doubling</a></td><td>From 16 to 32 servers, while half of the data stays where it is</td></tr>
    <tr><td nowrap><code>SS-10</code></td><td><a href="#ss-10">Splitting a Slot</a></td><td>What to do when one part alone is too large or too busy</td></tr>
    <!-- Move Speed -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Move Speed</h3>
    <h8>How fast, how many</h8></td>
    <td nowrap><code>MS-11</code></td><td><a href="#ms-11">Copy Time & Speed Limits</a></td><td>How long a move takes, and how much of the disk it may have</td></tr>
    <tr><td nowrap><code>MS-12</code></td><td><a href="#ms-12">Headroom</a></td><td>On which day one has to begin, so that the move can still finish</td></tr>
    <!-- Balancing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Balancing</h3>
    <h8>Which slot goes where</h8></td>
    <td nowrap><code>BA-13</code></td><td><a href="#ba-13">Balancing Metrics</a></td><td>Bytes, requests or processors, and what each one misses</td></tr>
    <tr><td nowrap><code>BA-14</code></td><td><a href="#ba-14">Minimal Movement</a></td><td>A plan for the 17th server, and what a simple rule reaches</td></tr>
    <tr><td nowrap><code>BA-15</code></td><td><a href="#ba-15">Three Automatic Movers</a></td><td>What to type in Vitess, MongoDB and CockroachDB, and the default to know</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 37 minutes</td></tr>
    <!-- Moving a Slot -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Moving a Slot</h3>
    <h8>Second by second</h8></td>
    <td nowrap><code>MV-16</code></td><td><a href="#mv-16">Account 7 in Slow Motion</a></td><td>One payment that falls into the copy, and one that falls into the cutover</td></tr>
    <tr><td nowrap><code>MV-17</code></td><td><a href="#mv-17">Snapshot & Change Stream</a></td><td>A slot moves between two real PostgreSQL servers, with four programs paying</td></tr>
    <tr><td nowrap><code>MV-18</code></td><td><a href="#mv-18">Shard Map Epochs</a></td><td>What the old shard must refuse, and two accidents that only a number prevents</td></tr>
    <tr><td nowrap><code>MV-19</code></td><td><a href="#mv-19">Mover Crash Recovery</a></td><td>The mover dies at each of eight steps, and what Ana notices</td></tr>
    <tr><td nowrap><code>MV-20</code></td><td><a href="#mv-20">Catch-Up Time</a></td><td>A formula with one dangerous denominator, and which cure helps when</td></tr>
    <tr><td nowrap><code>MV-21</code></td><td><a href="#mv-21">Redis Slot Migration on the Wire</a></td><td>MIGRATE, ASK and MOVED as bytes, and why newer versions do it like Jonna</td></tr>
    <!-- Running It -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Running It</h3>
    <h8>When a balancer means well</h8></td>
    <td nowrap><code>OP-22</code></td><td><a href="#op-22">Rebalance Oscillation</a></td><td>How a balancer at noon takes its own work for customers</td></tr>
    <tr><td nowrap><code>OP-23</code></td><td><a href="#op-23">Re-Replication Delay</a></td><td>Why a balancer should wait before it replaces a lost copy</td></tr>
    <tr><td nowrap><code>OP-24</code></td><td><a href="#op-24">Verification & Reverse Stream</a></td><td>What to compare before and after the cutover, and how long the way back stays open</td></tr>
    <tr><td nowrap><code>OP-25</code></td><td><a href="#op-25">In-Flight Work</a></td><td>Transactions, jobs and caches that still know the old address</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Moves in production</h8></td>
    <td nowrap><code>RC-26</code></td><td><a href="#rc-26">Asana's Second Mover</a></td><td>How two orders for one shard deleted the new copy</td></tr>
    <tr><td nowrap><code>RC-27</code></td><td><a href="#rc-27">Stripe's Gate</a></td><td>A number on every request, less than two seconds, and 1.5 petabytes</td></tr>
    <tr><td nowrap><code>RC-28</code></td><td><a href="#rc-28">Notion's Great Re-shard</a></td><td>From 32 to 96 servers in 2023, and why the indexes came last</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">Indiana Bell, 1930</a></td><td>A telephone exchange turned by 90 degrees while people went on calling</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, no packages</h8></td>
    <td nowrap><code>BY-30</code></td><td><a href="#by-30">Five Steps to a Mover</a></td><td>From a lost payment to a plan for the 17th server</td></tr>
    <tr><td nowrap><code>BY-31</code></td><td><a href="#by-31">Break It</a></td><td>Take the protections away one by one, and open both shards for a moment</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Exercises</a></td><td>A closed account, two movers, a server less, and a move without an end</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>For looking up</h8></td>
    <td nowrap><code>RF-33</code></td><td><a href="#rf-33">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-34</code></td><td><a href="#rf-34">Formulas</a></td><td>Copy, catching up, limits and plans, each with the example's values</td></tr>
    <tr><td nowrap><code>RF-35</code></td><td><a href="#rf-35">Glossary</a></td><td>Every term with its picture from the school</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A village school that's too small. No computer needed.

<a id="id-01"></a>
## `ID-01` Two Classes in One Room
<!-- The Idea | A scene | Why a school moves whole classes, and never a child at a time -->
The village has grown, and the school hasn't. Thirty-two classes share sixteen rooms, so half of the children come in the morning and the other half in the afternoon. Room 3 belongs to class 3a until noon, and then to 3b.

Now a second house stands across the street, with sixteen more rooms, numbers 17 to 32. Everybody wants to have lessons in the morning again. But the school can't close for a week. So the classes move one by one, while school goes on.

![An empty, curved school corridor with a blue floor and tall white columns](./figures/corridor.jpg)
*Figure 1: Empty rooms are the easy part of a move. Photo: David Hawgood, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Curving_corridor,_Hallfield_Primary_School_-_geograph.org.uk_-_4679118.jpg). Scaled down.*

Jonna, the school's secretary, needs a rule that everybody can remember. The first class of each room stays where it is. The second one goes **sixteen numbers further**: 3b moves from room 3 to room 19. So half of the classes don't move at all, and nobody has to shuffle the rest.

![The old house with rooms 1 to 16 and the new house with rooms 17 to 32, a street between them. Class 3a stays in room 3, class 3b goes to room 19. At the entrance hangs plan 7](./figures/houses.svg)
*Figure 2: One class moves as a whole, with everything that belongs to it. At the entrance hangs a plan that says which class is where, and the plan has a number.*

She moves classes and not single children. A list with 32 classes hangs at the entrance, and everybody can read it. A list with 800 children would be out of date every day.

The children of 3b find room 19 in a minute. What's hard to move is the **folder of the class**: who was ill, who may go home alone, and every mark that a teacher gave. Teachers write in it all day long.

<a id="id-02"></a>
## `ID-02` Celeste's Mark
<!-- The Idea |  | How a mark disappears although everybody did their job -->
Jonna makes a copy of the folder for the new house, sheet by sheet. It takes her forty minutes.

![Four pictures. At 9:00 Jonna copies the folder of 3b, which has no mark for Celeste. At 9:20 Ms. Varela writes Celeste's mark in the old folder. At 9:40 the copy lies in room 19 and the old folder is thrown away. In June Celeste has no mark](./figures/lost.svg)
*Figure 3: Nobody made a mistake, and nothing reported an error. The mark was written on a sheet that had already been copied.*

1. At 9:00 she begins with the first sheet. Celeste's sheet is on top, and it says nothing under "Music".
2. At 9:20 Ms. Varela opens the old folder and writes a mark for Celeste.
3. At 9:40 Jonna carries the copy across the street and throws the old folder away.
4. In June Celeste asks where her mark is.

Copying faster doesn't solve it, it only makes it rarer. And the school can't forbid writing for forty minutes, for each of sixteen classes.

<a id="id-03"></a>
## `ID-03` The Box of Slips
<!-- The Idea |  | Five steps after which nothing is lost, and what a teacher with an old plan sees -->
For the next try, Jonna puts a box next to the folder. Whoever writes something in the folder also writes it **on a slip, with a number**, and drops it into the box. First comes the box, and only then does she begin to copy.

![Five pictures. The box stands there before the copying begins. Ms. Varela writes the mark and slip 1. After copying, Jonna adds slips 1 to 5 to the new folder. For one minute nobody writes, slip 6 is added and plan 8 hangs at the entrance. Mr. Sorensen stands in room 3 with plan 7 and reads the note on the door](./figures/slips.svg)
*Figure 4: The copy may be old, because the slips know everything that came later.*

1. **The box** stands there. From now on no change can escape.
2. **The copy.** It takes forty minutes, and five slips fall into the box. Celeste's mark is on slip 1.
3. **Catching up.** Jonna adds the five slips to the new folder, in the order of their numbers. That takes five minutes, and in the meantime slip 6 comes. The list gets shorter with every round, because five minutes bring fewer changes than forty.
4. **One minute.** "Nobody writes for one minute, please!" She adds the last slip. Then she changes the plan at the entrance: "3b: room 19". It's plan number 8 now.
5. **The note on the door** of room 3 says "3b is in room 19 now". Mr. Sorensen, who teaches music once a week, still has plan 7 in his pocket. He walks to room 3, reads the note, and gets himself plan 8.

The number on the plan looks like a detail. But plans lie around in pockets and drawers, and one day somebody holds two of them. Then the higher number is right.

The old folder isn't thrown away yet. It goes into a locked cabinet for a week, and copies of the new slips go in with it. If the new house has a leaking roof, 3b can go back.

<a id="id-04"></a>
## `ID-04` Gustav's Monday
<!-- The Idea |  | Why moving everything at once stops the school -->
Gustav, the caretaker, finds this slow. "Sixteen classes, sixteen carts, one Monday, done!"

![The street between the two houses is full of carts with tables. Children stand on both sides and can't cross. Gustav says: all on Monday](./figures/monday.svg)
*Figure 5: The move and the school use the same street. If the move takes all of it, the school stands still.*

There's one street between the houses, and it isn't only for tables. Children cross it all day. With one cart on it they walk around it. With sixteen carts nobody gets across, not even the carts.

So Jonna makes three rules. **One cart at a time.** None in the busiest hour, when everybody is on the street. And whoever sees a crowd first asks whether these are children or carts. Gustav once saw the full street in front of room 3, thought "this room is far too busy", and sent for two more carts to empty it.

One case her rules don't solve. If a single class had ninety children, no room would be large enough, in neither house. It wouldn't help to move it. It would have to be **divided** into two classes with two names, and every list that says "3b" would have to change.

<a id="id-05"></a>
## `ID-05` From Classes to Slots
<!-- The Idea |  | The same move, for the balances of millions of people -->
Ana has 500 dollars in an app and sends 100 of them to her friend Bruno. Her balance lies in a database that's too large for one computer, so sixteen share it. Each of them is a **shard**. Ana's account belongs to one of 1,024 small parts, the **slots**, and it never leaves its slot, as Celeste never leaves 3b. When sixteen computers aren't enough, slots move to new ones. What if Ana pays at just that moment?

![Three pictures. Shard 3 and the copy on shard 19 both say that Ana has 500. Ana pays 100 to Bruno, shard 3 says 400 and the copy still 500. The slot has moved, shard 3 is empty, shard 19 says 500 and Bruno has his 100](./figures/bridge.svg)
*Figure 6: Jonna's first try, with money. Afterwards 100 dollars exist twice, and no program has reported an error.*

The cure is the same as in the school, only faster. The forty minutes of copying become 39 seconds, because a computer copies much faster than a hand (Level 2 has the sum), and Jonna's minute without writing is a fifth of a second. The class 3b is slot 563 from here on, and rooms 3 and 19 are shards 3 and 19.

| Word | In the school | In plain words |
|---|---|---|
| **Shard** | a room | one of the computers that share the data |
| **Slot** | a class | a small part of the data that moves as a whole |
| **Snapshot** | the copy of the folder | the data as it was at one moment |
| **Change log** | the numbered slips in the box | a list of all changes, in their order |
| **Catching up** | adding the slips to the new folder | the copy receives what changed since the snapshot |
| **Cutover** | the minute in which nobody writes | the short pause in which the new computer takes over |
| **Shard map** | the plan at the entrance, with its number | the list that says which shard has which slot |
| **Redirect** | the note on the door | the answer "not here any more, ask there" |
| **Rebalancing** | which class goes to which room | moving slots until no computer is too full |

**Where the picture stops being true.** Jonna goes home in the evening and knows the next morning where she stopped. A program that moves data can die in the middle of a step, and the next one knows only what was written down. Teachers wait politely for a minute, while programs give up or try again. And a class has 25 children, but one slot can have a thousand times as much work as its neighbor.

**Where you've met it.** You take your phone number along to another provider. For a short time nobody can say which of them rings you, and a list that all providers read says where the number lives now. Or you told everybody about your new apartment, and the post office still forwards letters for half a year: that's the note on the door, for people with an old plan.

**In one breath**: to move data while people go on changing it, first start a numbered list of all changes, then copy, then add what's on the list until almost nothing is left. Stop all writing for a moment, add the rest, and change the plan that says where everything is. Give the plan a number, so that nobody follows an old one, and never move so much at once that the customers can't get through.

How long does the moment without writing take, how many slots may move side by side, and which ones? And what if Jonna falls down the stairs between two steps?

# Level 2: How it works
The school is a payment service now. Its 32 classes have become 1,024 slots, its rooms are database servers, and somebody pays five thousand times a second.

These words come up from here on:

- A **server** is a computer that answers others over a network. **Clients** are the programs that ask it.
- A **database** keeps **rows**: one row for each account, with its balance. To **write** is to change a row, to **read** is to look at it.
- A **hash** makes a number out of any name, always the same one for the same name. The rule that we use is called CRC16. It makes 51,763 out of `account:7`, and the remainder after dividing by 1,024 is the slot: 563. [Hash Partitioning](../../sharding-strategies/hash-partitioning/README.md) shows how.
- A database writes each change into its **log** before it does anything else. Every place in the log has a number, its **position**.
- **To commit** a change is to make it final. A group of changes that's committed together or not at all is a **transaction**.
- Many databases keep each slot on several servers, so that one can fail. One of the copies takes all the writes and is called the **leader**. The others follow it.
- A **mover** is the program that does Jonna's work, and a **balancer** is the one that decides which slot should go to which server.
- The number of the shard map is called its **epoch**.
- **MB**, **GB** and **TB** are a million, a billion and a trillion bytes, and **MiB** is 1,048,576 bytes, 5 % more than an MB. **ms** is a thousandth of a second. `a % b` is the remainder of a divided by b.

```mermaid
flowchart LR
    C["Client<br/>its copy of the map:<br/>epoch 7"] -->|"1. pay from<br/>account:7"| S3["Shard 3<br/>slot 563 and<br/>63 others"]
    S3 -.->|"2. not here:<br/>MOVED"| C
    M["Map store<br/>epoch 8:<br/>563 on shard 19"] -->|"3. new map"| C
    C -->|"4. pay"| S19["Shard 19"]
    V["Mover"] -->|"copies and<br/>catches up"| S19
    S3 -->|"snapshot and log"| V
    V -->|"changes the map"| M
```
*Figure 7: The parts of a move. The map exists once, in the map store. Everybody else has a copy, and copies can be old.*

A payment that comes just after the move:

1. Ana's client computes slot 563, looks into its map with epoch 7, and asks shard 3.
2. Shard 3 doesn't have the slot any more. It changes nothing and says so.
3. The client gets the newest map, epoch 8.
4. It asks shard 19, which has the slot, and the payment is done.

## Reference database
| Parameter | Value | Origin |
|---|---|---|
| Data | accounts and their payments, 2 TB | set |
| Shards | 16 servers with 125 GB each, later 32 with 62.5 GB | set, calc |
| Slots | 1,024, so 64 on each of 16 shards. 1.95 GB each | set, calc |
| Rule | slot = CRC16(key) % 1024. Slot n lies on shard n % 16, after doubling on n % 32 | set |
| Writes | 5,000/s in all, so 312 per shard and about 5 per slot | set, calc |
| Busiest slot | 563 at its peak: 800 writes/s | set |
| Disk of a server | 200 GB, reads and writes 200 MB/s. Customers use 55 % of this speed, on the busiest shard 80 % | set |
| Copying | 50 MB/s for one copy. After a loss, each server reads at 25 MB/s and writes at 25 MB/s | set |
| Catching up | the new shard adds 2,000 changes a second | set |
| Cutover | 200 ms without writes | set |
| Growth | 1 GB a day for each of the 16 shards | set |
| Limits | a disk is full enough at 85 %. Preparing and doing a move takes 30 days | set |
| The example | Ana has `account:7`: slot 563, shard 3, later 19. Bruno has `account:27`: slot 583, shard 7 before and after | calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

Some real systems come up again and again. PostgreSQL, MongoDB and CockroachDB are databases. Vitess puts many MySQL databases together to one large one. Redis, and Valkey, which began in 2024 as a copy of its source code [[25]](#r25), keep data in memory, and as a *cluster* they divide it by slots. Stripe (payments), Notion (documents), Asana (tasks) and Shopify (web shops) have told in public how they moved their data.

<a id="mp-06"></a>
## `MP-06` Five Phases of a Move
<!-- Move Protocol | Who has the slot | Who answers in each phase, and how one goes back -->
Jonna's five steps are the five phases of nearly every system that moves data online. At each moment **exactly one shard has the slot**. The other one only collects.

| Phase | What the mover does | Who answers | The way back |
|---|---|---|---|
| 1 Log | remembers the position in shard 3's log | shard 3 | nothing to undo |
| 2 Copy | reads slot 563 as it was at this position, writes it to shard 19 | shard 3 | delete the copy |
| 3 Catch up | adds the changes after the position, in their order | shard 3 | delete the copy |
| 4 Cutover | shard 3 refuses the slot, the last changes are added, the map changes, shard 19 opens | **nobody**, for 200 ms | until the map changes: open shard 3 again |
| 5 Clean up | later: deletes the slot on shard 3 | shard 19 | none, unless the changes flow back |

- **The order of the first two is fixed.** The position is taken before the copy or together with it. An overlap does no harm, because a change that's added twice still gives the same balance, if the log says "balance is now 400" and not "take 100 away". A gap loses a payment.
- **The one step that counts** is the change of the map. It's a single write in a single place. Before it, everything can be undone. After it, there's only forward, or a second move back.
- **Phases 2 and 3 cost time, phase 4 costs customers.** So everything slow has to happen before phase 4.

[Live Data Migration](../../../system-design/system-evolution/live-data-migration/README.md) has the same heart, and a different body. There, two databases with different tables stand side by side for weeks, programs are rewritten, and people compare. Here both sides are equal, nothing changes its form, and the database itself does the move, hundreds of times a night. So it has to go without a human, and it has to survive its own death.

<a id="mp-07"></a>
## `MP-07` What a Client Notices
<!-- Move Protocol |  | Three kinds of answers during a cutover, and what the client does with each -->
Mr. Sorensen walks a few steps too many. That's all a client should ever notice.

| When | What the client gets | What it does | Cost |
|---|---|---|---|
| Phases 1 to 3 | normal answers, a little slower | nothing | the copy shares the disk with it |
| Cutover, a new write | no answer, or "try again" | waits and tries again | up to 200 ms |
| Cutover, a transaction that has begun | it may finish, or it's stopped after a limit | if it was stopped: begins again | one repeat |
| Afterwards, with map 7 | "slot 563 isn't here", often with the right address | gets map 8, asks shard 19 | two more trips over the network, once |
| Afterwards, with map 8 | normal answers | nothing | none |

The client's patience has to be longer than the cutover. If it gives up after 100 ms, the pause of 200 ms becomes an error that a person sees. Stripe gives this as its goal: a switch should be shorter than a planned change of the leader, a few seconds, and fit into the time in which its programs try again anyway. [[1]](#r1)

"Refused" is a safe answer: nothing was changed. "No answer" isn't, because the payment may have been done. For that, a payment needs a number of its own that makes a repeat harmless, as [At-Least-Once Delivery](../../delivery-guarantees/at-least-once-delivery/README.md) shows.

<a id="ss-08"></a>
## `SS-08` Logical Shards
<!-- Split Strategies | What moves | Why 1,024 small parts on 16 servers beat 16 large ones -->
The school moves classes. The payment service could have cut its data into 16 parts, one for each server. It cut it into 1,024, and put 64 on each. The slots are **logical shards**, the servers are the physical ones.

| | 16 large parts | 1,024 slots |
|---|---|---|
| A 17th server gets | nothing, or a part that must first be cut | 60 slots, as they are |
| One step of the move | 62.5 GB, 21 minutes | 1.95 GB, 39 seconds |
| If a copy breaks off | up to 21 minutes are lost | up to 39 seconds |
| Changes that wait after the copy, at 5 writes/s for each slot | 195,000, or 106 s to add them | 195, or a tenth of a second |
| A shard is busier than others | live with it, or cut it | give away a few slots |
| Price | none | a map with 1,024 lines that everybody needs |

The 195,000 come from 32 slots with 5 writes/s each, during the 21 minutes of the copy. The new shard adds 2,000 a second while 156 new ones arrive, and that takes 106 s. [Catch-Up Time](#mv-20) has the formula.

How many slots are right is computed in [Hash Partitioning](../../sharding-strategies/hash-partitioning/README.md). For a move, two borders matter. A slot should move in a minute or so, and there should be at least ten for each server you'll ever have. 2 TB in 1,024 slots, for up to 100 servers, fits both. When the data grows to 40 TB, a slot has 39 GB and takes 13 minutes. That still works.

In a database without slots of its own, such as PostgreSQL, a slot is often a schema (a folder for tables) or a column in each table. Notion has 480 schemas, first on 32 servers with 15 on each, then on 96 with 5 on each. [[2]](#r2)

<a id="ss-09"></a>
## `SS-09` Shard Doubling
<!-- Split Strategies |  | From 16 to 32 servers, while half of the data stays where it is -->
"Sixteen numbers further" is arithmetic. A slot lies on shard n % 16. With 32 servers it lies on n % 32. This is either the same number or the same plus 16.

![A grid. Each of the 16 old shards keeps 32 of its slots and gives 32 to the shard with a number 16 higher. Shard 3 keeps 3, 35, 67 and more, and gives 19, 51, 83 and more to shard 19, among them 563](./figures/doubling.svg)
*Figure 8: Doubling makes 16 pairs that have nothing to do with each other. Computed by model.py.*

```text
$ python3 model.py shape
slots that stay: 512, that move: 512, each by exactly 16 shards: True
shard 3 keeps [3, 35, 67, 99] ... and gives [19, 51, 83, 115] ...
slot 563: 563 % 16 = 3 and 563 % 32 = 19
```

- **Half of the data moves, and that's the least possible**: 32 servers with the same load need half of it on the new sixteen.
- **Each pair works alone.** Shard 3 sends only to 19, and 19 receives only from 3. So sixteen copies can run side by side, without two of them meeting on one disk.
- **The simplest trick needs no copy program.** Many databases have a complete spare server for each shard, which follows its log. Make a second one, let it become shard 19, and delete the wrong half on both sides. During the move everything is copied, 2 TB instead of 1, but by a machinery that runs every day anyway.
- **The price** is money: 16 new servers at once. Notion went from 32 to 96, tripling them, with smaller machines. [[2]](#r2) With 1,024 slots you can also add three.

<a id="ss-10"></a>
## `SS-10` Splitting a Slot
<!-- Split Strategies |  | What to do when one part alone is too large or too busy -->
The class with ninety children has to be divided. Some systems don't choose their parts in advance, but let them grow and split them when they're too large or too busy.

| System | A part is | It splits when | Who decides |
|---|---|---|---|
| Our payment service, Redis Cluster | one of a fixed number of slots | never | nobody |
| MongoDB 8 | a range of keys, such as all names from K to M. 128 MB by default [[3]](#r3) | the balancer cuts ranges as it moves them | the database |
| CockroachDB | a range of keys | it's too large, or has too much load. By default that's half a second of processor time per second. If load is counted in queries instead, it's 2,500 a second [[4]](#r4)[[7]](#r7) | the database |
| Vitess | a shard, with a range of hash values | an operator starts `Reshard` [[5]](#r5) | a person |

- **Splitting by load** needs a place to cut. If all the load is on one row, there's none: both halves can't have it. That's a different problem, and [Hot Partitions](../hot-partitions/README.md) is about it.
- **A split that moves nothing is cheap.** The database only writes a new line into the map: "from here on it's another part". The expensive part comes later, when one of the halves moves.
- **A new database starts with one part.** So all writes of the first hours go to one server until enough splits have happened. Systems with splitting let you cut in advance, before the first load.

Dynamic parts fit when keys are sorted and nobody knows how they'll grow. Fixed slots fit when a hash spreads the keys evenly. Then all parts grow alike, and there's nothing to split.

<a id="ms-11"></a>
## `MS-11` Copy Time & Speed Limits
<!-- Move Speed | How fast, how many | How long a move takes, and how much of the disk it may have -->
One cart leaves room for the children. On a server, the street is its disk. One copy at 50 MB/s needs a quarter of the 200 MB/s that the disk can do, and it needs it on both sides.

```text
$ python3 model.py times
one slot: 1.95 GB, 39.1 s. One shard: 125 GB
16 to 17, one new server takes all      60 slots =   117 GB   39.1 min
the same, from 4 old servers at once    60 slots =   117 GB   9.8 min
16 to 32, one pair after the other     512 slots =  1000 GB   5.6 h
16 to 32, 16 pairs side by side        512 slots =  1000 GB   20.8 min
```

- **By hand**: 2 TB / 1,024 = 1.95 GB. At 50 MB/s that's 39 s. Sixty slots, one after the other, are 39 minutes. The new server has no customers yet, so its disk could take four copies from four old servers at once: 10 minutes. Its own 200 MB/s are the limit then. In practice one takes fewer, because with the first slots the first customers arrive.
- **Doubling moves nearly nine times as much data** and needs only about twice as long, because 16 pairs of disks work side by side.

How much may a move take? The answer depends on what the customers leave:

```text
$ python3 model.py limits
customers   no move      one at 10 MB/s   one at 50 MB/s   three at 50 MB/s
      30%    30%, wait x1.4    35%, wait x1.5    55%, wait x2.2   105%, too much
      55%    55%, wait x2.2    60%, wait x2.5    80%, wait x5.0   130%, too much
      80%    80%, wait x5.0    85%, wait x6.7   105%, too much   155%, too much
one slot at 10 MB/s: 195 s
```

![Bars for a disk at 30, 55 and 80 percent use by customers. A copy of 50 MB/s adds 25 points and ends above 100 percent at the busiest hour. A copy of 10 MB/s adds 5 and stays below](./figures/limits.svg)
*Figure 9: The same copy is harmless at night and an outage at noon. Computed by model.py.*

"Wait" says how much longer a request takes than on an idle disk. Requests stand in line at a disk like people at a counter. If it's busy 80 % of the time, only 20 % is left to work the line off, and in the simplest model of such a line everything takes 1 / (1 - 0.8) = 5 times as long. At noon, 80 + 25 = 105 %: more is asked for than the disk can do, and the queue grows until the copy ends. At 10 MB/s it's 85 %, and the slot takes 195 s instead of 39.

So a move has three limits: **the speed of one copy**, **how many run at once** on one server, and **at what time**. A better one is a brake that looks at the customers: if their requests get slower than usual, the copy waits. A fixed number is right for one hour of the day only.

<a id="ms-12"></a>
## `MS-12` Headroom
<!-- Move Speed |  | On which day one has to begin, so that the move can still finish -->
A school that begins to build when the rooms are full has children in the corridor. Moving data needs room itself: disk, time, and a part of the speed that's missing already.

Our shards have 125 GB on disks of 200 GB. Say nobody wants them above 85 %, which is 170 GB. (**set**)

- 170 - 125 = 45 GB are left, at 1 GB a day **45 days**.
- Buying servers, rehearsing and moving takes 30 days (**set**). So the work begins in 15 days, with a disk that's 70 % full and looks healthy.

| What a move needs on the old server | How much |
|---|---|
| Speed for reading the copy | 50 of 200 MB/s for each copy |
| The log, kept until the new shard has it | for a slot next to nothing. For a mover that stopped on Friday, all changes of the weekend |
| Room for deleting | deleting is writing too. In many databases the disk gets *fuller* first, and is free only after a clean-up |
| The mover's own notes | little, and they belong on another server |

[Asana](#rc-26) met the last line in reality: the move away from a full server filled it faster than before. The rule: **begin while the busiest server can still carry a copy.** At 55 % it can: with 10 MB/s a request waits 2.5 times as long as on an idle disk instead of 2.2 times, with 50 MB/s already 5 times. At 80 %, a full-speed copy no longer fits at all.

<a id="ba-13"></a>
## `BA-13` Balancing Metrics
<!-- Balancing | Which slot goes where | Bytes, requests or processors, and what each one misses -->
Two rooms can have the same number of children and very different noise. Before a balancer moves anything, somebody has to say what "even" means.

| Balance by | Good when | What it misses |
|---|---|---|
| Number of slots | all slots are alike | slot 563 has 160 times the writes of the others |
| Bytes | the disk fills up first | the old slot with much data that nobody opens |
| Requests a second | requests are alike | one request that reads a million rows |
| Processor and disk time | nearly always, it's what runs out | it jumps up and down, and the move itself is in it |
| Number of leaders | each slot has several copies | reads that go to the others |

MongoDB balances bytes: it moves something when two shards differ by three times the range size, 384 MB with the default. [[6]](#r6) CockroachDB looks at the number of ranges, and separately at queries or processor time per server. Everything within 5 % of the mean counts as even for ranges, and within 10 % for load. [[7]](#r7) Shopify classified its shards by past database use and traffic, simulated the result of a list of moves, and only then moved. [[8]](#r8)

If slots have several copies, there's a cheaper move: another copy becomes the leader. It already has the data, so nothing is copied, and all the writes go to its server from now on. So a good balancer changes leaders first, and moves data only if that isn't enough.

<a id="ba-14"></a>
## `BA-14` Minimal Movement
<!-- Balancing |  | A plan for the 17th server, and what a simple rule reaches -->
Moving a class costs a cart. So among all plans that make the rooms even, the best is the one with the fewest carts.

One new server is added to sixteen. The rule "slot % 17" would move 960 of 1,024 slots. A plan needs 60: 1,024 / 17 = 60.2, so the new server gets 60, and each old one gives away three or four. Fewer can't be enough, since somebody has to fill the new one.

```text
$ python3 step5.py
stamp % 17:       960 of 1024 slots move
plan, equal slots: 60 move, fullest 1.013 x the mean
plan by writes, band 0%: 47 move, fullest 2.72 x the mean, slot 563 stays on 16 with 1 slots
plan by writes, band 10%: 34 move, fullest 2.72 x the mean, slot 563 stays on 16 with 1 slots
```

The plan is **greedy**. It takes the fullest and the emptiest server, moves the one slot that brings them closest together, and starts again. With equal slots that's already the best possible plan. With unequal ones it's not always, but it's good, quick, and easy to understand at three in the morning.

The last two lines show the border of all balancing. Slot 563 alone has 800 writes a second, 2.72 times the mean of a server. The plan gives it a server of its own, and that's the end. No plan can do better, because a slot can't be cut.

The word "band" in the output is a tolerance: servers within 10 % above or below the mean count as even, and nothing moves between them. That saves carts: 34 slots move instead of 47. Google's Slicer counts in the same way. Each round may move at most 9 % of all keys, and the moves with the most use for their price come first. [[9]](#r9)

<a id="ba-15"></a>
## `BA-15` Three Automatic Movers
<!-- Balancing |  | What to type in Vitess, MongoDB and CockroachDB, and the default to know -->
Most teams don't write a mover. They switch one on, and the settings are Jonna's three rules.

**Vitess** splits a shard on command. `vtctldclient` is its remote control. Each line below names the database (`accounts`), a name for this move (`double`), and one phase. The shard `0` holds all hash values, and `-80,80-` cuts them in the middle, into a lower and an upper half (`80` is a number in base 16): [[5]](#r5)[[10]](#r10)

```bash
vtctldclient Reshard --target-keyspace accounts --workflow double create \
  --source-shards '0' --target-shards '-80,80-'
vtctldclient VDiff   --target-keyspace accounts --workflow double create
vtctldclient Reshard --target-keyspace accounts --workflow double SwitchTraffic
vtctldclient Reshard --target-keyspace accounts --workflow double ReverseTraffic
vtctldclient Reshard --target-keyspace accounts --workflow double Complete
```

`create` is the copy and the catching up. `VDiff` compares both sides row by row. `SwitchTraffic` is the cutover: it stops writes on the old side and waits up to 30 s (default) until the new one has everything, otherwise it gives up. From then on the changes flow back, also by default, so that `ReverseTraffic` works. `Complete` takes the old side away, and the way back with it. So `ReverseTraffic` and `Complete` are alternatives, never both.

**MongoDB** moves by itself, at any hour. A window keeps it away from the busy ones. The command changes one entry in the database's own settings, or creates it (`upsert`) if it isn't there. What stands behind `$set` is the new value: [[11]](#r11)

```javascript
use config
db.settings.updateOne({ _id: "balancer" },
  { $set: { activeWindow: { start: "23:00", stop: "6:00" } } }, { upsert: true })
```

Phase 5 has a waiting time of its own: the old shard deletes a range only an hour after the move (`orphanCleanupDelaySecs`, 3,600 s in the current version), because long queries may still be reading it. [[26]](#r26)

**CockroachDB** moves by itself too. The brake is the speed of its copies, 32 MiB/s by default. This line lowers it: [[7]](#r7)

```sql
SET CLUSTER SETTING kv.snapshot_rebalance.max_rate = '10 MiB';
```

| | Vitess | MongoDB | CockroachDB |
|---|---|---|---|
| Starts | on command | always on by default | always on |
| Moves at once | what you start | each shard takes part in one at a time, so at most 8 with 16 shards [[6]](#r6) | many |
| Default to know | writes stop for up to 30 s before it gives up | no window: it also runs at noon | 32 MiB/s also for copies that *replace* lost ones |

The last cell is the accident that comes with the setting: a lower speed makes noon calmer, and after a dead disk it leaves you longer with one copy too few. All commands for Vitess, MongoDB and CockroachDB, and those for Redis and Valkey in Level 3, are taken from the manuals and weren't run here. PostgreSQL and the Python programs were.

How does a payment survive that falls exactly into the copy? Who stops a client with an old map if nobody has told it? And what happens when the mover dies between two of its steps?

# Level 3: Under the hood
One slot, one payment, and every moment in which it could get lost. Then the wire, the clock, and what happens when a balancer means well.

What only this level needs:

| Parameter | Value | Origin |
|---|---|---|
| One slot, copied | 39.06 s at 50 MB/s | calc |
| Changes travel | twice a second, in groups | set |
| Shares of the cutover | 100 ms until begun transactions have ended, 50 ms for the last changes, 50 ms for the map and for opening shard 19 | set |
| Map store | three servers that agree on each change, such as etcd | set |
| Measurements | two PostgreSQL 17 servers on one Apple M1 Max with macOS, connected by a socket. No network lies between them | |
| Redis | 8.4 and later, where it says so | |

<a id="mv-16"></a>
## `MV-16` Account 7 in Slow Motion
<!-- Moving a Slot | Second by second | One payment that falls into the copy, and one that falls into the cutover -->
Jonna copies from 9:00 to 9:40, and Celeste's mark comes at 9:20. Here the mover copies for 39 seconds, and Ana pays Bruno 100.00 after 21.4. This payment is called T1. Ana had 500.00.

![Slow motion in eight steps. The mover notes the log position, copies slot 563, Ana pays at 21.40 s, the copy arrives with 500.00, the log brings 400.00, shard 3 refuses at 40.16 s, the map gets epoch 8, a waiting payment goes to shard 19, an old client is sent on](./figures/account7.svg)
*Figure 10: For a second, shard 19 has a wrong balance, and nobody can see it, because nobody is sent there yet. Times from step2.py.*

| Time | What happens | Shard 3 | Shard 19 | Map |
|---:|---|---|---|---|
| 0.00 s | the mover notes the log's position, 2, and begins to copy | 500.00 | nothing | 7 |
| 21.40 s | T1: Ana pays 100.00. The change goes into the log like every other | 400.00 | nothing | 7 |
| 39.06 s | the copy is complete, as of 0.00 s. The log has 196 changes more | 400.00 | **500.00** | 7 |
| 39.66 s | 196 changes added, T1 among them | 400.00 | 400.00 | 7 |
| 40.16 s | three more came and are added. That's few enough: shard 3 refuses slot 563 | closed | 400.00 | 7 |
| 40.31 s | transactions that had begun are done. The last 3 changes are added | closed | 400.00 | 7 |
| 40.36 s | the map changes in a single write, and shard 19 opens. Another customer's payment, sent at 40.28 s, has waited for 0.08 s and is now done on shard 19 | closed | 400.00 | 8 |
| later | a client with map 7 asks shard 3, is refused, gets map 8 | closed | 400.00 | 8 |

```text
$ python3 step2.py
    0.00 s  log at 2, the copy begins
   39.06 s  copy done, the log is at 198
   39.66 s  196 changes carried over
   40.16 s  3 changes carried over
   40.31 s  nobody writes, the last 3 changes carried over
   40.36 s  the map says shard 19. Writes that waited: 1, for 0.08 s
account:7 on shard 19: 400.00
```

Two moments deserve a second look.

- **At 39.06 s shard 19 is wrong by 100.00.** That's no mistake. A copy has to be right only when somebody may look at it. So nothing may read from the new shard before the cutover, no report either.
- **At 40.16 s shard 3 stops first, and the map changes later.** The other way round, shard 19 would take payments while the last ones of shard 3 are still on their way. They'd arrive afterwards and write an old balance over a new one.

<a id="mv-17"></a>
## `MV-17` Snapshot & Change Stream
<!-- Moving a Slot |  | A slot moves between two real PostgreSQL servers, with four programs paying -->
The box has to stand there before the copying begins. In a real database, the difficulty is to say "before": the copy must show the data exactly as it was at a position of the log, not a little earlier and not later.

PostgreSQL has a tool for this, *logical replication*. A **publication** on the old server says which rows go out. A **subscription** on the new one reserves a position in the log, gets a snapshot that fits exactly to this position, copies it, and then takes every change from there on. [[12]](#r12) The filter `WHERE (slot = 563)` picks the class. [[13]](#r13)

```sql
-- both servers. Shard 3 also needs wal_level = logical, and that setting takes a restart
CREATE TABLE account (slot int, id int, balance bigint NOT NULL, note text, PRIMARY KEY (slot, id));
CREATE TABLE slot_owner (slot int PRIMARY KEY, here boolean NOT NULL, epoch int NOT NULL);
-- shard 3: INSERT INTO slot_owner VALUES (563, true, 7);   shard 19: the same with false
-- shard 3
CREATE PUBLICATION move_563 FOR TABLE account WHERE (slot = 563);
-- shard 19
CREATE SUBSCRIPTION move_563 CONNECTION 'host=shard3 dbname=postgres user=mover'
  PUBLICATION move_563 WITH (synchronous_commit = on);
-- shard 19: wait until this says 'r' for ready
SELECT srsubstate FROM pg_subscription_rel;
```

**Two accidents wait in these lines.** The column of the filter has to belong to the primary key (more exactly, to the *replica identity*, the columns by which the new server finds a row). [[13]](#r13) With `PRIMARY KEY (id)` alone, or with no primary key at all, every `UPDATE` on this table fails as soon as the publication exists, for all slots of shard 3 and not only for 563. And a subscription that nobody needs any more makes shard 3 keep its log until the disk is full. [Live Data Migration](../../../system-design/system-evolution/live-data-migration/README.md) shows how fast that goes, and the setting that limits it.

**The gate.** Shard 3 must be able to refuse a slot. The table `slot_owner` says whether it's there, and a lock makes sure that nobody is in the middle of a payment when that changes. Everybody who pays takes the lock together with the others:

```sql
BEGIN;
SELECT pg_advisory_xact_lock_shared(563);    -- a statement of its own, before the payment
UPDATE account SET balance = balance - 1
 WHERE slot = 563 AND id = 4711
   AND EXISTS (SELECT 1 FROM slot_owner WHERE slot = 563 AND here FOR SHARE)
RETURNING balance;                           -- no row, or "could not serialize access": ask the map, try again
COMMIT;
```

**The cutover.** The mover wants the same lock for itself alone. It waits until all payments that have begun are over, and whoever comes later stands in line behind it:

```sql
-- shard 3
BEGIN;
SET LOCAL lock_timeout = '2s';               -- if somebody holds it longer: give up, try later
SELECT pg_advisory_xact_lock(563);
UPDATE slot_owner SET here = false, epoch = 8 WHERE slot = 563 AND epoch < 8;
COMMIT;
SELECT pg_current_wal_insert_lsn();          -- position P: nothing for this slot comes after it
SELECT pg_logical_emit_message(true, 'move', 'end');
-- shard 3: wait until this is true
SELECT confirmed_flush_lsn >= 'P' FROM pg_replication_slots WHERE slot_name = 'move_563';
-- shard 19
DROP SUBSCRIPTION move_563;
-- map store: "563 is on 19, number 8", but only if 563 still has number 7. Refused? Then stop here
-- shard 19
UPDATE slot_owner SET here = true, epoch = 8 WHERE slot = 563 AND epoch < 8;
-- a day later, on shard 3:
DELETE FROM account WHERE slot = 563
   AND EXISTS (SELECT 1 FROM slot_owner WHERE slot = 563 AND NOT here AND epoch = 8);
DROP PUBLICATION move_563;
```

`P` stands for the position that the command before it printed. The message after it is only there so that the reader has something to confirm that lies behind P. The conditions with `epoch` look superfluous as long as everything goes well. They're for orders that come late, and [Shard Map Epochs](#mv-18) shows one.

- **While the mover waits for the lock, everybody behind it waits too.** So a payment that holds the slot for a minute costs all others the full `lock_timeout`. It has to be shorter than the clients' patience, and 2 s is a lot.
- **If shard 3 can't be reached at `DROP SUBSCRIPTION`**, the command fails, because it also wants to free the log there. The way on is `ALTER SUBSCRIPTION move_563 DISABLE`, then `SET (slot_name = NONE)`, then `DROP`. [[27]](#r27) The position on shard 3 stays behind and holds the log. When the server is back, `SELECT pg_drop_replication_slot('move_563')` frees it.

**If shard 19 doesn't confirm P in time**, say within a second, the mover has to go back. The map store decides whether it still may:

```sql
-- map store: "563 stays on 3, number 9", but only if 563 still has number 7. Refused? Then only forward
-- shard 3
UPDATE slot_owner SET here = true, epoch = 9 WHERE slot = 563 AND epoch < 9;
-- shard 19
DROP SUBSCRIPTION move_563;                  -- also frees the log on shard 3
UPDATE slot_owner SET epoch = 9 WHERE slot = 563 AND epoch < 9;
DELETE FROM account WHERE slot = 563         -- or the next try finds half a copy
   AND EXISTS (SELECT 1 FROM slot_owner WHERE slot = 563 AND NOT here AND epoch = 9);
-- shard 3
DROP PUBLICATION move_563;
```

`python3 pgmove.py abort` switches off the subscription just before the cutover and then does this. At the end, three orders of the first try arrive too late:

```text
$ python3 pgmove.py abort
slot 563: 200,000 rows, 89 MB. Four programs pay from its accounts
  0.011 s  publication and subscription exist
  0.970 s  the table is copied and has caught up (srsubstate = r)
  1.481 s  shard 3 refuses. P is the end of its log
  2.482 s  confirmed by shard 19: no
  2.483 s  shard 3 is open again. Nobody could write for 1,002 ms
late orders with number 8 (close 3, open 19, delete on 3): nothing changed
payments confirmed: 1,983, found on shard 3: 1,983. Rows left on shard 19: 0, log kept for it: no
```

This recipe has no way back once shard 19 has taken a payment. For that, a second stream has to run in the other direction, as in [Verification & Reverse Stream](#op-24).

**Why two locks?** The payment also holds the line of the table, with `FOR SHARE`. That alone would be correct, but not fair. New payments join those who are already holding the line, past the mover that's waiting. With the advisory lock everybody stands in one queue. Sixteen programs that hold the slot for 20 ms each, one payment after the other, show the difference:

```text
$ python3 pgmove.py gate
line held with FOR SHARE   not closed after 15 s (canceling statement due to statement timeout)
advisory lock              closed after 21 ms
a payment behind the mover, READ COMMITTED: no row, balance 100
a payment behind the mover, REPEATABLE READ: could not serialize access due to concurrent update, balance 100
```

The mover gave the same order both times. In the first case it has to wait for a moment in which by chance nobody is paying. In several runs that took between 0.3 s and more than 15, when we stopped it. And its `lock_timeout` of two seconds didn't end it, because each single wait was shorter than that. What stopped it was `statement_timeout`, which counts the whole command. Whoever builds the gate with `FOR SHARE` alone needs that limit too.

The advisory lock alone isn't enough either, and the last two lines say why. A payment that stands in the queue behind the mover may have a picture of the database from before the closing. With the usual setting, `READ COMMITTED`, it looks again. With `REPEATABLE READ` it still believes that the slot is here. Then `FOR SHARE` notices that the line has changed, and PostgreSQL refuses the payment instead of losing it.

`pgmove.py` does all this with 200,000 rows, while four programs take money from random accounts. First without a log, as in Jonna's first try, then with it:

```text
$ python3 pgmove.py copy
slot 563: 200,000 rows, 89 MB. Four programs pay from its accounts
  2.039 s  copied
  2.548 s  shard 19 is open. Nobody could write for 1 ms
  3.753 s  old rows deleted on shard 3
rows on shard 19: 200,000
payments confirmed: 3,209, found on shard 19: 1,691, lost: 1,518
longest wait of a program: 47 ms
```

```text
$ python3 pgmove.py quick
slot 563: 200,000 rows, 89 MB. Four programs pay from its accounts
  0.022 s  publication and subscription exist
  0.940 s  the table is copied and has caught up (srsubstate = r)
  1.452 s  shard 3 refuses. P is the end of its log
  1.456 s  shard 19 has confirmed this position
  1.472 s  shard 19 is open. Nobody could write for 23 ms
  2.663 s  old rows deleted on shard 3
rows on shard 19: 200,000
payments confirmed: 2,583, found on shard 19: 2,583, lost: 0
longest wait of a program: 32 ms
```

In the first run, every payment after the snapshot is gone. No program got an error, and the number of rows is right. Only somebody who adds up the money notices.

**Where the pause comes from.** With the default of the subscription it's much longer:

```text
$ python3 pgmove.py stream
slot 563: 200,000 rows, 89 MB. Four programs pay from its accounts
  0.016 s  publication and subscription exist
  1.001 s  the table is copied and has caught up (srsubstate = r)
  1.509 s  shard 3 refuses. P is the end of its log
  1.915 s  shard 19 has confirmed this position
  1.932 s  shard 19 is open. Nobody could write for 423 ms
  3.127 s  old rows deleted on shard 3
rows on shard 19: 200,000
payments confirmed: 2,656, found on shard 19: 2,656, lost: 0
longest wait of a program: 431 ms
```

The amount of data is the same. The difference is one setting. In repeated runs the pause was 16 to 48 ms with it, and 238 to 441 ms without, depending on when the background process happens to come by. By default a subscription doesn't wait for its disk (`synchronous_commit = off`). It reports a position as safe only when a background process has written it, a moment later. That's harmless for the data, because everything is sent again after a crash [[12]](#r12), and it costs us most of the pause. With `on`, the confirmation comes at once.

**The last command is the dangerous one.** If the old rows are deleted while the subscription still exists, the deleting is a change like any other, and it travels:

```text
$ python3 pgmove.py trap
slot 563: 200,000 rows, 89 MB. Four programs pay from its accounts
  0.016 s  publication and subscription exist
  0.898 s  the table is copied and has caught up (srsubstate = r)
  1.405 s  shard 3 refuses. P is the end of its log
  1.812 s  shard 19 has confirmed this position
  1.815 s  shard 19 is open. Nobody could write for 411 ms
  3.011 s  old rows deleted on shard 3
rows on shard 19: 0
```

Both servers have lost the slot now. So `DROP SUBSCRIPTION` comes before `DELETE`, and between the two there's a day in which somebody looks.

**What doesn't come along.** The counters that give out new numbers (*sequences*) stay at their start value, and large objects and changes to the table's structure aren't sent. A new column that arrives in the data before it exists on shard 19 stops the stream until somebody adds it. So no changes of the structure during a move, or first on shard 19. [[14]](#r14) PostgreSQL 19, out since November 2026, can bring a sequence over, but not the numbers that it gives out afterwards. [[28]](#r28)

<a id="mv-18"></a>
## `MV-18` Shard Map Epochs
<!-- Moving a Slot |  | What the old shard must refuse, and two accidents that only a number prevents -->
Mr. Sorensen has plan 7 in his pocket. That does no harm as long as somebody in room 3 says "not here". But the plan has a number for more than him.

**The shard checks, not the client.** The old shard has to refuse. It's the only one who always knows whether the slot is still there. A client that asks the map store before each payment doesn't replace it: the map can change between its look and its payment.

**Why a number, if the shard refuses anyway?** Because of messages that come late:

![Time runs down. The mover opens slot 563 on shard 19 with number 8, sends "delete, 8" to shard 3, which is delayed. The slot moves back to shard 3 with number 9. Then "delete, 8" arrives. Shard 3 has number 9, so 8 is refused](./figures/epochs.svg)
*Figure 11: The order to delete belongs to the first move. It arrives after the slot has come back to shard 3, and without a number it would delete the only live copy.*

```text
$ python3 break.py
a client has an old map  the shard checks    no   the write went to shard 3, shard 19 has 500.00
a client has an old map  the shard checks    yes  the write went to shard 19, shard 19 has 495.00
an old map comes late    maps have numbers   no   3 of 6 writes refused
an old map comes late    maps have numbers   yes  0 of 6 writes refused
an old order comes late  orders have numbers no   rows of slot 563 on shard 3: 0
an old order comes late  orders have numbers yes  rows of slot 563 on shard 3: 1
```

1. **A client has an old map.** The old rows still lie there for the way back, so a write finds them and succeeds. It's lost for everybody who asks shard 19. The cure is that the shard refuses, and for that it needs no number.
2. **An old map comes late.** Servers send each other maps. If map 7 was slow and arrives after map 8, a client without numbers believes the last one. Every second payment is refused.
3. **An old order comes late.** The slot goes to 19 and comes back. Then "delete slot 563", sent during the first move, reaches shard 3. Shard 3 has the slot, so asking "is it mine?" doesn't help. Only the number does.

What the number doesn't prevent: two maps with the same number and different content. So only one place may give numbers, and it gives them by agreement of a majority, as in [Raft](../../consensus/raft/README.md). The same trick for locks is called a *fencing token*, and [Distributed Locks & Fencing Tokens](../../coordination-services/distributed-locks-fencing-tokens/README.md) shows it from that side.

<a id="mv-19"></a>
## `MV-19` Mover Crash Recovery
<!-- Moving a Slot |  | The mover dies at each of eight steps, and what Ana notices -->
Jonna falls down the stairs, and a substitute takes over. All he has is her notebook. If it says "copied", was the last sheet still copied before the fall, or not?

He can't know. So each step has to be one that may be done **twice**. The mover does the work first and then writes a line into its notebook. If it dies in between, the next one does the step again. And the next one takes a higher number, because nobody can be sure that the first is dead and not only slow. It isn't enough that a mover checks its own number before a step: it may fall asleep right after the check. So **whoever gets the order checks it**, the shard and the map store, and refuses a mover with a lower number than one it has already heard. The notebook does the same, or a mover that wakes up late would write "done" behind steps of its successor.

| Step | Why doing it twice does no harm |
|---|---|
| Empty the target | an empty place stays empty. **But only if the target doesn't serve the slot** |
| Copy | begins again from an empty place |
| Catch up | the log says "is now 400", so the second time changes nothing |
| Close shard 3 | closed is closed |
| Change the map | first looks whether it says 19 already |
| Open shard 19, delete the rest | the same |

`step4.py` kills the mover before and after the work of every step, sixteen times. Each time Ana tries to pay before the next mover comes:

```text
$ python3 step4.py
dies ...            before its work        after it, before the note
empty the target    Ana pays on            Ana pays on
copy                Ana pays on            Ana pays on
catch up            Ana pays on            Ana pays on
close shard 3       Ana pays on            Ana can't pay
last changes        Ana can't pay          Ana can't pay
change the map      Ana can't pay          Ana can't pay
open shard 19       Ana can't pay          Ana pays on
delete the rest     Ana pays on            Ana pays on
16 deaths, 16 new movers, no cent lost, one owner each time
```

- **Four steps are free.** Before the closing, a dead mover costs time, and the log that shard 3 keeps for it. That's a matter for the next morning, not for the night, as long as the disk has room.
- **Between closing and opening, a dead mover is an outage** for this slot. Shard 3 refuses, shard 19 isn't open, and nobody works on it. The pause of 200 ms lasts until somebody comes.

```mermaid
stateDiagram-v2
    direction LR
    copying: Copy, catch up
    closed: Closed on both
    switched: Map says 19
    done: Open on 19
    [*] --> copying
    copying --> closed: shard 3 refuses
    closed --> copying: time limit, and map store<br/>says: stays on 3
    closed --> switched: the map changes
    switched --> done: only forward
    done --> [*]
```
*Figure 12: A mover that dies on the left begins again. One arrow goes back from the dangerous state, and only as long as the map hasn't changed.*

**The time limit has a trap of its own.** Shard 3 could open again by itself after two seconds. But is it sure that the mover isn't just writing the map at this moment? Redis has exactly this limit, and its configuration file says what can happen: if the source resumes its writes, and the target takes the slot over after all, these writes could be lost. So the default is 10,000 ms, for a pause that usually takes a few milliseconds, and the file advises against setting it too low. [[15]](#r15) The clean way is to ask the map store: shard 3 opens only after it has written "563 stays on 3, number 9" there. Then the late mover comes with number 8, is refused, and gives up. That's the first line of the way back in [Snapshot & Change Stream](#mv-17).

**And if a server dies, not the mover?** Each shard normally has followers, and one of them takes over ([Failover & Promotion](../../replication-mechanics/failover-promotion/README.md)). What counts is what this follower knows:

| Who dies | Before the closing | Between closing and opening | After the opening |
|---|---|---|---|
| Shard 3 | the copy begins again, unless the position in the log exists on the follower too. PostgreSQL 17 can keep it there with `failover = true` for the subscription and a standby that's set up for it [[29]](#r29) | **the follower must know that it's closed.** If it doesn't, it takes payments while shard 19 opens | nothing, except that the way back is gone |
| Shard 19 | begin again | open shard 3 again, by way of the map store | a failover like any other: what its followers don't have is lost |
| Map store | nothing | two of three servers are enough. If the answer to the change didn't come, it may have been done all the same: **read first, then decide** | clients keep their map |

The bold cell in the first line is the reason for one more wait in a real mover: the closing is confirmed by shard 3's followers before the map changes, and shard 19's followers have the copy before it opens. In PostgreSQL that's the job of `synchronous_standby_names`. Without followers, a restart is enough. In a separate run, whose program isn't in the folder, we stopped each of the two servers hard during the copy, while catching up and after the closing, and shard 19 after its opening. Each time it came back, the move went on, and every payment was there.

<a id="mv-20"></a>
## `MV-20` Catch-Up Time
<!-- Moving a Slot |  | A formula with one dangerous denominator, and which cure helps when -->
Jonna adds a slip in a minute, and in five minutes one new slip comes. If they came as fast as she writes, she'd never be done.

- While the slot is copied, changes pile up: `writes per second × copy time`.
- Then the pile shrinks only by the difference: `added per second - writes per second`.

```text
$ python3 model.py catchup
writes/s   one slot (39 s)          half a shard (20.8 min)
       5         195 late,      0 s       6,250 late,      3 s
     156       6,094 late,      3 s     195,000 late,    106 s
     800      31,250 late,     26 s   1,000,000 late, 13.9 min
    1500      58,594 late,    117 s   1,875,000 late, 62.5 min
    1900      74,219 late, 12.4 min   2,375,000 late,    6.6 h
    2000   never                    never
```

One row by hand: 39.06 s × 800/s = 31,250 changes. 2,000 are added each second and 800 new ones come, so the pile shrinks by 1,200. 31,250 / 1,200 = 26 s.

![Two curves over writes per second. For one slot the catching up takes 26 seconds at 800 writes a second and 12 minutes at 1,900. For half a shard it takes 14 minutes and 6.6 hours. Both rise steeply before 2,000](./figures/catchup.svg)
*Figure 13: The size of the piece moves the curve up or down. The wall at 2,000 stays where it is. The time axis has steps of ten times. Computed by model.py.*

- **Small slots win twice**: less piles up, and a pile that comes from 5 writes a second is gone in a tenth of a second.
- **Close to the wall, everything is slow, and nothing looks broken.** At 1,900 writes a second the mover works without an error, and the end is always "soon".
- **Behind it, the move never ends.** Then somebody has to decide.
- **The 2,000 are set, not measured.** Your wall depends on the size of the rows, the indexes and the disk, so measure it before the first move.

```text
$ python3 model.py cures
catching up, with ...             1,900 writes/s   2,500 writes/s
no cure                                12.4 min            never
writers slowed to 1,000/s                  74 s             98 s
two appliers side by side                  35 s             65 s
half the slot, half the writes             18 s             33 s
four appliers side by side                 12 s             18 s
```

The table is sorted by what each cure saves at 1,900. Half a slot helps twice: it's copied in half the time, and only half of the writes go to it. More *appliers* move the wall itself. They may work side by side only if two changes of the same account always go to the same one. Both cures need writes that are spread over many accounts. If a single account gets all 2,500, neither helps, because it can't be divided. And slowing down the writers is an honest cure: customers feel it for a minute, instead of a move that never ends.

Many systems have this fight built in. Valkey pauses the writes only when what's on its way has gone below a limit, which can be raised for slots with many writes. The price is a longer pause. [[16]](#r16) Vitess waits for 30 s at most, then takes the writes back and reports that it failed. [[5]](#r5)

<a id="mv-21"></a>
## `MV-21` Redis Slot Migration on the Wire
<!-- Moving a Slot |  | MIGRATE, ASK and MOVED as bytes, and why newer versions do it like Jonna -->
Redis Cluster had another idea for a long time: no snapshot, no log. It moves one key after the other, and while the slot moves, **both sides have a part of it**.

1. The new server gets `CLUSTER SETSLOT 2611 IMPORTING`, the old one `CLUSTER SETSLOT 2611 MIGRATING`. (Redis has 16,384 slots, so `account:7` is in slot 2,611 there.)
2. For each group of keys, the old server gets `MIGRATE`. It locks them, sends them over, waits for the `OK` and deletes them. While it does that, it does nothing else. [[17]](#r17)
3. A client that asks the old server for a key that's gone gets `ASK`: "for this one question, try there".
4. At the end `CLUSTER SETSLOT 2611 NODE` changes the owner, and from then on the answer is `MOVED`.

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant A as Old server
    participant B as New server
    A->>B: RESTORE-ASKING account:7
    B-->>A: +OK
    Note over A: deletes the key
    C->>A: GET account:7
    A-->>C: -ASK 2611 10.20.19.1:6379
    C->>B: ASKING, GET account:7
    B-->>C: 400.00
    Note over A,B: all keys are over,<br/>the owner changes
    C->>A: GET account:7
    A-->>C: -MOVED 2611 10.20.19.1:6379
```
*Figure 14: `ASK` is for one question, `MOVED` is for good. Only after `MOVED` does the client correct its map.*

The same as bytes, computed from the format by `wire.py`:

```text
$ python3 wire.py
account:7: CRC16 51763, slot 2611
DUMP payload: 00 06 34 30 30 2e 30 30 0c 00 11 b9 4c 69 64 8d d7 3e (18 bytes)
source -> target    72 bytes  b'*4\r\n$14\r\nRESTORE-ASKING\r\n$9\r\naccount:7\r\n$1\r\n0\r\n$18\r\n\x00\x06400.00\x0c\x00\x11\xb9Lid\x8d\xd7>\r\n'
target -> source     5 bytes  b'+OK\r\n'
client -> source    28 bytes  b'*2\r\n$3\r\nGET\r\n$9\r\naccount:7\r\n'
source -> client    27 bytes  b'-ASK 2611 10.20.19.1:6379\r\n'
client -> target    44 bytes  b'*1\r\n$6\r\nASKING\r\n*2\r\n$3\r\nGET\r\n$9\r\naccount:7\r\n'
target -> client    17 bytes  b'+OK\r\n$6\r\n400.00\r\n'
later, any client   28 bytes  b'*2\r\n$3\r\nGET\r\n$9\r\naccount:7\r\n'
source -> client    29 bytes  b'-MOVED 2611 10.20.19.1:6379\r\n'
```

`*4` says that four words follow, and `$14` that the next one has 14 bytes. The last word of the first message is the key's value as the old server stores it:

| Bytes | Meaning |
|---|---|
| `00` | the type: a text |
| `06` | its length, 6 |
| `34 30 30 2e 30 30` | `400.00` |
| `0c 00` | version 12 of the storage format, the smaller byte first [[18]](#r18) |
| `11 b9 4c 69 64 8d d7 3e` | a check sum over everything before it, so that no broken value is accepted |

**`ASKING` isn't politeness.** The new server isn't the owner yet, so it answers normal questions with `MOVED` to the old one. Without the extra word, a client with a wrong map would create a key there while the old server still has it. The permission holds for exactly one command. [[17]](#r17)

**Where it hurts.** `MIGRATE` stops both servers for as long as the transfer of its keys takes. [[30]](#r30) With one large key, a list with millions of entries, everybody else waits for that long. A command that needs two keys, one here and one there already, gets `TRYAGAIN`. [[17]](#r17) And a mover that dies in the middle leaves a slot in two halves, until somebody cleans up.

**So newer versions do what Jonna does.** Valkey 9.0 and Redis 8.4 have *atomic slot migration*. [[16]](#r16)[[19]](#r19) In Valkey, a copy of the process takes a snapshot of the slot and sends it, while the server collects the changes. They're sent afterwards, then the writes pause for a moment, and the whole slot changes its owner at once. Until then the new server hides the half-finished slot. [[16]](#r16)

In Redis 8.4 the *new* server is told to fetch the slot:

```bash
redis-cli -h 10.20.19.1 CLUSTER MIGRATION IMPORT 2611 2611
```

In Valkey 9.0 the *old* server is told to give it away. `<new-id>` stands for the name of the new node in the cluster:

```bash
redis-cli -h 10.20.3.1 CLUSTER MIGRATESLOTS SLOTSRANGE 2611 2611 NODE '<new-id>'
```

Both commands come from the manuals and weren't run here.

<a id="op-22"></a>
## `OP-22` Rebalance Oscillation
<!-- Running It | When a balancer means well | How a balancer at noon takes its own work for customers -->
Gustav sees a full street in front of room 3, thinks "too busy", and sends more carts. A program can do that every ten seconds.

Shard 3 is at 80 %, the others at 55 %. It's noon. The hasty balancer follows a simple rule: if the fullest disk is 5 points above the emptiest, move a slot. One copy adds 25 points to both disks. What it sees next is a shard 3 at 105 %, even fuller than before, and a new shard at 80 %, which looks like a second problem.

```text
$ python3 balancer.py
an hour of balancing        moves    copied   worst disk   minutes above 100 %   fullest afterwards
hasty, at noon                316     613 GB      579%              59                     70%   16 still open
  only: 10 MB/s               276     496 GB      294%              54                     65%   45 still open
  only: the band               64     128 GB      579%              12                     61%   0 still open
  only: customers count       360     678 GB      902%              60                     60%   33 still open
  only: orders count           15      30 GB      350%               4                     61%   0 still open
  only: one copy a server      15      30 GB      105%               3                     61%   0 still open
calm, 50 MB/s at noon          15      30 GB      105%               3                     61%   0 still open
calm, 10 MB/s at noon          15      30 GB       85%               0                     61%   0 still open
calm, 50 MB/s at night         15      30 GB       57%               0                     24%   0 still open
```

![Two curves over an hour. With the hasty balancer the busiest disk is asked for more than 100 percent from the second minute on and up to more than 500. With the calm one it stays at 85 percent or below and falls to 61](./figures/noon.svg)
*Figure 15: Both start with the same small problem. The calm one, here with 10 MB/s, solves it within the hour. The hasty one becomes the problem. At 50 MB/s the calm one would go up to 105 % for three minutes. Computed by balancer.py.*

A disk that's asked for more than it can do serves everybody in part. So each copy takes longer, more copies overlap, and every copy makes two more servers look busy. The loop feeds itself. About every thirteen minutes a wave of copies ends together, the disks are free for a moment, and the next wave begins. After an hour it has moved a third of the database, and it's still going.

The calm balancer has four rules. The lines that begin with "only" add a single one of them to the hasty balancer, and not every rule does what one would expect:

| Rule | Alone, against the loop | What it's for | What it costs |
|---|---|---|---|
| One copy at a time for each server | **ends it**: 15 moves | a server that copies can't be chosen again | on a large cluster it slows the balancing |
| Nothing within **10 % above the mean** | ends it after a while: 64 moves, and 12 minutes above 100 % | saves moves for a difference that nobody feels | the fullest stays at 61 %, while the mean is 57 % |
| 10 MB/s instead of 50 | doesn't end it: 276 moves | lowers the peak from 105 to 85 %, once the loop is gone | 15 slots take 52 minutes instead of 12 |
| Count only what **customers** use | **makes it worse**: 360 moves | copies don't look like customers | the database has to keep the two apart |

The line about the customers is a surprise. A slot that's being copied still serves its customers on shard 3 until it has arrived. So shard 3 looks just as busy as before, and every ten seconds the balancer orders one more copy. Gustav has sent a cart, sees that the room is still full, and sends another. Whoever allows more than one copy for each server has to count a slot at its new place as soon as the order is given. That's the line "only: orders count". It ends the loop too, after the same 15 moves. But they nearly all run at once, and for four minutes shard 3's disk is asked for up to 350 %. So this rule replaces none of the limits.

By hand: the mean is (15 × 55 + 80) / 16 = 56.6 %, the border 62.2 %. Each slot of shard 3 is worth 80 / 64 = 1.25 points. (80 - 62.2) / 1.25 = 14.2, so 15 slots.

**At night** the same 15 moves at full speed never go above 57 %. The best time to move data is when nobody is looking, and the second best is slowly. A window has one weakness: if a shard becomes too full at noon, the window says no. For that, a person needs a switch.

<a id="op-23"></a>
## `OP-23` Re-Replication Delay
<!-- Running It |  | Why a balancer should wait before it replaces a lost copy -->
Room 5 is locked in the morning, and nobody knows why. If Jonna at once has all folders of room 5 copied again, she may be done when the teacher comes back with the key.

Each slot usually exists on several servers. If one server falls silent, its copies are missing, and the balancer makes new ones. With 1,024 slots that's quick, because fifteen others share the work: each one reads 25 MB/s and writes 25 MB/s, so it's 125 GB / (15 × 25 MB/s) = 333 s. So quick that a restart of a few minutes copies nearly everything for nothing:

```text
$ python3 model.py wait
a dead shard's 64 slots, copied by 15 others at once: 333 s
wait before copying   a restart of 5 min   gone for good: copies are back after
           0 min        112 GB in vain        5.6 min
           1 min         90 GB in vain        6.6 min
           5 min          0 GB in vain       10.6 min
          15 min          0 GB in vain       20.6 min
          30 min          0 GB in vain       35.6 min
```

| System | Waits before it replaces copies (default) |
|---|---|
| Elasticsearch 8.19 | 1 minute [[20]](#r20) |
| CockroachDB | 5 minutes [[7]](#r7) |
| TiKV | 30 minutes [[21]](#r21) |

During the wait, one copy too few exists. How bad that is depends on how many are left: with two of three, five minutes are a small risk. With one of two it's a bet.

**In April 2011 the waiting was missing, and so was a brake.** At Amazon a network change cut off many storage servers from their copies. When the network was back, all of them looked for space for new copies at the same moment. The free space was soon used up, and the rest searched on in a loop, without pausing long enough in between. In the end, 13 % of the volumes in that zone were stuck. Amazon's own report calls it a *re-mirroring storm*. [[22]](#r22) [Block Storage (EBS)](../../../data-storage/files-blocks-objects/block-storage/README.md) tells more about it.

A loss of many copies at once is probably one cause and not many. So a balancer has an upper limit: if more than, say, a tenth of all servers are missing, it stops and calls a person.

<a id="op-24"></a>
## `OP-24` Verification & Reverse Stream
<!-- Running It |  | What to compare before and after the cutover, and how long the way back stays open -->
Before Jonna throws anything away, she lays both folders side by side.

| Check | When | Finds | Doesn't find |
|---|---|---|---|
| Count the rows | after catching up | a table that's missing | **the lost payments of our first run: the count was right** |
| Compare sums over ranges, both sides at the same log position | before the cutover | every difference | what goes wrong later |
| Ask both sides, compare answers | days before | wrong indexes, wrong rights, slow queries | rows that nobody asks for |
| Look for new writes on the old shard | after the cutover, for days | a program with a map of its own | |
| Compare the totals of money | always | what all others missed | where it happened |

The words "at the same log position" are the hard part of the second line. Two sides that are compared while changes are on the way always differ a little. Stripe compares two snapshots of the same moment, which also spares the busy shards. [[1]](#r1) How sums over ranges find one wrong row among millions is shown in [Live Data Migration](../../../system-design/system-evolution/live-data-migration/README.md).

**The way back.** The moment shard 19 opens, a second stream begins, from 19 to 3. As long as it runs, shard 3 is only a cutover away from being the owner again. Two things belong to it:

- **A mark on each change that the stream itself has written.** Otherwise the change goes from 19 to 3, is a change there, and goes back to 19, without end. Stripe's replication marks its writes for this reason. [[1]](#r1) PostgreSQL has `origin = none` for the subscription. [[12]](#r12)
- **An end.** The old rows take up the space for which the whole move was made. Notion's old servers kept following the new ones after its switch, in case they were needed. [[2]](#r2) A day is enough for most slots. A date in the calendar is better than "when we're sure".

<a id="op-25"></a>
## `OP-25` In-Flight Work
<!-- Running It |  | Transactions, jobs and caches that still know the old address -->
The folder has moved. But in the staff room lies a list, "bring 25 books to room 3 on Friday".

| Still knows the old shard | What goes wrong | What helps |
|---|---|---|
| A long transaction | the cutover waits for it, and all new writes wait too | a time limit: the cutover gives up, or the transaction does |
| A transfer over two shards, half done | Ana's side is prepared on shard 3, the end of it is looked for on 19 | don't close a slot with a prepared transaction in it, or move it along |
| A job in a queue: "clean up, shard 3" | it runs on the wrong shard | jobs carry the key or the slot, **never the number of a shard** |
| A cache with the shard in its key | an old value | the same: no shard in the key |
| A number giver on each shard | shard 19 begins at 1 again | set it before opening, with a distance |
| A report that reads one shard after the other | the slot is counted twice or not at all | read as of one moment, or not during moves |

T1 is harmless in this respect. Ana's slot moves, Bruno's 583 stays on shard 7. If the transfer runs as two steps with a message in between, the second step carries `account:27` and finds Bruno wherever he is.

**Shopify** has a lock for all of this. Every web request and every job that works for a shop holds a shared part of it, so any number can work side by side. The program that moves the shop asks for the whole lock. It gets it when everybody has let go, and then nobody new comes in. Jobs that don't belong to a single shop hold a similar lock for all. If the mover doesn't get its lock in time, it gives the move up. [[8]](#r8) That's Jonna's "nobody writes for one minute", with the difference that she waits until the last pen lies on the table.

<a id="rc-26"></a>
## `RC-26` Asana's Second Mover
<!-- Real Cases | Moves in production | How two orders for one shard deleted the new copy -->
**What people saw.** The users of one shard couldn't enter anything any more. When it was repaired, their last few minutes of work were gone. Asana told it in April 2015, and doesn't say on which day it happened. [[23]](#r23)

**What happened inside.** Asana had a single database and moved its customers' workspaces out of it, one shard after the other. One process copied, a second one copied again whatever was changed meanwhile. A lock table on each database said whether a shard was there, so an old process couldn't write to the old place. The mover itself was careful. The scripts that gave it its orders were less so, and gave two orders for the same shard. [[23]](#r23)

![Three steps. The order says: move shard X to Y, from wherever it is. The first mover brings X from the main database to Y. The second mover starts, finds X on Y, and so moves from Y to Y: it empties the target and then has nothing to copy](./figures/asana.svg)
*Figure 16: "From wherever it is now" was right when the order was written, and deadly when it was carried out.*

**The cause** was the order "move shard X to database Y". It didn't say from where. When the second mover came, X was already on Y. So it moved from Y to Y, and its script began by deleting the rows on the target. That line was there for a good reason. In the first test, with Asana's own data, the copy had brought new links between objects, but never removed deleted ones, and a task could come back into a list. [[23]](#r23)

**What was changed.** The shard was read from the original database again, which was still there, and that cost the last few minutes of writes. The scripts now refuse to move from a database to itself. [[23]](#r23)

**The rule**: the check belongs directly in front of the deleting: "does the target serve this slot?" The refusal "from = to" catches the second order when it comes late. A mover that has slept through the first move is only caught by a number that the shard compares, as [exercise 2](#by-32) shows. In the school: before you empty room 19, look whether a class sits in it.

**And a second lesson.** The moves should free the full main database. A few days after Asana had started more of them, it filled up faster than before: the notes that the movers kept were stored on that same database. When they were put elsewhere, the rate fell sharply. [[23]](#r23)

<a id="rc-27"></a>
## `RC-27` Stripe's Gate
<!-- Real Cases |  | A number on every request, less than two seconds, and 1.5 petabytes -->
**What people saw.** Nothing. That was the aim: more than 2,000 shards with petabytes of payment data, and over five million queries a second. [[1]](#r1)

**What happened inside.** The six steps are Jonna's, with one more for the check: note the move and build the indexes on the new shard, load a snapshot of moment T, replay all changes since T, compare, switch, clean up. Three details are worth stealing.

- **The changes don't come from the shard.** They're read from Kafka and from an archive, to which each shard's log goes anyway. So the move takes no reading time from customers, and a long copy doesn't depend on how long the shard keeps its log.
- **Sorted loading.** Filling the new shard was too slow, and larger groups and other settings hardly helped. Then the rows were sorted by the most common index before loading. That made it ten times as fast, because neighbors are now written next to each other.
- **The gate.** Every request carries a number. For the switch, the number on the old shard is raised, and from this moment it rejects all reads and writes for the piece. The last changes are carried over, the map gets the new address with the new number, and the proxies (the programs between Stripe's applications and its shards) fetch it. All this takes less than two seconds, and the rejected requests succeed when they're repeated. [[1]](#r1)

**What came of it.** In 2023 Stripe used it in the other direction: 1.5 petabytes were moved to pack thousands of half-empty databases together, and about three quarters of the shards were no longer needed. [[1]](#r1)

**The rule**: let the old shard refuse first, then change the map. In the school: first the note on the door, then the plan at the entrance.

<a id="rc-28"></a>
## `RC-28` Notion's Great Re-shard
<!-- Real Cases |  | From 32 to 96 servers in 2023, and why the indexes came last -->
**What people saw.** At worst a "saving" sign for about a second. [[2]](#r2)

**What happened inside.** [Choosing a Shard Key](../choosing-a-shard-key/README.md) tells how the 480 pieces came about. Toward the end of 2022 some of Notion's 32 databases were above 90 % of their processors at peak times, and New Year with its new users was near. The 480 logical shards were spread over 96 machines. PostgreSQL's logical replication did the copying, as in our own run, with three publications of five schemas on each old server. For the switch, a proxy (a program between the application and the databases) held back all traffic. The team checked that the new servers had everything, pointed the proxy to them, took away the application's right to use the old ones, and turned the stream round. [[2]](#r2)

**The value that counted.** The first copy took three days. The team then created the new tables without indexes and built these after the copy. That took 12 hours. [[2]](#r2) An index is a sorted list. Filling it row by row means a jump to another place for every row, and building it once at the end means sorting once. It's Stripe's discovery again, from the other side.

**What the check could say.** A part of the reads was asked twice, on the old and the new server, with a pause of one second for the stream, and only for answers of up to five rows. Nearly 100 % were equal, and Notion says what the rest *probably* was: queries without a fixed order, or a stream that was late. [[2]](#r2)

**The rule**: the longest phase is the copy, so that's where the days are won. In the school: put the sheets into the folder first, and make the table of contents at the end.

<a id="rc-29"></a>
## `RC-29` Indiana Bell, 1930
<!-- Real Cases |  | A telephone exchange turned by 90 degrees while people went on calling -->
**What people saw.** Little. The offices went on working, and more than five hundred long-distance lines were in use while their building was moving. [[24]](#r24)

![A brown office building of eight floors in 1930, behind a construction fence. A long covered walkway leads in a curve from the street to its entrance](./figures/indiana-bell.jpg)
*Figure 17: The Indiana Bell Telephone building in Indianapolis, 1930. Photo: William H. Bass Photo Company, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Indiana_Bell_Telephone_building,_1930.jpg).*

**What happened inside.** The company needed a larger house on the same ground. Instead of tearing the old one down, it had 11,000 tons turned on rollers, with jacks watched by 18 men, between October 14 and November 15, 1930. The speed was about 15 inches an hour, too slow to feel. [[24]](#r24)

**What made it possible** was slack. The cables were spliced to longer, armored ones that could follow the movement. For the people there was a walkway: look at the curve in the picture. [[24]](#r24)

**The rule** is older than any database, and the same: go slowly enough that nobody notices, and leave everything that leads in a bit longer than it has to be. For us, the slack is the client's patience of a few hundred milliseconds, and its second try.

# Build your own
A payment service with shards, a slot that moves, a map with a number, and a mover that dies sixteen times. Python 3.9 or later, nothing to install. Save the files in one folder, because each step imports the ones before.

<a id="by-30"></a>
## `BY-30` Five Steps to a Mover
<!-- Build Your Own | Python, no packages | From a lost payment to a plan for the 17th server -->
**Step 1: lose a payment.** Slots, shards, a map, and Jonna's first try.

```python
# Step 1: a slot is copied to another shard, and meanwhile somebody pays. Run: python3 step1.py
from binascii import crc_hqx

def slot(key):                                  # the class of a key: never changes
    return crc_hqx(key.encode(), 0) % 1024      # CRC16, the same rule as in Redis Cluster

shards = {n: {} for n in range(32)}             # shard -> slot -> key -> balance in cents
shard_of = {s: s % 16 for s in range(1024)}     # the shard map, the plan at the entrance

def write(key, change):
    rows = shards[shard_of[slot(key)]].setdefault(slot(key), {})
    rows[key] = rows.get(key, 0) + change

def read(key):
    return shards[shard_of[slot(key)]][slot(key)][key]

if __name__ == "__main__":
    write("account:7", 50000)                   # Ana has 500.00
    s = slot("account:7")
    print(f"account:7 is in slot {s}, on shard {shard_of[s]}")
    copy = dict(shards[3][s])                   # the folder is copied ...
    write("account:7", -10000)                  # ... and Ana pays 100.00 while the copy is on its way
    print(f"Ana pays 100.00 and sees {read('account:7') / 100:.2f}")
    shards[19][s] = copy                        # the copy arrives
    shard_of[s] = 19                            # the plan is changed
    del shards[3][s]                            # the old folder is thrown away
    print(f"after the move, on shard {shard_of[s]}: {read('account:7') / 100:.2f}")
```

```text
$ python3 step1.py
account:7 is in slot 563, on shard 3
Ana pays 100.00 and sees 400.00
after the move, on shard 19: 500.00
```

Ana's 100.00 are back in her account, and no line of the program is wrong by itself. The mistake lies in the order.

**Step 2: a log.** Each shard writes down its changes, and the mover carries them over in rounds. `clock` lets time pass: during that time the other customers' payments happen.

```python
# Step 2: every shard keeps a numbered log of its changes, and the mover uses it. Run: python3 step2.py
from step1 import slot

class Shard:
    def __init__(self, name):
        self.name, self.slots, self.log = name, {}, []
    def write(self, key, change):
        rows = self.slots.setdefault(slot(key), {})
        rows[key] = rows.get(key, 0) + change
        self.log.append((slot(key), key, rows[key]))        # the slip: the new value, not "minus 100"
    def apply(self, key, value):
        self.slots.setdefault(slot(key), {})[key] = value

def move(s, old, new, clock, say=print, copy=39.06, batch=0.5):
    """Copies slot s while others write. clock(until) lets time pass, and their writes happen. Returns the pause."""
    place = len(old.log)                                    # first the box for the slips ...
    snapshot = dict(old.slots.get(s, {}))                   # ... then the copy
    say(f"{clock(0):8.2f} s  log at {place}, the copy begins")
    clock(clock(0) + copy)                                  # 1.95 GB at 50 MB/s
    new.slots[s] = snapshot
    say(f"{clock(0):8.2f} s  copy done, the log is at {len(old.log)}")
    def catch_up():
        nonlocal place
        news = [c for c in old.log[place:] if c[0] == s]; place = len(old.log)
        for _, key, value in news: new.apply(key, value)
        return len(news)
    while True:                                             # rounds, until little is left
        n = catch_up(); clock(clock(0) + n / 2000 + batch)  # 2,000 changes a second, sent twice a second
        say(f"{clock(0):8.2f} s  {n} changes carried over")
        if n <= 10: break
    old.closed = s; start = clock(0)                        # "nobody writes for one minute"
    clock(start + 0.10)                                     # what has begun may finish
    n = catch_up(); clock(start + 0.15)
    say(f"{clock(0):8.2f} s  nobody writes, the last {n} changes carried over")
    return start

def writer(old, events):
    """events: (second, key, change), in order. A write during the pause waits."""
    now, waiting = [0.0], []
    def clock(until):
        while events and events[0][0] <= until:
            t, key, change = events.pop(0)
            if getattr(old, "closed", None) == slot(key): waiting.append((t, key, change))
            else: old.write(key, change)
        now[0] = max(now[0], until)
        return now[0]
    return clock, waiting

if __name__ == "__main__":
    three, nineteen = Shard("shard 3"), Shard("shard 19")
    three.write("account:7", 50000); three.write("account:1018", 50000)    # two accounts of slot 563
    events = [(21.40, "account:7", -10000)]                 # T1: Ana pays Bruno 100.00 in the middle of the copy
    events += [(0.08 + 0.2 * i, "account:1018", -1) for i in range(300)]   # and others pay, five times a second
    clock, waiting = writer(three, sorted(events))
    start = move(563, three, nineteen, clock)
    end = clock(start + 0.20)                               # the map gets its new line
    for t, key, change in waiting: nineteen.write(key, change)
    print(f"{end:8.2f} s  the map says shard 19. Writes that waited: {len(waiting)}, for {end - waiting[0][0]:.2f} s")
    print(f"account:7 on shard 19: {nineteen.slots[563]['account:7'] / 100:.2f}")
    assert nineteen.slots[563] == {"account:7": 40000, "account:1018": 50000 - sum(0.08 + 0.2 * i <= end for i in range(300))}
```

```text
$ python3 step2.py
...
   40.36 s  the map says shard 19. Writes that waited: 1, for 0.08 s
account:7 on shard 19: 400.00
```

The whole output stands in [Account 7 in Slow Motion](#mv-16). New is the first line of `move`: the place in the log is taken before the copy. The log holds the new balance and not the difference, so adding it twice does no harm.

**Step 3: a map with a number**, and shards that refuse.

```python
# Step 3: the map has a number, and a shard refuses what isn't its own. Run: python3 step3.py
from step1 import slot

class Moved(Exception): pass

class MapStore:                                             # the plan at the entrance, there's only one
    def __init__(self): self.epoch, self.shard_of = 7, {s: s % 16 for s in range(1024)}
    def switch(self, s, shard):
        self.epoch += 1; self.shard_of[s] = shard
        return self.epoch

class Shard:
    def __init__(self, n, store, check=True):
        self.n, self.check, self.slots, self.epoch = n, check, {}, {}   # epoch: slot -> number under which it's ours
        for s, shard in store.shard_of.items():
            if shard == n: self.slots[s], self.epoch[s] = {}, store.epoch
    def write(self, key, change, epoch):
        s = slot(key)
        if self.check and s not in self.epoch: raise Moved(f"slot {s} isn't on shard {self.n}")
        if self.check and epoch < self.epoch[s]: raise Moved(f"map {epoch} is older than {self.epoch[s]}")
        rows = self.slots.setdefault(s, {}); rows[key] = rows.get(key, 0) + change
        return rows[key]

class Client:
    def __init__(self, name, store, shards):
        self.name, self.store, self.shards, self.asked = name, store, shards, 0
        self.learn()
    def learn(self): self.epoch, self.map = self.store.epoch, dict(self.store.shard_of)
    def write(self, key, change):
        while True:
            self.asked += 1; n = self.map[slot(key)]
            try: return n, self.shards[n].write(key, change, self.epoch)
            except Moved as e:
                print(f"  {self.name} asks shard {n} with map {self.epoch}: MOVED, {e}")
                self.learn()                                # the note on the door

def switch(s, old, new, store):
    rows = old.slots.pop(s); old.epoch.pop(s, None)         # the old shard refuses first ...
    epoch = store.switch(s, new.n)                          # ... then the map changes ...
    new.slots[s], new.epoch[s] = rows, epoch                # ... then the new shard opens
    return epoch

def town(check=True):
    store = MapStore(); shards = {n: Shard(n, store, check) for n in range(32)}
    return store, shards

if __name__ == "__main__":
    store, shards = town()
    ana, sorensen = Client("Ana", store, shards), Client("Sorensen", store, shards)
    print("map 7:", ana.write("account:7", 50000))
    print("the slot moves, the map is now", switch(563, shards[3], shards[19], store))
    ana.learn()
    print("Ana's new map:", ana.write("account:7", -10000))
    print("an old map in the pocket:"); print("  then", sorensen.write("account:7", -500))
    assert shards[19].slots[563]["account:7"] == 39500 and sorensen.asked == 2
```

```text
$ python3 step3.py
map 7: (3, 50000)
the slot moves, the map is now 8
Ana's new map: (19, 40000)
an old map in the pocket:
  Sorensen asks shard 3 with map 7: MOVED, slot 563 isn't on shard 3
  then (19, 39500)
```

Look at the order in `switch`: the old shard lets go, the map changes, the new one opens. In between, nobody has the slot. That's the pause.

**Step 4: a mover that dies.** Everything that has to survive lies in `World`, and the notebook is part of it.

```python
# Step 4: the mover dies at each step, and a new one goes on from its notebook. Run: python3 step4.py
from step3 import town

STEPS = ["empty the target", "copy", "catch up", "close shard 3", "last changes", "change the map", "open shard 19", "delete the rest"]
class Dead(Exception): pass
class TooOld(Exception): pass

class World:
    """What survives a dead mover: the shards, their log, the map, and the notebook."""
    def __init__(self, check=True):
        self.store, self.shards = town()
        self.check, self.newest = check, {3: 0, 19: 0, "map": 0}        # the highest mover number that each one has heard
        self.log, self.ana, self.refused = [], 0, 0
        self.notebook = {"number": 1, "slot": 563, "from": 3, "to": 19, "next": 0, "place": 0}
        self.pay(50000)
    def tell(self, who, number, work):
        """An order to a shard or to the map. Whoever gets it checks the number, in the same moment in which it's done."""
        if self.check and number < self.newest[who]: raise TooOld(f"{who} has heard mover {self.newest[who]}, not {number}")
        self.newest[who] = number
        return work()
    def pay(self, change):                                  # Ana's client always reads the newest map
        n = self.store.shard_of[563]
        try: value = self.shards[n].write("account:7", change, self.store.epoch)
        except Exception: self.refused += 1; return
        self.log.append((n, value)); self.ana += change     # only what was confirmed counts

def mover(w, die_in=None, after=False, nap=lambda: None):
    """Does the steps from the notebook on. Dies in step die_in, before or after its work, but always before the note."""
    b = w.notebook; old, new, s, me = w.shards[b["from"]], w.shards[b["to"]], b["slot"], b["number"]
    if old is new: raise ValueError("from and to are the same shard")
    while b["next"] < len(STEPS):
        i = b["next"]; name = STEPS[i]; work = {}
        if i == die_in and not after: raise Dead(name)
        if name == "empty the target":
            if s in new.epoch: raise ValueError("the target serves this slot")
            w.tell(new.n, me, lambda: new.slots.pop(s, None)); work = {"place": len(w.log)}     # the place in the log, before the copy
        elif name == "copy":
            rows = w.tell(old.n, me, lambda: dict(old.slots[s])); nap()                         # read here ...
            w.tell(new.n, me, lambda: new.slots.update({s: rows}))                              # ... written there
        elif name in ("catch up", "last changes"):
            for n, value in w.log[b["place"]:]:             # sets a value, so twice does no harm
                if n == old.n: w.tell(new.n, me, lambda: new.slots[s].update({"account:7": value}))
            work = {"place": len(w.log)}
        elif name == "close shard 3": w.tell(old.n, me, lambda: old.epoch.pop(s, None))
        elif name == "change the map":                      # the point of no return
            if w.store.shard_of[s] != new.n: w.tell("map", me, lambda: w.store.switch(s, new.n))
        elif name == "open shard 19": w.tell(new.n, me, lambda: new.epoch.update({s: w.store.epoch}))
        elif name == "delete the rest": w.tell(old.n, me, lambda: old.slots.pop(s, None))
        if i == die_in and after: raise Dead(name)
        if w.check and w.notebook["number"] != me: raise TooOld("the notebook belongs to a newer mover")
        b.update(work, next=i + 1)                          # one write into the notebook
        w.pay(-100)                                         # Ana pays 1.00 after every step

def play(die_in, after):
    w = World()
    try: mover(w, die_in, after)
    except Dead: pass
    before = w.refused
    for _ in range(3): w.pay(-100)                          # while nobody moves anything
    waits = w.refused - before
    w.notebook = dict(w.notebook, number=2)                 # the next one gets a higher number and reads the notebook
    mover(w)
    owners = [n for n in w.shards if 563 in w.shards[n].epoch]
    left = [n for n in w.shards if w.shards[n].slots.get(563)]
    assert owners == left == [19] and w.shards[19].slots[563]["account:7"] == w.ana
    return waits

if __name__ == "__main__":
    print("dies ...            before its work        after it, before the note")
    for i, name in enumerate(STEPS):
        text = ["Ana can't pay" if play(i, after) else "Ana pays on" for after in (False, True)]
        print(f"{name:18}  {text[0]:21}  {text[1]}")
    print(f"{2 * len(STEPS)} deaths, 16 new movers, no cent lost, one owner each time")
```

```text
$ python3 step4.py
...
16 deaths, 16 new movers, no cent lost, one owner each time
```

The table before this line stands in [Mover Crash Recovery](#mv-19). `tell` is the place where a shard compares the mover's number. The `assert` in `play` is the promise: after each death and each new mover there's one owner, one copy, and every cent.

**Step 5: a plan.** Which slots should go to the 17th server?

```python
# Step 5: a plan for the 17th server that moves as little as possible. Run: python3 step5.py
from collections import Counter

def plan(load, owner, servers, band=0.0, limit=1024):
    """Greedy: from the fullest server to the emptiest, the slot that narrows the gap most. Stops inside the band."""
    owner = dict(owner); total = {n: 0.0 for n in servers}; moves = []
    for s, n in owner.items(): total[n] += load[s]
    mean = sum(total.values()) / len(servers)
    while len(moves) < limit:
        empty = min(total, key=total.get)
        for full in sorted(total, key=total.get, reverse=True):         # a server with one huge slot can't be helped: try the next
            gap = total[full] - total[empty]
            if gap <= 2 * band * mean: return moves, owner, max(total.values()) / mean      # near enough
            best = min((s for s in owner if owner[s] == full), key=lambda s: abs(gap / 2 - load[s]), default=None)
            if best is not None and load[best] < gap - 1e-9: break      # the two come closer, and don't just swap
        else: break
        owner[best] = empty; total[full] -= load[best]; total[empty] += load[best]; moves.append((best, full, empty))
    return moves, owner, max(total.values()) / mean

if __name__ == "__main__":
    sixteen = {s: s % 16 for s in range(1024)}
    same = {s: 1.0 for s in range(1024)}
    print("stamp % 17:      ", sum(s % 16 != s % 17 for s in range(1024)), "of 1024 slots move")
    moves, owner, full = plan(same, sixteen, range(17))
    print(f"plan, equal slots: {len(moves)} move, fullest {full:.3f} x the mean")
    assert len(moves) == 1024 // 17 and set(Counter(owner.values()).values()) == {60, 61}
    real = {s: 4000 / 1022 for s in range(1024)}                # 5,000 writes a second in all
    real[563] = 800.0; real[51] = 200.0                         # a very busy slot and a busy one, both on shard 3
    for band in (0.0, 0.1):
        moves, owner, full = plan(real, sixteen, range(17), band)
        print(f"plan by writes, band {band:.0%}: {len(moves)} move, fullest {full:.2f} x the mean, "
              f"slot 563 stays on {owner[563]} with {sum(n == owner[563] for n in owner.values())} slots")
```

```text
$ python3 step5.py
stamp % 17:       960 of 1024 slots move
plan, equal slots: 60 move, fullest 1.013 x the mean
...
```

The other lines stand in [Minimal Movement](#ba-14).

<a id="by-31"></a>
## `BY-31` Break It
<!-- Build Your Own |  | Take the protections away one by one, and open both shards for a moment -->
The program for the three accidents of [Shard Map Epochs](#mv-18), each without its protection and with it:

```python
# Break it: three accidents, each without its protection and then with it. Run: python3 break.py
import contextlib, io
from step3 import Client, Moved, switch, town

def nobody_checks(check):
    """The shard takes whatever comes. Its old rows still lie there, for the way back."""
    store, shards = town(check); sorensen = Client("Sorensen", store, shards)
    sorensen.write("account:7", 50000)
    copy = dict(shards[3].slots[563]); switch(563, shards[3], shards[19], store); shards[3].slots[563] = copy
    with contextlib.redirect_stdout(io.StringIO()): where, value = sorensen.write("account:7", -500)
    return f"the write went to shard {where}, shard 19 has {shards[19].slots[563]['account:7'] / 100:.2f}"

def old_map_comes_late(numbers):
    """Maps are sent around. Map 7 was slow and arrives after map 8, again and again."""
    store, shards = town(); old = (store.epoch, dict(store.shard_of))
    c = Client("Sorensen", store, shards); c.learn = lambda: None
    switch(563, shards[3], shards[19], store); new = (store.epoch, dict(store.shard_of))
    refused = 0
    for epoch, shard_of in (new, old, new, old, new, old):
        if not numbers or epoch > c.epoch: c.epoch, c.map = epoch, shard_of
        try: shards[c.map[563]].write("account:7", 100, c.epoch)
        except Moved: refused += 1
    return f"{refused} of 6 writes refused"

def slot_comes_back(numbers):
    """563 goes to 19 and back to 3. Then the order 'delete 563 on shard 3' of the first move arrives."""
    store, shards = town(); ana = Client("Ana", store, shards); ana.write("account:7", 50000)
    order = switch(563, shards[3], shards[19], store)           # the order carries the number of its move
    switch(563, shards[19], shards[3], store)
    if not numbers or order > shards[3].epoch[563]: shards[3].slots[563] = {}
    return f"rows of slot 563 on shard 3: {len(shards[3].slots[563])}"

if __name__ == "__main__":
    for name, cure, play in (("a client has an old map", "the shard checks", nobody_checks), ("an old map comes late", "maps have numbers", old_map_comes_late),
                             ("an old order comes late", "orders have numbers", slot_comes_back)):
        for on in (False, True): print(f"{name:24} {cure:19} {'yes' if on else 'no ':4} {play(on)}")
```

```text
$ python3 break.py
a client has an old map  the shard checks    no   the write went to shard 3, shard 19 has 500.00
a client has an old map  the shard checks    yes  the write went to shard 19, shard 19 has 495.00
...
```

Now turn the order of the cutover round. The new shard opens first, and the old one lets go a moment later. In between comes a payment with an old map:

```python
# Break it: the new shard opens before the old one lets go. Run: python3 both.py
from step3 import Client, town

def switch(s, old, new, store, sorensen):
    epoch = store.switch(s, new.n)
    new.slots[s], new.epoch[s] = dict(old.slots[s]), epoch      # the new shard opens ...
    n, balance = sorensen.write("account:7", -10000)            # ... a payment comes with map 7 ...
    print(f"Sorensen pays 100.00 on shard {n}: confirmed, {balance / 100:.2f} left")
    old.slots.pop(s); old.epoch.pop(s)                          # ... and only now the old one lets go

store, shards = town(); sorensen = Client("Sorensen", store, shards)
sorensen.write("account:7", 50000)
switch(563, shards[3], shards[19], store, sorensen)
print(f"shard 19 has {shards[19].slots[563]['account:7'] / 100:.2f}")
```

```text
$ python3 both.py
Sorensen pays 100.00 on shard 3: confirmed, 400.00 left
shard 19 has 500.00
```

The payment was confirmed, and it's gone. For one moment there were two owners, and that was enough.

<a id="by-32"></a>
## `BY-32` Exercises
<!-- Build Your Own |  | A closed account, two movers, a server less, and a move without an end -->
1. **Easy.** Bruno closes his account while the slot is being copied. Which row is wrong afterwards on the new shard, and what does the log have to say?
2. **Medium.** Two orders for the same slot exist, as at Asana. Which check stops the second one if it starts after the first? If it was read before? If its mover had read the old rows already and then slept?
3. **Medium.** Shard 5 is to be taken out of service. How many slots move, how full are the others, and how long does it take?
4. **Hard.** Compute the catching up in rounds, as Jonna does it: each round carries what came during the last one. How many rounds are there at 800, 1,900 and 2,000 writes a second?

<details>
<summary>Answer 1</summary>

The closed account is there again. It was in the snapshot, and a log that knows only new values says nothing about it. A deletion has to be an entry of its own. That was the first error Asana found in its mover.

```python
# Exercise 1: an account is closed while its slot is copied. Run: python3 ex1.py
def move(deletes_travel):
    old, log = {"account:7": 40000, "account:27": 12500}, []
    place, snapshot = len(log), dict(old)               # the box for the slips, then the copy
    del old["account:27"]; log.append(("account:27", None))         # None says: this row is gone
    old["account:7"] = 39000; log.append(("account:7", 39000))
    new = snapshot
    for key, value in log[place:]:
        if value is not None: new[key] = value
        elif deletes_travel: new.pop(key, None)
    return old, new

for travel in (False, True):
    old, new = move(travel)
    print(f"deletions travel: {travel!s:5}  shard 3 {sorted(old)}, shard 19 {sorted(new)}")
assert old == new
```

```text
$ python3 ex1.py
deletions travel: False  shard 3 ['account:7'], shard 19 ['account:27', 'account:7']
deletions travel: True   shard 3 ['account:7'], shard 19 ['account:7']
```

</details>

<details>
<summary>Answer 2</summary>

Each case needs a stronger check than the one before. "From" and "to" are the same: refuse. The order still says "from 3", but shard 19 serves the slot by now: never empty a shard that serves it. And the mover that's already past this check does harm that no look at the map can prevent any more: it writes old rows over new ones. Only the shard can stop it, by comparing numbers in the moment of writing. That's `tell` in step 4. Here the comparison is switched off once:

```python
# Exercise 2: two movers for one slot. Run: python3 ex2.py
from step4 import TooOld, World, mover

def order(w):                                           # "move slot 563 to database 19", wherever it is now
    return {"number": 1, "slot": 563, "from": w.store.shard_of[563], "to": 19, "next": 0, "place": 0}

w = World(); mover(w)                                   # the first order is done, 563 lives on shard 19
w.notebook = order(w)                                   # the second one was still in the queue
try: mover(w); print("done")
except ValueError as e: print("a second order, begun after the first:", e)

w = World(); second = order(w); mover(w)                # the second one read "from 3", then slept
w.notebook = second
try: mover(w); print("done")
except ValueError as e: print("a second order, read before the first ended:", e)

def falls_asleep(check):
    """Mover 1 has read the rows of shard 3 and falls asleep. Mover 2 takes over and finishes. Then mover 1 writes."""
    w = World(check)
    def nap(): w.notebook = dict(w.notebook, number=2); mover(w)
    try: mover(w, nap=nap); end = "its old rows are written"
    except TooOld as e: end = f"refused, {e}"
    return end, w.ana, w.shards[19].slots[563]["account:7"]

for check in (False, True):
    end, right, there = falls_asleep(check)
    print(f"mover 1 wakes up, numbers {'checked' if check else 'ignored'}: {end}. Ana should have {right / 100:.2f}, has {there / 100:.2f}")
    assert (right == there) == check
```

```text
$ python3 ex2.py
a second order, begun after the first: from and to are the same shard
a second order, read before the first ended: the target serves this slot
mover 1 wakes up, numbers ignored: its old rows are written. Ana should have 488.00, has 491.00
mover 1 wakes up, numbers checked: refused, 19 has heard mover 2, not 1. Ana should have 495.00, has 495.00
```

In the first of the two last lines, three payments of 1.00 are forgotten: Ana made them on shard 19, and mover 1 covered them with old rows from shard 3. So she has 3.00 too much. (She pays 1.00 after every step of a mover, so she has less where more steps were done.)

</details>

<details>
<summary>Answer 3</summary>

64 slots, exactly those that lay on shard 5. The others have 68 or 69 afterwards instead of 64. It takes 64 × 39 s = 42 minutes, because everything comes from one disk.

```python
# Exercise 3: shard 5 is taken out of service. Run: python3 ex3.py
from collections import Counter
from step5 import plan

owner = {s: s % 16 for s in range(1024)}
rest = [n for n in range(16) if n != 5]
moves = []
for s in [s for s in owner if owner[s] == 5]:           # its 64 slots go to whoever has the fewest
    count = Counter(n for n in owner.values() if n != 5)
    n = min(rest, key=lambda n: count[n]); owner[s] = n; moves.append(s)
print(len(moves), "slots move, the others have", sorted(set(Counter(owner.values()).values())))
print("one could do better:", len(plan({s: 1.0 for s in owner}, owner, rest)[0]), "more moves")
print(f"copying at 50 MB/s from one server: {len(moves) * 125 / 64 / 0.05 / 60:.0f} minutes")
assert len(moves) == 64 and max(Counter(owner.values()).values()) == 69
```

```text
$ python3 ex3.py
64 slots move, the others have [68, 69]
one could do better: 0 more moves
copying at 50 MB/s from one server: 42 minutes
```

</details>

<details>
<summary>Answer 4</summary>

Each round is shorter than the one before by the factor `writes / added per second`. At 800 that's 0.4, so the pile melts quickly. At 1,900 it's 0.95, and at 2,000 it's 1: each round is as long as the last. The sum of all rounds is the formula of [Catch-Up Time](#mv-20).

```python
# Exercise 4: how long does the catching up take, and when does it never end? Run: python3 ex4.py
def rounds(copy_seconds, writes, apply):
    """Each round carries what came during the one before. Returns the rounds and their seconds."""
    left, n, seconds = copy_seconds * writes, 0, 0.0
    while left >= 1 and n < 1000:
        t = left / apply; seconds += t; left = t * writes; n += 1
    return n, seconds

for writes in (5, 800, 1500, 1900, 2000):
    n, seconds = rounds(39.0625, writes, 2000)
    print(f"{writes:5} writes a second: " + (f"{n:3} rounds, {seconds:6.1f} s" if n < 1000 else "no end"))
assert abs(rounds(39.0625, 800, 2000)[1] - 39.0625 * 800 / (2000 - 800)) < 0.01
```

```text
$ python3 ex4.py
    5 writes a second:   1 rounds,    0.1 s
  800 writes a second:  12 rounds,   26.0 s
 1500 writes a second:  39 rounds,  117.2 s
 1900 writes a second: 219 rounds,  742.2 s
 2000 writes a second: no end
```

</details>

The page's other programs print its tables and measurements: `python3 model.py times`, or `shape`, `limits`, `catchup`, `cures` and `wait` instead of `times`. Then `python3 balancer.py`, `python3 wire.py`, and `python3 pgmove.py quick` if you have PostgreSQL 17.

# Reference
The mistakes, the formulas, the words, and where the numbers come from.

<a id="rf-33"></a>
## `RF-33` What People Get Wrong
<!-- Reference | For looking up | Nine sentences that sound right -->
| People say | In truth |
|---|---|
| "We copy it at night, then nobody writes" | somebody always does: a job, a customer abroad, a retry. One write is enough for a wrong balance |
| "The number of rows is the same, so the copy is right" | in our measurement it was the same, and more than a thousand payments were missing |
| "The pause depends on how much data there is" | it depends on how far the new shard is behind. the same 89 MB moved with a pause of 23 ms or 423 ms, by one setting |
| "First the new map, then close the old shard" | then two shards take writes. The old one has to refuse first |
| "The clients get the new map, so the shard needn't check" | some client always has the old one |
| "If the mover dies, we start it again" | right before the closing. Between closing and opening it's an outage, and starting again is only safe if each step may be done twice |
| "The new server is empty, so it helps at once" | it helps when the first slots have arrived. Filling it takes 10 to 39 minutes in our example, and costs the old ones speed that they don't have |
| "The balancer runs by itself" | it does, also at noon |
| "Smaller slots cure every slow move" | not if all the writes go to one account. It can't be divided |

<a id="rf-34"></a>
## `RF-34` Formulas
<!-- Reference |  | Copy, catching up, limits and plans, each with the example's values -->
| What | Formula | In the example |
|---|---|---|
| Copy one slot | size / speed | 1.95 GB / 50 MB/s = 39 s |
| Changes that pile up | writes per second × copy time | 800 × 39.06 = 31,250 |
| Catching up | pile / (added - writes), if added > writes | 31,250 / 1,200 = 26 s |
| Load during a move | customers + copies × speed / disk | 55 % + 50 / 200 = 80 % |
| Slots for one new server | slots / (servers + 1), rounded down | 1,024 / 17 = 60 |
| Data that moves from N to M servers | (M - N) / M | 16 to 32: a half |
| Copying a dead server's slots | its data / (others × speed) | 125 GB / (15 × 25 MB/s) = 333 s |
| Days until one has to begin | (limit - used) / growth - days of work | 45 / 1 - 30 = 15 |

<a id="rf-35"></a>
## `RF-35` Glossary
<!-- Reference |  | Every term with its picture from the school -->
| Term | In the school | Meaning |
|---|---|---|
| **Applier** | whoever adds slips to the new folder | the part of the new shard that adds changes from the log |
| **ASK / MOVED** | "for this one question, go there" / the note on the door | Redis' two kinds of redirect |
| **Backlog** | slips in the box | changes that the new shard doesn't have yet |
| **Balancer** | Gustav, or better Jonna | the program that decides which slot goes where |
| **Catching up** | adding the slips | replaying changes until the backlog is small |
| **Cutover** | one minute without writing | the pause in which the owner changes |
| **Dark read** | asking in both houses, and comparing | the same query to old and new, only one answer counts |
| **Epoch** | the number on the plan | a number that grows with each change of the map |
| **Greedy plan** | one cart after the other, always from the fullest room | a plan that takes the best next move each time |
| **Headroom** | the free half of the street | capacity that's kept free for moves and failures |
| **Logical shard, slot** | a class | a part that moves as a whole |
| **Mover** | Jonna | the program that moves a slot |
| **Re-replication** | copying the folders of a locked room | making new copies for those that were lost |
| **Resharding** | a second house, or dividing a class | changing the number of shards |
| **Reverse stream** | slips for the old folder | changes flow back, so that the way back stays open |
| **Snapshot** | the copy as of 9:00 | the data at one position of the log |

<a id="rf-36"></a>
## `RF-36` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Morzaria, Narkhede, "How Stripe's document databases supported 99.999% uptime with zero-downtime data migrations", Stripe, 2024 [link](https://stripe.dev/blog/how-stripes-document-databases-supported-99.999-uptime-with-zero-downtime-data-migrations) | `read` |
| <a id="r2"></a>2 | "The Great Re-shard: adding Postgres capacity (again) with zero downtime", Notion, 2023 [link](https://www.notion.com/blog/the-great-re-shard) | `read` |
| <a id="r3"></a>3 | MongoDB Manual, "Data Partitioning with Chunks" (version 8, opened in December 2026) [link](https://www.mongodb.com/docs/manual/core/sharding-data-partitioning/) | `read` |
| <a id="r4"></a>4 | CockroachDB documentation, "Load-Based Splitting" (stable, opened in December 2026) [link](https://www.cockroachlabs.com/docs/stable/load-based-splitting) | `read` |
| <a id="r5"></a>5 | Vitess 24.0 reference, "Reshard" [link](https://vitess.io/docs/24.0/reference/vreplication/reshard/) | `read` |
| <a id="r6"></a>6 | MongoDB Manual, "Sharded Cluster Balancer" (version 8, opened in December 2026) [link](https://www.mongodb.com/docs/manual/core/sharding-balancer-administration/) | `read` |
| <a id="r7"></a>7 | CockroachDB documentation, "Cluster Settings" (stable, opened in December 2026) [link](https://www.cockroachlabs.com/docs/stable/cluster-settings) | `read` |
| <a id="r8"></a>8 | Madan, "Shard Balancing: Moving Shops Confidently with Zero-Downtime at Terabyte-scale", Shopify Engineering, 2021 [link](https://shopify.engineering/mysql-database-shard-balancing-terabyte-scale) | `read` |
| <a id="r9"></a>9 | Adya et al., "Slicer: Auto-Sharding for Datacenter Applications", OSDI 2016 [link](https://www.usenix.org/system/files/conference/osdi16/osdi16-adya.pdf) | `read` |
| <a id="r10"></a>10 | Vitess 24.0 user guide, "Resharding" [link](https://vitess.io/docs/24.0/user-guides/configuration-advanced/resharding/) | `read` |
| <a id="r11"></a>11 | MongoDB Manual, "Manage Sharded Cluster Balancer" (version 8, opened in December 2026) [link](https://www.mongodb.com/docs/manual/tutorial/manage-sharded-cluster-balancer/) | `read` |
| <a id="r12"></a>12 | PostgreSQL 17 documentation, "CREATE SUBSCRIPTION" [link](https://www.postgresql.org/docs/17/sql-createsubscription.html) | `read` |
| <a id="r13"></a>13 | PostgreSQL 17 documentation, "Row Filters" [link](https://www.postgresql.org/docs/17/logical-replication-row-filter.html) | `read` |
| <a id="r14"></a>14 | PostgreSQL 17 documentation, "Logical Replication: Restrictions" [link](https://www.postgresql.org/docs/17/logical-replication-restrictions.html) | `read` |
| <a id="r15"></a>15 | Redis 8.4.0, `redis.conf` [link](https://raw.githubusercontent.com/redis/redis/8.4.0/redis.conf) | `read` |
| <a id="r16"></a>16 | Valkey documentation, "Atomic slot migration" (since 9.0, opened in December 2026) [link](https://valkey.io/topics/atomic-slot-migration/) | `read` |
| <a id="r17"></a>17 | Redis cluster specification (opened in December 2026) [link](https://redis.io/docs/latest/operate/oss_and_stack/reference/cluster-spec/) | `read` |
| <a id="r18"></a>18 | Redis 8.4.0, `src/rdb.h` [link](https://raw.githubusercontent.com/redis/redis/8.4.0/src/rdb.h) | `read` |
| <a id="r19"></a>19 | Redis documentation, "CLUSTER MIGRATION" (opened in December 2026) [link](https://redis.io/docs/latest/commands/cluster-migration/) | `read` |
| <a id="r20"></a>20 | Elasticsearch 8.19 guide, "Delaying allocation when a node leaves" [link](https://www.elastic.co/guide/en/elasticsearch/reference/8.19/delayed-allocation.html) | `read` |
| <a id="r21"></a>21 | TiDB documentation, "PD Configuration File" (stable, opened in December 2026) [link](https://docs.pingcap.com/tidb/stable/pd-configuration-file) | `read` |
| <a id="r22"></a>22 | "Summary of the Amazon EC2 and Amazon RDS Service Disruption in the US East Region", AWS, 2011 [link](https://aws.amazon.com/message/65648/) | `read` |
| <a id="r23"></a>23 | "Sharding the Asana Database", Asana, 2015 [link](https://asana.com/inside-asana/sharding-is-bitter-medicine) | `read` |
| <a id="r24"></a>24 | "Instead of Moving Mountains, They Moved a Building", Indiana Historical Society, 2024 [link](https://indianahistory.org/blog/instead-of-moving-mountains-they-moved-a-building/) | `read` |
| <a id="r25"></a>25 | Valkey documentation, "History" (opened in December 2026) [link](https://valkey.io/topics/history/) | `read` |
| <a id="r26"></a>26 | MongoDB Manual, "Server Parameters": orphanCleanupDelaySecs (opened in December 2026) [link](https://www.mongodb.com/docs/manual/reference/parameters/) | `read` |
| <a id="r27"></a>27 | PostgreSQL 17 documentation, "DROP SUBSCRIPTION" [link](https://www.postgresql.org/docs/17/sql-dropsubscription.html) | `read` |
| <a id="r28"></a>28 | PostgreSQL 19 documentation, "Logical Replication: Restrictions" [link](https://www.postgresql.org/docs/19/logical-replication-restrictions.html) | `read` |
| <a id="r29"></a>29 | PostgreSQL 17 documentation, "Logical Replication Failover" [link](https://www.postgresql.org/docs/17/logical-replication-failover.html) | `read` |
| <a id="r30"></a>30 | Redis documentation, "MIGRATE" (opened in December 2026) [link](https://redis.io/docs/latest/commands/migrate/) | `read` |
