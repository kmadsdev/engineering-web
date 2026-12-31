<!-- AD-08.97 | deep | M -->
# In-Sync Replicas & the High Watermark
`AD-08.97` [Distributed Systems](../../README.md) › Messaging › Log Internals · about 67 minutes

Three computers keep the same list, and one of them writes it. Which lines may the world already see, so that nobody ever has to take one back? And what happens when one of the three gets slow, or when the one that writes falls over? Kafka, the system behind the event streams of thousands of companies, answers with two things: a line called the high watermark, and a list of those who keep up. After this page you can say what a "yes" from Kafka is worth with your settings, find the setting with which "all" quietly means "one", and follow every record through a change of leader.

**Needs**: [Log-Based Streaming](../../messaging-models/log-based-streaming/README.md), [Single-Leader Replication](../../replication-topologies/single-leader-replication/README.md). **Leads to**: [Apache Kafka](../../brokers/apache-kafka/README.md), [Broker Metadata Quorum (KRaft)](../broker-metadata-quorum/README.md), [Failover & Promotion](../../replication-mechanics/failover-promotion/README.md), [TLA+ & Model Checking](../../proving-a-design/tla-plus-model-checking/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Two Slips for One Crate</a></td><td>How two people can both be right about the same fish</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Board in the Window</a></td><td>Which line the whole street may believe</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The List of Those Who Keep Up</a></td><td>Why the slowest hand may not stop the street, and why there's still a limit</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">The First Clerk Comes Back</a></td><td>Which lines somebody may strike who was away</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Auction to Broker</a></td><td>Where the same three books stand in a computer</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 20 minutes</td></tr>
    <!-- High Watermark -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>High Watermark</h3>
    <h8>The board, exactly</h8></td>
    <td nowrap><code>WM-06</code></td><td><a href="#wm-06">Log End Offset & High Watermark</a></td><td>Which three numbers decide what readers may see</td></tr>
    <tr><td nowrap><code>WM-07</code></td><td><a href="#wm-07">Follower Fetch as Acknowledgment</a></td><td>How the leader learns what the others have, without a single receipt</td></tr>
    <!-- In-Sync Replicas -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>In-Sync Replicas</h3>
    <h8>Who's on the list</h8></td>
    <td nowrap><code>IS-08</code></td><td><a href="#is-08">replica.lag.time.max.ms</a></td><td>Why the clock decides and not the number of missing records</td></tr>
    <tr><td nowrap><code>IS-09</code></td><td><a href="#is-09">acks & min.insync.replicas</a></td><td>How two settings, at two different places, make one promise</td></tr>
    <!-- Choosing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Choosing</h3>
    <h8>What each setting is worth</h8></td>
    <td nowrap><code>CH-10</code></td><td><a href="#ch-10">Loss Table</a></td><td>Which accident breaks which promise, and how many records it takes along</td></tr>
    <tr><td nowrap><code>CH-11</code></td><td><a href="#ch-11">Unclean Leader Election</a></td><td>Wait for the one who has everything, or go on with somebody who doesn't</td></tr>
    <tr><td nowrap><code>CH-12</code></td><td><a href="#ch-12">ISR vs Majority Quorums</a></td><td>Three copies against five, and who has to wait for the slowest</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 23 minutes</td></tr>
    <!-- One Record -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>One Record</h3>
    <h8>From the producer to visible</h8></td>
    <td nowrap><code>CT-13</code></td><td><a href="#ct-13">Record Commit Timeline</a></td><td>Why one extra round decides who may see it, and another one who knows it</td></tr>
    <tr><td nowrap><code>CT-14</code></td><td><a href="#ct-14">AlterPartition</a></td><td>Who may change the list, and why the leader can't do it alone</td></tr>
    <tr><td nowrap><code>CT-15</code></td><td><a href="#ct-15">Checkpoint Files</a></td><td>What a broker still knows about all this after a restart</td></tr>
    <!-- Leader Change -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Leader Change</h3>
    <h8>Friday in seconds</h8></td>
    <td nowrap><code>LC-16</code></td><td><a href="#lc-16">Leader Failover Sequence</a></td><td>Who loses which record when the leader's process dies</td></tr>
    <tr><td nowrap><code>LC-17</code></td><td><a href="#lc-17">Leader Epochs & Fencing</a></td><td>The question about shift 7, byte by byte</td></tr>
    <!-- Durability -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Durability</h3></td>
    <td nowrap><code>DU-18</code></td><td><a href="#du-18">Power Loss & Page Cache</a></td><td>Why "in all three logs" doesn't mean "on a disk"</td></tr>
    <!-- Operation -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Operation</h3></td>
    <td nowrap><code>OP-19</code></td><td><a href="#op-19">Under-Replicated Partitions</a></td><td>Which numbers tell you in time that "all" has become "one"</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three gaps in the promise</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Truncation by the High Watermark, 2014 to 2017</a></td><td>How a careful rule deleted confirmed records</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Last Replica Standing, 2023 to 2025</a></td><td>How one broker with an empty memory made two others forget</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Honeycomb, December 2025</a></td><td>What's left to choose when all brokers of a partition are gone</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one line to a change of leader</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Three Books and a Board</a></td><td>A partition with a list, a minimum and epochs, in five steps</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It</a></td><td>The setting that everybody has by default, and what it does on a bad day</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Four questions, from a minimum by hand to 5,000 random evenings</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Glossary</a></td><td>Every term with its place in the hall</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A fish auction at five in the morning. No computer needed.

<a id="id-01"></a>
## `ID-01` Two Slips for One Crate
<!-- The Idea | A scene | How two people can both be right about the same fish -->
In a harbor hall, fish is sold by the crate. Each crate is a **lot** and has a number, and the lots are sold strictly one after the other, a new one every six seconds. Ragnar calls them out. When somebody has bought, he writes one line in his book: "105, cod, Orla". Then he tears off a slip for the buyer. With the slip you collect your crate at the gate.

![Fish market seen from above. A man in a cap bends over blue crates full of red fish. Paper notes with numbers lie on many of the crates](./figures/fish-crates.jpg)
*Figure 1: Look at the paper notes on the crates. When everything goes this fast, somebody has to write down what belongs to whom. Photo: Syced, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Fish_auction_in_Numazu_%2865844%29.jpg). Scaled down.*

A book can get lost, so there are three. Thora and Isidor sit behind Ragnar and copy his page, line by line. If something happens to him, one of them goes on.

On Monday something happens. Ragnar writes lot 105 and gives Orla her slip at once, as he always does. In the next second he faints, and his book slides over the edge into the harbor. Thora takes over. She looks into her own book: the last line is 104. So she sells lot 105, the cod, to a stranger.

![Three pictures. Ragnar writes lot 105 and gives Orla a slip, while Thora is still at line 104. Ragnar faints and his book falls into the harbor. Thora sells lot 105 again, and Orla and a stranger both hold a slip for it](./figures/two-slips.svg)
*Figure 2: Nobody made a mistake. Ragnar gave a slip for a line that existed only once in the world.*

At the gate stand two people with a real slip and one crate. Three books weren't enough, because the slip went out **before** the line was in the second one.

<a id="id-02"></a>
## `ID-02` The Board in the Window
<!-- The Idea |  | Which line the whole street may believe -->
From Tuesday on there's a new rule: **a slip is given only when the line stands in all three books.** And because everybody in the street wants to know how far the sale has come, a board hangs in the window. It says "sold up to lot 103".

Ragnar is at 105 by then. Why does the board say 103? Because Isidor is a bit slower and has only written 103. The board shows the last line that **all three** have.

