<!-- AD-08.79 | deep | M -->
# Consumer Groups
`AD-08.79` [Distributed Systems](../../README.md) › Messaging › Messaging Models · about 68 minutes

Several copies of one program share the work of reading a long stream of messages. Each part of the stream belongs to exactly one of them, and when one dies, the others take over its parts. That's how a payment service, a search index or a fraud check keeps up with a busy shop. After this page you can say how many copies you need, how long a dead one goes unnoticed, what's done twice afterwards, and why one slow copy can make all the healthy ones stand still.

The mean part: a copy can call "I'm still here" every three seconds and do nothing at all.

**Needs**: [Log-Based Streaming](../log-based-streaming/README.md), [Failure Detectors & Heartbeats](../../coordination-services/failure-detectors-heartbeats/README.md), both for Level 3. **Leads to**: [Consumer Lag](../../delivery-guarantees/consumer-lag/README.md), [Apache Kafka](../../brokers/apache-kafka/README.md), [Exactly-Once Processing](../../delivery-guarantees/exactly-once-processing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Twelve Streets, Four Children</a></td><td>Why no street ever belongs to two children</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">An Empty Street</a></td><td>How long to wait for somebody who doesn't answer</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Number on the List</a></td><td>Who gets a second paper, and how a list grows old</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">The Duck Pond</a></td><td>Somebody who calls every minute and does nothing</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Paper Round to Computer</a></td><td>The same twelve streets in a web shop</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Groups -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Groups</h3>
    <h8>One partition, one member</h8></td>
    <td nowrap><code>GR-06</code></td><td><a href="#gr-06">Partition Ownership</a></td><td>What the rule gives, and what it forbids</td></tr>
    <tr><td nowrap><code>GR-07</code></td><td><a href="#gr-07">How Many Members</a></td><td>Why the fifth member brings nothing, and the sixth a lot</td></tr>
    <tr><td nowrap><code>GR-08</code></td><td><a href="#gr-08">Three Ways to Rebalance</a></td><td>Whistle, half a whistle, or none</td></tr>
    <tr><td nowrap><code>GR-09</code></td><td><a href="#gr-09">Partition Assignors</a></td><td>Four ways to divide twelve partitions, and what each one moves</td></tr>
    <tr><td nowrap><code>GR-10</code></td><td><a href="#gr-10">Settings & a Safe Loop</a></td><td>What to set, and the order of four lines</td></tr>
    <tr><td nowrap><code>GR-11</code></td><td><a href="#gr-11">Leases, Subscriptions & Pending Lists</a></td><td>The same job in Kinesis, Pulsar and Redis</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 28 minutes</td></tr>
    <!-- The Handover -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Handover</h3>
    <h8>From the last heartbeat to the first record</h8></td>
    <td nowrap><code>HO-12</code></td><td><a href="#ho-12">Handover in Slow Motion</a></td><td>Where 46 seconds go</td></tr>
    <tr><td nowrap><code>HO-13</code></td><td><a href="#ho-13">The Wait for the Slowest</a></td><td>Why a large group stands still longer than a small one</td></tr>
    <tr><td nowrap><code>HO-14</code></td><td><a href="#ho-14">Incremental Rebalance</a></td><td>How to move one street without a whistle</td></tr>
    <!-- On the Wire -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>On the Wire</h3>
    <h8>What members and coordinator really send</h8></td>
    <td nowrap><code>WI-15</code></td><td><a href="#wi-15">Requests & Bytes</a></td><td>The payloads, and where the notebook lies</td></tr>
    <!-- Old Lists -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Old Lists</h3>
    <h8>What the number protects</h8></td>
    <td nowrap><code>FE-16</code></td><td><a href="#fe-16">Generation Fencing</a></td><td>Two different refusals, and what gets through</td></tr>
    <tr><td nowrap><code>FE-17</code></td><td><a href="#fe-17">Records Done Twice</a></td><td>How the time between two commits decides it</td></tr>
    <!-- Limits -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Limits</h3>
    <h8>A record that takes six minutes</h8></td>
    <td nowrap><code>LI-18</code></td><td><a href="#li-18">max.poll.interval.ms Eviction</a></td><td>How one record goes around the group for ever</td></tr>
    <tr><td nowrap><code>LI-19</code></td><td><a href="#li-19">Rolling Restarts & Static Membership</a></td><td>Eighty rebalances for one new version, or none</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three reports</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Very Good Security, 2025</a></td><td>A hundred members that did little else than join</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Cloudflare, 2023</a></td><td>A health check that caused what it was looking for</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Uber, 2021</a></td><td>When one child per street is the wrong rule</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 13 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A coordinator that you can stop and start</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Kiosk in Five Steps</a></td><td>From a list to a handover without a whistle</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It</a></td><td>One child too many, and one house that takes too long</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Commit time, goodbye, badge and health check</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Glossary</a></td><td>The words of the page, each with its picture</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A small town, twelve streets, and four children with bicycles. No computer needed.

<a id="id-01"></a>
## `ID-01` Twelve Streets, Four Children
<!-- The Idea | A scene | Why no street ever belongs to two children -->
Every morning at six, Mrs. Alban opens her kiosk, and four children come for the newspapers: Frida, Matteo, Lorcan and Uma. The town has twelve streets, so each of them gets three.

On the wall hangs a list that says whose street is whose. Next to it lies a notebook. Whenever children have done a good piece of a street, they call Mrs. Alban on their walkie-talkie, and she writes it down: "Mill Street, up to 14".

![A map of the town. Twelve streets in four groups of three, each group in the color of its child. At the kiosk hang list 6, with the streets of each child, and a notebook that says: Mill Street, up to 14](./figures/town.svg)
*Figure 1: One street, one child. The list says who, the notebook says how far. Only the first ten houses of each street are drawn.*

There's one rule that nobody may break: **a street belongs to one child**. With two in the same street, some houses would get two papers, and each child would think that the other one had done the rest. With one, nobody has to ask anybody. Lorcan knows that house 15 is still without a paper, because he's the only one who could have brought it.

![An old bicycle in a museum. A high pile of newspapers is strapped to its rack, and a wire basket hangs at the handlebar](./figures/delivery-bicycle.jpg)
*Figure 2: A bicycle that once delivered newspapers, with a pile of them on its rack. Photo: Jacklee, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Old_newspaper_delivery_bicycle_on_temporary_display_at_the_National_Museum_of_Singapore_-_20140809.jpg). Scaled down.*

The rule has a price that shows on the day when a fifth child wants to help: a street has to be taken from somebody. And a thirteenth child would stand around all morning, because there's no thirteenth street.

<a id="id-02"></a>
## `ID-02` An Empty Street
<!-- The Idea |  | How long to wait for somebody who doesn't answer -->
The children also have to call once a minute, even if there's nothing to tell: "I'm still here!" On Thursday, Lorcan's calls stop at 6:26.

What does Mrs. Alban know? Only that it's quiet. Maybe he has had an accident. Maybe he's riding on, and only his radio is broken. If she gives his streets away at once, she'll do it every time somebody rides through a tunnel. If she waits, three streets have no newspaper. So she has a rule for this too: fifteen minutes.

At 6:41 she blows her whistle. That's how it has always been done: everybody comes back, she makes a new list, reads it out, and everybody rides off again.

![Four pictures. 6:20: Lorcan reports Mill Street up to 14. 6:26: a flat tire at house 20, the radio lies in the brook. 6:41: Mrs. Alban whistles after 15 minutes without a call. 6:41 to 6:44: no papers in all twelve streets, a man and a woman wait](./figures/whistle.svg)
*Figure 3: One child is missing, and then for some minutes twelve streets have nobody.*

The whistle has a good reason. While all of them stand in front of her, nobody can be in a street that's no longer theirs, so the rule holds. But look at the price. In nine streets nothing was wrong. They wait all the same, and they wait for the slowest: Matteo was held up at a door at the far end of the town, and until he was back, nobody got a list. Today that takes three minutes. It can take as long as somebody talks at a door.

<a id="id-03"></a>
## `ID-03` The Number on the List
<!-- The Idea |  | Who gets a second paper, and how a list grows old -->
Next month Mrs. Alban does it another way. Again Lorcan falls silent at 6:26. At 6:41 she calls three children, one after the other: Frida gets Church Lane, Matteo gets Station Road, and Uma gets Mill Street. Everybody keeps what they have, and nobody comes back.

![Four pictures. 6:41: list 7 gives Lorcan's three streets to Frida, Matteo and Uma. 6:44: Uma starts at house 15, whose letterbox already has a paper. 7:05: Lorcan reports Mill Street up to 24. Mrs. Alban says that his list has number 6, that number 7 hangs here without him, and writes nothing down](./figures/list7.svg)
*Figure 4: Nine streets notice nothing. Uma brings a second paper to houses 15 to 20, and an old list is turned away.*

Two things happen that are worth a closer look.

**Houses 15 to 20 get a second paper.** The notebook said "up to 14", so Uma starts at house 15. But Lorcan had done 15 to 20 before his tire went flat, and hadn't told anybody yet. Nobody can know that. If Uma skipped some houses to be on the safe side, somebody might get no paper at all. So she begins where the notebook ends, and two papers are the smaller evil. In Church Lane and Station Road it's the same, so it's eighteen houses in all.

**Lorcan comes back.** A neighbor has mended his tire and lent him a radio. He knows nothing of the new list. He rides on in Mill Street at house 21, and at 7:05 he calls: "Mill Street, up to 24!" Uma has been there long ago and has reported up to 35 by now. If Mrs. Alban wrote 24 into her notebook, it would go backward. But every list has a number. "Which one do you have? Six? Here hangs seven, and you aren't on it. Come back to me!" She writes nothing down.

His name alone would give him away this time. The number is for the day when his name is on the new list again, with other streets, and he still rides by the old one.

The number protects the notebook. It doesn't protect the letterboxes: houses 21 to 24 now have two papers as well.

One more thing is new. If a street has to move from one child to another while both are well, Mrs. Alban calls the old one first: "Tell me how far you are, and leave that street." Only then does she give it to the new one.

![Three pictures. Nadia is new and shall get Hill Road. Mrs. Alban asks Uma how far she is. Uma answers: up to 30, I'm leaving it. Only then Mrs. Alban tells Nadia to begin at 31](./figures/letgo.svg)
*Figure 5: The note, then letting go, then the next one. No whistle, and never two in one street.*

<a id="id-04"></a>
## `ID-04` The Duck Pond
<!-- The Idea |  | Somebody who calls every minute and does nothing -->
On Friday, Frida calls every minute: "I'm still here!" It's true. She stands at the pond and feeds the ducks. In Park Road people wait in their slippers.

![Three pictures. Frida calls every minute from the pond. In Park Road two people wait and have no paper. Mrs. Alban sees that Frida's last house was long ago, and gives Park Road to somebody else](./figures/pond.svg)
*Figure 6: Her calls are true, and they say nothing about the papers.*

The calls only prove that Frida and her radio are well. So Mrs. Alban needs a second rule: whoever hasn't been to a house for too long is taken off the list as well, however cheerfully they call. She has to choose this time with care. At house 40 in Mill Street lives a man who wants to talk about his paper, and it always takes a while. If he talks longer than her rule allows, she takes the street from the child who stands at his door and sends the next one. The next one rings, and the man begins to talk.

<a id="id-05"></a>
## `ID-05` From Paper Round to Computer
<!-- The Idea |  | The same twelve streets in a web shop -->
You order a kettle in a web shop. The shop writes a message, "order 7001 was placed", at the end of a long file. A program called billing reads it and writes your invoice. On a busy evening one copy of billing can't keep up, so several run side by side. So that no order gets two invoices and none is forgotten, the file is cut into twelve parts, and each part belongs to one copy. A house is one message, and its paper is the invoice. And Frida at the pond is a copy that hangs on one order for minutes and still says "I'm here" all the while. A second time limit catches it.

![The web shop writes orders into a file with twelve partitions, called the topic orders. Partitions 0 to 2 go to member C1, 3 to 5 to C2, 6 to 8 to C3 and 9 to 11 to C4, in the colors of Frida, Matteo, Lorcan and Uma. C3 calls the coordinator, which has the list and the notebook like Mrs. Alban](./figures/computer.svg)
*Figure 7: Twelve parts of one stream, which is called a topic, and four copies of one program. The colors are those of the four children. The coordinator keeps the list and the notebook, and hears the calls of all four.*

| Word | In the town | In plain words |
|---|---|---|
| **Partition** | a street | one part of a long file of messages. New ones are added at its end |
| **Member** | a child | one running copy of the program that reads |
| **Consumer group** | the four children together | all copies that share one job |
| **Coordinator** | Mrs. Alban | a computer that keeps the list, and notices who is missing |
| **Heartbeat** | "I'm still here!" | a short call at regular times |
| **Commit** | "Mill Street, up to 14" | a member's note of how far it has come |
| **Rebalance** | a new list | the partitions are divided again |
| **Generation** | the number of the list | grows with each new division, so that an old one is recognized |

**Where the picture stops being true.** A street ends, and at eight o'clock all papers are delivered. A partition never ends: new messages arrive at its end all day, also while nobody reads it. Uma can see a paper in a letterbox and keep hers. A program doesn't look, unless somebody has taught it to. And two papers in one letterbox are no trouble, while two charges on your card are.

**Where you've met it.** Any job that's split by area works this way: letter carriers, meter readers, the wards of a hospital, the tables of a restaurant. When a waiter goes home sick, somebody takes over the tables, and one guest is asked twice what they'd like to drink.

**In one breath**: several copies of a program share the parts of a stream, and each part belongs to one copy, so they never have to talk about it. If a copy falls silent, the others wait for a while, take over its parts, and begin at its last note, so a little is done twice. Each new division has a number, and whoever comes back with an old number isn't believed. And a copy that calls and gets nothing done is replaced too.

How many copies do you need, who is Mrs. Alban in a real system, and what do you have to set yourself?

# Level 2: How it works
The town grows: 120 messages a second instead of twelve streets a morning. The words that come on top:

- **Server**: a computer that runs day and night and works for others.
- **Broker**: a server that stores messages and hands them out. We use Apache Kafka, whose names most other systems have borrowed. Version 4.4, October 2026.
- **Record**: one message. **Topic**: a named stream of records, such as `orders`, cut into partitions.
- **Offset**: the number of a record in its partition: 0, 1, 2 and so on. That's the house number.
- **Poll**: a member asks "is there anything new?" and gets a handful of records.
- **Lag**: how many records of a partition still wait.

![Partitions 0 to 11 of the topic orders lead to the four members C1 to C4 of the group billing. Heartbeats and commits go to the coordinator, which writes to the store of offsets: partition 8, next is 8,015](./figures/parts.svg)
*Figure 8: Members fetch records from the partitions. The coordinator never touches a record. It has the list, the number and the notebook. One heartbeat and one commit are drawn, every member sends both.*

What a member does, from its start:

1. It asks any broker: who's the coordinator of the group `billing`?
2. It joins there, and gets its partitions and the number of the division.
3. It asks how far each of them is committed, and fetches records from there on.
4. It works through them, then polls again.
5. Every few seconds it commits: "partition 8, next is 8,015". That's one more than the last record it finished.
6. Meanwhile a second thread, a part of the program that runs beside the rest, sends a heartbeat every 3 seconds.

## Reference group
| Parameter | Value | Origin |
|---|---|---|
| Group | `billing`, members C1 to C4 (Frida, Matteo, Lorcan, Uma) | set |
| Topic | `orders`, 12 partitions. Mill Street is partition 8 | set |
| Records, ordinary evening | 30 orders/s with 4 records each = 120/s, 10/s per partition, 30/s per member | set, calc |
| Records, yearly peak | 116 orders/s, exactly 463 records/s = 38.6/s per partition | set, calc |
| Work per record | 10 ms, one after the other, so a member can do 100/s | set |
| Heartbeat | every 3 s | default [[1]](#r1) |
| Silent member is out | after 45 s | default [[1]](#r1) |
| Longest time between two polls | 5 min | default [[1]](#r1) |
| Records per poll | at most 500 | default [[1]](#r1) |
| Automatic commit | on, every 5 s | default [[1]](#r1) |
| Commit in our own loop | every 5 s | set |

**set** is a value chosen for this page, **calc** is computed here. A minute in the town is 3 s here: 15 minutes of patience are 45 s, and a call every minute is a heartbeat every 3 s. Only the houses go faster: a child does about one a minute in Mill Street, a member 10 records a second in its partition.

<a id="gr-06"></a>
## `GR-06` Partition Ownership
<!-- Groups | One partition, one member | What the rule gives, and what it forbids -->
One child per street, and nobody has to ask anybody. For a program this means three things:

- **No locks.** A lock is a sign on the door: "occupied, please wait". Nobody needs one here. On one list a partition has one member, so members need no agreement about single records. The only thing they agree on is the division, and that changes rarely.
- **Order.** The records of a partition are worked on one after the other. The shop puts all records of one order into the same partition, so "paid" never overtakes "placed" ([Message Ordering](../../delivery-guarantees/message-ordering/README.md)).
- **A single number for progress.** "Next is 8,015" says everything about the partition. A queue has to remember each message by itself ([Message Queues](../message-queues/README.md)).

What it forbids: helping. If partition 8 has a lot of work and C1 has none, C1 can't take a few records off it. And one slow record holds up all behind it.

**Two groups don't notice each other.** `billing` and `search` both read all twelve partitions, each with its own notebook, list and coordinator. That's how one topic feeds many services. Inside a group a record goes to one member, and each group gets every record.

What "never two" is worth depends on everybody hearing about a new list in time. Lorcan didn't, and for four houses two children were in one street. [`FE-16`](#fe-16) shows what holds in that case and what doesn't.

<a id="gr-07"></a>
## `GR-07` How Many Members
<!-- Groups |  | Why the fifth member brings nothing, and the sixth a lot -->
Four children with three streets each are done at the same time. A fifth one makes nobody faster who still has three.

At the yearly peak 463 records arrive each second, and each needs 10 ms, so there's work for 4.6 members. Are five enough? Twelve partitions among five: two members get three, and three get two. A member with three partitions receives 3 × 38.6 = 116 records a second and can do 100. It falls behind, while the others have time left.

![A step curve of what the group can take against its members. 400 a second with 4 and with 5 members, 600 from 6 to 11, 1,200 from 12 on. The yearly peak of 463 a second lies above the step of 5 and below that of 6](./figures/sizing.svg)
*Figure 9: Capacity grows in steps, because the member with the most partitions decides. Computed by sizing.py.*

```text
capacity of the group = partitions / ceil(partitions / members) / time per record
```

`ceil` rounds up: it's the number of partitions of the fullest member. For 5 members: 12 / 3 / 0.010 s = 400/s. For 6: 12 / 2 / 0.010 s = 600/s.

```text
$ python3 sizing.py
ordinary evening: 120/s, 1.2 members' worth of work, enough from 2 members on
yearly peak: 463/s, 4.6 members' worth of work, enough from 6 members on
members   partitions of the fullest   records/s   busy at 463/s (the fullest)
      3                           4         300            154%
      4                           3         400            116%
      5                           3         400            116%
      6                           2         600             77%
     11                           2         600             77%
     12                           1       1,200             39%
     13                           1       1,200             39%
```

- **A member that adds no speed can still be a reserve.** Members beyond the number of partitions only stand by. The 13th gets nothing. It's useful only as somebody who can take over.
- **Plan for a death.** Six can do 600 a second, and 463 arrive. If one of them dies, five are left, the fullest has three partitions again, and five can do 400. So for the yearly peak we plan **seven**: the seventh adds no speed, but after a death six are left. If a whole third of the machines may fail at once, it takes nine.
- **The number of partitions is the ceiling, so choose it first.** You can add partitions later, but the shop finds the partition of a record by a sum: a number made from its key, here the order's number, divided by how many partitions there are. The remainder is the partition. With 13 instead of 12, most keys have another remainder, and for a while old and new records of one order lie in two of them ([Hash Partitioning](../../sharding-strategies/hash-partitioning/README.md)).
- **An automatic scaler should know these steps.** One that adds a fifth member against a growing lag pays for it, causes a rebalance and gains no speed.

The formula takes for granted that all partitions get the same share. A *hot* one, which gets far more than the others, needs its own sum.

<a id="gr-08"></a>
## `GR-08` Three Ways to Rebalance
<!-- Groups | Changing the list | Whistle, half a whistle, or none -->
A new list is needed when a member joins, leaves or falls silent, and when the topic gets more partitions. How the group gets from the old list to the new one is the largest difference between its settings. (A *KIP*, in the last row, is a Kafka Improvement Proposal, a numbered document that describes a change. The *classic protocol* is all that came before KIP-848: the first two rows.)

| Way | In the town | What healthy members do meanwhile | How to get it |
|---|---|---|---|
| **Eager** | the whistle: all come back | stand still until the last one has come | **the default of Kafka's Java client**, also in 4.4 [[1]](#r1) |
| **Cooperative** | all report, but ride on | keep what stays theirs. A partition that moves needs a second round | the setting `partition.assignment.strategy`, with only `CooperativeStickyAssignor` in it |
| **New protocol** (KIP-848) | she calls each one | keep what stays theirs. Nobody waits for the others | `group.protocol=consumer`, brokers from 4.0 on, where it was declared ready for production [[2]](#r2) |

Kafka's plan is to make the new protocol the default in version 5.0 and to remove the old one from the client in 6.0. [[3]](#r3)

**What to take.** With Kafka 4 and the Java client: the new protocol, unless you have written an *assignor* of your own, the piece of code that divides the partitions. It doesn't support those. [[2]](#r2) A client in another language: look up whether it speaks it. Otherwise cooperative. Eager only if you know why.

Why is eager still there? That setting is a list, and by default it names two assignors: `RangeAssignor`, which is eager, and `CooperativeStickyAssignor`. The first is used. The second is there so that a group can switch by restarting its members one by one, each with `RangeAssignor` struck off its list. [[1]](#r1)

<a id="gr-09"></a>
## `GR-09` Partition Assignors
<!-- Groups |  | Four ways to divide twelve partitions, and what each one moves -->
Mrs. Alban could write a completely new list each time. But every street that changes hands costs something: a commit, a pause, perhaps a warm cache. So a good list changes little.

```text
$ python3 assignors.py
range        before  C1 0 1 2      C2 3 4 5      C3 6 7 8      C4 9 10 11
             after   C1 0 1 2 3    C2 4 5 6 7    C4 8 9 10 11
             taken from a healthy member: 1 [3]
round robin  before  C1 0 4 8      C2 1 5 9      C3 2 6 10     C4 3 7 11
             after   C1 0 3 6 9    C2 1 4 7 10   C4 2 5 8 11
             taken from a healthy member: 6 [3, 4, 5, 7, 8, 9]
sticky       before  C1 0 1 2      C2 3 4 5      C3 6 7 8      C4 9 10 11
             after   C1 0 1 2 6    C2 3 4 5 7    C4 8 9 10 11
             taken from a healthy member: 0
range, three topics with 5 partitions each: C1 6, C2 3, C3 3, C4 3
```

The last line of each block counts the partitions that a healthy member has to give up, though nothing was wrong with it.

- **Range** cuts the row into pieces. When C3 dies, the pieces shift, and partition 3 moves from C2 to C1 although both are well. With several topics it's also uneven: it starts at C1 in each topic, so C1 has six partitions and the others three.
- **Round robin** deals them out like cards. It's even, and after a death nearly everything moves: six partitions of healthy members, besides the three of C3.
- **Sticky** leaves everything where it is and gives away only what's free.

Who does this sum? In the classic protocol the coordinator picks one member as the *leader*. It sends the leader the names of all members, the leader works out who gets what, and the coordinator passes the result on. In the new protocol the coordinator does it all itself. It has `uniform`, the default, which is even and sticky, and `range`. [[2]](#r2)

<a id="gr-10"></a>
## `GR-10` Settings & a Safe Loop
<!-- Groups |  | What to set, and the order of four lines -->
A member in Java, with the new protocol. If you don't read Java: the loop asks for records, writes an invoice for each, and notes how far it is. Every 5 seconds it commits. The three `onPartitions...` functions are called when partitions come or go, and the block at the top when somebody asks the program to end.

```properties
group.id=billing
group.protocol=consumer
enable.auto.commit=false
auto.offset.reset=earliest
max.poll.records=100
```

```java
static volatile boolean running = true;

public static void main(String[] args) {
    var loop = Thread.currentThread();
    Runtime.getRuntime().addShutdownHook(new Thread(() -> {    // SIGTERM arrives here
        running = false;
        try { loop.join(); } catch (InterruptedException e) { }   // wait until the loop has said goodbye
    }));
    var done = new HashMap<TopicPartition, OffsetAndMetadata>();  // finished and not yet committed
    try (var consumer = new KafkaConsumer<String, String>(settings())) {
        consumer.subscribe(List.of("orders"), new ConsumerRebalanceListener() {
            public void onPartitionsRevoked(Collection<TopicPartition> leaving) { commit(consumer, done); }
            public void onPartitionsLost(Collection<TopicPartition> gone) { done.clear(); }
            public void onPartitionsAssigned(Collection<TopicPartition> mine) { }
        });
        long last = System.nanoTime();
        while (running) {
            for (var r : consumer.poll(Duration.ofMillis(500))) {
                writeInvoice(r);                                  // does nothing if this invoice exists
                done.put(new TopicPartition(r.topic(), r.partition()), new OffsetAndMetadata(r.offset() + 1));
            }
            if (System.nanoTime() - last > 5_000_000_000L) { commit(consumer, done); last = System.nanoTime(); }
        }
        commit(consumer, done);
    }                                                             // close(): the partitions are free at once
}

static void commit(KafkaConsumer<String, String> consumer, Map<TopicPartition, OffsetAndMetadata> done) {
    try { consumer.commitSync(done); }
    catch (CommitFailedException | RebalanceInProgressException e) { log(e); }   // refused: it will be repeated
    done.clear();
}
```

This loop is written against the documented interface. It hasn't run against a broker here, so try it on a test topic first.

- **First the work, then the commit.** The other way round, a crash between the two loses records without a trace ([At-Least-Once Delivery](../../delivery-guarantees/at-least-once-delivery/README.md)).
- **Why the automatic commit is off.** By default the client commits by itself, inside `poll()`, everything that the polls before it handed out. That's fine as long as each batch is finished before the next poll. Hand the records to another thread, or stop in the middle of a batch after an error and close, and records count as done that nobody has worked on.
- **The work has to bear a repetition.** No setting of the group takes that away from you.
- **`close()` is worth 45 seconds.** With it a member says goodbye, and its partitions are given away at once. A process that's killed says nothing. When a server wants a program to end, for a new version for example, it first sends it a short notice, the signal SIGTERM. Java then runs the *shutdown hook*, and stops as soon as the hook returns. So the hook has to wait for the loop, or there's no goodbye. [[28]](#r28) The loop looks at `running` after each poll, so at the latest after half a second and the batch in hand. If you let `poll()` wait longer, the hook also calls `consumer.wakeup()`, the only method that another thread may call. The waiting `poll()` then ends with a `WakeupException`, which the loop has to catch before its last commit. [[27]](#r27)
- **When a partition leaves**, `onPartitionsRevoked` is the last moment to commit it. `onPartitionsLost` means that it's too late: somebody else may have it already.
- **A refused commit isn't a reason to stop.** The member has been taken off the list, or a new list is being made. It drops its notes and polls again, and somebody repeats those records.
- **`auto.offset.reset`** counts when there's no commit yet. The default is `latest`: a new group begins at the end, and doesn't see what was there before. [[1]](#r1)

| Setting | Default | Too small | Too large |
|---|---|---|---|
| `session.timeout.ms` | 45 s | a short pause counts as a death | a dead member's partitions wait longer |
| `heartbeat.interval.ms` | 3 s | more requests | a new list is heard of later. At most a third of the session timeout [[1]](#r1) |
| `max.poll.interval.ms` | 5 min | a slow batch counts as a death | a stuck member keeps its partitions |
| `max.poll.records` | 500 | more polls and commits | the batch may not be done in 5 minutes |

**With the new protocol the first two are no longer yours.** The broker sets them: heartbeat 5 s, session 45 s, and a group can't be given less than 45 s unless the broker's minimum is lowered. [[4]](#r4)

**What it costs.** Heartbeats: 4 members / 5 s = 0.8 requests a second, or 1.3 in the classic protocol with its 3 s. Commits every 5 s: 0.8 a second. That's nothing beside 120 records. Without the 5 seconds it would be another picture: at 30 records a second a poll brings about one record, so a loop that commits after every poll sends nearly one commit per record.

<a id="gr-11"></a>
## `GR-11` Leases, Subscriptions & Pending Lists
<!-- Groups |  | The same job in Kinesis, Pulsar and Redis -->
Kinesis is a service in Amazon's cloud, Pulsar and Redis are programs that you run yourself, and all three can store a stream. Every system that shares out a stream has to answer three questions: what does one member own, who decides it, and how is a death noticed?

| System | What one member owns | Who decides | How a death is noticed |
|---|---|---|---|
| Kafka, consumer group | a partition | the coordinator, a broker | no heartbeat for 45 s |
| Amazon Kinesis with its client library | a shard, which is a partition | the members themselves, through a table of [leases](../../coordination-services/leases/README.md) in DynamoDB | its lease, an entry "mine, for a short time", wasn't renewed for 10 s, by default [[5]](#r5)[[6]](#r6) |
| Apache Pulsar, `Failover` | a partition | the broker picks one member per partition | the member disconnects [[7]](#r7) |
| Apache Pulsar, `Key_Shared` | all messages with the same key | the broker | the same |
| Redis Streams | single messages. A list says which ones are handed out and not yet confirmed (*pending*) | whoever asks next | not at all. Another member claims what has been pending for longer than a time that it names [[8]](#r8)[[9]](#r9) |

The first three rows hand out streets. Redis hands out newspapers: more members always help, and order is gone. Kafka has this too, as *share groups*: there each record is handed out and confirmed by itself ([Log-Based Streaming](../log-based-streaming/README.md)). So the choice isn't about a product: **if the records of one key need their order, own partitions. If they don't, and the work is slow or uneven, own messages.**

What happens in the 46 seconds between a member's death and the first record that somebody else works on? And why does the largest part of them have nothing to do with speed?

# Level 3: Under the hood
Lorcan's Thursday in milliseconds, then the bytes, then the three ways in which it goes wrong in practice.

| Object | Value | Origin |
|---|---|---|
| Kafka | 4.4.0, names from its source code and schema files | |
| Round trip between member and coordinator | 0.5 ms | set |
| Coordinator writes a change to its own log | 3 ms | set |
| C3's last heartbeat | 1.0 s before its death | set |
| C3's last commit | 0.6 s before its death, partition 8: next is 8,015 | set |
| Records finished since | 0.6 s × 10/s = 6 per partition, 18 in its three. In partition 8: 8,015 to 8,020 | calc |

The last digits are Lorcan's houses: 15 to 20, done and not reported.

<a id="ho-12"></a>
## `HO-12` Handover in Slow Motion
<!-- The Handover | From the last heartbeat to the first record | Where 46 seconds go -->
C3 loses power on an ordinary evening. Nobody says goodbye, no connection is closed. This is the classic protocol with the default list of assignors, so the eager way:

![Slow motion in eight steps. C3 dies at 0 s with record 8,020 done and 8,015 committed. At 44.4 s it's out. C2, C4 and C1 hear of it at 44.8, 45.5 and 46.3 s, and each gives up its partitions. After the last one comes generation 7, and at 46.329 s C4 has done 8,015 again](./figures/handover.svg)
*Figure 10: 44 seconds of silence, then 2 seconds in which more and more healthy members stop, then 15 milliseconds of real work. Computed by timeline.py.*

```text
$ python3 timeline.py
 -1,000.0  C3           Heartbeat, generation 6 -> OK
   -600.0  C3           OffsetCommit, partition 8: next is 8,015
      0.0  C3           loses power. Record 8,020 is done, nobody knows
 44,400.0  coordinator  45 s without C3: it's out. PreparingRebalance
 44,800.2  C2           Heartbeat, generation 6 -> REBALANCE_IN_PROGRESS
 44,814.2  C2           commits, gives up its partitions, JoinGroup has arrived
 45,500.2  C4           Heartbeat, generation 6 -> REBALANCE_IN_PROGRESS
 45,514.2  C4           commits, gives up its partitions, JoinGroup has arrived
 46,300.2  C1           Heartbeat, generation 6 -> REBALANCE_IN_PROGRESS
 46,314.2  C1           commits, gives up its partitions, JoinGroup has arrived
 46,314.2  coordinator  all three have joined: generation 7, C1 is the leader
 46,317.8  coordinator  C1's assignment is stored, SyncGroup is answered
 46,329.0  C4           has read the commit (8,015) and finished record 8,015 a second time
healthy partitions stand still: C1 0.0 s, C2 1.5 s, C4 0.8 s
partition 8: 469 records wait at 46.3 s, none at 54.2 s
partitions 6 and 7, both with C2: 939 records wait, none at 62.0 s
waiting for the 45 s to end: 96% of the time to the first record
```

- **0 to 44.4 s: waiting for certainty.** The coordinator counts 45 s from the last sign of life. In the classic protocol a commit counts as one too [[26]](#r26), and C3's last commit came 0.6 s before its death. With a heartbeat every 3 s, a sudden death is noticed after 42 to 45 s. That's 96 % of the whole time, and a faster protocol doesn't change it.
- **44.4 to 46.3 s: gathering.** The coordinator can't call anybody. It answers the next heartbeat of each member with `REBALANCE_IN_PROGRESS`, and those come within 3 s. Whoever hears it finishes everything that its last poll brought, because the client joins again only inside the next `poll()`. On this evening that's one record. Behind a pile it's up to 500, so 5 s. Then it commits, gives up its partitions, and asks to join.
- **46.314 to 46.329 s: the division.** C1 is the leader and does the sum, the coordinator stores it, and C4 asks for the commit of partition 8. The default assignor, range, cuts the row anew: C1 gets 0 to 3, C2 4 to 7, C4 8 to 11. So partition 3 changes its owner too, although neither C1 nor C2 had a problem.

The two waits aren't mistakes that somebody could program away. The first is the price of not knowing whether C3 is dead or only slow ([Failure Detectors & Heartbeats](../../coordination-services/failure-detectors-heartbeats/README.md)). The second is the price of nobody being in two places.

Meanwhile the shop goes on selling:

![The records that wait in partition 8. They grow from 6 at the death to 469 after 46.3 s, then fall to none at 54.2 s](./figures/waiting.svg)
*Figure 11: Partition 8 has nobody for 46 seconds, and has caught up after 54. Computed by timeline.py for the ordinary evening, if C4 works on partition 8 with all the time that its other three leave it.*

One point by hand: 6 repeated records + 10/s × 46.3 s = 469. C4 can do 100 a second, its own three partitions need 30, and partition 8 gets 10 new ones. So 60 a second are left for the pile: 469 / 60 = 7.8 s.

Partitions 6 and 7 need longer. Range gives both to C2, which then has two piles and the same 60 a second for them: 2 × 469 / 60 = 15.6 s, so they're level only at 62 s.

At the yearly peak it takes longer, even with the seven members of [`GR-07`](#gr-07). After a death each of the other six has two partitions, 77 records a second, and 23 a second are left for the pile. In 46.3 s, 38.6 × 46.3 = 1,787 records have gathered in one partition, and 0.6 × 38.6 = 23 are repeated: 1,810 / 22.8 = 79 s more (**calc**). That holds if the dead member's two partitions go to two members, as the sticky assignors do it. Range gives both to the same one, and then it's 159 s. With only four members the sum would never end: C4 would receive 154 a second and can do 100.

<a id="ho-13"></a>
## `HO-13` The Wait for the Slowest
<!-- The Handover |  | Why a large group stands still longer than a small one -->
A sergeant who calls the roll can't report until the last name has an answer, and until then nobody may leave.

![A painting. A long row of exhausted soldiers in tall bearskin caps stands in the snow, some lean on others, one lies on the ground. A mounted officer rides along the row](./figures/roll-call.jpg)
*Figure 12: "The Roll Call", a painting by Elizabeth Thompson. The question is the one of the coordinator: who's still here? Photo: Elizabeth Thompson, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Roll-call.JPG). Scaled down.*

The eager rebalance is such a roll call. In the code of the coordinator it's one condition: `if (group.hasAllMembersJoined())`, and if not, a timer that waits for the rest. [[10]](#r10) How long? As long as the largest `max.poll.interval.ms` in the group, because a member can only join when its loop comes back to `poll()`. [[11]](#r11) By default that's **five minutes**.

So the question isn't how fast the group is, but how slow its slowest member may be at this moment. Say that one member in 100 is busy with something that takes 30 s, a big export for example:

![The time that healthy members stand still, against the size of the group. 1.0 s with 4 members, 5.6 s with 40, 21.2 s with 400. With the cooperative and the new protocol it's 0](./figures/barrier.svg)
*Figure 13: Each member is as fast as before. Only the chance grows that one of them is slow just now. The three rings are 2,000 simulated deaths each, the line is the formula. Computed by barrier.py.*

```text
$ python3 barrier.py
members   healthy partitions stand still     dead member's partitions wait (after the 45 s)
          eager   cooperative   new          eager, cooperative   new
      4    1.0 s       0.0 s     0.0 s              2.7 s         2.6 s
     40    5.6 s       0.0 s     0.0 s              7.3 s         2.6 s
    400   21.2 s       0.0 s     0.0 s             22.9 s         2.6 s
40 members, by case: nobody slow 1.4 s, somebody slow 14.2 s
at least one of the other 3 is in a slow job: 3%
at least one of the other 39 is in a slow job: 32%
at least one of the other 399 is in a slow job: 98%
```

By hand for 40: the chance that none of the other 39 is in a slow job is 0.99³⁹ = 68 %. In the remaining 32 % all wait for the rest of a job of 30 s. Without slow jobs the last of 39 heartbeats comes after 3 × 39/40 = 2.9 s, and the mean one after 1.5 s, so they stand still for 1.4 s. With one, all wait for what's left of its 30 s. That's 15 s on average, a bit more because there may be two, and about 2 s less because each member first goes on until it hears of the matter: 14.2 s. Together 0.68 × 1.4 + 0.32 × 14.2 = 5.5 s, and the simulation prints 5.6.

This is why a rebalance goes unnoticed in a test with three members and becomes an incident with three hundred.

<a id="ho-14"></a>
## `HO-14` Incremental Rebalance
<!-- The Handover |  | How to move one street without a whistle -->
A fifth member comes, and gets partition 8 from C3 and 11 from C4. Let's follow 8. Only two have to agree on an order: first C3 lets go, then C5 begins. For the others nothing changes.

**Cooperative, in the classic protocol**, does it in two rounds:

```mermaid
sequenceDiagram
    participant C3 as C3 (has 6, 7, 8)
    participant K as Coordinator
    participant C5 as C5 (new)
    Note over K: C1, C2 and C4 join<br/>in both rounds too
    C5->>K: JoinGroup, owns nothing
    C3->>K: JoinGroup, owns 6, 7, 8<br/>and goes on working
    K->>C3: round 1: yours are 6, 7
    K->>C5: round 1: nothing yet
    C3->>K: commits 8, lets go,<br/>JoinGroup again
    K->>C5: round 2: yours is 8
```
*Figure 14: Round 1 says what has to be given up, round 2 gives it to somebody. C3 works on 6 and 7 all the time.*

All five go on working, but all five have to join, and that twice. So the move itself still waits for the slowest.

When a member dies, one round is enough, because nobody has to let go of anything. The healthy ones may go on processing during a rebalance since version 2.5. [[12]](#r12) But the roll call is still there: C3's partitions wait until all have joined, as in the eager way.

**The new protocol** drops the roll call. There's one request for everything, `ConsumerGroupHeartbeat`. The coordinator computes the target by itself and tells each member only what changes for that member: first "give up 8", and once that's confirmed, "8 is yours" to the other. Everybody moves at their own pace. [[13]](#r13)

![Three groups of bars from 43 to 48 seconds. Eager: C2 stands still for 1.5 s, C4 for 0.8 s, and partition 8 starts at 46.3 s. Cooperative: the healthy ones go on, partition 8 starts at 46.3 s. New protocol: the healthy ones go on, partition 7 starts at 45.3 s, 8 at 46.5 s and 6 at 47.8 s](./figures/protocols.svg)
*Figure 15: What the newer ways save is the time of the healthy. The dead member's partitions gain nothing in a small group. Computed by timeline.py, with each member's next heartbeat somewhere within 3 s in the classic protocol, and evenly spread over 5 s in the new one.*

```text
$ python3 timeline.py new
 -1,000.0  C3           ConsumerGroupHeartbeat, epoch 6 -> OK
   -600.0  C3           OffsetCommit, partition 8: next is 8,015
      0.0  C3           loses power. Record 8,020 is done, nobody knows
 44,000.0  coordinator  45 s without C3: it's out. Group epoch 7
 45,253.2  C2           heartbeat -> epoch 7, and partition 7 on top
 46,503.2  C4           heartbeat -> epoch 7, and partition 8 on top
 46,514.5  C4           finishes record 8,015 a second time
 47,753.2  C1           heartbeat -> epoch 7, and partition 6 on top
healthy partitions stand still: C1 0.0 s, C2 0.0 s, C4 0.0 s
partition 8: 471 records wait at 46.5 s, none at 54.4 s
waiting for the 45 s to end: 95% of the time to the first record
```

Each of C3's partitions waits only for the next call of its own new member. But these calls are 5 s apart and not 3, so with four members the mean is the same: 2.6 s against 2.7, says the table of `barrier.py`. In a group of 400 with a slow member now and then, its last two columns show the difference: a dead member's partitions wait 2.6 s instead of 22.9, and that doesn't grow with the group.

Since version 4.4 the coordinator also computes a new target at most once a second per group, by default. [[4]](#r4) Fifty members that start together then don't cause fifty divisions.

<a id="wi-15"></a>
## `WI-15` Requests & Bytes
<!-- On the Wire | What members and coordinator really send | The payloads, and where the notebook lies -->
In the classic protocol a member needs five kinds of request. The first three form the group:

```text
C4 -> coordinator   JoinGroup v9                          coordinator -> C4
  GroupId             "billing"                             ErrorCode     0
  SessionTimeoutMs    45000                                 GenerationId  7
  RebalanceTimeoutMs  300000    = max.poll.interval.ms      ProtocolName  "range"
  MemberId            "billing-4-..."                       Leader        "billing-1-..."
  GroupInstanceId     null                                  MemberId      "billing-4-..."
  ProtocolType        "consumer"                            Members       []   only the leader gets them all
  Protocols           range, cooperative-sticky

C1 -> coordinator   SyncGroup v5                          coordinator -> C4, answer to its own SyncGroup
  GenerationId        7                                     ErrorCode     0
  Assignments         one per member, from the leader       Assignment    orders: 8, 9, 10, 11
```

The names of the fields are those of the schema files, the values are ours. [[14]](#r14) A member that comes for the first time sends an empty `MemberId`, gets one with the error `MEMBER_ID_REQUIRED`, and asks again.

The other two are heartbeat and commit. Here is Lorcan, back from the dead: C3 comes to life with generation 6 in its memory. Without the 4 bytes of length that go in front of each message:

```text
$ python3 wire.py
Heartbeat request, 81 bytes
  00 0c                                            api key
  00 04                                            version
  00 00 03 d1                                      correlation id
  00 09 62 69 6c 6c 69 6e 67 2d 33                 client id
  00                                               no tags
  08 62 69 6c 6c 69 6e 67                          group
  00 00 00 06                                      generation 6
  2f 62 69 6c 6c 69 6e 67 2d 33 .. 34 65 31 30     member id
  00                                               no group.instance.id
  00                                               no tags
its answer, 12 bytes
  00 00 03 d1                                      correlation id
  00                                               no tags
  00 00 00 00                                      throttle time
  00 19                                            error 25
  00                                               no tags
OffsetCommit request, 109 bytes
  00 08                                            api key
  00 09                                            version
  00 00 03 d2                                      correlation id
  00 09 62 69 6c 6c 69 6e 67 2d 33                 client id
  00                                               no tags
  08 62 69 6c 6c 69 6e 67                          group
  00 00 00 06                                      generation 6
  2f 62 69 6c 6c 69 6e 67 2d 33 .. 34 65 31 30     member id
  00                                               no group.instance.id
  02                                               1 topic
  07 6f 72 64 65 72 73                             topic
  02                                               1 partition
  00 00 00 08                                      partition 8
  00 00 00 00 00 00 1f 59                          next offset 8,025
  00 00 00 03                                      leader epoch 3
  01                                               metadata, empty
  00 00 00                                         no tags, three times
its answer, 27 bytes
  00 00 03 d2                                      correlation id
  00                                               no tags
  00 00 00 00                                      throttle time
  02                                               1 topic
  07 6f 72 64 65 72 73                             topic
  02                                               1 partition
  00 00 00 08                                      partition 8
  00 19                                            error 25
  00 00 00                                         no tags, three times
"billing".hashCode() = -109,829,509, so the group lives in partition 9 of __consumer_offsets
record key, 23 bytes
  00 01                                            type 1: a commit
  00 07 62 69 6c 6c 69 6e 67                       group
  00 06 6f 72 64 65 72 73                          topic
  00 00 00 08                                      partition 8
record value, 42 bytes
  00 04                                            version 4
  00 00 00 00 00 00 1f 4f                          next offset 8,015
  00 00 00 03                                      leader epoch 3
  01                                               metadata, empty
  00 00 01 a2 a4 46 49 28                          commit time, Unix ms
  01 00 10                                         1 tag: number 0, 16 bytes
  5d 1f 0a 3c 7e 2b 4c 68 91 2f d4 a1 b0 7c 3e 55  topic id
```

- **There's the number of the list**, `00 00 00 06`, in both requests. Lorcan is already refused for his name, because C3 isn't a member any more. The number catches somebody who is on the list and holds an old one.
- **`00 19` is error 25**, `UNKNOWN_MEMBER_ID`. Mrs. Alban's "come back to me" has 12 bytes.
- **The member id** is the client's name and a random UUID. After a restart C3 gets another one, and so it's a stranger.

**Where's the notebook?** It's a topic itself, `__consumer_offsets`, with 50 partitions by default. [[4]](#r4) Each commit is a record in it. Its key is group, topic and partition, 23 bytes here, and its value holds the offset, 42 bytes here. The topic is *compacted*: of all records with the same key, only the newest has to be kept ([Log Segments & Offsets](../../log-internals/log-segments-offsets/README.md)).

This also answers who the coordinator is. Kafka takes the hash of the group's name, without its sign, modulo 50. For `billing` that's 109,829,509 mod 50 = 9, and **the broker that leads partition 9 of this topic is the coordinator**. [[15]](#r15) If it dies, the next leader of partition 9 reads the records and has list and notebook. Nobody has to elect a Mrs. Alban.

A group that has had no members for 7 days loses its commits, by default. [[4]](#r4) After that `auto.offset.reset` decides where it begins.

<a id="fe-16"></a>
## `FE-16` Generation Fencing
<!-- Old Lists | What the number protects | Two different refusals, and what gets through -->
C3 wasn't dead at all. Its virtual machine stood still for 50 seconds, and now it goes on in the middle of its loop, with generation 6 and a batch of records in its memory. This is the check that its commit meets, shortened from `ClassicGroup.java`: [[16]](#r16)

```java
validateMember(memberId, groupInstanceId, ...);   // not on the list: UNKNOWN_MEMBER_ID (25)
if (generationId != this.generationId)
    throw Errors.ILLEGAL_GENERATION.exception();  // on the list, with an old number (22)
if (isInState(COMPLETING_REBALANCE))
    throw Errors.REBALANCE_IN_PROGRESS.exception();   // (27)
```

The order matters for whoever reads the logs. A member that was taken off the list gets **`UNKNOWN_MEMBER_ID`**, and not the error about the generation, as one might think. `ILLEGAL_GENERATION` is for somebody who is on the new list and still uses the old number. In Java both usually reach your program as a `CommitFailedException`. [[24]](#r24)

```mermaid
sequenceDiagram
    participant C3 as C3 (list 6)
    participant K as Coordinator
    participant C4 as C4 (list 7)
    participant DB as Invoices
    Note over C3: stands still for 50 s
    K->>C4: list 7: partition 8
    C4->>DB: invoice for 8,021
    Note over C3: wakes up
    C3->>DB: invoice for 8,021
    C3->>K: commit 8,025, list 6
    K-->>C3: UNKNOWN_MEMBER_ID
```
*Figure 16: The coordinator refuses the note. The invoice was already written, and nobody asked the coordinator about it.*

**The number protects the notebook, and nothing else.** Between waking up and the first refused request, C3 writes invoices that C4 has written too. Three things help, and each has its limit:

- **Work that bears a repetition.** An invoice with the order's number as its unique key can't be written twice. This is the one that always helps, if the work has such a key.
- **The commit in the same database as the work.** The member stores "partition 8, next is 8,025" in the transaction of the invoice and doesn't use Kafka's notebook. Then the database has to do the check: update only where the stored offset is the one that this member knows. And whoever takes over a partition has to begin at the database's number and not at Kafka's: in `onPartitionsAssigned`, read it and call `consumer.seek(partition, offset)`. After a refused update the member rolls back and does the same. It doesn't help with a mail or a call to a bank.
- **Kafka's transactions**, if the result goes back into Kafka. They carry the generation along, and an old one is refused together with its records ([Exactly-Once Processing](../../delivery-guarantees/exactly-once-processing/README.md)).

It's the same idea as the [fencing token of a lock](../../coordination-services/distributed-locks-fencing-tokens/README.md): a number that grows, checked at the place where the harm would be done.

**The new protocol is milder with the healthy.** Its number is the *member epoch*, one per member. A commit with an older epoch is accepted as long as the partition has belonged to this member since then. [[17]](#r17) So a new list doesn't spoil the commits of those whom it doesn't concern. If the partition has gone to somebody else, the answer is `STALE_MEMBER_EPOCH`. One who was thrown out gets `UNKNOWN_MEMBER_ID` here too. And a heartbeat whose epoch doesn't fit gets `FENCED_MEMBER_EPOCH`: give up all partitions and join again. [[20]](#r20)

<a id="fe-17"></a>
## `FE-17` Records Done Twice
<!-- Old Lists |  | How the time between two commits decides it -->
Uma begins where the notebook ends. So the number of repeated records is what a member does between its last commit and its death.

A member handles 30 records a second. If it commits every 5 s and dies at a random moment, 2.5 s of work are unreported on average: 30 × 2.5 = 75 records, and 150 at worst.

| Commit every | Twice on average | At worst | Commits a day, 4 members |
|---|---:|---:|---:|
| 1 s | 15 | 30 | 345,600 |
| 5 s | 75 | 150 | 69,120 |
| 60 s | 900 | 1,800 | 5,760 |

**calc**: rate × interval / 2, rate × interval, and 4 × 86,400 / interval. After a goodbye it's none, because a member commits before it leaves. [Exercise 1](#by-25) lets 10,000 members die at random moments and finds the same.

A shorter interval makes repetitions rarer and never makes them impossible: between the work and the commit there's always a moment. If the work doesn't bear a repetition, committing every second only means that the mistake shows up less often, and later.

These numbers are for a member that keeps up. Behind a pile it does 100 records a second, and then 5 s are 500.

<a id="li-18"></a>
## `LI-18` max.poll.interval.ms Eviction
<!-- Limits | A record that takes six minutes | How one record goes around the group for ever -->
The man at house 40 in Mill Street wants to talk. One record of partition 8, a yearly statement with a hundred thousand lines, needs six minutes. The limit between two polls is five.

Heartbeats can't notice that. They come from a thread of their own, and it goes on calling while the loop is stuck. So the client measures the time between two polls by itself. After five minutes it gives up, writes "consumer poll timeout has expired" into its log and leaves the group. [[18]](#r18) That's the second rule of Mrs. Alban, only that the child calls: "I've been here too long. Take me off the list." (A member with a fixed name, as in [`LI-19`](#li-19), only stops its heartbeats. Its partitions move after the session timeout on top. [[1]](#r1))

The work goes on all the same. A thread that computes can't be stopped from outside, and at minute six it's done. Its commit is refused. By then somebody else has the partition, begins at the last commit, and meets the same record.

![Bars over 30 minutes. Lorcan and Uma take turns at house 40, each on the list for five minutes and one more minute off it. All other streets go on for one minute and stand still for four, again and again](./figures/loop.svg)
*Figure 17: One record, two members, no end. In the eager way everybody else stands still for four of every five minutes. Computed by break2.py.*

Why do the others stand still? When Lorcan is done at minute 6, he joins again. That's a new rebalance, and it has to wait for Uma, who stands at house 40 until minute 10. With the cooperative or the new protocol they'd go on. Only the partitions of the member that's stuck would wait.

Nobody crashes, and each member is healthy. What you see from outside: a rebalance every five minutes, one partition whose commit never moves, and eleven identical statements in an hour ([`BY-24`](#by-24)).

**It doesn't take a slow record.** The limit counts from poll to poll, so for the whole batch: 300 s / 500 records = 0.6 s per record. A service that needs 10 ms is far from it. One that calls a slow partner for each record isn't.

| Cure | Saves | Doesn't help, or loses |
|---|---|---|
| A smaller `max.poll.records` | the whole batch. With 100, each record may take 3 s | against a single record of six minutes |
| A larger `max.poll.interval.ms` | slow records up to the new limit | a member that hangs is noticed later, and in the eager way everybody may wait that long |
| Hand the record to a thread, `pause()` its partition, go on polling | records of any length | you count for yourself what's done, and mustn't commit beyond the slow one |
| Put it aside after some tries, into a [dead-letter queue](../../delivery-guarantees/dead-letter-queues/README.md) | the partition from a record that never works | its order, and a consumer group doesn't count tries: you need a counter outside the member |

For work that takes minutes, a queue is the better tool. In a [message queue](../message-queues/README.md) a slow message holds up nobody but its worker.

<a id="li-19"></a>
## `LI-19` Rolling Restarts & Static Membership
<!-- Limits |  | Eighty rebalances for one new version, or none -->
A new version of `billing` goes out, one member after the other. Each says goodbye, and that's a rebalance. A moment later it's back under a new name, and that's a second one. For 4 members that makes 8, for 40 it makes 80, and partitions move away and back again.

The cure is a badge. With **`group.instance.id`**, a fixed name such as `billing-3`, a member is *static*. It leaves without a goodbye. The coordinator holds its partitions for it, and whoever comes back with this name within the session timeout gets them again, without a new division. [[1]](#r1)[[19]](#r19) [Exercise 3](#by-25) builds one: away for 20 s, back, and the list with the old number still holds.

The price is on the other side: **nobody takes over its partitions in the meantime**.

- A restart of 20 s means 20 s without work on three partitions. A dynamic member's goodbye would have cost about 3 s, if nobody is slow.
- A static member that you remove for good, because the group gets smaller, leaves its partitions unread for the whole session timeout, even though it ended cleanly. Unless you strike it off the list yourself: the admin client has `removeMembersFromConsumerGroup`, which takes its `group.instance.id`. [[19]](#r19)[[25]](#r25)
- People then raise the timeout to survive slower restarts, and pay the same minutes at every real death.

Each name may exist once. If a second copy starts with it, the classic protocol lets the newcomer in and refuses the old one (`FENCED_INSTANCE_ID`). In the new protocol it's the newcomer who is refused, until the old one has left (`UNRELEASED_INSTANCE_ID`). [[20]](#r20) So the name must come from something unique, like the number of a pod in a Kubernetes StatefulSet, and never from a configuration that all copies share.

**When is it worth it?** When moving a partition is expensive, because a member keeps gigabytes of state for it. For a service like `billing` without any state, a goodbye and the new protocol are simpler: each restart moves three partitions twice, and nobody else notices.

<a id="rc-20"></a>
## `RC-20` Very Good Security, 2025
<!-- Real Cases | Three reports | A hundred members that did little else than join -->
**What they saw.** Very Good Security sends notifications to its customers' servers. A group of 100 members read a topic with 100 partitions, on Kafka 2.8.1, with the Python client aiokafka and the round-robin assignor, so the eager way. Members dropped out with `CommitFailedError`, requests to join ran into their time limit, and the tool showed the group as "rebalancing" for long stretches. It handled 13 requests a second, and the backlog grew. [[21]](#r21)

**The first suspicions.** One broker of three had twice the network packets of the others: it was the coordinator. Its processor peaked at 8.9 %. They also raised the group from 100 to 400 members. It brought nothing, and more load for the coordinator. With 100 partitions, 300 of them had no street, and the group went back to 100.

**What happened inside.** Some members worked for a long time on the records that they had fetched. Kafka took them off the list. When they were done, they came back and had to be let in again, and that meant a new round for all 100. It happened with every slow batch and every crash. "Most of the time", they write, went into negotiating between members and cluster.

**What they changed.**

| Setting | Before | After |
|---|---:|---:|
| `max_poll_interval_ms` | 300,000 | 600,000 |
| `max_poll_records` | 10 | 5 |
| `session_timeout_ms` | 30,000 | 60,000 |
| `heartbeat_interval_ms` | not given | 20,000 |
| `request_timeout_ms` | 60,000 | 120,000 |
| Assignor | round robin | sticky |

These numbers show how much time a record was allowed. Before, a batch of 10 had 300 s, so 30 s per record. Afterwards it was 600 / 5 = 120 s, four times as much (**calc**). How long the work really took isn't in the report. The longer heartbeat has a price: a member may hear of a new list 20 s late. According to the report the new time limits ended the loop, and the assignor then made each remaining rebalance cheaper. In the end the group handled 135 requests a second, ten times as many, with about the same processor load.

**What stays open.** Everything was changed within one project, so nobody can say how much each step gave. And the report calls the new assignor "Cooperative Sticky", while the setting that it prints reads `[Sticky]`.

**In the town**: children who talked too long at a door were taken off the list. Each time one came back, Mrs. Alban blew her whistle, and a hundred children rode more to the kiosk than to the houses. Three hundred more children didn't help.

<a id="rc-21"></a>
## `RC-21` Cloudflare, 2023
<!-- Real Cases |  | A health check that caused what it was looking for -->
**What they saw.** Consumers at Cloudflare reported that they were healthy, and read nothing. The check asked whether the connection to Kafka worked, and it did. Usually somebody had to restart the program by hand. [[22]](#r22)

**What happened inside.** In a rebalance each member is told to stop reading. In their library, a member that didn't acknowledge this went on waiting for messages from a partition that was no longer its own, without end.

**The first cure.** They no longer asked "am I connected?" but "does the notebook move?". Each copy remembers the committed offset of its partitions. If there are new messages and the commit is the same as last time, the copy is unhealthy, and Kubernetes restarts it.

**The second failure.** Some time after the release, copies began to fall one after the other. A copy remembered the offset of a partition, then a rebalance gave this partition to another one. The copy still compared, with a value that it no longer updated, found that nothing moved, and reported itself as unhealthy. The restart caused the next rebalance, and that took partitions from other copies.

```mermaid
flowchart LR
    A["Rebalance:<br/>partition 8 moves"] --> B["Old owner still<br/>checks partition 8"]
    B --> C["'It doesn't move':<br/>unhealthy"]
    C --> D["Kubernetes<br/>restarts the copy"]
    D --> A
```
*Figure 18: Each turn makes the next one. Partition 8 stands for any partition that moves.*

**What they changed.** When a rebalance happens, the copy forgets the offsets of the partitions that it gives away. They tested it by growing a service from one copy to as many as there were partitions, and back to one. How many services were hit, and for how long, isn't in the report.

[Exercise 4](#by-25) has both checks.

**In the town**: Mrs. Alban sends children home if their street doesn't get on in the notebook. But she looked at last week's list, and sent home the wrong ones. Each time she had to make a new list, and then more of her notes were out of date.

<a id="rc-22"></a>
## `RC-22` Uber, 2021
<!-- Real Cases |  | When one child per street is the wrong rule -->
**What they saw.** More than 300 of Uber's services used Kafka to hand work to each other. In five years the load had grown from 1 to 12 million messages a second. For this use the rule "one partition, one member" became the obstacle. They explain it with an invented example: a service charges a card for each trip, and the call to the payment provider takes 1 second. [[23]](#r23)

**What happens inside.** At 1,000 trips a second and 1 s per call, 1,000 calls have to run at the same time. One call at a time per member and one member per partition: that takes 1,000 partitions. Each then carries 1 message a second, though it could carry about 10,000. They put a cluster's limit at about 200,000 partitions, so it would be full with 200 such topics. And if one provider is slow, all trips that lie behind one of its trips have to wait, also those of the other provider.

![Four trips lie in one partition. A single Consumer Proxy reads them and hands each to another copy of the service. Copy 2 is slow, and the others go on](./figures/proxy.svg)
*Figure 19: One child fetches the papers for the street, and any number of helpers carry them to the doors. Drawn after figure 7 of the report.*

**What they changed.** They put a service of their own in between, the Consumer Proxy. It's the member of the group and owns the partitions. It pushes single messages to any number of copies, and each copy confirms each message. The proxy commits to Kafka up to the point where there's no gap. A message that never works goes to a dead-letter queue, so that it can't hold the point back. When the report appeared, hundreds of services used it.

**What it costs.** Order is gone, and there's more repetition: if a proxy fails, everything after the oldest gap is delivered again, also what was confirmed long ago. They write that their services mostly recognize repetitions anyway. One more gain: the many copies of a service no longer are members, so restarting them causes no rebalance.

**In the town**: for a street where people talk at the door, one child per street is too few. So one child fetches the papers and keeps the notebook, and many others ring the bells. The note says how far there's no gap, and not who was the furthest.

# Build your own
A kiosk, four children and twelve streets, in five steps. It needs only Python 3.9, and time is simulated, so a minute of waiting takes no time at all. Save the programs in one folder under the names `step1.py` to `step5.py`, because each one uses those before it. The numbers are those of the page: a call every 3 s, 45 s of patience, a new house in each street every 100 ms.

<a id="by-23"></a>
## `BY-23` Kiosk in Five Steps
<!-- Build Your Own | A coordinator that you can stop and start | From a list to a handover without a whistle -->
**Step 1: one owner per street.** A list, and a rule for a new one that moves as little as possible.

```python
# Step 1: twelve streets, four children, one list. A street has exactly one owner.
STREETS = 12
NAMES = ("Frida", "Matteo", "Lorcan", "Uma")

def divide(members, old):
    """A new list, {street: child}. Everybody keeps what they have, as long as the shares stay fair."""
    least, extra = divmod(STREETS, len(members))
    has = lambda m: sum(1 for owner in old.values() if owner == m)
    room = {m: least for m in members}
    for m in sorted(members, key=has, reverse=True)[:extra]:
        room[m] += 1                                          # who has most may keep one more
    new = {}
    for street in range(STREETS):                             # first what stays where it is
        m = old.get(street)
        if room.get(m, 0) > 0: new[street] = m; room[m] -= 1
    for street in range(STREETS):                             # then what's left, to the next one with room
        if street not in new:
            m = next(m for m in members if room[m] > 0)
            new[street] = m; room[m] -= 1
    return new

def show(owner, members):
    return "  ".join(f"{m} {[s for s in owner if owner[s] == m]}" for m in members)

if __name__ == "__main__":
    first = divide(NAMES, {})
    print("list 6:", show(first, NAMES))
    rest = [m for m in NAMES if m != "Lorcan"]
    print("list 7:", show(divide(rest, first), rest))
```

```text
$ python3 step1.py
list 6: Frida [0, 1, 2]  Matteo [3, 4, 5]  Lorcan [6, 7, 8]  Uma [9, 10, 11]
list 7: Frida [0, 1, 2, 6]  Matteo [3, 4, 5, 7]  Uma [9, 10, 11, 8]
```

**Step 2: the kiosk.** It notes who called and when. Whoever is silent for 45 s is out. The first list has number 6, because five others hung here before.

```python
# Step 2: the kiosk. Who called and when, the list with its number, and the notebook. All times in ms.
from step1 import NAMES, STREETS, divide, show
PATIENCE = 45_000                                             # so long without a call, and a child is out

class Kiosk:
    def __init__(self, names):
        self.last_call = {name: 0 for name in names}
        self.number, self.owner = 6, divide(names, {})        # five lists hung here before
        self.notebook = {s: 0 for s in range(STREETS)}        # the next house of each street

    def new_list(self, now, why):
        self.number += 1
        self.owner = divide(list(self.last_call), self.owner)
        print(f"{now:>7,}  list {self.number}, {why}: {show(self.owner, self.last_call)}")

    def join(self, name, now):
        self.last_call[name] = now
        self.new_list(now, f"{name} is new")

    def call(self, name, number, now):                        # "I'm still here": the heartbeat
        if name not in self.last_call: return "UNKNOWN_MEMBER_ID"
        self.last_call[name] = now
        return "OK" if number == self.number else "NEW_LIST"

    def look_at_the_clock(self, now):
        for name, last in list(self.last_call.items()):
            if now - last >= PATIENCE:
                del self.last_call[name]
                self.new_list(now, f"{name} silent since {last:,}")

    def note(self, name, number, street, house, now):         # the commit. Nobody checks who's calling
        self.notebook[street] = house
        return "OK"

if __name__ == "__main__":
    kiosk = Kiosk(NAMES)
    print("      0  list 6:", show(kiosk.owner, NAMES))
    for now in range(0, 60_001, 100):
        for name, first in zip(NAMES, (400, 1_900, 1_100, 2_600)):
            if now % 3_000 == first % 3_000 and not (name == "Lorcan" and now > 2_100):
                kiosk.call(name, kiosk.number, now)
        kiosk.look_at_the_clock(now)
```

```text
$ python3 step2.py
      0  list 6: Frida [0, 1, 2]  Matteo [3, 4, 5]  Lorcan [6, 7, 8]  Uma [9, 10, 11]
 46,100  list 7, Lorcan silent since 1,100: Frida [0, 1, 2, 6]  Matteo [3, 4, 5, 7]  Uma [9, 10, 11, 8]
```

Lorcan's last call was at 1.1 s, so he's out at 46.1 s.

**Step 3: the children ride.** Each remembers the next house of each of its streets, and reports every 1.5 s. (Kafka's 5 s would work as well. With 1.5 s the notebook stops at the same house as in Level 1.) At 2.1 s Lorcan falls silent.

```python
# Step 3: the children ride. In each street one more house is due every 100 ms. Lorcan falls silent.
import sys
from collections import Counter
from step1 import NAMES, STREETS
from step2 import Kiosk
FIRST_CALL = {"Frida": 400, "Matteo": 1_900, "Lorcan": 1_100, "Uma": 2_600, "Nadia": 0}

class Child:
    def __init__(self, name, kiosk):
        self.name, self.kiosk, self.silent, self.streets = name, kiosk, False, {}
        self.read_list()

    def read_list(self):
        k = self.kiosk
        mine = [s for s in k.owner if k.owner[s] == self.name]
        self.streets = {s: self.streets.get(s, k.notebook[s]) for s in mine}   # new street: ask the notebook
        self.number = k.number

    def step(self, now, papers):
        if self.silent: return
        if now % 3_000 == FIRST_CALL[self.name] and self.kiosk.call(self.name, self.number, now) == "NEW_LIST":
            self.report(now)
            self.read_list()
        self.deliver(now, papers)
        if now % 1_500 == 0: self.report(now)

    def deliver(self, now, papers):
        for street in self.streets:
            for _ in range(3):                                # three times as fast as houses come due
                if self.streets[street] * 100 < now:
                    papers[street, self.streets[street]] += 1
                    self.streets[street] += 1

    def report(self, now):
        for street, house in self.streets.items():
            answer = self.kiosk.note(self.name, self.number, street, house, now)
            if answer != "OK": return self.refused(answer, street, house, now)

def morning(kiosk, event, end=60_000, child=Child):
    team, papers = {n: child(n, kiosk) for n in NAMES}, Counter()
    for now in range(0, end + 1, 100):
        for c in list(team.values()): c.step(now, papers)
        event(now, team)
        kiosk.look_at_the_clock(now)
    return team, papers

def twice(papers):
    for street in range(STREETS):
        houses = sorted(h for (s, h), n in papers.items() if s == street and n > 1)
        if houses: print(f"street {street}: two papers for houses {houses[0]} to {houses[-1]}, {len(houses)} in all")
    for street in range(STREETS):                             # and is anybody left without one?
        last = max(h for s, h in papers if s == street)
        assert all(papers[street, h] for h in range(last)), "a house was left out"

if __name__ == "__main__":
    kiosk = Kiosk(NAMES)
    def silent(now, team):
        if now == 2_100:
            team["Lorcan"].silent = True
            print(f"{now:>7,}  Lorcan falls silent. In street 8 the next house is {team['Lorcan'].streets[8]}, "
                  f"the notebook says {kiosk.notebook[8]}")
    def joins(now, team):
        if now == 10_000: kiosk.join("Nadia", now); team["Nadia"] = Child("Nadia", kiosk)
    twice(morning(kiosk, joins if "join" in sys.argv else silent)[1])
```

```text
$ python3 step3.py
  2,100  Lorcan falls silent. In street 8 the next house is 21, the notebook says 15
 46,100  list 7, Lorcan silent since 1,100: Frida [0, 1, 2, 6]  Matteo [3, 4, 5, 7]  Uma [9, 10, 11, 8]
street 6: two papers for houses 15 to 20, 6 in all
street 7: two papers for houses 15 to 20, 6 in all
street 8: two papers for houses 15 to 20, 6 in all
```

There are the six houses, in each of his three streets. Nobody was left out: `twice` checks it with an `assert`.

This works because Lorcan is really gone. If a street is taken from somebody who's well, the same program breaks the rule. Nadia is new and starts at once, while Lorcan and Uma hear of it only with their next call:

```text
$ python3 step3.py join
 10,000  list 7, Nadia is new: Frida [0, 1, 2]  Matteo [3, 4, 5]  Lorcan [6, 7]  Uma [9, 10]  Nadia [8, 11]
street 8: two papers for houses 90 to 99, 10 in all
street 11: two papers for houses 90 to 114, 25 in all
```

**Step 4: look at the number.** First without it. Lorcan comes back after 50 s, rides on where he stopped, and reports:

```python
# Step 4: Lorcan comes back with list 6 in his pocket. Now the kiosk looks at the number before it writes.
import sys
from step1 import NAMES
from step2 import Kiosk
from step3 import Child, morning, twice

class StrictKiosk(Kiosk):
    def note(self, name, number, street, house, now):
        if name not in self.last_call: return "UNKNOWN_MEMBER_ID"      # not on the list any more
        if number != self.number: return "ILLEGAL_GENERATION"          # on it, but holding an old list
        self.notebook[street] = house
        return "OK"

class OpenKiosk(Kiosk):
    def note(self, name, number, street, house, now):                  # writes whatever anybody says
        if street == 8 and house < self.notebook[8]:
            print(f"{now:>7,}  {name} sets street 8 BACK from {self.notebook[8]} to {house}")
        return super().note(name, number, street, house, now)

class PoliteChild(Child):
    def refused(self, answer, street, house, now):
        print(f"{now:>7,}  {self.name}, list {self.number}, street {street} next {house}: {answer}")
        if answer == "UNKNOWN_MEMBER_ID": self.silent = True           # stop at once
        else:
            if self.number < self.kiosk.number - 1: self.streets = {}  # missed a list: believe only the notebook
            self.read_list()

if __name__ == "__main__":
    kiosk = (OpenKiosk if "open" in sys.argv else StrictKiosk)(NAMES)
    def event(now, team):
        if now == 2_100: team["Lorcan"].silent = True
        if now == 50_000:
            team["Lorcan"].silent = False
            if "again" in sys.argv: kiosk.join("Lorcan", now)          # on the list again, but he rides by list 6
            print(f"{now:>7,}  Lorcan rides on in street 8 at house {team['Lorcan'].streets[8]}, "
                  f"Uma is at house {team['Uma'].streets[8]}")
    twice(morning(kiosk, event, 52_000, PoliteChild)[1])
```

```text
$ python3 step4.py open
 46,100  list 7, Lorcan silent since 1,100: Frida [0, 1, 2, 6]  Matteo [3, 4, 5, 7]  Uma [9, 10, 11, 8]
 50,000  Lorcan rides on in street 8 at house 21, Uma is at house 90
 51,000  Lorcan sets street 8 BACK from 75 to 51
street 6: two papers for houses 15 to 80, 66 in all
street 7: two papers for houses 15 to 80, 66 in all
street 8: two papers for houses 15 to 80, 66 in all
```

If Uma fell silent now, the next child would begin at 51. With the number:

```text
$ python3 step4.py
 46,100  list 7, Lorcan silent since 1,100: Frida [0, 1, 2, 6]  Matteo [3, 4, 5, 7]  Uma [9, 10, 11, 8]
 46,500  Frida, list 6, street 0 next 465: ILLEGAL_GENERATION
 46,500  Matteo, list 6, street 3 next 465: ILLEGAL_GENERATION
 46,500  Uma, list 6, street 9 next 465: ILLEGAL_GENERATION
 50,000  Lorcan rides on in street 8 at house 21, Uma is at house 120
 51,000  Lorcan, list 6, street 6 next 51: UNKNOWN_MEMBER_ID
street 6: two papers for houses 15 to 50, 36 in all
street 7: two papers for houses 15 to 50, 36 in all
street 8: two papers for houses 15 to 50, 36 in all
```

Lorcan is stopped at his first report, by the first line of `note`: his name is gone. The houses that he had already done have two papers all the same. The other three meet the second line, because they hadn't heard of list 7 yet. They read it and go on. (Kafka's classic coordinator is kinder: it accepts the old number until the last member has joined.)

What's the number for, if the name is enough? For a Lorcan who is on the list again. At 50 s somebody has put him on list 8, and he still rides by list 6:

```text
$ python3 step4.py again
 46,100  list 7, Lorcan silent since 1,100: Frida [0, 1, 2, 6]  Matteo [3, 4, 5, 7]  Uma [9, 10, 11, 8]
 46,500  Frida, list 6, street 0 next 465: ILLEGAL_GENERATION
 46,500  Matteo, list 6, street 3 next 465: ILLEGAL_GENERATION
 46,500  Uma, list 6, street 9 next 465: ILLEGAL_GENERATION
 50,000  list 8, Lorcan is new: Frida [0, 1, 2]  Matteo [3, 4, 5]  Uma [8, 9, 10]  Lorcan [6, 7, 11]
 50,000  Lorcan rides on in street 8 at house 21, Uma is at house 120
 50,600  Uma, list 7, street 9 next 505: ILLEGAL_GENERATION
 51,000  Frida, list 7, street 0 next 510: ILLEGAL_GENERATION
 51,000  Matteo, list 7, street 3 next 510: ILLEGAL_GENERATION
 51,000  Lorcan, list 6, street 6 next 51: ILLEGAL_GENERATION
...
```

His name is good, his number isn't. Without that second line street 6 would go back from house 96 to 51. He forgets all that he knew and asks the notebook.

**Step 5: two safe ways to a new list.** `Whistle` waits until all have come. `HandOver` moves each street by itself: first the note, then let go, then the next one begins.

```python
# Step 5: two safe ways to change the list. "whistle": all come back first. "hand": street by street.
import sys
from step1 import NAMES
from step3 import FIRST_CALL, morning, twice
from step4 import PoliteChild, StrictKiosk

class Whistle(StrictKiosk):
    here = None                                               # who has come back, while a whistle is on
    def new_list(self, now, why):
        print(f"{now:>7,}  whistle, {why}")
        self.here = set()
    def call(self, name, number, now):
        answer = super().call(name, number, now)
        if answer == "UNKNOWN_MEMBER_ID" or self.here is None or name in self.here: return answer
        return "COME_BACK"
    def arrive(self, name, now):
        self.here.add(name)
        if self.here >= set(self.last_call):                  # the last one is here: only now a new list
            self.here = None
            super().new_list(now, f"{name} came last")

class HandOver(StrictKiosk):
    def __init__(self, names):
        super().__init__(names)
        self.holder = dict(self.owner)                        # who really has the street in hand
    def free(self, street):
        return self.holder[street] not in self.last_call      # given back, or its child is out
    def note(self, name, number, street, house, now):
        if name not in self.last_call: return "UNKNOWN_MEMBER_ID"
        if self.holder[street] != name: return "STALE_MEMBER_EPOCH"
        self.notebook[street] = house                         # an old list will do, for a street still in hand
        return "OK"

class Rider(PoliteChild):
    late, told, busy = {}, None, (0, 0)                       # longest wait per street; last answer; a slow house

    def step(self, now, papers):
        k = self.kiosk
        if self.silent: return
        if now % 3_000 == FIRST_CALL[self.name]: self.told = k.call(self.name, self.number, now)
        if self.busy[0] <= now < self.busy[1]: return         # she calls, but her hands are full
        if self.told == "COME_BACK":
            self.report(now)
            self.streets, self.told = {}, None
            k.arrive(self.name, now)
        elif isinstance(k, Whistle):
            if k.here is None and self.number != k.number: self.read_list()
        elif self.told == "NEW_LIST": self.hand_over(now)
        for s, house in self.streets.items():
            if house * 100 < now: self.late[s] = max(self.late.get(s, 0), now - house * 100)
        self.deliver(now, papers)
        if now % 1_500 == 0: self.report(now)

    def hand_over(self, now):
        k, self.number = self.kiosk, self.kiosk.number
        for s in [s for s in self.streets if k.owner[s] != self.name]:
            k.note(self.name, self.number, s, self.streets.pop(s), now)          # first the notebook
            k.holder[s] = None                                                   # then let go
        new = [s for s in k.owner if k.owner[s] == self.name and s not in self.streets]
        for s in filter(k.free, new):
            k.holder[s], self.streets[s] = self.name, k.notebook[s]
        if all(s in self.streets for s in new): self.told = None                 # or look again in a moment

def run(way, joins, slow):
    kiosk = Whistle(NAMES) if way == "whistle" else HandOver(NAMES)
    Rider.late = {}
    def event(now, team):
        if now == 0 and slow: team["Matteo"].busy = (45_000, 54_000)
        if now == 2_100 and not joins: team["Lorcan"].silent = True
        if now == 46_000 and joins:
            kiosk.join("Nadia", now)
            team["Nadia"] = Rider("Nadia", kiosk)
            team["Nadia"].streets, team["Nadia"].told = {}, kiosk.call("Nadia", 0, now)
    twice(morning(kiosk, event, 75_000, Rider)[1])
    return Rider.late

if __name__ == "__main__":
    late = run("whistle" if "whistle" in sys.argv else "hand", "join" in sys.argv, "slow" in sys.argv)
    for i, name in enumerate(NAMES):
        print(f"{name + ',':<8} streets of list 6, longest wait:", *(f"{late[s] / 1000:.1f} s" for s in range(3 * i, 3 * i + 3)))
```

Lorcan falls silent again. First with the whistle, then street by street:

```text
$ python3 step5.py whistle
 46,100  whistle, Lorcan silent since 1,100
 48,400  list 7, Frida came last: Frida [0, 1, 2, 6]  Matteo [3, 4, 5, 7]  Uma [9, 10, 11, 8]
street 6: two papers for houses 15 to 20, 6 in all
street 7: two papers for houses 15 to 20, 6 in all
street 8: two papers for houses 15 to 20, 6 in all
Frida,   streets of list 6, longest wait: 0.2 s 0.2 s 0.2 s
Matteo,  streets of list 6, longest wait: 1.6 s 1.6 s 1.6 s
Lorcan,  streets of list 6, longest wait: 47.0 s 46.9 s 46.9 s
Uma,     streets of list 6, longest wait: 0.9 s 0.9 s 0.9 s
```

```text
$ python3 step5.py hand
 46,100  list 7, Lorcan silent since 1,100: Frida [0, 1, 2, 6]  Matteo [3, 4, 5, 7]  Uma [9, 10, 11, 8]
street 6: two papers for houses 15 to 20, 6 in all
street 7: two papers for houses 15 to 20, 6 in all
street 8: two papers for houses 15 to 20, 6 in all
Frida,   streets of list 6, longest wait: 0.1 s 0.1 s 0.1 s
Matteo,  streets of list 6, longest wait: 0.1 s 0.1 s 0.1 s
Lorcan,  streets of list 6, longest wait: 46.9 s 45.4 s 46.1 s
Uma,     streets of list 6, longest wait: 0.1 s 0.1 s 0.1 s
```

Frida's, Matteo's and Uma's streets don't notice the second way. Lorcan's own streets gain at most 1.5 s of 47, and only because the toy calls every 3 s in both ways. Kafka's new protocol calls every 5 s, and there even this is gone. (0.1 s is one step of the program, so it means "no wait".) Now with a Matteo who has his hands full for nine seconds, just when the whistle blows:

```text
$ python3 step5.py whistle slow
 46,100  whistle, Lorcan silent since 1,100
 54,000  list 7, Matteo came last: Frida [0, 1, 2, 6]  Matteo [3, 4, 5, 7]  Uma [9, 10, 11, 8]
street 6: two papers for houses 15 to 20, 6 in all
street 7: two papers for houses 15 to 20, 6 in all
street 8: two papers for houses 15 to 20, 6 in all
Frida,   streets of list 6, longest wait: 5.8 s 5.8 s 5.8 s
Matteo,  streets of list 6, longest wait: 9.2 s 9.2 s 9.2 s
Lorcan,  streets of list 6, longest wait: 52.6 s 52.6 s 52.5 s
Uma,     streets of list 6, longest wait: 6.5 s 6.5 s 6.5 s
```

```text
$ python3 step5.py hand slow
 46,100  list 7, Lorcan silent since 1,100: Frida [0, 1, 2, 6]  Matteo [3, 4, 5, 7]  Uma [9, 10, 11, 8]
street 6: two papers for houses 15 to 20, 6 in all
street 7: two papers for houses 15 to 20, 6 in all
street 8: two papers for houses 15 to 20, 6 in all
Frida,   streets of list 6, longest wait: 0.1 s 0.1 s 0.1 s
Matteo,  streets of list 6, longest wait: 9.1 s 9.1 s 9.1 s
Lorcan,  streets of list 6, longest wait: 46.9 s 52.5 s 46.1 s
Uma,     streets of list 6, longest wait: 0.1 s 0.1 s 0.1 s
```

With the whistle Frida and Uma wait for him, 5.8 and 6.5 s. Without it only his own three streets wait, and the one that he was to take over. And Nadia, who broke the rule in step 3, now does no harm, with neither `whistle join` nor `hand join`:

```text
$ python3 step5.py hand join
 46,000  list 7, Nadia is new: Frida [0, 1, 2]  Matteo [3, 4, 5]  Lorcan [6, 7]  Uma [9, 10]  Nadia [8, 11]
Frida,   streets of list 6, longest wait: 0.1 s 0.1 s 0.1 s
Matteo,  streets of list 6, longest wait: 0.1 s 0.1 s 0.1 s
Lorcan,  streets of list 6, longest wait: 0.1 s 0.1 s 0.1 s
Uma,     streets of list 6, longest wait: 0.1 s 0.1 s 0.1 s
```

<a id="by-24"></a>
## `BY-24` Break It
<!-- Build Your Own |  | One child too many, and one house that takes too long -->
**A thirteenth child.** Save it as `break1.py`:

```python
# Break it, 1: thirteen children for twelve streets.
from step1 import STREETS, divide
team = [f"child {i}" for i in range(1, 14)]
owner = divide(team, {})
idle = [m for m in team if m not in owner.values()]
assert len(set(owner.values())) == STREETS
print(f"{len(team)} children, {STREETS} streets, without a street: {', '.join(idle)}")
```

```text
$ python3 break1.py
13 children, 12 streets, without a street: child 13
```

**A house that takes six minutes**, with a rule of five. This is the way of the whistle, and the file is `break2.py`:

```python
# Break it, 2: house 40 of street 8 takes six minutes. Who reports no house for five is off the list.
from step1 import NAMES, divide
LIMIT, SLOW, HOUR = 5, 6, 60                                   # minutes. The way of the whistle, as in step 5
team, owner, number = list(NAMES), divide(NAMES, {}), 6
rings, back, standing = [(0, owner[8])], [], 0
for now in range(1, HOUR):
    start, child = rings[-1]
    back += [name for t, name in rings if t + SLOW == now]     # done. The note is refused, back to the kiosk
    if now == start + LIMIT:                                   # she's off the list, so the whistle can end
        team = [m for m in team if m != child] + back
        owner, number, back = divide(team, {s: m for s, m in owner.items() if m != child}), number + 1, []
        rings.append((now, owner[8]))
    elif back: standing += 1                                   # all wait for the one at house 40
for now, child in rings: print(f"{now:>3} min  {child} rings at house 40")
papers = sum(t + SLOW <= HOUR for t, _ in rings)
print(f"after an hour: list {number}, {papers} papers in one letterbox, nobody ever got to house 41,")
print(f"and for {standing} of 60 minutes everybody stood at the kiosk")
```

```text
$ python3 break2.py
  0 min  Lorcan rings at house 40
  5 min  Uma rings at house 40
 10 min  Lorcan rings at house 40
 15 min  Uma rings at house 40
 20 min  Lorcan rings at house 40
 25 min  Uma rings at house 40
 30 min  Lorcan rings at house 40
 35 min  Uma rings at house 40
 40 min  Lorcan rings at house 40
 45 min  Uma rings at house 40
 50 min  Lorcan rings at house 40
 55 min  Uma rings at house 40
after an hour: list 17, 11 papers in one letterbox, nobody ever got to house 41,
and for 44 of 60 minutes everybody stood at the kiosk
```

Lorcan and Uma take turns. Whoever is thrown out leaves street 8 to the first one with room, and that's the one who has just come back with empty hands. One of the eleven papers was right, ten are the price.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Commit time, goodbye, badge and health check -->
**1.** How many houses get two papers if a child reports after every tenth of a second, every 5 s, or once a minute? A child does 30 houses a second. Work out the mean by hand, then write a program that lets a child fall silent at 10,000 random moments, and compare.

<details><summary>Answer</summary>

On average half the time between two notes, times 30: 1.5, 75 and 900. The program counts whole houses, so it's up to 1.5 below that.

```python
# Exercise 1: how often should a child report? Lorcan falls silent at a random moment, 10,000 times.
import random
random.seed(8)
RATE = 3 * 10                                                 # houses a second in his three streets
for every in (0.1, 1.5, 5, 60):
    lost = [int(random.uniform(0, every) * RATE) for _ in range(10_000)]
    print(f"a note every {every:>4} s: {sum(lost) / len(lost):6.1f} houses twice on average, {max(lost):5} at worst, "
          f"{int(86_400 / every):>7,} rounds of notes a day")
```

```text
$ python3 ex1.py
a note every  0.1 s:    1.0 houses twice on average,     2 at worst, 864,000 rounds of notes a day
a note every  1.5 s:   21.9 houses twice on average,    44 at worst,  57,600 rounds of notes a day
a note every    5 s:   73.6 houses twice on average,   149 at worst,  17,280 rounds of notes a day
a note every   60 s:  898.7 houses twice on average,  1799 at worst,   1,440 rounds of notes a day
```
</details>

**2.** Give the kiosk a goodbye. How long do Lorcan's streets wait then, and how many houses get two papers?

<details><summary>Answer</summary>

```python
# Exercise 2: Lorcan says goodbye. He notes his houses and leaves the list himself.
from step1 import NAMES
from step3 import morning, twice
from step5 import HandOver, Rider

class Goodbye(HandOver):
    def leave(self, name, now):
        del self.last_call[name]
        self.new_list(now, f"{name} says goodbye")

kiosk = Goodbye(NAMES)
def event(now, team):
    if now == 2_100:
        team["Lorcan"].report(now)                            # first the notebook, then the goodbye
        kiosk.leave("Lorcan", now)
        team["Lorcan"].silent = True
twice(morning(kiosk, event, 20_000, Rider)[1])
print("streets 6 to 8, longest wait:", *(f"{Rider.late[s] / 1000:.1f} s" for s in (6, 7, 8)))
```

```text
$ python3 ex2.py
  2,100  list 7, Lorcan says goodbye: Frida [0, 1, 2, 6]  Matteo [3, 4, 5, 7]  Uma [9, 10, 11, 8]
streets 6 to 8, longest wait: 1.3 s 2.8 s 0.5 s
```

No house gets two papers: he noted his houses before he left. The streets wait until Matteo, Uma and Frida call the next time, which is at most 3 s. That's the difference between `close()` and a pulled plug: 3 s against 45.
</details>

**3.** Give Lorcan a badge: whoever comes back under this name in time gets his streets, without a new list. What happens after 20 s, and what after 60?

<details><summary>Answer</summary>

```python
# Exercise 3: a badge. Lorcan is away for a while, and comes back under the same name with an empty pocket.
import sys
from step1 import NAMES
from step3 import morning, twice
from step5 import HandOver, Rider

away = int(sys.argv[1]) if len(sys.argv) > 1 else 20          # seconds
kiosk = HandOver(NAMES)
def event(now, team):
    if now == 2_100:
        team["Lorcan"].report(now)                            # a clean end: he notes his houses, but says no goodbye
        team["Lorcan"].silent = True
    if now == 2_100 + away * 1000:
        if "Lorcan" not in kiosk.last_call: kiosk.join("Lorcan", now)
        else: print(f"{now:>7,}  Lorcan shows his badge. List {kiosk.number} still holds")
        fresh = Rider("Lorcan", kiosk)                        # he remembers nothing, and asks the notebook
        if kiosk.holder[8] != "Lorcan": fresh.streets, fresh.told = {}, "NEW_LIST"
        team["Lorcan"] = fresh
_, papers = morning(kiosk, event, 90_000, Rider)
twice(papers)
print("streets 6 to 8, longest wait:", *(f"{Rider.late[s] / 1000:.1f} s" for s in (6, 7, 8)))
```

After 20 s list 6 still holds:

```text
$ python3 ex3.py 20
 22,100  Lorcan shows his badge. List 6 still holds
streets 6 to 8, longest wait: 20.1 s 20.1 s 20.1 s
```

After 60 s he's too late:

```text
$ python3 ex3.py 60
 46,100  list 7, Lorcan silent since 1,100: Frida [0, 1, 2, 6]  Matteo [3, 4, 5, 7]  Uma [9, 10, 11, 8]
 62,100  list 8, Lorcan is new: Frida [0, 1, 2]  Matteo [3, 4, 5]  Uma [8, 9, 10]  Lorcan [6, 7, 11]
streets 6 to 8, longest wait: 46.3 s 44.8 s 45.5 s
```

Two lists instead of none, and he gets other streets than before. No house gets two papers here, because he noted his houses before he went. Badge or not, a real crash would repeat six in each street: a badge saves the new list, and not the missing note.
</details>

**4.** Write the health check from the [Cloudflare case](#rc-21): a member is unhealthy if a partition had records waiting at the last look and its commit hasn't moved since. Then let a partition move to somebody else.

<details><summary>Answer</summary>

```python
# Exercise 4: a health check that asks "did the notebook move since I last looked?", with and without the mistake.
def moved(p, seen, committed):
    """seen[p] = (commit, end) at the last look. No news then, or a new commit since: that's healthy."""
    return p not in seen or committed[p] != seen[p][0] or seen[p][0] == seen[p][1]

def healthy(seen, committed, end, mine):
    return all(moved(p, seen, committed) for p in mine), {p: (committed[p], end[p]) for p in mine}

def careless(seen, committed, end, mine):                     # never forgets a partition that it gave away
    seen = {**seen, **{p: seen.get(p, (None, 0)) for p in mine}}
    ok = all(moved(p, seen, committed) for p in seen)
    return ok, {p: (committed[p], end[p]) for p in seen}

LOOKS = [((6, 7, 8), (10, 10, 10), (99, 99, 10)),             # Lorcan's three streets. In street 8 all is done
         ((6, 7, 8), (20, 20, 10), (99, 99, 11)),             # one house has just come up in street 8. That's no fault
         ((6, 7, 8), (30, 30, 20), (99, 99, 99)),
         ((6, 7),    (40, 40, 20), (99, 99, 99)),             # street 8 went to Nadia, who has just begun
         ((6, 7),    (40, 50, 40), (99, 99, 99))]             # street 6 is stuck. This alarm is right
for check in (careless, healthy):
    seen, answers = {}, []
    for mine, committed, end in LOOKS:
        ok, seen = check(seen, dict(zip((6, 7, 8), committed)), dict(zip((6, 7, 8), end)), mine)
        answers.append("ok" if ok else "RESTART")
    print(f"{check.__name__:<9}", *answers)
assert answers == ["ok", "ok", "ok", "ok", "RESTART"]
```

```text
$ python3 ex4.py
careless  ok ok ok RESTART RESTART
healthy   ok ok ok ok RESTART
```

`careless` raises the alarm at the fourth look, over a street that Lorcan no longer has. `healthy` forgets what it gave away, and still finds the street that's really stuck. The second look is a trap as well: a single record that has just arrived isn't a fault, so the check also remembers whether anything was waiting. The time between two looks has to be longer than the time between two commits plus your slowest record.
</details>

The other programs of this page run the same way: `sizing.py`, `assignors.py`, `timeline.py` with or without `new`, `barrier.py` and `wire.py`.

# Reference
Eight mistakes, the words of the page, and the source of each number.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | To look up | Eight sentences that sound right -->
| Often heard | What's true |
|---|---|
| "More members make it faster" | Only up to the number of partitions, and in steps: from 4 to 5 members on 12 partitions nothing is gained |
| "It sends heartbeats, so it works" | Heartbeats come from a thread of their own. Watch whether the commits move while new records arrive |
| "The generation keeps a zombie from doing harm" | It keeps it from committing. What it writes into a database or sends by mail goes through |
| "A member that was thrown out gets `ILLEGAL_GENERATION`" | It gets `UNKNOWN_MEMBER_ID`. The other error is for a member of the new list with an old number |
| "The new protocol makes failover fast" | It frees the healthy members. A sudden death still takes 45 s to be noticed |
| "Kafka rebalances cooperatively today" | The Java client can. Its default in 4.4 is still the classic protocol with `RangeAssignor`, and that's eager |
| "Commit more often, then nothing is done twice" | Then it's done twice less often. Only work that bears a repetition is safe |
| "Static membership is always better for restarts" | Nobody takes over its partitions while it's away, and one that you remove for good has to be struck off by hand, or its partitions wait for a whole session timeout |

<a id="rf-27"></a>
## `RF-27` Glossary
<!-- Reference |  | The words of the page, each with its picture -->
| Word | Meaning | In the town |
|---|---|---|
| Assignor | the rule by which partitions are divided | how Mrs. Alban writes a list |
| Commit | "the next record of this partition is ..." | a note in the book |
| Coordinator | the broker that keeps a group's members, number and commits | Mrs. Alban |
| Eager, cooperative | all partitions are given up first, or only those that move | the whistle, or a call to those concerned |
| Eviction | a member is taken off the list because it's silent or too slow | fifteen minutes, or the duck pond |
| Fencing | an old number is refused | "Here hangs seven" |
| Generation, member epoch | the number of the division, for the group or for each member | the number on the list |
| Rebalance | from one division to the next | a new list |
| Session timeout | how long a member may be silent | fifteen minutes |
| Static member | a member with a fixed name whose place is held for it | a badge |
| Zombie | a member that doesn't know that it was replaced | Lorcan with list 6 |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Apache Kafka 4.4 documentation, Consumer Configs: `session.timeout.ms`, `heartbeat.interval.ms`, `max.poll.interval.ms`, `max.poll.records`, `partition.assignment.strategy`, `group.instance.id`, `group.protocol` [link](https://kafka.apache.org/44/configuration/consumer-configs/) | `read` |
| <a id="r2"></a>2 | Apache Kafka 4.4 documentation, Consumer Rebalance Protocol [link](https://kafka.apache.org/44/operations/consumer-rebalance-protocol/) | `read` |
| <a id="r3"></a>3 | KIP-1274: Deprecate and remove support for Classic rebalance protocol in KafkaConsumer, version of April 1, 2026 [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-1274%3A+Deprecate+and+remove+support+for+Classic+rebalance+protocol+in+KafkaConsumer) | `read` |
| <a id="r4"></a>4 | Apache Kafka 4.4 documentation, Broker Configs: `group.consumer.*`, `offsets.topic.num.partitions`, `offsets.retention.minutes` [link](https://kafka.apache.org/44/configuration/broker-configs/) | `read` |
| <a id="r5"></a>5 | AWS, Kinesis Data Streams Developer Guide, KCL concepts [link](https://docs.aws.amazon.com/streams/latest/dev/kcl-concepts.html) | `read` |
| <a id="r6"></a>6 | AWS, Kinesis Data Streams Developer Guide, KCL configurations: `failoverTimeMillis` [link](https://docs.aws.amazon.com/streams/latest/dev/kcl-configuration.html) | `read` |
| <a id="r7"></a>7 | Apache Pulsar 4.1 documentation, Messaging: subscription types [link](https://pulsar.apache.org/docs/4.1.x/concepts-messaging/) | `read` |
| <a id="r8"></a>8 | Redis documentation, XREADGROUP [link](https://redis.io/docs/latest/commands/xreadgroup/) | `read` |
| <a id="r9"></a>9 | Redis documentation, XAUTOCLAIM [link](https://redis.io/docs/latest/commands/xautoclaim/) | `read` |
| <a id="r10"></a>10 | Apache Kafka 4.4.0, `GroupMetadataManager.java`: `maybeCompleteJoinElseSchedule`, `completeClassicGroupJoin` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/group-coordinator/src/main/java/org/apache/kafka/coordinator/group/GroupMetadataManager.java) | `read` |
| <a id="r11"></a>11 | Apache Kafka 4.4.0, `GroupRebalanceConfig.java` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/clients/GroupRebalanceConfig.java) | `read` |
| <a id="r12"></a>12 | KIP-429: Kafka Consumer Incremental Rebalance Protocol [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-429%3A+Kafka+Consumer+Incremental+Rebalance+Protocol) | `read` |
| <a id="r13"></a>13 | KIP-848: The Next Generation of the Consumer Rebalance Protocol, version of June 10, 2026 [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-848%3A+The+Next+Generation+of+the+Consumer+Rebalance+Protocol) | `read` |
| <a id="r14"></a>14 | Apache Kafka 4.4.0, message schemas: `JoinGroupRequest.json`, in the same folder `JoinGroupResponse`, `SyncGroupRequest`, `HeartbeatRequest`, `HeartbeatResponse`, `OffsetCommitRequest`, `OffsetCommitResponse` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/resources/common/message/JoinGroupRequest.json) | `read` |
| <a id="r15"></a>15 | Apache Kafka 4.4.0, `GroupCoordinatorService.java`: `partitionFor`. The record's form: `OffsetCommitKey.json`, `OffsetCommitValue.json` and `GroupCoordinatorRecordHelpers.java` in the same module [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/group-coordinator/src/main/java/org/apache/kafka/coordinator/group/GroupCoordinatorService.java) | `read` |
| <a id="r16"></a>16 | Apache Kafka 4.4.0, `ClassicGroup.java`: `validateMember`, `validateOffsetCommit` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/group-coordinator/src/main/java/org/apache/kafka/coordinator/group/classic/ClassicGroup.java) | `read` |
| <a id="r17"></a>17 | Apache Kafka 4.4.0, `ConsumerGroup.java`: `validateOffsetCommit`, `createAssignmentEpochValidator` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/group-coordinator/src/main/java/org/apache/kafka/coordinator/group/modern/consumer/ConsumerGroup.java) | `read` |
| <a id="r18"></a>18 | Apache Kafka 4.4.0, `AbstractCoordinator.java`: `handlePollTimeoutExpiry` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/clients/consumer/internals/AbstractCoordinator.java) | `read` |
| <a id="r19"></a>19 | KIP-345: Introduce static membership protocol to reduce consumer rebalances [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-345%3A+Introduce+static+membership+protocol+to+reduce+consumer+rebalances) | `read` |
| <a id="r20"></a>20 | Apache Kafka 4.4.0, `Errors.java` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/common/protocol/Errors.java) | `read` |
| <a id="r21"></a>21 | R. Ranjbar, J. Patel, "Solving Kafka Rebalancing Issues: A Case Study", Very Good Security, June 11, 2025 [link](https://www.verygoodsecurity.com/blog/posts/solving-kafka-rebalancing-issues-a-case-study) | `read` |
| <a id="r22"></a>22 | C. Shepherd, A. Medda, "Intelligent, automatic restarts for unhealthy Kafka consumers", Cloudflare, January 24, 2023 [link](https://blog.cloudflare.com/intelligent-automatic-restarts-for-unhealthy-kafka-consumers/) | `read` |
| <a id="r23"></a>23 | "Enabling Seamless Kafka Async Queuing with Consumer Proxy", Uber, August 31, 2021 [link](https://www.uber.com/blog/kafka-async-queuing-with-consumer-proxy/) | `read` |
| <a id="r24"></a>24 | Apache Kafka 4.4.0, `ConsumerCoordinator.java`: the answer to an OffsetCommit [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/clients/consumer/internals/ConsumerCoordinator.java) | `read` |
| <a id="r25"></a>25 | Apache Kafka 4.4.0, `Admin.java`: `removeMembersFromConsumerGroup` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/clients/admin/Admin.java) | `read` |
| <a id="r26"></a>26 | Apache Kafka 4.4.0, `OffsetMetadataManager.java`: `commitOffset` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/group-coordinator/src/main/java/org/apache/kafka/coordinator/group/OffsetMetadataManager.java) | `read` |
| <a id="r27"></a>27 | Apache Kafka 4.4.0, `KafkaConsumer.java`: documentation of `wakeup()` and the pattern for stopping from another thread [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/clients/consumer/KafkaConsumer.java) | `read` |
| <a id="r28"></a>28 | Java SE 25 API, class `Runtime`: shutdown sequence [link](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Runtime.html) | `read` |