![Three clerks with their books. Ragnar's ends at line 105, Thora's at 104, Isidor's at 103. The board in the window says: sold up to lot 103](./figures/board.svg)
*Figure 3: Three books, three last lines. The board takes the smallest one, because that line can't get lost with one book.*

So the board is always a little behind Ragnar. That's the price. What you get for it: whatever is on the board stays true, as long as one book is left that has it. With three books, even two may fall into the harbor, and the third still has every line up to 103.

How does Ragnar know what the other two have? They don't report it. They only ask for their next line. When Thora calls "105, please!", he knows that she has written everything up to 104. The question is the receipt.

<a id="id-03"></a>
## `ID-03` The List of Those Who Keep Up
<!-- The Idea |  | Why the slowest hand may not stop the street, and why there's still a limit -->
On Wednesday, after line 100, Isidor's hand cramps. Ragnar sells on, 101, 102, 103. Thora copies. But the board stands at 100, and no buyer gets a slip any more. One hand has stopped the whole street.

The auction master has thought of that. On the wall hangs a **list** with three names: those who keep up. The board only waits for people on the list. Whoever hasn't been level with Ragnar for half a minute is crossed off. So after half a minute Isidor's name goes, and in the same moment the board jumps from 100 to 104, Thora's last line. Four slips go out together.

![Three pictures. Isidor's hand has cramped at line 100 and a buyer asks him for the slip. After half a minute the auction master crosses Isidor off the list, and the board jumps to 104. When Thora stops too, only Ragnar is on the list, and the master stops the sale](./figures/list.svg)
*Figure 4: The list may get shorter, so that one slow hand never stops everybody for long. It may not get so short that one book is all there is.*

Then Thora gets something in her eye and stops as well. After another half minute she'd be crossed off, and Ragnar would be alone on the list. "The last line that everybody on the list has" would be simply his own last line. The board would show everything he writes at once, and it would be Monday again: slips for lines that exist only once.

For that there's a second rule: **with fewer than two on the list, there's no sale.** The hall stands still until somebody has caught up. That hurts, and it's honest. It also says exactly what a slip is worth: a line that was sold while only two were on the list is in two books, so it survives the loss of one of them, not of two.

When Isidor's hand is better, he copies everything that he's missing. As soon as he's level with Ragnar, his name goes back on the list.

<a id="id-04"></a>
## `ID-04` The First Clerk Comes Back
<!-- The Idea |  | Which lines somebody may strike who was away -->
Whoever has been away may have lines in the book that no longer count. Which ones must be struck out? At first they use the board for it: "Strike everything after the number that you last saw on the board. The rest is certain." That sounds careful. On Thursday it goes wrong.

![Three pictures. Thora is back from a walk. She last saw 103 on the board, though it says 104 by now. She strikes her line 104 to copy it again. In that moment Ragnar faints. Basil has a slip for lot 104, and no book has the line](./figures/walk.svg)
*Figure 5: Line 104 stood in two books. Being careful, Thora deleted one of them, and a moment later the other one was gone too.*

Isidor is still off the list on Thursday, so two books count. Both have line 104, the board says 104, and Basil has his slip. Thora goes out for a moment. When she comes back, she remembers 103, the number that she saw before she left. So she strikes line 104, to copy it again. Just then Ragnar faints, and his book is gone. Now nobody has line 104, and Basil's slip is worth nothing.

The board was the wrong thing to ask. What Thora remembers of it is always a little old. So the master invents something better. Every time a new person takes over the calling, a new **shift** begins, and he numbers the shifts. Ragnar is calling **shift 7**. And each line gets the number of the shift in which it was written.

On Friday, with all three on the list, Ragnar faints again, right after he has written "105, cod, Orla". This time Orla has no slip yet, because nobody else had the line. Thora takes over, and **shift 8** begins. She sells lot 105 to a stranger, then 106 and 107. When Ragnar is back, he doesn't look at the board. He asks Thora: "My last line is from shift 7. Where does shift 7 end in your book?" "At line 104." So he strikes his 105, and only that, and copies hers.

![Three pictures. Thora begins shift 8 and sells lot 105 to a stranger, Orla has no slip. Ragnar comes back and asks where shift 7 ends in Thora's book, at line 104. He strikes his line 105 and copies 105 to 107 from Thora](./figures/shift8.svg)
*Figure 6: Orla is disappointed, but nobody had promised her the cod. One question is enough to make the books the same again.*

<a id="id-05"></a>
## `ID-05` From Auction to Broker
<!-- The Idea |  | Where the same three books stand in a computer -->
The auction goes online. Now computers all over the country write down sales and read them. The three books are files on three computers. A computer that keeps such a file and hands it out is called a **broker**. The first one, B1, takes in every line. B2 and B3 copy from it.

![The hall's till sends each sale to broker B1, the leader, which has the records 101 to 105. B2 has them up to 104, B3 up to 103. A red line after 103, the high watermark, crosses all three logs. Readers get the records up to 103](./figures/brokers.svg)
*Figure 7: Tuesday morning as computers. The red line is the board. Readers don't hear of 104 and 105 yet.*

The slip has its place too: it's the "yes" that B1 sends back to the till when a sale is on the safe side of the red line.

| Word | In the hall | In plain words |
|---|---|---|
| **Record** | a line in the book | one thing that happened, with its number |
| **Leader** | Ragnar | the computer that writes every record first |
| **Follower** | Thora, Isidor | a computer that copies from the leader and can take over |
| **High watermark** | the board | how far everybody on the list has copied. Readers see nothing beyond it |
| **In-sync replicas** | the list on the wall | those who keep up. A replica is a copy, and the leader counts as one |
| **Minimum** | "fewer than two, no sale" | how short the list may get before writing stops |
| **Acknowledgment** | the slip | the "yes" for whoever sent the record |
| **Epoch** | shift 7, shift 8 | a number that goes up with each new leader |
| **Controller** | the auction master | keeps the list and names the next leader |

**Where the picture stops being true.** In the hall everybody sees when Ragnar faints. A leader hears only the questions of its followers, and when they stop, it can't tell a crash from a cut cable. A line in ink stays on the paper. A record lies in the computer's memory first, and a power cut takes the newest ones along. So the promise "it's in two books" needs two books that don't share a socket. And one auction has three clerks, while a real broker leads thousands of such books at once and follows in thousands of others.

**Where you've met it.** When you order something online, "we've received your order" is often a line in such a log, and the shop, the warehouse and the invoice all read from it. Location updates of taxis and clicks on web pages go the same way.

**In one breath**: a line is safe to show when everybody who keeps up has it. Who doesn't keep up is taken off the list, so that one slow computer can't stop the rest, and when the list gets too short, writing stops. When the leader falls over, somebody from the list goes on. And when the old leader comes back, it asks the new one: "Where did my shift end in your book?" It strikes what it has beyond that, and copies.

How does a leader notice that somebody is too slow, and which settings decide whether a "yes" can be lost?

# Level 2: How it works
The hall sells online now: 5,000 lines a second instead of one every six seconds, and the way from one clerk to the next takes 0.3 thousandths of a second.

These words come up from here on:

- A **log** is a file to which records are only ever appended. Each record has a number, its **offset**. In Kafka a log is called a **partition**, and one or more partitions form a **topic**. Ours is partition 0 of the topic `sales`. Lot 105 has offset 105, because offset 0 holds the line "doors open".
- A **producer** is a program that sends records. A **consumer** is one that reads them.
- To **fetch** means to ask for the records from a certain offset on. Followers and consumers use the same request.
- **ISR** is short for in-sync replicas: the list on the wall. **Replication factor** is the number of copies, here 3.
- **acks** is what the producer asks for: how many copies must have a record before it gets its yes. **min.insync.replicas** is the fewest names on the list with which writing goes on.
- A **heartbeat** is a short "I'm alive" that every broker keeps sending to the controller.
- A **zone** is a part of a data center region with its own power and network. B1, B2 and B3 stand in three of them.
- **ms** is a thousandth of a second.

![The producer sends a record to B1, the leader in zone a. B2 and B3 in zones b and c fetch from B1. The consumer fetches from B1 too. B1 tells the controller when B3 is late](./figures/parts.svg)
*Figure 8: All questions end at the leader. It never sends a record unasked: the followers ask, and the records come back in the answer.*

This is the way of one record:

1. The producer sends it to B1. B1 appends it to its log and gives it the next offset.
2. B2 and B3 have long asked for that offset and are waiting. B1 answers both with the record.
3. Each of them appends it and asks for the next one. With that B1 knows that they have it.
4. When everybody in the ISR has asked beyond it, B1 moves the high watermark over the record. Only now is it **committed**: the producer gets its yes, and consumers may read it.

## Reference partition
| Parameter | Value | Origin |
|---|---|---|
| Topic `sales`, partition 0 | 3 copies: B1 in zone a leads, B2 in zone b, B3 in zone c | set |
| Load | 5,000 records/s of 2 KB = 10 MB/s | set |
| Network, one way between two zones | 0.3 ms | set |
| Append to a log, in memory | 0.05 ms | set |
| Copying at full speed, for somebody who has to catch up | 100 MB/s | set |
| `acks` of the producer | `all`, the default since Kafka 3.0 | [[7]](#r7)[[10]](#r10) |
| `min.insync.replicas` | 2. The default is 1 | set, [[8]](#r8) |
| `replica.lag.time.max.ms` | 30 s, looked at every 15 s: both defaults | [[5]](#r5)[[3]](#r3) |
| `replica.fetch.wait.max.ms` | 500 ms, how long a follower's question may wait: default | [[5]](#r5) |
| A broker's heartbeat to the controller | every 2 s, given up after 9 s: both defaults | [[6]](#r6) |
| A producer's memory for waiting records | `buffer.memory`, 32 MiB (33.6 MB). When it's full, `send()` waits for up to `max.block.ms`, 60 s: both defaults. We count with a round 32 MB, because batches are never packed quite full | [[7]](#r7) |
| Epoch | 7 while B1 leads, 8 when B2 does | set |
| Software | Kafka 4.4.0 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="wm-06"></a>
## `WM-06` Log End Offset & High Watermark
<!-- High Watermark | The board, exactly | Which three numbers decide what readers may see -->
Every book has a last line. Kafka notes it differently: it writes down the **next free** number, the **log end offset**. Ragnar's last line is 105, so B1's log end offset is 106.

The high watermark is written the same way. It's the smallest log end offset in the ISR:

```text
B1 (leader)   last record 105   log end offset 106
B2            last record 104   log end offset 105
B3            last record 100   log end offset 101     high watermark = min(106, 105, 101) = 101
```

![Three logs. B1 ends before 106, B2 before 105, B3 before 101. A red line at 101 separates the records that all three have from those that only some have](./figures/marks.svg)
*Figure 9: Wednesday in the hall, seconds before Isidor is crossed off. The board says "up to 100", Kafka says 101, and both mean the same.*

- **Off by one, on purpose.** "High watermark 101" means that everything **below** 101 is safe. With the next free number an empty log needs no special case: it's 0.
- **Consumers end there.** B1 has the records 101 to 105 and doesn't hand them to consumers. If it did, a consumer could act on a sale that the next leader has never heard of. A consumer that reads only finished [transactions](../idempotent-transactional-producers/README.md) stops even earlier, before the first one that's still open.
- **It only goes up.** The leader takes the new minimum only if it's larger than the old one. [[2]](#r2)
- **The leader alone computes it.** The followers are told, with some delay. What that delay did to Thora is in [Truncation by the High Watermark](#rc-20).

Sources: [[1]](#r1)[[2]](#r2)

<a id="wm-07"></a>
## `WM-07` Follower Fetch as Acknowledgment
<!-- High Watermark |  | How the leader learns what the others have, without a single receipt -->
"105, please!" is a question and a receipt in one. A follower that asks for offset 105 says that it has everything before it. So for each follower B1 notes the offset of its last question, when that came, and where B1's own log ended at that time. That's all it knows about them. On Wednesday, just before Isidor is crossed off, its notes say:

| Who | Asked last for | At | B1's log ended then at | So it has everything up to |
|---|---|---|---|---|
| B2 (Thora) | 105 | 5:10:22 | 105 | 104 |
| B3 (Isidor) | 101 | 5:09:55 | 101 | 100 |

The second column gives the high watermark, the smallest number in it. The third and fourth decide who stays on the list, and that's the next topic.

- **The question comes one round later than the record.** B1 sends record 104, and learns that it has arrived only when the question for 105 is back.
- **Nobody knocks in a loop.** If there's nothing new, B1 keeps the question open until a record comes, for 500 ms at most. With the next record the answer goes out at once.
- **One request serves many partitions.** B2 asks B1 for everything that it copies from there in one request. For B1 a follower is just one more reader, which is allowed to see beyond the high watermark.
- **More followers don't make a round longer**, because they all ask at the same time. But the slowest one on the list counts, and with more of them the slowest is slower.

In [Three Books and a Board](#by-23) this mechanism is about 30 lines of Python.

Sources: [[1]](#r1)[[2]](#r2)[[5]](#r5)

<a id="is-08"></a>
## `IS-08` replica.lag.time.max.ms
<!-- In-Sync Replicas | Who's on the list | Why the clock decides and not the number of missing records -->
A follower leaves the ISR when it hasn't been level with the leader for **30 seconds**. "Level" means one of two things. Its question asks for the leader's present log end offset, so it has everything there is. Or it asks for the place where the leader's log ended **at the follower's previous question**. Then it counts as level at that earlier time. An example: Isidor asks for line 105, so he has 104. Ragnar has just written 105 too, so Isidor isn't at the end. But when he asked the last time, Ragnar's book ended at 104. So at that moment he was missing nothing that he hasn't got now. The second rule keeps somebody on the list who's always one step behind and never falls back further ([Exercises](#by-25)). [[4]](#r4)

There are three ways off the list, and they take different times:

| What's wrong with B3 | Who notices | Off the list after |
|---|---|---|
| It runs and sends heartbeats, but doesn't keep up | the leader, which looks every 15 s for a lag of over 30 s | 30 to 45 s |
| It has crashed or lost its power | whoever is first. With these values that's the controller, which hears no heartbeat for 9 s | 7 to 9 s |
| It's shut down in order | the controller, because B3 says so | at once |

Sources for the table: [[1]](#r1)[[3]](#r3)[[6]](#r6)

The first row needs new records. On a partition where nobody writes, a follower that has everything can't fall behind, so the leader leaves even a silent one on the list. Only the controller takes it off. [[4]](#r4)

Until it's off the list, everybody waits for it:

![Last line of each book over time. Isidor stays at lot 100 from 5:09:55 on. The board stands at 100 for 28 seconds, while Ragnar and Thora go on to 105 and 104. At 5:10:26 Isidor is taken off the list and the board jumps to 104](./figures/stands-still.svg)
*Figure 10: Isidor is there and doesn't keep up: the first row of the table. The flat piece of the board is the time in which no buyer gets a slip. It ends when the list gets shorter, not when Isidor gets better. Computed by build/step2.py.*

In 30 to 45 s our producers want to write 150,000 to 225,000 records (**calc**: × 5,000/s). They wait in front of Kafka, in the producer's own memory. That holds 32 MB, or 16,000 of our records, and with a single producer it's full after 3.2 s. From then on its `send()` waits, for up to a minute, and with it the program that called it. **So a slow follower shows up first as a slow web page.** A smaller value ends the wait sooner and takes healthy followers off after a short pause ([Exercises](#by-25)).

**Why not count records?** Kafka did, until version 0.9. A follower that was more than 4,000 records behind was out, and no number was right: [[9]](#r9)

![Records behind over ten seconds. Three times a batch of 6,000 records arrives, and the line jumps over the old limit of 4,000. Each time the follower is level again after 0.15 seconds](./figures/lag.svg)
*Figure 11: One big batch, and a healthy follower is "too far behind" until it has copied it. Computed by lag.py for 1,000 records a second and batches of 6,000.*

For a busy topic 4,000 records are the work of a moment. For a topic with one record a minute they're 66.7 hours, and for that long a dead follower would have counted as healthy. Time fits both.

**Back on the list**: a follower is added again when it has everything up to the high watermark, and also everything that was there when the present leader took over. B1 waits for it from then on. [[2]](#r2) After 60 s away it has 600 MB to copy. At 100 MB/s, with 10 MB/s of new records coming in all the time, that takes 6.7 s (**calc**: 600 / (100 − 10)).

Sources: [[2]](#r2)[[3]](#r3)[[4]](#r4)[[9]](#r9)

<a id="is-09"></a>
## `IS-09` acks & min.insync.replicas
<!-- In-Sync Replicas |  | How two settings, at two different places, make one promise -->
When does a producer get its yes? It chooses that itself, with `acks`:

| `acks` | The yes comes | In the hall |
|---|---|---|
| `0` | never. The producer doesn't wait for an answer | the buyer leaves without asking for a slip |
| `1` | when the leader has the record | Monday |
| `all` | when everybody **in the ISR** has it | from Tuesday on |

`all` sounds like the end of the discussion. It isn't, because the ISR may shrink. With only B1 left in it, "all" is one, and it's Monday again. That's what the second setting is for. `min.insync.replicas` belongs to the topic, and it says how short the list may be:

```mermaid
stateDiagram-v2
    three: ISR = 3<br/>yes after all three have it
    two: ISR = 2<br/>yes after both have it
    one: ISR = 1<br/>acks=all is refused
    three --> two: B3 is late
    two --> one: B2 is late too
    one --> two: one has caught up
    two --> three: the third too
```
*Figure 12: The states with a minimum of 2. With the default of 1, the lowest state says "yes after the leader has it".*

```bash
kafka-topics.sh --bootstrap-server b1:9092 --create --topic sales \
  --partitions 64 --replication-factor 3 --config min.insync.replicas=2
```

- **The default is 1.** `acks=all` has been the producer's default since 3.0, the minimum never followed. Whoever creates a topic without the setting at the end of the command, in a cluster whose own default nobody has raised, has a promise with a hole, and no error message will say so.
- **Below the minimum**, `acks=all` gets the error `NOT_ENOUGH_REPLICAS`, and nothing is written. Reading what's committed goes on.
- **A producer with `acks=1` is still let in**, even then. But the high watermark stands still below the minimum, so no consumer sees its records until the list is long enough again. If the leader is lost before that, they're gone, although each had its yes. [[8]](#r8)[[21]](#r21)
- **There's a third answer.** If the list shrinks while a record waits, the producer hears `NOT_ENOUGH_REPLICAS_AFTER_APPEND` or runs into its time limit. The record is in the leader's log and may still be committed. So this error means "unknown" and never "not written".
- **Who sends it again matters.** The producer library retries by itself, and that's safe by default: it gives its batches running numbers, and the broker drops one whose number it already has. That's called an [idempotent producer](../idempotent-transactional-producers/README.md). But when the error has reached your program and it calls `send()` again, that's a new record with a new number, and the sale may stand there twice. So give the library its time (`delivery.timeout.ms`, 120 s), and give each sale a number of its own that readers check.

| Copies, minimum | One broker is away | Two are away | Good for |
|---|---|---|---|
| 3, 2 | writing goes on | writing stops, nothing is lost | nearly everything |
| 3, 1 | writing goes on | writing goes on, with one copy | records that may get lost, such as clicks |
| 3, 3 | writing stops | writing stops | hardly anything: every restart is an outage |
| 2, 2 | writing stops | nothing is left | the same |

Before `min.insync.replicas` existed, the engineer Kyle Kingsbury, who tests databases by cutting their networks, tried exactly this hole in version 0.8, shortly before it came out. He cut the leader off from the others, the list shrank to one, and then a broker without the new records became the leader. In the run that he printed, 520 of 987 records that had their yes were gone. [[28]](#r28) [Apache Kafka](../../../systems/apache-kafka/README.md) goes through it step by step.

Sources: [[2]](#r2)[[7]](#r7)[[8]](#r8)[[10]](#r10)[[21]](#r21)

<a id="ch-10"></a>
## `CH-10` Loss Table
<!-- Choosing | What each setting is worth | Which accident breaks which promise, and how many records it takes along -->
A promise is best judged by its accidents. The program `loss.py` picks 10,000 random moments for every setting and three accidents, and counts the records that had a yes (or were sent, for `acks=0`) and aren't in the next leader's log. It's a model and not a measurement of Kafka. Its middle column has **one producer, which holds back at most 32 MB** while it waits. With more producers, more is held back, and with `acks=all` and a minimum of 1 more is lost:

```text
$ python3 loss.py
                     leader destroyed,    both followers stuck       power gone in
                        followers well     for 60 s, then that     all three zones
acks=0    min any            100 %, 3.1        100 %, 300,000.0     100 %, 87,680.9
acks=1    min any             86 %, 1.6        100 %, 300,000.0     100 %, 87,680.9
acks=all  min 1                0 %, 0.0        100 %, 128,942.6     100 %, 87,680.9
acks=all  min 2                0 %, 0.0                0 %, 0.0     100 %, 87,680.9
each cell: share of the runs that broke a yes, and records lost on average
middle column: one producer that holds back at most 32 MB while it waits
```

- **First column**: B1 burns down, and both followers are well. With `acks=1` the loss is what B1 had said yes to since the follower's last question. That's 1.6 records on average. By hand: an answer takes 0.3 ms to the follower, writing takes 0.05, and the next question takes 0.3 back, so a question comes every 0.65 ms. The crash falls anywhere between two questions, so on average the last one is half of that old, and 0.325 ms × 5 records per ms = 1.6. With `acks=0` the records on the way to B1 come on top, and the row counts only up to the crash: a producer that doesn't wait for answers may go on sending to a dead broker for a while. The 1.6 are few, but in 86 of 100 crashes at least one.
- **Second column**: both followers have hung for a minute, and then B1 burns down. Here only the minimum of 2 keeps its word. With `acks=1` B1 never waited, so the whole minute is gone: 60 s × 5,000/s = 300,000. With `acks=all` and a minimum of 1 everybody waits until the list shrinks. In the moment in which only B1 is left on it, "all" have the records: the 16,000 that one producer had held back get their yes, and so does everything that follows, on average for 60 − 37.5 = 22.5 s. Together that's 16,000 + 112,500 = 128,500 (37.5 is the middle of 30 and 45). **The producer had asked for all, and lost more than a hundred thousand.**
- **Third column**: the power fails in all three zones at once. None of the settings in this table helps, because none of them waits for a disk ([Power Loss & Page Cache](#du-18)).

What the table leaves out: with a minimum of 2 the second accident costs something else. For the first 30 to 45 s writes wait, then they're refused until a second copy is there. No yes is broken, because none was given. And somebody has to make one of the two followers the leader, although they're off the list. When Kafka does that by itself and when a person must decide is the next topic.

The model is simple: followers without load, one accident at a time, and an operating system that keeps new records only in memory for up to 35 s before it writes them to the disk. Take the order of magnitude from it, not the digits.

Sources: [[20]](#r20)

<a id="ch-11"></a>
## `CH-11` Unclean Leader Election
<!-- Choosing |  | Wait for the one who has everything, or go on with somebody who doesn't -->
Ragnar's and Thora's books are both in the harbor. Only Isidor is left, and his ends at line 100. Should he go on from there?

It depends on what he may be missing. The next leader comes from the ISR. If nobody from it is alive, Kafka asks a second list, on by default in new clusters since 4.1: those who left when the ISR got **shorter than the minimum**. Nothing was confirmed after they left, so they lack nothing ([Last Replica Standing](#rc-21)). Isidor isn't one of them. He was crossed off while two were still left, and those two went on and confirmed 101 to 104. So he has to wait, and the partition has no leader. Nothing can be written or read until Ragnar or Thora is back with a book. If both books are lost for good, a person has to decide. An **unclean leader election** breaks the rule and takes anybody who has a copy. Since version 0.11 it's off by default. [[10]](#r10)

| | Off (default) | On (`unclean.leader.election.enable=true`) |
|---|---|---|
| The partition | stands still until somebody from the ISR or the second list is back | goes on after seconds, or at most minutes |
| Records | none lost, if that one still has everything: its disk, and what was only in its memory | everything after the new leader's end is gone, also what had its yes |
| Consumers | wait | may have read records that no longer exist, and find other ones under the same offsets |

If Isidor has been away for ten minutes, that's 600 s × 5,000/s = 3 million records, or 6 GB (**calc**). When B1 and B2 come back later, they don't bring those records along. They follow B3 now and cut their own logs to fit.

- **On** makes sense where a new record is worth more than an old one: metrics, positions of vehicles.
- **Off** everywhere else. Then the last way out is a person who decides it for one partition, after looking for a better copy:

```bash
kafka-leader-election.sh --bootstrap-server b1:9092 \
  --election-type unclean --topic sales --partition 0
```

**The accident to avoid with this command** is haste. A broker that's restarting comes back after minutes, with everything. Once the command has run, its additional records are cut off, and nothing brings them back.

Sources: [[1]](#r1)[[10]](#r10)[[26]](#r26)

<a id="ch-12"></a>
## `CH-12` ISR vs Majority Quorums
<!-- Choosing |  | Three copies against five, and who has to wait for the slowest -->
Kafka's list is one of two ways to say "enough copies". The other is a fixed majority: more than half of all copies, any 2 of 3, no matter which. [Quorums](../../replication-mechanics/quorums/README.md) explains why that's enough, and [Raft](../../consensus/raft/README.md) is the best-known protocol that keeps a log this way.

| | A list (Kafka) | A majority (Raft) |
|---|---|---|
| Copies, so that a record survives the loss of any two | 3, if all three were on the list | 5 |
| 3 copies, one is away | writing goes on (minimum 2) | writing goes on |
| Who's waited for | the slowest on the list | the fastest that make up a majority |
| A follower hangs | writes stand still for 30 to 45 s, then the list is shorter | writing goes on without a stop |
| A follower crashes | writes stand still for 7 to 9 s | writing goes on without a stop |
| Traffic from the leader to its followers | 20 MB/s with 3 copies | 40 MB/s with 5 copies |
| Who names the next leader | the controller, from the list | the copies themselves, by voting |

How often does a write meet somebody who's in a pause? Say each follower is in one for 1 % of the time, independently (**calc**, sums.py):

- **List of three**: both followers have to answer. 1 − 0.99² = 1.99%.
- **Majority of three**: only if both are in a pause. 0.01² = 0.01%.

So a majority hides one slow computer, and a list doesn't. What a list has for it is storage: it survives two losses with three copies instead of five. For a log of many terabytes that counts, and for a small, important table it doesn't. That's why Kafka uses both. The records go by list, and **the list itself** is kept by the controllers with a majority. A list needs somebody who decides who's on it, and that decision mustn't have two versions. [Broker Metadata Quorum](../broker-metadata-quorum/README.md) is about them.

The table's first row has a condition: "if all three were on the list". What's guaranteed is only the minimum. A record that got its yes while two were on the list survives the loss of one.

The rules are complete now. What do they look like in the milliseconds in which a leader dies, and in the bytes that go over the line?

Sources: [[1]](#r1)

# Level 3: Under the hood
Now the same week in milliseconds. The version is Kafka 4.4.0, and the code that the text names is pinned to that release.

| Parameter | Value | Origin |
|---|---|---|
| High watermark written to disk | every 5 s, `replica.high.watermark.checkpoint.interval.ms` | [[5]](#r5) |
| Threads that copy from one other broker | 1, `num.replica.fetchers` | [[5]](#r5) |
| Most that one answer to a follower carries | 1 MiB per partition, 10 MiB in all | [[5]](#r5) |
| Linux writes changed memory to disk | when it's older than 30 s, looked at every 5 s | [[20]](#r20) |
| Producer gives up on one request, on one record | after 30 s, after 120 s | [[7]](#r7) |
| Version of the fetch messages | 18, from metadata version 4.1 on | [[11]](#r11) |

<a id="ct-13"></a>
## `CT-13` Record Commit Timeline
<!-- One Record | From the producer to visible | Why one extra round decides who may see it, and another one who knows it -->
Record 104 on a quiet evening: lot 104, herring, Basil. B2 and B3 have asked for offset 104 and are waiting at B1. B3 is a little busy, it needs 0.4 ms longer to write.

![Slow motion in nine steps. Record 104 reaches B1's log at 0.35 ms, B2's at 0.70, B3's at 1.10. At 1.40 ms B1 knows that both have it and moves the high watermark from 104 to 105. The producer has its yes at 1.70 ms. B2 learns the new high watermark at 501.30 ms, B3 at 501.70](./figures/commit.svg)
*Figure 13: Watch the small number at B2 and B3. They have the record long before they know that it's safe. Times from timeline.py.*

```text
$ python3 timeline.py commit
   0.00 ms  the producer sends record 104
   0.35 ms  it's in B1's log. B1 answers both waiting questions with it
   0.70 ms  it's in B2's log. B2 asks: "105, please"
   1.00 ms  B1 hears that B2 has 104. B3 is missing
   1.10 ms  it's in B3's log. B3 asks: "105, please"
   1.40 ms  B1 hears it. The high watermark goes from 104 to 105
   1.70 ms  the producer has its yes, and the consumer has the record
 501.00 ms  without a new record: B1 answers B2's question, empty, with the high watermark
 501.30 ms  B2 knows the high watermark 105
 501.70 ms  B3 knows it too
```

- **The yes costs one round trip and the slowest writer.** 1.70 ms = 0.35 to B1's log, 0.30 + 0.45 to B3's, 0.30 back with the question, 0.30 to the producer. Without B3's delay it's 1.30 ms.
- **From 1.40 ms on record 104 is committed**, and only B1 knows. If B1 dies now, B2 or B3 leads and has 104. As the new leader it starts with its own old high watermark, 104, and raises it as soon as the other follower has asked. So for a moment the new leader knows less than consumers have seen, but it has every record that they saw.
- **The followers hear of it with the next answer.** B1 puts its high watermark into every answer. If records keep coming, that's a fraction of a millisecond later. If nothing comes for any partition that B2 copies from B1, the question waits its full 500 ms.

This last wait was once removed and came back. Since 2.4 a leader had answered at once when a follower's high watermark was old, so that consumers can read from the nearest follower without delay. That raised the number of requests on clusters that didn't need it, and with 2.6 it was limited again. [[12]](#r12)[[13]](#r13) In 4.4.0 the leader's conditions for an immediate answer are enough bytes, an error, a diverging epoch, a better replica to read from, or a question that doesn't want to wait. An old high watermark isn't among them. [[3]](#r3) The controllers' own log had the same wait, and there it was removed another way: since version 18 of the fetch request a controller can say which high watermark it knows, and it's answered at once if that one is old. [[30]](#r30)

**In the code** it's one function, `maybeIncrementLeaderHW`. Shortened, with the names of the original: [[2]](#r2)

```scala
if (isUnderMinIsr) return false                     // fewer than the minimum: it stands still
var newHighWatermark = leaderLog.logEndOffsetMetadata
remoteReplicasMap.forEach { (_, replica) =>
  if (replica.logEndOffset < newHighWatermark &&
      (maximalIsr.contains(replica.brokerId) || shouldWaitForReplicaToJoinIsr))
    newHighWatermark = replica.logEndOffset         // the smallest one wins
}
leaderLog.maybeIncrementHighWatermark(newHighWatermark)
```

`maximalIsr` is the list, and a little more: the next topic says what. `shouldWaitForReplicaToJoinIsr` waits for a follower that has caught up and isn't on the list yet. Without it the leader, alone on its list, would run ahead of a follower that's always one step behind, and that one would never get on.

Sources: [[2]](#r2)[[3]](#r3)[[11]](#r11)[[12]](#r12)[[13]](#r13)[[30]](#r30)

<a id="ct-14"></a>
## `CT-14` AlterPartition
<!-- One Record |  | Who may change the list, and why the leader can't do it alone -->
In the hall the list hangs on the master's wall, and Ragnar can only ask him to cross somebody off. In Kafka it's the same: the leader sees who's late, but the list belongs to the controller. The leader sends it a request, `AlterPartition`. For Isidor it holds: [[27]](#r27)

| Field | Value (set) | Why it's there |
|---|---|---|
| `BrokerId`, `BrokerEpoch` | 1, 4711 | who asks, and since which start of this broker |
| `LeaderEpoch` | 7 | a leader whose time is over is refused |
| `PartitionEpoch` | 12 | goes up with every change of this partition. If the list has changed in the meantime, the request is refused |
| `NewIsrWithEpochs` | 1 and 2, each with its broker epoch | the proposed list. A broker that has restarted since then is recognized |

```mermaid
sequenceDiagram
    participant B1 as B1, leader
    participant C as Controller
    Note over B1: B3 hasn't been level<br/>for over 30 s
    B1->>C: new list: 1, 2<br/>(partition epoch 12)
    Note over B1: still waits for B3
    Note over C: checks both epochs,<br/>stores the new list
    C-->>B1: list 1, 2<br/>(partition epoch 13)
    Note over B1: high watermark<br/>101 becomes 105
```
*Figure 14: Between the question and the answer B1 works with the longer list.*

**Until the answer is there, B1 counts with the larger of the two lists**, the `maximalIsr`. When somebody is to go, that's the old list. When somebody is to join, it's the new one. Waiting for one too many costs a moment. Waiting for one too few could lose a record: the controller might choose exactly the broker that B1 no longer waited for. [[2]](#r2)

That closes a hole. If the network cuts B1 off from everybody, it can't shrink the list to itself and go on saying yes to `acks=all`: its request never arrives. Its high watermark stands still, and that's right, because on the other side of the cut somebody else may lead already.

Sources: [[2]](#r2)[[27]](#r27)

<a id="ct-15"></a>
## `CT-15` Checkpoint Files
<!-- One Record |  | What a broker still knows about all this after a restart -->
The name comes from rivers, where a line on a post shows how high the water has stood.

![A gauge at a river: a white board with black marks and the numbers 60, 70, 80 and 90. A second one stands behind it, closer to the water](./figures/gauge.jpg)
*Figure 15: One look, one number. Kafka's line is stricter: it isn't the highest that anybody has reached, it's the height that everybody on the list has reached. Photo: Shixart1985, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Water_level_gauge_on_the_river.jpg). Scaled down.*

Kafka's numbers live in memory, and two of them also in small text files. This one lies in each data folder, for all of its partitions: [[14]](#r14)

```text
$ cat replication-offset-checkpoint
0                      <- version of the format
1                      <- number of lines that follow
sales 0 105            <- topic, partition, high watermark
```

It's written every 5 s. After a crash it can be 5 s old, and at 5,000 records a second that's 25,000 records too low (**calc**). So this number is good for starting to read, and bad for deciding what to delete.

For deleting there's the second file, one in the folder of each partition. This is B2's, after Friday's change of leader:

```text
$ cat sales-0/leader-epoch-checkpoint
0                      <- version of the format
3                      <- number of lines that follow
5 0                    <- epoch 5 begins at offset 0
7 62                   <- epoch 7 begins at offset 62
8 105                  <- epoch 8 begins at offset 105
```

- **An epoch ends where the next one begins.** Epoch 7 has the offsets 62 to 104.
- **Epoch 6 is missing.** Its leader didn't write a single record. Whoever asks for the end of epoch 6 gets "the largest one that I know up to there is 5, and it ends at 62". [[15]](#r15)
- **The epoch also stands in each batch of records** as `partitionLeaderEpoch`. If the file is lost, it can be built again from the log.

Sources: [[5]](#r5)[[14]](#r14)[[15]](#r15)

<a id="lc-16"></a>
## `LC-16` Leader Failover Sequence
<!-- Leader Change | Friday in seconds | Who loses which record when the leader's process dies -->
Orla's cod, as data. Record 105 is in B1's log and on its way to nobody. In that moment B1's process crashes. The computer itself goes on running, so the operating system still writes the record to the disk.

![Slow motion in nine steps. B1 crashes with record 105 that only it has. After 8 seconds the controller takes it off the list, and B2 leads in epoch 8. A stranger's record gets offset 105 on B2 and B3. After 60 seconds B1 is back, hears that epoch 7 ends at 105, cuts off its own 105, copies B2's and is on the list again](./figures/failover.svg)
*Figure 16: Two different records have had offset 105. The first one was never visible, and nobody had a yes for it. 105' is the stranger's. Times from timeline.py.*

```text
$ python3 timeline.py failover
   0.00 ms  record 105 (Orla) is in B1's log, nowhere else. B1's process crashes
  8.0000 s  9 s after its last heartbeat the controller gives up on B1. New list: B2, B3
  8.0100 s  B2 leads and notes: epoch 8 begins at 105
  8.0207 s  another record 105 (a stranger) is on B2 and B3. The high watermark is 106
 60.0000 s  B1 is back and asks: "106, please. My last record is from epoch 7"
 60.0003 s  B2 answers: "epoch 7 ends at 105"
 60.0006 s  B1 cuts its record 105 off and asks: "105, please"
 60.0013 s  B1 has B2's records 105, 106 and 107
 60.0016 s  B2 hears it. B1 is level again, and back on the list a moment later
```

- **Eight seconds of silence.** B1's last heartbeat came 1 s before the crash, and the controller waits 9 s from there. With a heartbeat every 2 s it's always between 7 and 9 s. For that long nobody can write to this partition. A planned restart doesn't have this gap, because a broker that shuts down in order says so first.
- **Everything that had a yes is there.** B2 was in the ISR, so it has all records below the high watermark, 105.
- **Orla's program gets no yes**, looks up the new leader and sends its record again. It arrives after the stranger's and gets offset 106. The log now says who came first, and a program that reads it has to refuse the second sale of lot 105. **Kafka keeps records in order and doesn't lose them. Whether two of them contradict each other is the business of whoever reads them.**
- **B1 cuts one record**, and not everything after its old high watermark. That's the question about shift 7.

Sources: [[2]](#r2)[[6]](#r6)[[15]](#r15)

<a id="lc-17"></a>
## `LC-17` Leader Epochs & Fencing
<!-- Leader Change |  | The question about shift 7, byte by byte -->
"Where does shift 7 end in your book?" was a message of its own at first, `OffsetForLeaderEpoch`. Since version 12 of the fetch request it's a field in every fetch: **the epoch of my last record**. So a follower doesn't have to think of asking. Here are B1's first question after its return and B2's answer, as `wire.py` builds them from Kafka's definition of the format. The numbers in the first column are the bytes on the line:

```text
$ python3 wire.py
B1 -> B2
  00 00 00 78                                         length: 120 bytes follow
  00 01 00 12                                         Fetch, version 18
  00 00 00 01                                         correlation id 1
  00 12 62 72 6f 6b 65 72 2d 31 2d 66 ... (21 bytes)  client id "broker-1-fetcher-0"
  00 00 01 f4 00 00 00 01 00 a0 00 00                 wait up to 500 ms for at least 1 byte, at most 10 MiB
  00                                                  isolation level 0: a follower may see everything
  00 00 00 00 00 00 00 00                             no fetch session yet, start one
  02 5b 1f 3c 9e 7a 42 4d 0b 9c 35 2f ... (17 bytes)  1 topic (written as count + 1), its id
  02 00 00 00 00                                      1 partition: number 0
  00 00 00 08                                         CURRENT LEADER EPOCH 8: I know that B2 leads
  00 00 00 00 00 00 00 6a                             FETCH OFFSET 106: I have everything before it
  00 00 00 07                                         LAST FETCHED EPOCH 7: that's where my last record is from
  00 00 00 00 00 00 00 00                             my log starts at offset 0
  00 10 00 00                                         at most 1 MiB from this partition
  00 00                                               no extra fields for the partition and the topic
  01 01                                               no partitions to forget, no rack
  01 01 0d 00 00 00 01 00 00 00 00 00 00 12 67 00     1 extra field, tag 1: I'm broker 1, broker epoch 4711
B2 -> B1
  00 00 00 57                                         length: 87 bytes follow
  00 00 00 01 00                                      correlation id 1
  00 00 00 00 00 00 00 00 1b 59                       no throttling, no error, fetch session 7001
  02 5b 1f 3c 9e 7a 42 4d 0b 9c 35 2f ... (17 bytes)  1 topic, its id
  02 00 00 00 00 00 00                                partition 0, no error
  00 00 00 00 00 00 00 6c                             HIGH WATERMARK 108: everything up to 107 is on all in-sync copies
  00 00 00 00 00 00 00 6c                             last stable offset 108, for transactions
  00 00 00 00 00 00 00 00                             B2's log starts at offset 0
  00                                                  no list of aborted transactions
  ff ff ff ff                                         no better replica to read from
  01                                                  0 bytes of records
  01 00 0d 00 00 00 07 00 00 00 00 00 00 00 69 00     1 extra field, tag 0, DIVERGING EPOCH: 7 ends at 105
  00 00                                               no more extra fields
```

Read the three lines in the middle of the question together: **in epoch 8, I want offset 106, and my last record is from epoch 7.** B2 looks into its list. Epoch 7 ends at 105, and 105 is less than 106, so the two logs differ. It sends no records, only the end of epoch 7. B1 cuts its log at 105 and asks again.

The rule on B2's side is one line: the logs differ if the epoch that it finds is **smaller** than the one asked for, or its end is **smaller** than the offset asked for. [[2]](#r2) If B1's last epoch is one that B2 has never seen, B2 names the one before it, and B1 looks in its own list where **that** one ended. The smaller end counts. Then it may take a second round.

**Current leader epoch** is the other new field, and it stops somebody who's behind the times:

| Whoever asks says | The broker's epoch is | Answer |
|---|---|---|
| 7 | 8 | `FENCED_LEADER_EPOCH`: your news is old, look up who leads |
| 8 | 7 | `UNKNOWN_LEADER_EPOCH`: mine is old, try again in a moment |
| 8 | 8 | the records |

Suppose B1 hadn't crashed but was only cut off, and still thinks that it leads epoch 7. B2 and B3 don't ask it any more. Its high watermark can't move, because B2 and B3 are on its list and are silent. After 30 to 45 s it wants to take them off, but the controller doesn't accept anything from epoch 7 any more ([AlterPartition](#ct-14)). So B1 can append records, and it can never commit one. With `acks=1` it does say yes to them, and those are lost when it comes back. [[19]](#r19)

Sources: [[2]](#r2)[[11]](#r11)[[15]](#r15)[[19]](#r19)

<a id="du-18"></a>
## `DU-18` Power Loss & Page Cache
<!-- Durability |  | Why "in all three logs" doesn't mean "on a disk" -->
Ragnar's ink dries slowly. A broker appends a record to a file, and the operating system keeps it in memory at first, in the [page cache](../../../operating-systems-virtualization/input-output/page-cache/README.md). Linux writes it to the disk when it's older than 30 s, and it looks every 5 s. [[20]](#r20) Kafka doesn't wait for that. When it says yes, the record is in the memory of all brokers in the ISR.

| What fails | What happens to the newest records |
|---|---|
| the broker's process | nothing. The memory belongs to the operating system, and that goes on |
| the computer, or the power of one zone | gone on this broker, up to about 35 s of them. It leaves the ISR, cuts, and copies them from the others |
| the power of all three zones at once | gone on all three, with every setting in the [Loss Table](#ch-10) |

35 s × 5,000/s = 175,000 records, or 350 MB (**calc**), is what one broker can have in memory only. So **the copies replace the disk, and they do it only as long as they don't fail together.** That makes the zones part of the promise. Three brokers in one rack, on one power line, are Ragnar, Thora and Isidor in one boat.

A topic can be told to write to the disk after each record, with `flush.messages=1`. Kafka's design avoids it on purpose: its manual says that this can make things slower by two to three orders of magnitude. [[1]](#r1) What a disk write really costs is in [fsync & Write Durability](../../../operating-systems-virtualization/input-output/fsync-write-durability/README.md).

**A broker that comes back with less than it had** is the dangerous one. As long as it's off the list, that does no harm: it asks, cuts and copies. It gets dangerous when it was the **last one on the list**, and that's the case in [Last Replica Standing](#rc-21).

Sources: [[1]](#r1)[[20]](#r20)

<a id="op-19"></a>
## `OP-19` Under-Replicated Partitions
<!-- Operation |  | Which numbers tell you in time that "all" has become "one" -->
It's ten past two at night, and B2's and B3's connections get so slow that they can't keep up. This topic was created in a hurry, without a minimum. For 30 to 45 seconds the writes wait. Then the list is `1`, and everything looks well again. There's no error, and writes are even faster than before, because nobody has to be waited for. For hours every yes is worth one copy. That's Ragnar, alone in the hall, still handing out slips. The tool shows it, if somebody looks:

```text
$ kafka-topics.sh --bootstrap-server b1:9092 --describe --topic sales
Topic: sales  Partition: 0  Leader: 1  Replicas: 1,2,3  Isr: 1  Elr:   LastKnownElr:
```

(The fields are the tool's, the values ours. It prints a tab between them.) `Replicas` is who should have a copy, `Isr` is whose copy keeps up. B2 and B3 still have theirs, only an old one. These four numbers tell you without looking: [[23]](#r23)

| Metric | Counts partitions with | Wake somebody |
|---|---|---|
| `UnderReplicatedPartitions` | a list shorter than the number of copies | if it stays above 0 for minutes. During a restart it's normal |
| `AtMinIsrPartitionCount` | a list exactly as long as the minimum | the next failure stops writes, or costs records if the minimum is 1 |
| `UnderMinIsrPartitionCount` | a list shorter than the minimum | at once: writes with `acks=all` are refused |
| `OfflinePartitionsCount` | no leader | at once: no reading, no writing |

**With a minimum of 1, `UnderMinIsrPartitionCount` stays at 0 all night.** One is never less than one. The alarm that everybody sets up first is blind to exactly this fault. The two rows above it aren't.

When the first row is above 0, ask whether it's always the same broker:

- **One broker is missing in all lists**: it's down, its disk is slow, or its network is. Look there and not at Kafka.
- **One leader has all the short lists**: its followers can't get their answers fast enough. The leader is overloaded.
- **The lists get shorter and longer all the time** (`IsrShrinksPerSec`): somebody is just at the limit, often through long pauses. A larger `replica.lag.time.max.ms` hides it and makes each real stop longer.

Sources: [[23]](#r23)[[24]](#r24)

<a id="rc-20"></a>
## `RC-20` Truncation by the High Watermark, 2014 to 2017
<!-- Real Cases | Three gaps in the promise | How a careful rule deleted confirmed records -->
Thora's Thursday stood in Kafka's code for years.

**What could be seen.** On January 16, 2014, KAFKA-1211 was opened. It describes a weak moment during a change of leader: the followers cut their logs before they fetch from the new leader, and if that one fails too, records are lost that had their yes. [[17]](#r17) KIP-101, the later proposal for the repair (KIP stands for Kafka Improvement Proposal), names a second case, in which two logs differ from then on. Neither says how often it has hit somebody, or whom.

**What happened inside.** A follower that restarted cut its log at its **own** high watermark. That number is always a little old, as the timeline above shows. So it deleted records that it had, that were committed, and that it would have got back a moment later. If the leader died in this moment, the follower led without them. That's the walk.

The second case is worse, because nobody notices it. Both brokers lose their power. B2 had record 104 only in memory:

![Two logs in four stages. Before: both have 103 and 104. After the power cut B2 has lost 104, leads, and writes another 104 and 105. B1 returns: by the board it cuts nothing, and the logs differ at 104. By the epoch it cuts 104 and copies both records](./figures/split.svg)
*Figure 17: B1's high watermark says that its 104 is certain, so it stays. From offset 105 on it copies as if nothing had happened.*

The record itself may be lost here, since all brokers that had it failed at once. But now offset 104 has two contents, and what a consumer reads depends on who leads. With compressed batches a follower could even get stuck, because an offset pointed into the middle of the other one's batch. [[16]](#r16)

**The decision behind it**: a number that says what's **safe to read** was used for what's **right to keep**. Those are two questions.

**What was changed.** Version 0.11.0.0 of June 2017 brought the leader epoch into every batch, the list of epochs, and the question for the end of an epoch. [[17]](#r17) It wasn't the last word. With two quick changes of leader, a follower could still ask for an epoch that the new leader had never seen, and got an answer that was too large. Version 2.0.0 repaired that: the answer now names the epoch that it's about. [[18]](#r18) Version 2.1.0 added the fencing. [[19]](#r19)

In the hall: Thora struck out a line because she had looked at the board too early.

Sources: [[16]](#r16)[[17]](#r17)[[18]](#r18)[[19]](#r19)

<a id="rc-21"></a>
## `RC-21` Last Replica Standing, 2023 to 2025
<!-- Real Cases |  | How one broker with an empty memory made two others forget -->
**What could be seen.** KIP-966 describes it as a sequence that every cluster with three copies and a minimum of 2 could run into. [[21]](#r21) No setting was wrong, and every rule was kept. Whether and where it cost somebody records, the proposal doesn't say.

![Five stages for three brokers. All have record 104. B3 and then B2 are cut off, the list is B1 alone. B1 loses power and with it record 104. Without eligible leader replicas B1 leads after its return, and B2 and B3 cut 104 off. With eligible leader replicas B2 leads, and B1 copies 104 from it](./figures/last-standing.svg)
*Figure 18: The record was on B2's and B3's disks the whole time. They deleted it because the last one on the list didn't have it.*

**What happened inside.** The list never got empty: the last one stayed on it, even when it was off. So after the power cut only B1 was allowed to lead. It came back without record 104, and as the leader it was right by definition. B2 and B3 followed and cut their logs to match.

**The line that caused it**: "on the list" stood for "has everything". After a power cut that's no longer true, and nobody checked it.

**What was changed.** Two rules, and they need each other:

1. **Below the minimum the high watermark stands still**, whatever `acks` a producer uses. So after B2 has gone nothing new becomes certain that B2 doesn't have.
2. **The controller remembers who left the list when it got too short**: the **eligible leader replicas**, ELR. These have everything up to the high watermark. A broker that starts again says whether it was shut down in order. If it wasn't, it's taken off both lists.

So the controller asks B2 first. In Kafka 4.0 this can be switched on with `eligible.leader.replicas.version=1`. In new clusters it's on since 4.1. **An upgraded cluster still behaves as in the fourth column of the figure until somebody switches it on**, also with 4.4. `kafka-features.sh --bootstrap-server b1:9092 describe` prints one line per feature, and `FinalizedVersionLevel` in the line of `eligible.leader.replicas.version` has to be 1. [[22]](#r22)[[29]](#r29)

**What it doesn't do**: the promise covers one power cut fewer than the minimum. With a minimum of 2 that's one. With the default of 1 it's none. If the power goes everywhere at once, both lists can end up empty. Then the controller takes the last known leader as soon as it's back, with whatever its disk still has. [[22]](#r22)

In the hall: Ragnar was the last one on the list, came back with pages missing, and the others tore out their own pages to be like him.

Sources: [[21]](#r21)[[22]](#r22)[[29]](#r29)

<a id="rc-22"></a>
## `RC-22` Honeycomb, December 2025
<!-- Real Cases |  | What's left to choose when all brokers of a partition are gone -->
Honeycomb stores and searches events that programs send about themselves. All of them go through Kafka. Its report is about the region in the EU. [[25]](#r25)

**What people saw.** On December 5 the company practiced the loss of a zone, in production, as it does every year. The practice went well. The cleaning up afterwards didn't: for hours no events were taken in at all. The last steps of the recovery lasted until December 17.

```mermaid
flowchart TB
    a["Dec 5: practice succeeds,<br/>clean-up kills older<br/>brokers too"] --> b["partitions without<br/>any leader"]
    b --> c["damaged partitions are<br/>closed for writing"]
    c --> d["Dec 6: disks nearly full,<br/>intake switched off"]
    d --> e["tiered storage off,<br/>intake on again"]
    e --> f["second week: administrative<br/>commands time out"]
    f --> g["move to a new cluster,<br/>finished in two hours"]
```
*Figure 19: The brokers were gone within one step of a runbook. What followed took twelve days.*

**What happened inside.** Each partition had three copies, one in each of three zones. The practice took one zone away, and new, empty brokers came up in the other two and began to copy. When the team then moved the load back, its runbook, the written list of steps, had it remove brokers, and by accident some of the **old** ones went, which were in sync. So a partition could lose its first copy in the practice and the other two in the cleaning up, before the new brokers had everything. Several partitions had no leader left. Among them were some with customers' events, some with the bookmarks of consumers, and some with Kafka's own metadata.

**Why no test had shown it.** Four rehearsals in smaller clusters had gone well. In the smallest, with three brokers, the practice takes one and the cleaning up takes one. That leaves one in sync, and it can lead. Only in a cluster with more brokers can the two steps hit all three copies of a partition.

**What the twelve days were.** The team closed the broken partitions for writing, so that intake ran again. Then partitions were moved to fresh brokers, the moves got stuck, and the disks went on filling. On Saturday morning, with 5 % left, the intake was switched off. Space came back when somebody switched off tiered storage, which moves old records to cheaper storage elsewhere. On Wednesday of the second week the team worked on the partitions of another feature, the Activity Log. There it did try the election described below. That failed, so it deleted the topics to create them again. The deletion timed out, and from then on the brokers answered no administrative command except the one that lists topics. The team planned the move to a new cluster.

**The choice.** The report calls it a "dirty" election: if all brokers of a partition are lost, the next leader can only be somebody with less, and the offsets go back partly or completely. Honeycomb's own storage program counts with these offsets, so it couldn't go on with numbers that suddenly were smaller. That's why they didn't simply take the next best leader, and tried to save as much of each partition as there was. Roughly a third of that program's partitions were hit. One lost everything, which the report puts at roughly 2.5 % of the cluster.

**Not in the report**: the value of `min.insync.replicas`. It does mention ZooKeeper, Kafka's older way to keep the lists. The eligible leader replicas of the case before exist only without ZooKeeper, so they weren't there to help. [[21]](#r21)

**What was changed.** They moved to a new, empty cluster. For that, the storage program first had to learn to accept offsets that start again. The move took two hours, with up to one hour of delay in the data.

**What to take along.** The list and the minimum decide about a yes. They don't stop anybody from switching off brokers that are on the list. After the practice the lists were shorter, and that was the moment to wait. Before each broker that a runbook takes away, it should look whether a partition would be left without enough copies, and stop if so. `UnderReplicatedPartitions` at 0 before each step is the simple form of that check.

In the hall: Isidor had just been replaced, and his successor was still copying. Then the cleaners took Ragnar's and Thora's books away with the old paper.

Sources: [[21]](#r21)[[25]](#r25)

# Build your own
The three clerks in about 200 lines of Python, without installing anything. Save the files as `step1.py`, `step2.py` and so on in one folder, because the later ones use the earlier ones. Then open a terminal in that folder and type the line behind the `$`, for example `python3 step1.py`.

<a id="by-23"></a>
## `BY-23` Three Books and a Board
<!-- Build Your Own | From one line to a change of leader | A partition with a list, a minimum and epochs, in five steps -->
**Step 1: three books and a board.** The heart is `fetch`: a follower writes down what the last answer brought, and asks for the next line. That question tells the leader what it has. Nothing else does.

```python
# Step 1: three books and a board. Whoever asks for line 105 has written everything before it.
class Clerk:
    def __init__(self, name):
        self.name, self.book = name, ["doors open"]   # that's line 0, so lot 1 is line 1
        self.hand = []                                # lines that were received and aren't written yet
        self.board = 1                                # the last number heard from the leader
    def end(self):
        return len(self.book)                         # the next free line

class Partition:
    def __init__(self, leader, followers):
        self.leader, self.followers = leader, followers
        self.in_sync = [leader] + followers
        self.asked = {f: 1 for f in followers}        # all that the leader knows about them
        self.waiting = set()                          # who has asked and got nothing yet
    def sell(self, text):
        self.leader.book.append(text)
        for f in list(self.waiting):
            self.answer(f)
        self.move_board()
    def fetch(self, f):
        f.book += f.hand                              # write down what the last answer brought
        self.asked[f] = f.end()                       # "105, please" = "I have up to 104"
        self.answer(f)
        self.move_board()
    def answer(self, f):
        f.hand = self.leader.book[f.end():]
        if f.hand:                                    # an answer carries the board along
            f.board = self.leader.board
            self.waiting.discard(f)
        else:                                         # nothing new: the question waits
            self.waiting.add(f)
    def move_board(self):
        ends = [self.leader.end() if c is self.leader else self.asked[c] for c in self.in_sync]
        self.leader.board = max(self.leader.board, min(ends))

def evening(lots, make=Partition):
    ragnar, thora, isidor = Clerk("Ragnar"), Clerk("Thora"), Clerk("Isidor")
    p = make(ragnar, [thora, isidor])
    for f in p.followers:
        p.fetch(f)
    for n in range(1, lots + 1):
        p.sell(f"lot {n}")
        for f in p.followers:
            p.fetch(f)
    return p, ragnar, thora, isidor

if __name__ == "__main__":
    p, ragnar, thora, isidor = evening(103)
    print("what happens                  Ragnar  Thora  Isidor  board says")
    def show(what):
        print(f"{what:<30}{ragnar.end() - 1:>6}{thora.end() - 1:>7}{isidor.end() - 1:>8}  sold up to {ragnar.board - 1}")
    show("the evening so far")
    p.sell("lot 104, herring, Basil")
    show("Ragnar writes lot 104")
    p.fetch(thora)
    show('Thora: "105, please"')
    p.fetch(isidor)
    show('Isidor: "105, please"')
    print(f"Thora has {thora.end() - 1} and still believes that the board says {thora.board - 1}.")
```

```text
$ python3 step1.py
what happens                  Ragnar  Thora  Isidor  board says
the evening so far               103    103     103  sold up to 103
Ragnar writes lot 104            104    103     103  sold up to 103
Thora: "105, please"             104    104     103  sold up to 103
Isidor: "105, please"            104    104     104  sold up to 104
Thora has 104 and still believes that the board says 103.
```

Look at the last line: Thora has 104 and knows only 103 as certain. That's the small number in the slow motion, and it will cost Basil his herring in step 4.

**Step 2: a clock and a list.** Now it's Wednesday. Isidor stops after line 100.

```python
# Step 2: a clock and a list. Whoever hasn't been level with Ragnar for 30 seconds is crossed off.
from step1 import Clerk, Partition

class Timed(Partition):
    max_lag = 30
    def __init__(self, leader, followers):
        super().__init__(leader, followers)
        self.now = 0
        self.level = {f: 0 for f in followers}        # when each one last had everything
    def fetch(self, f):
        super().fetch(f)
        if self.asked[f] >= self.leader.end():
            self.level[f] = self.now
            if f not in self.in_sync:
                self.in_sync.append(f)                # back on the list
    def check(self):
        for f in self.followers:
            if f in self.in_sync and self.now - self.level[f] > self.max_lag:
                self.in_sync.remove(f)
        self.move_board()                             # a shorter list can move the board at once

def clock(second):
    return f"5:{second // 60:02d}:{second % 60:02d}"

def morning(p, thora_stops=10**9, isidor_stops=100, until=626):
    """A lot every 6 s from 5:00:00. Isidor needs 1 s for a line, Thora 4. Yields after each event."""
    thora, isidor = p.followers
    for f in p.followers:
        p.fetch(f)
    for p.now in range(until + 1):
        lot, rest = p.now // 6 + 1, p.now % 6
        if rest == 0:
            p.sell(f"lot {lot}")
            yield f"lot {lot} sold"
        if rest == 1 and lot <= isidor_stops:
            p.fetch(isidor)
            yield f"Isidor has {lot}"
        if rest == 4 and lot <= thora_stops:
            p.fetch(thora)
            yield f"Thora has {lot}"
        if p.now % 15 == 11:                          # the auction master looks up every 15 s
            before = len(p.in_sync)
            p.check()
            if len(p.in_sync) < before:
                yield "the list gets shorter"

if __name__ == "__main__":
    ragnar, thora, isidor = Clerk("Ragnar"), Clerk("Thora"), Clerk("Isidor")
    p = Timed(ragnar, [thora, isidor])
    print("time     what happens             R    T    I  board  list")
    for what in morning(p):
        if p.now >= 594:                              # from lot 100 on
            print(f"{clock(p.now)}  {what:<22}{ragnar.end() - 1:>4}{thora.end() - 1:>5}{isidor.end() - 1:>5}"
                  f"{ragnar.board - 1:>7}  {', '.join(c.name for c in p.in_sync)}")
```

```text
$ python3 step2.py
time     what happens             R    T    I  board  list
5:09:54  lot 100 sold           100   99   99     99  Ragnar, Thora, Isidor
5:09:55  Isidor has 100         100   99  100     99  Ragnar, Thora, Isidor
5:09:58  Thora has 100          100  100  100    100  Ragnar, Thora, Isidor
5:10:00  lot 101 sold           101  100  100    100  Ragnar, Thora, Isidor
5:10:04  Thora has 101          101  101  100    100  Ragnar, Thora, Isidor
5:10:06  lot 102 sold           102  101  100    100  Ragnar, Thora, Isidor
5:10:10  Thora has 102          102  102  100    100  Ragnar, Thora, Isidor
5:10:12  lot 103 sold           103  102  100    100  Ragnar, Thora, Isidor
5:10:16  Thora has 103          103  103  100    100  Ragnar, Thora, Isidor
5:10:18  lot 104 sold           104  103  100    100  Ragnar, Thora, Isidor
5:10:22  Thora has 104          104  104  100    100  Ragnar, Thora, Isidor
5:10:24  lot 105 sold           105  104  100    100  Ragnar, Thora, Isidor
5:10:26  the list gets shorter  105  104  100    104  Ragnar, Thora
```

(Thora is level here with every line, so this step gets by without Kafka's second rule. Exercise 2 needs it.)

Nothing happened to Isidor's book in the last line, and yet the board jumped by four.

**Step 3: a lower limit.** Now Thora stops too, after line 104. The hall stays open until lot 120.

```python
# Step 3: a lower limit. With fewer than two on the list nothing is sold. How many slips exist for a line that only Ragnar has?
import sys
from step1 import Clerk
from step2 import Timed, morning

class Limited(Timed):
    minimum = 2
    refused = 0
    def sell(self, text):
        if len(self.in_sync) < self.minimum:
            self.refused += 1                         # "no sale": nothing is written
        else:
            super().sell(text)
    def move_board(self):
        if len(self.in_sync) >= self.minimum:         # and the board stands still
            super().move_board()

def both_stop(minimum):
    ragnar, thora, isidor = Clerk("Ragnar"), Clerk("Thora"), Clerk("Isidor")
    p = Limited(ragnar, [thora, isidor])
    p.minimum = minimum
    for _ in morning(p, thora_stops=104, isidor_stops=100, until=719):    # 5:00:00 to 5:11:59, 120 lots
        pass
    slips = ragnar.board - 1                          # a slip for every line up to the board
    return p, slips, max(0, slips - (thora.end() - 1))

if __name__ == "__main__":
    minimum = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    if not 1 <= minimum <= 3:
        sys.exit("the minimum is 1, 2 or 3")
    p, slips, alone = both_stop(minimum)
    print(f"minimum {minimum}: Ragnar's book ends at {p.leader.end() - 1}, slips up to {slips}, {p.refused} lots refused, "
          f"list: {', '.join(c.name for c in p.in_sync)}")
    print(f"slips for lines that stand in no other book: {alone}")
```

```text
$ python3 step3.py 2
minimum 2: Ragnar's book ends at 110, slips up to 104, 10 lots refused, list: Ragnar
slips for lines that stand in no other book: 0
```

With a minimum of 2, Ragnar wrote six more lines before Thora was crossed off. Nobody got a slip for them. Then ten lots were refused.

**Step 4: the leader changes, and the board decides what's struck.** Here are Thursday's walk and the power cut from [Truncation by the High Watermark](#rc-20).

```python
# Step 4: the first clerk changes, by the rule of the first years: strike everything the board didn't show yet, then copy.
import sys
from step1 import evening

def by_board(clerk, leader):
    return min(clerk.end(), clerk.board)              # keep the lines before this one

def join(clerk, leader, rule):
    keep = rule(clerk, leader)
    struck, clerk.book, clerk.hand = clerk.book[keep:], clerk.book[:keep], []
    return struck

def copy_all(clerk, leader):
    clerk.book += leader.book[clerk.end():]
    clerk.board = leader.board

def start():
    p, ragnar, thora, isidor = evening(103)
    p.in_sync.remove(isidor)                          # his hand hurts, two are on the list
    p.sell("lot 104, herring, Basil")
    p.fetch(thora)                                    # the board says 104 now, and Basil gets his slip
    assert ragnar.board == 105 and thora.board == 104 # Thora still knows the board of a line ago
    return ragnar, thora

def walk(rule):
    """Thora goes for a short walk. She's back, and before she has copied anything Ragnar faints."""
    ragnar, thora = start()
    struck = join(thora, ragnar, rule)
    return ragnar, thora, struck

def split(rule):
    """The light goes out. Thora's last line wasn't dry and is gone. She's back first and sells on."""
    ragnar, thora = start()
    thora.book.pop()
    thora.book += ["lot 104, herring, a stranger", "lot 105, cod, Orla"]
    struck = join(ragnar, thora, rule)
    copy_all(ragnar, thora)
    return ragnar, thora, struck

def report(rule):
    ragnar, thora, struck = walk(rule)
    print("walk :", f"Thora strikes {struck or 'nothing'}, her book ends with {thora.book[-1]!r}")
    print("       Basil's slip for 104 is", "still true" if any("Basil" in line for line in thora.book) else "worth nothing")
    ragnar, thora, struck = split(rule)
    print("split:", f"Ragnar strikes {struck or 'nothing'}")
    print("       line 104 at Ragnar:", ragnar.book[104], "| at Thora:", thora.book[104])

if __name__ == "__main__":
    report(by_board)
```

```text
$ python3 step4.py
walk : Thora strikes ['lot 104, herring, Basil'], her book ends with 'lot 103'
       Basil's slip for 104 is worth nothing
split: Ragnar strikes nothing
       line 104 at Ragnar: lot 104, herring, Basil | at Thora: lot 104, herring, a stranger
```

Both faults are there: a slip without a line, and two books with different lines 104.

**Step 5: each line knows its shift.** The books are the same as before, plus the number of the shift. `by_shift` is the question from Friday.

```python
# Step 5: each line carries the number of its first clerk's shift. Whoever joins asks where that shift ended in the leader's book.
from step1 import Clerk
from step4 import copy_all, join

class Dated(Clerk):
    def __init__(self, name, lines):                  # lines = [(shift, text), ...]
        super().__init__(name)
        self.book = list(lines)
    def end_of(self, shift):
        """The last shift in this book up to the one asked for, and the line after its last line."""
        lines = [(s, n) for n, (s, _) in enumerate(self.book) if s <= shift]
        return (max(s for s, _ in lines), lines[-1][1] + 1) if lines else (None, 0)

def by_shift(clerk, leader):
    keep = clerk.end()
    while keep:
        mine = clerk.book[keep - 1][0]                # "my last line is from shift 7"
        shift, end = leader.end_of(mine)              # "shift 7 ended before line 105"
        if shift == mine:
            return min(keep, end)
        keep = clerk.end_of(shift)[1] if shift else 0 # the leader never had that shift: go back to one that we share
        keep = min(keep, end)
    return 0

def books(ragnar, thora):
    old = [(7, "doors open")] + [(7, f"lot {n}") for n in range(1, 104)]
    return Dated("Ragnar", old + ragnar), Dated("Thora", old + thora)

BASIL, ORLA = (7, "lot 104, herring, Basil"), (7, "lot 105, cod, Orla")

def play(name):
    if name == "walk":                                # Thora comes back, Ragnar still leads
        ragnar, thora = books([BASIL], [BASIL])
        return join(thora, ragnar, by_shift), thora, ragnar
    if name == "split":                               # Ragnar comes back, Thora leads and has sold 104 again
        ragnar, thora = books([BASIL], [(8, "lot 104, herring, a stranger"), (8, "lot 105, cod, Orla")])
    if name == "faint":                               # Ragnar comes back with a line that nobody else has
        ragnar, thora = books([BASIL, ORLA], [BASIL, (8, "lot 105, cod, a stranger"), (8, "lot 106"), (8, "lot 107")])
    struck = join(ragnar, thora, by_shift)
    copy_all(ragnar, thora)
    return struck, ragnar, thora

if __name__ == "__main__":
    for name in ("walk", "split", "faint"):
        struck, clerk, leader = play(name)
        assert clerk.book == leader.book              # the promise: afterwards both books are the same
        print(f"{name:<6}{clerk.name} strikes {[text for _, text in struck] or 'nothing'}, both books end at {clerk.end() - 1}")
```

```text
$ python3 step5.py
walk  Thora strikes nothing, both books end at 104
split Ragnar strikes ['lot 104, herring, Basil'], both books end at 105
faint Ragnar strikes ['lot 105, cod, Orla'], both books end at 107
```

In the walk Thora strikes nothing now. In the split Basil's line goes, because it was lost at the leader in the power cut. But all books say the same, and nobody reads one thing today and another tomorrow. The last row is Orla's Friday.

<a id="by-24"></a>
## `BY-24` Break It
<!-- Build Your Own |  | The setting that everybody has by default, and what it does on a bad day -->
Set the minimum to 1, as Kafka does if you don't say anything. Then let Isidor and Thora stop as before, and throw Ragnar's book into the harbor at the end. Save this as `break1.py`, next to the steps.

```python
# Break it: minimum 1, and Ragnar's book falls into the harbor. How many buyers hold a slip for a line that no book has?
from step3 import both_stop

for minimum in (1, 2):
    p, slips, alone = both_stop(minimum)
    thora, isidor = p.followers
    best = max(p.followers, key=lambda clerk: clerk.end())
    lost = slips - (best.end() - 1)
    print(f"minimum {minimum}: {slips} slips, the best book left is {best.name}'s with {best.end() - 1} lines, "
          f"{lost} slips are worth nothing, {p.refused} lots were refused")
    if minimum == 2:
        assert lost == 0
```

```text
$ python3 break1.py
minimum 1: 120 slips, the best book left is Thora's with 104 lines, 16 slips are worth nothing, 0 lots were refused
minimum 2: 104 slips, the best book left is Thora's with 104 lines, 0 slips are worth nothing, 10 lots were refused
```

With a minimum of 1 the auction looked better all morning: no lot refused, a slip for everybody. The 16 slips for the lots 105 to 120 are the bill. Compare the numbers with a minimum of 2: there ten people were told "no", and nobody was told something false.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Four questions, from a minimum by hand to 5,000 random evenings -->
The answers are programs too. Save them as `ex1.py` to `ex4.py` in the same folder.

**1.** Five copies. The next free offsets are B1 106 (the leader), B2 105, B3 101, B4 106, B5 98. Where's the high watermark with all five on the list? And without B5? What does it become if only B1 and B4 are on it, and why is that not good news?

<details><summary>Answer</summary>

```python
# Exercise 1: five books. What does the board say with everybody on the list, and what without the slowest one?
ends = {"B1": 106, "B2": 105, "B3": 101, "B4": 106, "B5": 98}      # the next free line of each, B1 leads
def board(on_list):
    return min(ends[name] for name in on_list)
print("all five:  ", board(ends))
print("without B5:", board([name for name in ends if name != "B5"]))
print("B1 and B4: ", board(["B1", "B4"]))
```

```text
$ python3 ex1.py
all five:   98
without B5: 101
B1 and B4:  106
```

It's always the smallest on the list. With B1 and B4 it's as high as it can be, and each of these records may then exist only twice. The high watermark tells you what's committed under the present list. It doesn't tell you how good the list is.

</details>

**2.** A lot is sold every 3 seconds. Thora copies everything there is in one go and needs 4 seconds for it, so whenever she's done, Ragnar has at least one more. She's never level in the sense of step 2. Is she crossed off? Should she be?

<details><summary>Answer</summary>

```python
# Exercise 2: a lot every 3 seconds. Thora copies all there is in 4 seconds. Is she "level" with Ragnar, and does she stay on the list?
from step1 import Clerk
from step2 import Timed

class Fair(Timed):
    """Kafka's second rule: whoever now has what the leader had at the last question was level at that moment."""
    def __init__(self, leader, followers):
        super().__init__(leader, followers)
        self.last = {f: (0, 1) for f in followers}    # when each one asked last, and where the leader's book ended then
    def fetch(self, f):
        then, end_then = self.last[f]
        super().fetch(f)
        if self.asked[f] >= end_then:
            self.level[f] = max(self.level[f], then)
        self.last[f] = (self.now, self.leader.end())

def run(make):
    ragnar, thora = Clerk("Ragnar"), Clerk("Thora")
    p, worst, left = make(ragnar, [thora]), 0, None
    p.fetch(thora)
    for p.now in range(1, 121):
        if p.now % 3 == 0:
            p.sell("a lot")
        if p.now % 4 == 0:
            p.fetch(thora)
            worst = max(worst, ragnar.end() - thora.end())
        p.check()
        if thora not in p.in_sync and left is None:
            left = p.now
    return worst, left

for make in (Timed, Fair):
    worst, left = run(make)
    print(f"{make.__name__:<6} at most {worst} lines behind,", f"crossed off after {left} s" if left else "never crossed off")
```

```text
$ python3 ex2.py
Timed  at most 2 lines behind, crossed off after 39 s
Fair   at most 2 lines behind, never crossed off
```

`Timed` from step 2 throws out somebody who's never more than two lines behind. Kafka has the second rule for this: whoever now has what the leader had at the **previous** question was level at the time of that question. The comment in `Replica.java` gives this very reason. [[4]](#r4)

</details>

**3.** B3 hangs, and writes stand still until it's off the list. A colleague suggests `replica.lag.time.max.ms = 5000`. How long is the stop then, how many records wait, and what does it cost?

<details><summary>Answer</summary>

```python
# Exercise 3: a follower hangs. How long do writes stand still, and how many records wait?
RATE = 5000                                    # records/s
for limit in (30, 5):
    check = limit / 2                          # the leader looks twice per limit
    shortest, longest = limit, limit + check
    print(f"limit {limit:>2} s: {shortest:g} to {longest:g} s, {shortest * RATE:,} to {longest * RATE:,.0f} records")
```

```text
$ python3 ex3.py
limit 30 s: 30 to 45 s, 150,000 to 225,000 records
limit  5 s: 5 to 7.5 s, 25,000 to 37,500 records
```

The stop gets shorter by a factor of six. But every pause of a follower that's longer than 5 to 7.5 s now makes the list shorter, for example a disk that hesitates, or a garbage collection, in which a Java program stands still to clean up its memory. A B3 that has crashed leaves by whichever check comes first. At 30 s that's the controller's, after 7 to 9 s. At 5 s it's usually the leader's own, after 5 to 7.5 s. With a minimum of 2, two such pauses at the same time stop all writes, although nobody was broken. Before you lower the value, look up how long your brokers' pauses really are.

</details>

**4.** Is `by_shift` right in general, or only in three plays that were made for it? Let chance write 5,000 evenings: crashes, wet ink, and leaders that lack lines. After each change of leader check that whoever joins keeps exactly what both have in common.

<details><summary>Answer</summary>

```python
# Exercise 4: 5,000 random evenings with crashes, wet ink and leaders that lack lines. Are the books the same afterwards?
import random
from step4 import by_board, copy_all, join
from step5 import Dated, by_shift

def evening(rng, rule):
    clerks = [Dated(name, [(1, "doors open")]) for name in "RTI"]
    leader, shift, sale = clerks[0], 1, 0
    for _ in range(rng.randint(3, 12)):
        for _ in range(rng.randint(0, 3)):
            sale += 1
            leader.book.append((shift, f"sale {sale}"))
        for c in clerks:
            if c is not leader and rng.random() < 0.6:    # some copy a part, some nothing
                c.book += leader.book[c.end():c.end() + rng.randint(1, 3)]
                c.board = min(c.end(), leader.end())
        if rng.random() < 0.3:                            # wet ink: the last lines are gone
            c = rng.choice(clerks)
            c.book = c.book[:max(1, c.end() - rng.randint(1, 2))]
        leader, shift = rng.choice(clerks), shift + 1     # anybody may lead next, also one who lacks lines
        for c in clerks:
            if c is not leader:
                shared = next((n for n, (a, b) in enumerate(zip(c.book, leader.book)) if a != b), min(c.end(), leader.end()))
                if rule is by_shift:
                    assert by_shift(c, leader) == shared   # never strikes a line that both have, never keeps another
                join(c, leader, rule)
    for c in clerks:
        if c is not leader:
            copy_all(c, leader)
    return all(c.book == leader.book for c in clerks)

for rule in (by_board, by_shift):
    rng = random.Random(97)
    same = sum(evening(rng, rule) for _ in range(5000))
    print(f"{rule.__name__:<9} {same:>5} of 5,000 evenings end with three equal books")
```

```text
$ python3 ex4.py
by_board   1688 of 5,000 evenings end with three equal books
by_shift   5000 of 5,000 evenings end with three equal books
```

By the board, two of three evenings end with different books. By the shift, none does, and the `assert` in the middle says more: it never strikes a line that both have. Look at what the test does **not** say. The evenings also have leaders that lack confirmed lines, so sales do get lost here. Epochs make the books the same. That the right lines are in them is the work of the list and the minimum.

</details>

The other programs of this page print the numbers of Level 2 and 3: `python3 loss.py`, `python3 lag.py`, `python3 sums.py`, `python3 timeline.py commit`, `python3 timeline.py failover` and `python3 wire.py`.

# Reference
To look something up: common errors, all terms, all sources.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | To look up | Eight sentences that sound right -->
| People say | What's true |
|---|---|
| "`acks=all` means that all three copies have it" | All that are on the list at that moment. With a minimum of 1 that can be the leader alone |
| "`acks=all` is safe, and it's the default" | Only together with `min.insync.replicas=2`, and that's **not** the default |
| "A minimum of 2 means that two copies are enough for the yes" | The yes waits for everybody on the list, also for the third. The minimum only says when writing stops |
| "The high watermark is the last safe record" | It's the offset after it. High watermark 105 means that 104 is safe |
| "A committed record is on a disk" | It's in the memory of all brokers on the list. The disk comes up to 35 s later |
| "A follower that's 10,000 records behind is out of sync" | Since 0.9 only time counts. After a big batch that can be a tenth of a second |
| "An error means that the record wasn't written" | `NOT_ENOUGH_REPLICAS` does. `NOT_ENOUGH_REPLICAS_AFTER_APPEND` and a timeout mean "unknown" |
| "Under-min-ISR is 0, so all's well" | With a minimum of 1 it's 0 even when every list has shrunk to one |

<a id="rf-27"></a>
## `RF-27` Glossary
<!-- Reference |  | Every term with its place in the hall -->
| Term | Meaning | In the hall |
|---|---|---|
| **Acknowledgment** (`acks`) | the yes to the producer, after 0, 1 or all on the list | the slip |
| **Committed** | everybody in the ISR has it, and the ISR is long enough | what's on the board |
| **Controller** | keeps the list, names the leader, counts the epochs | the auction master |
| **ELR** | replicas that left a list that was too short and still have everything committed | crossed off, but their books are complete |
| **Epoch** | a number for each term of a leader | shift 7, shift 8 |
| **Fencing** | refusing somebody whose epoch is old | "your shift is over" |
| **High watermark** | the smallest log end offset in the ISR | the board |
| **ISR** | the replicas that keep up, leader included | the list on the wall |
| **Log end offset** | the next free offset of one log | the next empty line |
| **Offset** | the number of a record in its partition | the number of the lot |
| **Partition** | one log with one leader and its copies | one auction with its three books |
| **Truncation** | cutting off the end of a log | striking lines |
| **Unclean election** | a leader from outside the ISR | Isidor goes on from line 100 |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Kafka 4.4 documentation, Design, "Replication" and "Replicated Logs: Quorums, ISRs, and State Machines" [link](https://kafka.apache.org/44/design/design/) | `read` |
| <a id="r2"></a>2 | Apache Kafka 4.4.0, `Partition.scala` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/core/src/main/scala/kafka/cluster/Partition.scala) | `read` |
| <a id="r3"></a>3 | Apache Kafka 4.4.0, `ReplicaManager.scala` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/core/src/main/scala/kafka/server/ReplicaManager.scala) | `read` |
| <a id="r4"></a>4 | Apache Kafka 4.4.0, `Replica.java`, with `ReplicaState.java` next to it [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/server/src/main/java/org/apache/kafka/server/replica/Replica.java) | `read` |
| <a id="r5"></a>5 | Apache Kafka 4.4.0, `ReplicationConfigs.java` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/server/src/main/java/org/apache/kafka/server/config/ReplicationConfigs.java) | `read` |
| <a id="r6"></a>6 | Apache Kafka 4.4.0, `KRaftConfigs.java` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/raft/src/main/java/org/apache/kafka/raft/KRaftConfigs.java) | `read` |
| <a id="r7"></a>7 | Apache Kafka 4.4.0, `ProducerConfig.java` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/clients/producer/ProducerConfig.java) | `read` |
| <a id="r8"></a>8 | Kafka 4.4 documentation, Topic Configs, `min.insync.replicas` [link](https://kafka.apache.org/44/configuration/topic-configs/) | `read` |
| <a id="r9"></a>9 | KIP-16: Automated Replica Lag Tuning, done in 0.9.0.0 as KAFKA-1546 [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-16+-+Automated+Replica+Lag+Tuning) | `read` |
| <a id="r10"></a>10 | Kafka 3.9 documentation, Upgrading, notes for 0.11 to 3.9 [link](https://kafka.apache.org/39/getting-started/upgrade/) | `read` |
| <a id="r11"></a>11 | Apache Kafka 4.4.0, `FetchRequest.json`, with `FetchResponse.json` next to it and `MetadataVersion.java` for the version [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/resources/common/message/FetchRequest.json) | `read` |
| <a id="r12"></a>12 | KIP-392: Allow consumers to fetch from closest replica [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-392%3A+Allow+consumers+to+fetch+from+closest+replica) | `read` |
| <a id="r13"></a>13 | KAFKA-9731, "Increased fetch request rate with leader selector due to HW propagation", fixed in 2.6.0 [link](https://issues.apache.org/jira/rest/api/2/issue/KAFKA-9731?fields=summary,resolution,fixVersions,description) | `read` |
| <a id="r14"></a>14 | Apache Kafka 4.4.0, `OffsetCheckpointFile.java`, with `LeaderEpochCheckpointFile.java` next to it [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/storage/src/main/java/org/apache/kafka/storage/internals/checkpoint/OffsetCheckpointFile.java) | `read` |
| <a id="r15"></a>15 | Apache Kafka 4.4.0, `LeaderEpochFileCache.java` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/storage/src/main/java/org/apache/kafka/storage/internals/epoch/LeaderEpochFileCache.java) | `read` |
| <a id="r16"></a>16 | KIP-101: Alter Replication Protocol to use Leader Epoch rather than High Watermark for Truncation [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-101+-+Alter+Replication+Protocol+to+use+Leader+Epoch+rather+than+High+Watermark+for+Truncation) | `read` |
| <a id="r17"></a>17 | KAFKA-1211, opened January 16, 2014, fixed in 0.11.0.0 [link](https://issues.apache.org/jira/rest/api/2/issue/KAFKA-1211?fields=summary,status,resolution,fixVersions,created,resolutiondate,description) | `read` |
| <a id="r18"></a>18 | KIP-279: Fix log divergence between leader and follower after fast leader fail over, done in 2.0.0 as KAFKA-6361 [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-279%3A+Fix+log+divergence+between+leader+and+follower+after+fast+leader+fail+over) | `read` |
| <a id="r19"></a>19 | KIP-320: Allow fetchers to detect and handle log truncation [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-320%3A+Allow+fetchers+to+detect+and+handle+log+truncation) | `read` |
| <a id="r20"></a>20 | Linux 6.12, `mm/page-writeback.c`, `dirty_expire_interval` and `dirty_writeback_interval` [link](https://raw.githubusercontent.com/torvalds/linux/v6.12/mm/page-writeback.c) | `read` |
| <a id="r21"></a>21 | KIP-966: Eligible Leader Replicas [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-966%3A+Eligible+Leader+Replicas) | `read` |
| <a id="r22"></a>22 | Kafka 4.4 documentation, Eligible Leader Replicas [link](https://kafka.apache.org/44/operations/eligible-leader-replicas/) | `read` |
| <a id="r23"></a>23 | Kafka 4.4 documentation, Monitoring [link](https://kafka.apache.org/44/operations/monitoring/) | `read` |
| <a id="r24"></a>24 | Apache Kafka 4.4.0, `TopicCommand.java` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/tools/src/main/java/org/apache/kafka/tools/TopicCommand.java) | `read` |
| <a id="r25"></a>25 | Honeycomb, Fred Hebert, "Incident Report: Exercises, Cleanups, and Evacuations", February 25, 2026 [link](https://honeycomb.io/blog/incident-report-exercises-cleanups-and-evacuations) | `read` |
| <a id="r26"></a>26 | Apache Kafka 4.4.0, `LeaderElectionCommand.java` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/tools/src/main/java/org/apache/kafka/tools/LeaderElectionCommand.java) | `read` |
| <a id="r27"></a>27 | Apache Kafka 4.4.0, `AlterPartitionRequest.json` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/resources/common/message/AlterPartitionRequest.json) | `read` |
| <a id="r28"></a>28 | Kyle Kingsbury, "Jepsen: Kafka", September 24, 2013 [link](https://aphyr.com/posts/293-jepsen-kafka) | `read` |
| <a id="r29"></a>29 | Kafka 4.4 documentation, KRaft, "Describe KRaft Version" [link](https://kafka.apache.org/44/operations/kraft/) | `read` |
| <a id="r30"></a>30 | KIP-1166: Improve high-watermark replication [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-1166%3A+Improve+high-watermark+replication) | `read` |
