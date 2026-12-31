<!-- AD-08.78 | deep | M -->
# Log-Based Streaming
`AD-08.78` [Distributed Systems](../../README.md) › Messaging › Messaging Models · about 71 minutes

A log is a file that only grows at its end. Each entry gets the next number, every reader remembers one number, and reading takes nothing away. That's how one stream of events serves a fraud check in the same second, a search index an hour later and a team that doesn't exist yet. After this page you can say what it costs to read history again, why one bad record can stop a whole partition, how a reader loses a week without an error, and when a queue is the better tool.

**Needs**: [Message Queues](../message-queues/README.md). **Leads to**: [Apache Kafka](../../brokers/apache-kafka/README.md), [Consumer Groups](../consumer-groups/README.md), [Log Segments & Offsets](../../log-internals/log-segments-offsets/README.md), [Change Data Capture (CDC)](../../../data-engineering/pipelines/change-data-capture/README.md), [Stream Engines (Flink, Kafka Streams)](../../../data-engineering/stream-processing/stream-engines/README.md), [Event Sourcing](../../../system-design/event-patterns/event-sourcing/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">One Book, Four Readers</a></td><td>Why three people can read the same book without disturbing each other</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Telephone Rings</a></td><td>How 40 tons of fuel are counted twice although everybody can read</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Line 821</a></td><td>How one wet line keeps the doctor from seeing a broken arm</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Logbook to Computer</a></td><td>Which part of a web shop is the book, the line and the bookmark</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 21 minutes</td></tr>
    <!-- Log Model -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Log Model</h3>
    <h8>One number for each reader</h8></td>
    <td nowrap><code>LM-05</code></td><td><a href="#lm-05">Offset or Message State</a></td><td>What becomes easy and what becomes impossible when a broker keeps no state per message</td></tr>
    <tr><td nowrap><code>LM-06</code></td><td><a href="#lm-06">Reader Code & Settings</a></td><td>Which six lines every reader has, and which two settings decide what gets lost</td></tr>
    <tr><td nowrap><code>LM-07</code></td><td><a href="#lm-07">Partitions & Readers</a></td><td>Why 63 readers are no better than 32, and the 65th has nothing to do</td></tr>
    <!-- Capabilities -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Capabilities</h3>
    <h8>What the history makes possible</h8></td>
    <td nowrap><code>CA-08</code></td><td><a href="#ca-08">Replay</a></td><td>How many hours it takes to read a week again, and when it never ends</td></tr>
    <tr><td nowrap><code>CA-09</code></td><td><a href="#ca-09">Stream & Table</a></td><td>How a list of changes becomes "what's true now", and why the offset belongs to the table</td></tr>
    <tr><td nowrap><code>CA-10</code></td><td><a href="#ca-10">Integration Topology</a></td><td>Why 30 connections become 11, and what the 11 have in common</td></tr>
    <!-- Choice -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Choice</h3>
    <h8>Which model for which work</h8></td>
    <td nowrap><code>CH-11</code></td><td><a href="#ch-11">Queue or Log</a></td><td>Three questions that decide, tried on two streams of the same shop</td></tr>
    <tr><td nowrap><code>CH-12</code></td><td><a href="#ch-12">Kafka, Kinesis, Redpanda & Redis Streams</a></td><td>Where each of them keeps the book, and for how long</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 26 minutes</td></tr>
    <!-- Mechanism -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Mechanism</h3>
    <h8>From append to replay</h8></td>
    <td nowrap><code>MO-13</code></td><td><a href="#mo-13">One Click in Slow Motion</a></td><td>How four readers get the same click, and what a crash before the bookmark costs</td></tr>
    <tr><td nowrap><code>MO-14</code></td><td><a href="#mo-14">Record & Commit Bytes</a></td><td>Where the number 5,000,000 stands on the disk, and what a saved bookmark looks like</td></tr>
    <tr><td nowrap><code>MO-15</code></td><td><a href="#mo-15">Files, Index & Deletion</a></td><td>How a number becomes a place on the disk, and when exactly a click disappears</td></tr>
    <!-- Limits -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Limits</h3>
    <h8>Where one number per reader hurts</h8></td>
    <td nowrap><code>LI-16</code></td><td><a href="#li-16">Poison Records</a></td><td>Stop, skip or park, and how to tell a bad record from a bad day</td></tr>
    <tr><td nowrap><code>LI-17</code></td><td><a href="#li-17">Expired Offsets</a></td><td>How a reader loses eight days without an error, and which setting decides about it</td></tr>
    <tr><td nowrap><code>LI-18</code></td><td><a href="#li-18">Time per Click</a></td><td>How much time one partition leaves for each record, and what helps when it isn't enough</td></tr>
    <tr><td nowrap><code>LI-19</code></td><td><a href="#li-19">Share Groups</a></td><td>How Kafka lets several readers work on one partition, and what it has to remember for it</td></tr>
    <tr><td nowrap><code>LI-20</code></td><td><a href="#li-20">Log as a Database</a></td><td>What a log can't answer, can't refuse and can't forget</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>One bookmark too old, one book kept forever</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">LinkedIn's Second Mails, 2015</a></td><td>Why developers got mails about deployments that were long done</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">The New York Times' Monolog, 2017</a></td><td>Why a newspaper keeps every article since 1851 in one partition</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, no installation</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Logbook in Five Steps</a></td><td>A file that grows, bookmarks, a crash, a table and two ships</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It</a></td><td>Line 821, first without and then with a separate sheet</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Retention, replay time and four helpers with one bookmark</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Glossary</a></td><td>The other words of this page, besides those of Level 1</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A ship's logbook. No computer needed.

<a id="id-01"></a>
## `ID-01` One Book, Four Readers
<!-- The Idea | A scene | Why three people can read the same book without disturbing each other -->
The freighter Aurora leaves Bergen every morning and is back every evening. On the bridge lies the logbook. Osman, the mate, writes down whatever happens, one line after the other, about eight a day. Every line has a number. He never crosses anything out and never squeezes a line in between. The only place where he writes is the end. The crew is small, and two of the sailors are Maja and Mikkel.

![Two open pages of a ship's logbook, written by hand with a pen. Entry stands below entry, and small drawings show a coast](./figures/medea-logbook.jpg)
*Figure 1: Two pages from the logbook of the Dutch frigate Medea, written by Arnold Buyskes in 1786. What happened first stands first. Photo: A.A. Buyskes, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Page_from_the_logbook_of_the_Dutch_warship_Medea_in_1786.jpg). Scaled down.*

On Monday Osman begins a new book, because the old one is full. Its first line isn't number 1. The numbers simply go on:

> 812: left Bergen
> 813: Maja has a fever
> 814: took on 40 tons of fuel

In the evening people from the harbor come aboard and read. Solveig owns the ship and looks for the fuel. Dr. Amadi, the harbor doctor, looks for illnesses, every evening. Mr. Pereira from the insurance looks for storms and comes only on Fridays.

![Monday evening. The book has the lines 812 to 819, and line 820 is still empty. Mr. Pereira's bookmark is at 812, Solveig's at 814, Dr. Amadi's at 820. Osman will write at 820 too](./figures/bookmarks.svg)
*Figure 2: Each reader has a bookmark, and it says which line comes next. Nobody has to know how far the others are.*

None of them takes anything out of the book. Dr. Amadi has read line 813, and it's still there for Mr. Pereira on Friday. All that a reader has to keep is a bookmark with one number: the next line to read.

On Saturday a new clerk starts at the insurance. Yusuf knows nothing about the Aurora. Nobody has to tell him the story. He sits down with the old books, opens the first one at line 1 and reads. At half a minute a line, 851 lines take him seven hours. In the evening he knows what everybody else knows, and he also finds things that nobody ever looked for.

Compare that with Lotte's [bicycle repair shop](../message-queues/README.md#id-01), where each job hangs on a bike as a slip. A slip is thrown away when the job is done. That's right for work, because nobody wants to repair a bike twice. But a slip that's gone can't be read by a second person, and no new clerk will ever learn from it.

<a id="id-02"></a>
## `ID-02` The Telephone Rings
<!-- The Idea |  | How 40 tons of fuel are counted twice although everybody can read -->
Solveig wants to know how much fuel is on board. When the new book began, it was 60 tons. She keeps the number on a note and works through the lines.

![Four pictures. On Monday Solveig reads line 814 and changes the fuel on her note from 60 to 100. The telephone rings and she runs, her bookmark still says 814. On Tuesday she reads 814 again and changes 100 to 140. Osman says that they took on only 40](./figures/telephone.svg)
*Figure 3: The sum is one thing and the bookmark is another. The telephone rings exactly between them.*

She did two things, first the sum and then the bookmark, and she was called away in between. Doing them in the other order isn't better. Then the bookmark says 815, the sum still says 60, and 40 tons are missing for ever.

The way out is to make one thing of the two. Solveig writes the number of the next line on the same note as the sum, in the same moment.

![Three pictures. Solveig's note now has two rows, fuel 100 and next line 815. The telephone rings. On Tuesday she goes on at 815, and the fuel is still 100](./figures/onenote.svg)
*Figure 4: "100 tons, next line 815" is always true, whenever the telephone rings.*

The note is worth more than it looks. "Fuel now" stands nowhere in the book. It's worked out from all the lines, and with the line number next to it, it can be carried on by anybody. If she loses the note, she can make a new one from the book, as long as the old lines are there.

<a id="id-03"></a>
## `ID-03` Line 821
<!-- The Idea |  | How one wet line keeps the doctor from seeing a broken arm -->
On Tuesday a wave comes through the window of the bridge. Line 821 is a gray smear. An "M" can be made out, no more. Solveig sees that it isn't about fuel and reads on. Mr. Pereira won't care either. But Dr. Amadi has a rule: every illness in its order, and the bookmark moves only when a line is dealt with. Is it Maja again? Or Mikkel?

![Four pictures. On Tuesday Dr. Amadi can't read line 821. On Wednesday she is still there, and 14 lines wait behind it. On Friday 30 lines wait, and one of them says that Mikkel has a broken arm. On board Mikkel asks if the doctor is coming](./figures/unreadable.svg)
*Figure 5: Line 830 says that Maja is well, and line 845 that Mikkel has broken his arm. Both can be read. The doctor stands in front of 821.*

A bookmark can't say "everything except 821". It has one number, and that number means that all lines before it are done. So either she waits, or she finds another place for line 821.

![Three pictures. Dr. Amadi copies line 821 onto a separate sheet and moves her bookmark to 822. On Friday she has read line 845 and looks at Mikkel's arm. Later Osman explains that in line 821 Maja felt worse, but line 830 says she is well, and that's newer](./figures/sheet.svg)
*Figure 6: One line on a sheet of its own, and the other 30 get read. When the sheet is dealt with, its line is an old one.*

The sheet has a price, and the third picture shows it. On Friday Osman remembers: line 821 said that Maja felt worse. If the doctor now simply wrote "Maja: worse" on her list, she'd be wrong, because line 830 says that Maja is well. A line that was put aside comes back late. The number on it tells her that it's older than what she already knows.

<a id="id-04"></a>
## `ID-04` From Logbook to Computer
<!-- The Idea |  | Which part of a web shop is the book, the line and the bookmark -->
Two more rules, and the harbor is complete. **Old books are thrown away.** The shelf has room for one year. Whoever stays away longer finds their bookmark in a book that no longer exists. And **every ship has its own book**. The Borealis has a line 814 too, and it has nothing to do with the Aurora's. Within one book the order is certain. Between two books the numbers say nothing about what came first.

Now the web shop. A customer opens the page of a lamp, then the cart, then the checkout. For each click the shop writes one line at the end of a **log**. Some programs want to read these lines, and each wants something else.

![A web shop appends the clicks cart, lamp and checkout to a log. The program fraud is at the end of it, search is a little behind, report is further back, and recommend, which starts next week, will begin at the front](./figures/computer.svg)
*Figure 7: Osman is the web shop. The doctor is a program that looks for fraud in every click at once. Solveig is the nightly report that adds up, Mr. Pereira is the search, which runs later, and Yusuf is a program that will be written next week.*

The accidents have their counterparts too. The telephone is a **crash**: a program stops between its work and its bookmark. Solveig's one note is a program that saves its result and its bookmark in a single step. And the separate sheet is a second, small log, into which a program copies what it can't read, so that it can go on.

| Word | On the ship | In plain words |
|---|---|---|
| **Log** | the book | a list that only grows at its end |
| **Record** | a line | one thing that happened |
| **Offset** | the number of a line | a record's place in the log |
| **Partition** | the book of one ship | one of several logs that share the work, each with its own order |
| **Committed offset** | the bookmark | the number of the next record a reader wants |
| **Replay** | Yusuf starts at the first line | reading old records again |
| **Retention** | the shelf for one year | how long records are kept, read or not |
| **Poison record** | line 821 | a record on which a reader fails every time |

**Where the picture stops being true.** On the bridge only one person can read at a time. A computer sends copies, so hundreds of programs read at once. Seawater isn't the usual trouble either: the stored line is mostly in perfect order, and it's the reading program that doesn't understand it, today and tomorrow. And a person who meets a gray smear thinks of the separate sheet by themselves. A program does it only if somebody has written that down before. And a harbor has a book for each ship, while a shop has far more customers than logs. Here about 312,500 customers share one. The clicks of each customer stay in order, but a record that a reader can't get past holds up everybody who shares its log.

**Where you've met it.** Your bank statement is a log: each payment is a line, and the balance is worked out from the lines. In a group chat everybody has a bookmark of their own, "12 unread messages". Somebody who's been away reads the same messages as the others, only later. And if a shop's page showed you matching lamps a moment after you had looked at one, a program had probably read your click from a log.

**In one breath**: a log is like a ship's logbook, in which lines are only added at the end and reading takes nothing away. Every reader has a bookmark with one number, so many programs can read the same events, each at its own pace, and a new one can start at the oldest line that's still on the shelf. The price is that old books are thrown away whether everybody has read them or not, and that one line a reader can't get past holds up all the lines behind it.

How do a billion lines a day get into such a book, and how long does Yusuf need then?

# Level 2: How it works
The harbor grows. The web shop has 20 million customers and writes a billion lines a day, and one book is no longer enough.

- A **server** is a computer that works for other computers. A program that keeps logs for others and hands them out is a **broker**, and it usually runs on several servers. **Kafka** is the best-known one for logs, and this page takes its names and defaults from there.
- A **queue** is a program too. It hands each message to one worker and forgets it when the work is done.
- **Append** means to write at the end. A **producer** is a program that appends, a **consumer** or reader is one that reads.
- A **topic** is a name for logs that belong together, here `clicks`. Its logs are the **partitions**, 64 of them. A record may have a **key**, here the number of the customer. The same key always leads to the same partition.
- A **group** is a team of readers with one set of bookmarks. The partitions are divided among its members. `fraud` and `search` are two groups.
- To **poll** is to ask for the next records. To **commit** is to save the bookmark.
- The **lag** is the number of records between a reader and the end of the log.
- **KB, MB, GB, TB** are a thousand, a million, a billion and a trillion bytes, **ms** is a thousandth of a second.
- A server's **memory** is fast, small, and empty after a power cut. Its **disk** is slower and larger, and keeps what's on it.
- A **database** is a program that keeps tables and finds rows in them. An **index** is its lookup list, as in a book. A **warehouse** is a database for reports over years. A **cluster** is several servers that work as one.

![Three web servers write into the topic clicks. It has 64 partitions, and the key c42 leads to partition 12. The groups fraud and search each get every click, and inside a group two readers share the partitions](./figures/parts.svg)
*Figure 8: One topic, many logs. Each group gets every click. Inside a group each partition belongs to one reader.*

The way of one click:

1. Customer c42 opens `/checkout`. A web server makes a record: key `c42`, value `/checkout`, and the time.
2. A fixed calculation turns the key into a large number. Divided by 64, it leaves a remainder from 0 to 63, and that's the partition. If the number were 4,876, that would be 76 x 64 + 12, so partition 12. The same key always gives the same number. (More in [Hash Partitioning](../../sharding-strategies/hash-partitioning/README.md).)
3. The broker appends the record to partition 12. It gets the next offset, 5,000,000. Two other servers take a copy into their memory, and all three write it to their disks a little later.
4. A reader of `fraud` polls and gets the click. It works, and commits 5,000,001.
5. A reader of `search` does the same with the same click, an hour later.
6. After 7 days at the earliest the click is deleted, whether anybody has read it or not.

## Reference log
| Parameter | Value | Origin |
|---|---|---|
| Events | clicks of the shop, 1 KB each, 1 billion a day | set |
| Rate | 11,574/s on average and 116,000/s at the yearly peak = 11.6 and 116 MB/s | calc, set |
| Partitions | 64, chosen by the key. 181/s each on average, 1,808/s at the peak | set, calc |
| Copies | 3, on servers in three buildings. A click is accepted if at least 2 have it (`min.insync.replicas=2`) | set |
| Retention | 7 days = 7 billion clicks = 7 TB, 21 TB with all copies | set, calc |
| Start | the topic was created on Monday at 00:00:00, each partition began at offset 0 | set |
| Network, writing | 0.5 ms for each way, 2 ms to store a record with its copies, 5 ms to save a bookmark | set |
| A reader that only counts or stores | 10,000 clicks/s = 10 MB/s from one partition, 640,000/s from all 64 | set |
| `fraud` | 2 ms for each click, one after the other = 500/s for one reader | set |
| `search` | its servers accept 50,000 clicks/s in all. A new index gets servers of its own, just as fast | set |
| `report` | every evening at 20:00 it counts the clicks of each page | set |
| `recommend` | a new team, starts on the next Monday at 07:00 | set |
| Example | click 5,000,000 of partition 12, `c42` opens `/checkout` | set |

**set** is a value chosen for this page, **calc** is computed here by [`sums.py`](sums.py), **typ** is a usual order of magnitude. Defaults are those of Kafka 4.4 (October 2026).

When is click 5,000,000 written? One partition gets 1,000,000,000 / 86,400 / 64 = 180.84 clicks a second, and 5,000,000 / 180.84 = 27,648 s after midnight is Monday, 07:40:48.

<a id="lm-05"></a>
## `LM-05` Offset or Message State
<!-- Log Model | One number for each reader | What becomes easy and what becomes impossible when a broker keeps no state per message -->
Lotte's bicycle shop has a tag on every bike: waiting, taken, done. Osman's book has no mark on any line. That's the whole difference between a queue and a log, and everything else on this page follows from it.

![Above, a queue with six messages, each with a state: done and gone, taken by B, taken by A, or ready. Below, a log with six records without any mark, and two readers. The next one for search is 2, and fraud waits for 7](./figures/states.svg)
*Figure 9: The queue knows for each message how it's doing. The log knows nothing about its records, and one number about each reader.*

| What has to be remembered for the clicks | Size |
|---|---|
| The bookmarks of one group | 64 partitions x 8 bytes = 512 bytes |
| A state for each click of one day, at 32 bytes | 1 billion x 32 bytes = 32 GB |
| The same for all 7 days | 224 GB |

The 32 bytes are what one kind of queue in RabbitMQ, a well-known broker for queues, needs at least in memory for each message that it holds [[2]](#r2). A queue escapes the big number by forgetting what's done, and with that it gives up the second reading. The 512 bytes are the bare numbers, and Kafka stores the names of group and topic with each. Its documentation calls the position of a consumer in a partition "just a single integer" [[1]](#r1).

**What gets easier**

- **A further reader costs almost nothing.** `search` adds 11.6 MB/s of network and 512 bytes. In a queue each click would be stored a second time, for the second kind of worker.
- **Going back** means writing a smaller number into the bookmark.
- **Readers can't disturb each other's position.** If `search` stands still for an hour, `fraud` doesn't notice.

**What can't be done any more**

- **Confirming one record alone.** "Next is 5,000,001" says that everything before it is done. "All but 4,999,998" can't be said. That's Dr. Amadi's trouble, and [`LI-16`](#li-16) deals with it.
- **Priority and delay.** A log has one order, the order of arrival.
- **Deleting when it's done.** Nobody knows when everybody is done. So the clock deletes.

Sources: [[1]](#r1)[[2]](#r2)

<a id="lm-06"></a>
## `LM-06` Reader Code & Settings
<!-- Log Model |  | Which six lines every reader has, and which two settings decide what gets lost -->
A reader is a loop: ask, work, move the bookmark. In Java, with Kafka's own library:

```java
// report.properties:  group.id=report   enable.auto.commit=false   auto.offset.reset=none
KafkaConsumer<String, String> consumer = new KafkaConsumer<>(settings);
consumer.subscribe(List.of("clicks"));
while (true) {
    ConsumerRecords<String, String> clicks = consumer.poll(Duration.ofSeconds(1));   // at most 500
    addToTable(clicks);          // first the work ...
    consumer.commitSync();       // ... then the bookmark
}
```

The order of the last two lines decides what a crash does, as it did for Solveig. Work first means that some clicks may be counted twice, bookmark first that some may be missing. [At-Least-Once Delivery](../../delivery-guarantees/at-least-once-delivery/README.md) follows that through. To get neither, put sum and bookmark into one transaction of the reader's own database. A **transaction** is a group of changes that are stored all or not at all. Kafka's documentation describes this way [[3]](#r3). Whenever the reader is given a partition, it takes the number from its own table and jumps there with `seek`:

```java
consumer.subscribe(List.of("clicks"), new ConsumerRebalanceListener() {
    public void onPartitionsRevoked(Collection<TopicPartition> gone) { }
    public void onPartitionsAssigned(Collection<TopicPartition> mine) {
        for (TopicPartition p : mine) consumer.seek(p, nextFromMyTable(p));
    }
});
```

The transaction then contains the new sums and one condition: move the number from 5,000,000 to 5,000,500 *only if it is still 5,000,000*. If it isn't, another program has taken over this partition in the meantime, and everything is rolled back. Without the condition a program that was only slow would count the same clicks a second time.

The writer can repeat too, and no bookmark notices that. If the answer of the broker is lost, the web server sends the click again. Kafka's library numbers what it sends, so the broker recognizes the second copy and drops it (`enable.idempotence`, on by default). It doesn't recognize a click that the shop's program sends once more after a restart. And if the result of a reader is another topic, Kafka can store results and bookmark together: [Idempotent & Transactional Producers](../../log-internals/idempotent-transactional-producers/README.md).

Two settings do harm quietly:

| Setting | Default | What it means |
|---|---|---|
| `enable.auto.commit` | `true`, every 5 s | The library commits by itself what earlier polls returned. That's fine as long as your code is done with one batch before it polls again. If it hands clicks to other threads, the bookmark can overtake the work |
| `auto.offset.reset` | `latest` | Where to begin if there's no bookmark, or if it points at something that's deleted. `latest` is the end of the log: everything before it is skipped, and the program runs on. `earliest` is the oldest record that's left. `by_duration:P2D` goes back by a time, here two days. `none` raises an error [[4]](#r4) |

For a report that must be complete, `none` is the honest choice, because then a person decides. It has two consequences. Somebody has to set the first bookmark by hand, while no member runs:

```bash
kafka-consumer-groups.sh --bootstrap-server broker:9092 --group report --topic clicks --reset-offsets --to-earliest --dry-run
```

This only shows what it would do. With `--execute` instead of `--dry-run` it does it [[5]](#r5). And if somebody adds partitions to the topic later, the new ones have no bookmark either, so the report stops with the same error. Neither the programs nor the command have been run here. They follow the documentation of version 4.4.

Sources: [[3]](#r3)[[4]](#r4)[[5]](#r5)

<a id="lm-07"></a>
## `LM-07` Partitions & Readers
<!-- Log Model |  | Why 63 readers are no better than 32, and the 65th has nothing to do -->
Two ships, two books: two mates can write at once, and two people can read. Partitions do the same for a topic. The price is the order. All clicks of `c42` lie in partition 12, one behind the other. Between partition 12 and partition 13 no order is recorded.

Inside a group each partition is read by exactly one member. If two read the same one, they'd have to agree on who has which click, and that would be the state per message again. So 64 partitions give work to at most 64 members. Less known is what happens below that number.

![Two staircases that show the delay of a click against the number of readers. On average load the delay is minutes up to 31 readers, falls to 4.6 ms at 32, stays there up to 63 and is 2.6 ms from 64 on. At the yearly peak it's hours everywhere and doesn't improve after 64](./figures/stairs.svg)
*Figure 10: Delay goes down in steps, because partitions are handed out whole. The vertical axis is logarithmic: each line is ten times the one below. Computed by [`readers.py`](readers.py) for the busiest reader of `fraud`, one hour after the start.*

```text
$ python3 readers.py
readers  partitions of the busiest  busy   delay on average   at the yearly peak
      1                         64  2315 %  79733 s and growing             829733 s
     16                          4  145 %  1608 s and growing              48483 s
     22                          3  109 %  306 s and growing              35462 s
     24                          3  109 %  306 s and growing              35462 s
     31                          3  109 %  306 s and growing              35462 s
     32                          2   72 %             4.6 ms              22442 s
     48                          2   72 %             4.6 ms              22442 s
     63                          2   72 %             4.6 ms              22442 s
     64                          1   36 %             2.6 ms               9421 s
     65                          1   36 %             2.6 ms               9421 s
```

"Busy" is the part of a second in which the reader with the most partitions has work. Above 100 % it can't keep up, and the delay grows as long as this lasts.

**One row by hand, 31 readers.** All together they could do 31 x 500 = 15,500 clicks a second, more than the 11,574 that arrive. But 64 partitions on 31 readers means that somebody has three. Three partitions bring 3 x 180.84 = 543 clicks a second, and this reader manages 500. It falls behind by 43 a second, although others have time to spare. With 32 readers everybody has two: 362 a second, 72 % busy. From 33 to 63 somebody still has two, so nothing changes for their clicks. The next step is 64.

- **Choose a number of readers that divides the partitions, and is large enough.** For `fraud` that's 32 or 64. 16 divides 64 too, but then each reader gets 4 x 181 = 723 clicks a second and manages 500.
- **The 65th reader** gets no partition. It isn't quite useless, because it takes over when another one dies.
- **At the yearly peak** 64 readers of 500/s manage 32,000/s, and 116,000 arrive. No number of readers helps, only less time for each click ([`LI-18`](#li-18)).

How partitions are divided, and what happens when a member leaves: [Consumer Groups](../consumer-groups/README.md). What order means: [Message Ordering](../../delivery-guarantees/message-ordering/README.md).

<a id="ca-08"></a>
## `CA-08` Replay
<!-- Capabilities | What the history makes possible | How many hours it takes to read a week again, and when it never ends -->
Yusuf reads the old books, and meanwhile Osman goes on writing. As long as Yusuf reads faster than Osman writes, he catches up. If not, he never will.

`recommend` wants all 7 billion clicks that are kept, and 11,574 new ones arrive every second. It comes nearer to the end only by the difference:

> time = old clicks / (speed of the reader - speed of the writers)

![A curve of days against the speed of a replay. Below 11,574 clicks a second it never ends. At 13,000 it takes 57 days, at 20,000 it takes 9.6 days and at 50,000 it takes 2.1 days](./figures/replay.svg)
*Figure 11: Just above the speed of the writers a little more speed saves weeks. Far above it, hardly anything. The shaded part never ends. Computed by [`replay.py`](replay.py).*

```text
$ python3 replay.py
  10000 clicks/s: never
  11574 clicks/s: never
  12000 clicks/s: 190.2 days = 16434783 s
  15000 clicks/s: 23.6 days = 2043243 s
  20000 clicks/s: 9.6 days = 830769 s
  50000 clicks/s: 2.1 days = 182169 s
 100000 clicks/s: 22.0 hours = 79162 s
 640000 clicks/s: 3.1 hours = 11139 s
  50000 clicks/s, shared with the old index: 3.0 days = 260690 s
```

**By hand, for a new search index** on servers of its own that accept 50,000 clicks/s: 50,000 - 11,574 = 38,426. 7,000,000,000 / 38,426 = 182,169 s = 2.1 days. The log could deliver 640,000/s, and then it would be 3.1 hours. Usually it isn't the log that's slow, it's the system behind the reader. If the new index shares its servers with the old one, which takes its own 11,574 clicks/s, only 26,852 are left as a gain, and the 2.1 days become 3.0.

A replay that ends well:

1. **Start a new group, with `auto.offset.reset=earliest`.** A new group has no bookmark, and with the default `latest` it would begin at the end and read no history at all, without an error. Never move the bookmarks of the group that's running.
2. **Write into a new table or index**, next to the old one, which goes on serving.
3. **Switch off everything that acts on the world.** A replay of last week's orders must not send last week's mails. Mails belong to a reader of their own.
4. **Limit its speed.** 640,000 clicks/s are 640 MB/s out of the brokers, 55 times the stream of a normal reader. They come from disk, while readers near the end are served from memory. In Kafka a limit for each client is called a quota.
5. **Compare, then switch** when the lag is near zero. Keep the old table until the next day.

What breaks most often is that **old events meet new code**. A field that was added on Wednesday is missing in the clicks of Monday, and code that has only ever seen today's events stops at the first old one.

A queue can't do any of this once its messages are confirmed. What a log can't do is go back further than its retention: [Retention & Replay](../../delivery-guarantees/retention-replay/README.md).

Sources: [[1]](#r1)[[5]](#r5)

<a id="ca-09"></a>
## `CA-09` Stream & Table
<!-- Capabilities |  | How a list of changes becomes "what's true now", and why the offset belongs to the table -->
"Took on 40 tons" is an event. "100 tons on board" is a state. The first stands in the book, the second on Solveig's note. Jay Kreps, one of the builders of Kafka, compared it to a bank in 2013: the log is the list of all credits and debits, the table holds the current balances [[6]](#r6). The log can make the table. The table can't make the log, unless every change to it is written down.

Six clicks of partition 12, folded into two tables:

| Offset | Key | Value | Table 1: last page of each customer | Table 2: clicks of each page |
|---:|---|---|---|---|
| 4,999,996 | c42 | /kettle | c42: /kettle | kettle 1 |
| 4,999,997 | c17 | /home | c42: /kettle, c17: /home | kettle 1, home 1 |
| 4,999,998 | c42 | /cart | c42: /cart, c17: /home | kettle 1, home 1, cart 1 |
| 4,999,999 | c17 | /lamp | c42: /cart, c17: /lamp | kettle 1, home 1, cart 1, lamp 1 |
| **5,000,000** | c42 | /checkout | c42: /checkout, c17: /lamp | kettle 1, home 1, cart 1, lamp 1, checkout 1 |
| 5,000,001 | c17 | none | c42: /checkout | unchanged |
| read again from 4,999,999 | | | c42: /checkout | kettle 1, home 1, cart 1, **lamp 2, checkout 2** |

The record 5,000,001 has a key and no value. It's a **tombstone**, and it means "remove c17 from the table".

- **A table is a state and an offset.** "Last page as of 5,000,001" can be saved, loaded on another machine and carried on. Without the offset nobody can carry it on.
- **The two tables react differently to a second reading**, as the last row shows. Table 1 ends up the same, because each value overwrites the last one. In table 2 `/lamp` and `/checkout` now have 2. That's Solveig's 140 tons. Table 2 needs the offset in the same transaction, or it goes wrong.
- **Seven days of clicks don't contain the whole table 1.** A customer who last came 8 days ago is missing after a rebuild. A log is a complete source only if it keeps everything, or at least the last record of each key. The second is [Key-Based Log Compaction](../../log-internals/key-based-log-compaction/README.md).

In the other direction, a database writes down each change of its tables anyway, and that list can be read like a log: [Change Data Capture (CDC)](../../../data-engineering/pipelines/change-data-capture/README.md).

Sources: [[6]](#r6)

<a id="ca-10"></a>
## `CA-10` Integration Topology
<!-- Capabilities |  | Why 30 connections become 11, and what the 11 have in common -->
The harbor has one ship and three readers. A company has many of both. The shop has 6 sources (orders, clicks, stock, payments, customers, prices) and 5 targets (search, warehouse, fraud, suggestions, mail). If each target fetches from each source, that's 6 x 5 = 30 connections, each with its own format, timetable and owner. With a log in the middle it's 6 + 5 = 11.

![Left, six sources are joined with five targets by 30 lines. Right, each source and each target has one line to a log in the middle, 11 lines in all](./figures/topology.svg)
*Figure 12: A twelfth system costs six more lines on the left if it's a target, and one on the right.*

This count is where Kafka comes from. LinkedIn saw that connecting all its systems with each other would end in a number of pipelines that grows with the square, and that this "would never be operable" [[6]](#r6). In 2013 more than 60 billion messages a day were written to Kafka there, without the copies between data centers [[6]](#r6).

The count hides a price. All eleven now depend on one cluster and on the format of its events. If the orders team renames a field, five targets can break at once, and the orders team may not even know them. So the log needs [schemas](../../../data-engineering/pipelines/streaming-ingestion/README.md), descriptions of the format with rules for changing it, before it needs a sixth target.

Sources: [[6]](#r6)

<a id="ch-11"></a>
## `CH-11` Queue or Log
<!-- Choice | Which model for which work | Three questions that decide, tried on two streams of the same shop -->
Lotte's slips or Osman's book? The shop has two streams that look alike and need opposite tools.

| | Receipts, one mail for each order | Clicks |
|---|---|---|
| Rate at the peak | 116/s | 116,000/s |
| Work for each message | 200 ms, sometimes 30 s | 2 ms, or far less in batches |
| Readers | one kind of worker | `fraud`, `search`, `report`, and teams to come |
| Order | doesn't matter | matters for each customer |
| Value after the work | none | high for weeks |
| **In a queue** | 32 workers. A slow job delays only itself | a queue for each kind of reader, and for each of them 3 changes of state per click = 348,000/s |
| **In a log** | 64 partitions x 5/s = 320/s are enough. But a job of 30 s holds up its partition: 30 x 116 / 64 = 54 receipts wait | 64 appends side by side, 512 bytes for each group |
| **Choice** | queue | log |

1. **Will a second kind of reader, or a second reading, want these messages?** Then a log.
2. **Does one message take long, or do they take very different times?** Then a queue, or a share group, a newer kind of reader in Kafka that confirms record by record ([`LI-19`](#li-19)).
3. **Must messages with the same key stay in order?** Then a log. A queue gives up its parallel workers for that, or needs groups of messages.

If 1 and 2 are both true, use both: the order goes into the log, and one reader of the log puts a job into the queue.

The rate alone decides nothing. 116 messages a second aren't a reason for a log, and "we may grow" isn't one either. And two wishes speak against it:

| Wish | What a queue does | What's left in a log |
|---|---|---|
| Paying customers first | priority for each message, if the product has it | a topic of its own for them, read first |
| Not before 18:00 | delay for each message, up to 15 minutes in Amazon SQS [[7]](#r7) | a table with times, and a job that writes the event when it's due |
| Try this one again in 30 s | the deadline of the message | a second topic, whose reader waits before each record |

Each entry on the right works, and each is a second system: [Priority & Delayed Messages](../priority-delayed-messages/README.md).

Sources: [[7]](#r7)

<a id="ch-12"></a>
## `CH-12` Kafka, Kinesis, Redpanda & Redis Streams
<!-- Choice |  | Where each of them keeps the book, and for how long -->
All four are books with numbered lines. They differ in who keeps the book, and on which shelf.

| | Where the log lives | Kept for | What to know |
|---|---|---|---|
| Kafka 4.4 | files on brokers, usually 3 copies. Old files can move to an object store, a cheap service for large files, ready for production since 3.9 [[8]](#r8) | 7 days by default [[9]](#r9) | you choose the number of partitions |
| Amazon Kinesis | in the service, in shards (its word for partitions) of 1 MB/s or 1,000 records/s in and 2 MB/s out [[10]](#r10) | 24 hours by default, 365 days at most [[11]](#r11) | the yearly peak of the clicks needs 116 shards |
| Redpanda | files on brokers, each partition is a [Raft](../../consensus/raft/README.md) group [[12]](#r12) | you choose | speaks Kafka's protocol, and is one program without Java. (Raft is a way for servers to agree by majority) |
| Redis Streams | in memory, one key on one server | until you cut it | a group keeps a list of records that aren't confirmed yet, so a state per message is back [[13]](#r13) |

A replay shows the difference. In Kinesis 116 shards x 2 MB/s are 232 MB/s, so 7 TB take 7,000,000 / 232 = 30,172 s = 8.4 hours, if no other reader uses the 2 MB/s, and without the clicks that arrive meanwhile. In Redis the question doesn't come up, because 7 TB don't fit into the memory of a server. Programs that compute on top of a log are in [Stream Engines (Flink, Kafka Streams)](../../../data-engineering/stream-processing/stream-engines/README.md).

Sources: [[8]](#r8)[[9]](#r9)[[10]](#r10)[[11]](#r11)[[12]](#r12)[[13]](#r13)

Click 5,000,000 has been read by four programs at four times, and nothing in the log has changed. What exactly happened in each of these moments, and where does it break?

# Level 3: Under the hood
Osman's bridge with a clock that shows milliseconds. First four readers and one click, then the bytes, then the four places where the model hurts.

| Settings of Kafka 4.4 that this level uses | Default |
|---|---|
| Size of one file of a partition, `log.segment.bytes` | 1 GiB = 1,073,741,824 bytes [[9]](#r9) |
| How often old files are looked for, `log.retention.check.interval.ms` | 5 minutes [[9]](#r9) |
| Distance between two entries of the index, `log.index.interval.bytes` | 4,096 bytes [[9]](#r9) |
| A file is closed after this time even if it isn't full, `log.roll.hours` | 168 hours = 7 days [[9]](#r9) |
| Life of the bookmarks of a group without members, `offsets.retention.minutes` | 7 days [[9]](#r9) |
| Records that one poll returns at most, `max.poll.records` | 500 [[4]](#r4) |
| A silent member is taken out after, `session.timeout.ms` | 45 s [[4]](#r4) |

Until the next member reads, this page adds 1.5 s (**set**).

<a id="mo-13"></a>
## `MO-13` One Click in Slow Motion
<!-- Mechanism | From append to replay | How four readers get the same click, and what a crash before the bookmark costs -->
On Monday Osman wrote line 814, and three people read it on three days. Here the click is written at 07:40:48, and the last reader gets it a week later.

![Click 5,000,000 is written once. fraud reads it after 3 ms and saves its bookmark. search reads it an hour later. report reads it at 20:08:20, counts it, dies before saving its bookmark, and 46.5 s later the next program counts it again. A week later recommend reads it too](./figures/slowmo.svg)
*Figure 13: The top row never changes after the second step. Everything that happens, happens to the numbers of the readers. Times from [`timeline.py`](timeline.py).*

```text
$ python3 timeline.py
07:40:48.00 | Monday. The web server sends the click
   +  2.5 ms | the click has its number, 5,000,000. The next one will be 5,000,001
   +  3.0 ms | fraud has it and starts its check
   +  5.0 ms | fraud is done and sends its bookmark: next is 5,000,001
   + 10.0 ms | fraud's bookmark is saved
08:40:48.00 | search gets 5,000,000 to 5,000,499
08:40:48.65 | search's bookmark is saved: next is 5,000,500
20:08:20.00 | report gets 5,000,000 to 5,000,499
20:08:20.05 | report has added them to its table, and dies before it saves its bookmark
20:09:06.55 | the next report program finds the bookmark at 5,000,000 and gets the same 500
20:09:06.60 | bookmark apart from the table: 500 clicks count twice. In one transaction: once
07:00:00.00 | A week later. recommend is new and starts at the oldest click, 4,294,964
07:01:10.50 | recommend gets click 5,000,000
```

- **A click with a number can't be read at once.** One server, the leader, writes the partition, and the copies fetch from it. Once every copy that keeps up has the record, a mark called the **high watermark** moves past 5,000,000, and only what lies before the mark is given to readers. That's the 2 ms. With `acks=all`, the default, the web server's "thank you" waits for the same moment. `min.insync.replicas` says how few copies may be left before such writes are refused. Its default is 1, and then a confirmed click may exist on a single server. So this page sets 2.
- **"Has it" means in memory.** Kafka doesn't force each record onto the disk by default [[1]](#r1). The click is safe because servers in several buildings have it, and it can be lost if all of them lose power at once.
- **A log can get shorter.** If a server without the newest records is made leader (`unclean.leader.election.enable`, off by default [[9]](#r9)), the end of the log is lost and its numbers are given out again. A bookmark can then point behind the end. [In-Sync Replicas & the High Watermark](../../log-internals/in-sync-replicas-the-high-watermark/README.md)
- **`fraud` commits while it goes on working.** Waiting 5 ms for each bookmark after 2 ms of work would allow 1,000 / 7 = 143 clicks a second, and 181 arrive. So it sends the bookmark and doesn't wait. In the worst case the clicks of the last few milliseconds are checked twice.
- **`search` commits once for 500 clicks.** Its servers take 50,000 / 64 = 781 clicks a second from this partition, so 500 take 640 ms.
- **`report` is Solveig.** It dies after the sum and before the bookmark. The broker notices after 45 s, because a dead machine doesn't say goodbye. The next program starts at the old bookmark. If the table keeps its offset itself, in the same transaction, this program finds 5,000,500 there, jumps to it, and starts behind the 500.
- **`recommend` is Yusuf.** Its oldest click isn't number 0. The first files of the partition were deleted by then, as [`MO-15`](#mo-15) explains.

Click 5,000,000 was read five times and written once. No reader waited for another one.

Sources: [[1]](#r1)[[4]](#r4)[[9]](#r9)

<a id="mo-14"></a>
## `MO-14` Record & Commit Bytes
<!-- Mechanism |  | Where the number 5,000,000 stands on the disk, and what a saved bookmark looks like -->
Osman writes the number in front of every line. Kafka saves the space. Producers send **batches**, groups of records with one common head, and only the head has a full offset. Each record says how far behind the head it is.

![The head of a batch holds the base offset 4,999,998, a length, a check sum, the last delta 2 and the count 3. Its third record holds a length, plus 11 ms, plus 2 for the offset, the key c42 and the value /checkout](./figures/batch.svg)
*Figure 14: 4,999,998 + 2 = 5,000,000. The broker writes one number into the head, and every record has its place without being touched.*

```text
$ python3 wire.py
batch with the clicks 4,999,998 to 5,000,000 (110 bytes)
    0  00 00 00 00 00 4c 4b 3e 00 00 00 62 00 00 00 03 02 83 00 7c
   20  89 00 00 00 00 00 02 00 00 01 a2 bb 98 43 f5 00 00 01 a2 bb
   40  98 44 00 ff ff ff ff ff ff ff ff ff ff ff ff ff ff 00 00 00
   60  03 1c 00 00 00 06 63 34 32 0a 2f 63 61 72 74 00 1c 00 0c 02
   80  06 63 31 37 0a 2f 6c 61 6d 70 00 24 00 16 04 06 63 34 32 12
  100  2f 63 68 65 63 6b 6f 75 74 00
its last record, click 5,000,000 (19 bytes)
    0  24 00 16 04 06 63 34 32 12 2f 63 68 65 63 6b 6f 75 74 00
the bookmark of fraud: next is 5,000,001 (65 bytes)
    0  00 00 00 3d 00 08 00 09 00 00 00 29 00 07 66 72 61 75 64 2d
   20  31 00 06 66 72 61 75 64 00 00 00 07 03 6d 31 00 02 07 63 6c
   40  69 63 6b 73 02 00 00 00 0c 00 00 00 00 00 4c 4b 41 00 00 00
   60  03 01 00 00 00
the bookmark itself: 00 00 00 00 00 4c 4b 41 at byte 49
```

The two digits of each pair are one byte in **hex**, the notation with 16 digits from 0 to f. `4c 4b 40` is 5,000,000, and the batch begins with `4c 4b 3e`, 4,999,998. Bytes 17 to 20, `83 00 7c 89`, are the check sum (CRC-32C) of everything behind them. The base offset stands in front of it. That's why the broker can fill in the number without computing the sum again. The row of `ff` is three times -1, "none": this batch comes from a producer that doesn't number what it sends. The last record, byte by byte:

| Bytes | Hex | Meaning |
|---|---|---|
| 0 | `24` | 18 bytes follow. Small numbers are stored doubled, so that -1 fits into one byte too: 0x24 = 36, half of it is 18 |
| 1 | `00` | flags, unused |
| 2 | `16` | 11 ms after the first record of the batch |
| 3 | `04` | **offset: 2 behind the base** |
| 4-7 | `06 63 34 32` | key, 3 bytes: `c42` |
| 8-17 | `12 2f ... 74` | value, 9 bytes: `/checkout` |
| 18 | `00` | no headers |

With a thousand clicks in a batch the head's 61 bytes hardly count. With one click in a batch they are more than this whole record. Every byte of the head is explained in [Apache Kafka](../../../systems/apache-kafka/README.md#rc-03).

The bookmark travels in a request of its own, `OffsetCommitRequest`, here version 9:

| Bytes | Hex | Meaning |
|---|---|---|
| 0-3 | `00 00 00 3d` | 61 bytes follow |
| 4-7 | `00 08 00 09` | request 8 = commit, version 9 |
| 8-21 | `00 00 00 29 ... 00` | number of the request, 41, and the name of the client, `fraud-1` |
| 22-27 | `06 66 72 61 75 64` | the group, `fraud` |
| 28-35 | `00 00 00 07 ... 00` | generation 7 of the group, member `m1` (shortened, real names are longer), no fixed name |
| 36-43 | `02 07 63 ... 73` | one topic, `clicks` |
| 44-48 | `02 00 00 00 0c` | one partition, 12 |
| 49-56 | `00 00 00 00 00 4c 4b 41` | **the bookmark: next is 5,000,001** |
| 57-60 | `00 00 00 03` | the period of the leader that wrote the last record it read |
| 61-64 | `01 00 00 00` | an empty remark (its length plus 1), then three times "no further fields": for the partition, the topic and the request |

8 of 65 bytes are the bookmark. The rest says whose it is. The generation keeps out a member that was taken out of the group and doesn't know it yet, which is [Consumer Groups'](../consumer-groups/README.md) subject. The broker stores the bookmark as a record of yet another log, `__consumer_offsets`. The bytes are made by [`wire.py`](wire.py) from the published formats, they aren't a recording. Version 10 has the topic's 16-byte ID in place of its name.

Sources: [[14]](#r14)[[15]](#r15)

<a id="mo-15"></a>
## `MO-15` Files, Index & Deletion
<!-- Mechanism |  | How a number becomes a place on the disk, and when exactly a click disappears -->
Yusuf looks for line 814 in the right book first, and then on the right page. A partition is a row of files too, called **segments**, and each file is named after its first offset, like Osman's book 812.

![A reel of magnetic tape lies in a display case. A sign says that the Russians used this type of tape for telemetric data recordings, and that the tapes were shipped to the U.S. for START compliance analysis](./figures/telemetry-tape.jpg)
*Figure 15: The kind of tape on which the measurements of a flight were recorded, one after the other. Such tapes went from Russia to the U.S. under START, a treaty on nuclear arms, and were read there a second time with other questions. A tape has no index: whoever wants the end winds through the beginning. Photo: ArnoldReinhold, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Russian_magnetic_tape_used_to_store_telemetry_data,_at_National_Cryptologic_Museum.agr.jpg). Scaled down.*

**From 5,000,000 to a place**, in three steps:

1. **The file.** One file of 1 GiB holds 1,073,741 whole clicks of 1,000 bytes. Click 5,000,000 lies in the fifth, `00000000000004294964.log`, because that's the largest name that isn't larger than 5,000,000.
2. **The index.** Next to it lies a small file with one entry for about every 4,096 bytes. A search by halves finds the last entry that isn't behind the click.
3. **The rest.** From there the broker reads forward, about 4 KB.

After that a reader needs no search at all. The next record stands behind the last one, and that's what every storage device does best. Readers near the end don't even reach the disk, because the newest records are still in memory. The first paper on Kafka measured 9 bytes of overhead for each message, against 144 in the queue ActiveMQ of 2011 [[16]](#r16). More in [Log Segments & Offsets](../../log-internals/log-segments-offsets/README.md).

**When is click 5,000,000 gone?** Kafka deletes whole files, and a file goes when its *newest* record is older than 7 days. The fifth file is filled on Monday at 08:14:46. So the click, written at 07:40:48, stays until the next Monday at 08:14:46, and up to 5 minutes longer until the next check. All this is **calc** without the overhead of the format:

```text
$ python3 sums.py
one partition: 180.84 clicks/s on average, 1808 at the peak
click 5,000,000 is written on Monday at 07:40:48
bookmarks of one group: 512 bytes, a state of 32 bytes for each click: 32 GB a day, 224 GB in 7 days
a file of 1 GiB holds 1073741 clicks and is full after 5937 s = 1.65 h
click 5,000,000 lies in file 5, clicks 4294964 to 5368704, full at 08:14:46
a week later at 07:00, 4 files are gone, and the oldest click is 4294964, written at 06:35:49
partition 12 blocked for 1 minute: 10851 clicks wait, at the peak rate 108507
...
```

So retention is a promise about the least, not about the most. Whoever has to delete something after 7 days, for a law or a customer, can't rely on it. In a partition with little traffic a file fills slowly. The first record that arrives more than 7 days after the file's first one goes into a new file. So the newest record of the old file can be almost 7 days younger than its first, and the file goes 7 days after that newest one. Its first record can live for 7 + 7 = 14 days, and up to 5 minutes more until the check (**calc**, with the defaults, and with time stamps that are right). In 2015 it was still possible to live much longer, and at LinkedIn that turned a small mistake into a visible one ([`RC-21`](#rc-21)).

Sources: [[9]](#r9)[[16]](#r16)

<a id="li-16"></a>
## `LI-16` Poison Records
<!-- Limits | Where one number per reader hurts | Stop, skip or park, and how to tell a bad record from a bad day -->
Dr. Amadi stands in front of line 821. In the shop, click 5,000,000 has a broken field, and `fraud` throws an error on it. In a queue one worker would fail with one message, while the others go on. Here the bookmark can't pass. The program restarts, reads the same number, and fails again.

| Partition 12 blocked for | Clicks that wait behind it (**calc**) | At the peak rate |
|---|---:|---:|
| 1 minute | 10,851 | 108,507 |
| 1 hour | 651,042 | 6.5 million |
| 7 days | 109 million, and from then on clicks are deleted that nobody has read | |

It can get worse than one partition. If the member dies of the error, the group gives partition 12 to another member, which dies as well, and so on through the group.

| Choice | What happens to click 5,000,000 | When it's right | When it loses |
|---|---|---|---|
| **Stop** | nothing, until a person comes | money: a wrong balance is worse than a late one | at night, when nobody comes |
| **Skip** | a line in an error log, then commit 5,000,001 | statistics: 1 click in a billion changes nothing | if a new version of the shop breaks *every* click, everything is skipped |
| **Park** | copied into a second topic with the error, then commit 5,000,001 | orders and alarms that somebody will repair | if a later event for the same key builds on it |

The place for parked records is a [Dead-Letter Queue](../../delivery-guarantees/dead-letter-queues/README.md). In a consumer group the application writes it, and it has to be sure that the copy is stored before it commits. Kafka Connect, the tool for moving data in and out, stops at the first error by default (`errors.tolerance` is `none`) [[17]](#r17).

**First tell two kinds of error apart.** A broken record fails today and tomorrow. If the database behind `fraud` is down, *every* record fails in every partition, and a program that parks would move 11,574 x 3,600 = 41.7 million good clicks an hour into the wrong topic.

```mermaid
flowchart TB
    E["click fails"] --> T{"would the next click<br/>fail as well?"}
    T -->|"yes: database down"| W["commit up to the click,<br/>seek back to it, pause,<br/>try it again"]
    T -->|"no: this click is broken"| P["store a copy<br/>in the second topic"]
    P --> C["commit 5,000,001"]
    P --> N["count it"]
    N -->|"more than 100 a minute"| S["stop and call a person"]
```
*Figure 16: Parking is for one bad record. The counter at the end notices when it's a bad day instead. The limit of 100 is set.*

A pause must not look like death. A Kafka reader that doesn't poll for 5 minutes (`max.poll.interval.ms`) is taken out of its group [[4]](#r4). So it goes on polling, and tells the library to deliver nothing from this partition meanwhile. Three calls in this order do that:

1. `commitSync` with the number 5,000,000 for partition 12. Without a number it would commit the whole batch that was polled, with the click that failed.
2. `seek` to 5,000,000, because the library has already moved on behind the batch.
3. `pause` for the partition. After `resume` the next poll returns the same click again.

When the group divides its partitions anew, the pause can be lost, depending on how it divides them [[3]](#r3). So the program sets it again whenever it's given a partition for which it's still waiting.

**Parked is late.** When the repaired record comes back, newer ones of the same key have been used. What to do with it depends on what the reader does with a record:

- **A new value replaces the old one** (the sick list, the last page of a customer): use the late record only if nothing newer is known for its key. That was "Maja felt worse". `break1.py` below does exactly that.
- **A value is added** (fuel, clicks for each page): use it however late it is, but only once. If line 814, "fuel +40", were parked and then dropped because line 817, "fuel -6", is newer, Solveig would have 54 tons on her note instead of 94. So the reader remembers which parked records are already in the sum.
- **The order itself decides** (a balance that must not go below 0): don't park, stop.

Sources: [[3]](#r3)[[4]](#r4)[[17]](#r17)

<a id="li-17"></a>
## `LI-17` Expired Offsets
<!-- Limits |  | How a reader loses eight days without an error, and which setting decides about it -->
Whoever stays away from the harbor for longer than a year finds that the book with their bookmark is gone. For `report` the shelf holds 7 days.

Suppose somebody has started `report` without the settings of [`LM-06`](#lm-06), so that Kafka's defaults apply. On Friday evening, after its work, it stops. The reason doesn't matter, an expired password will do. It's the holidays, and nobody looks. Eight days later, on Saturday evening, somebody starts it again. It runs, it counts, no error appears. At the end of the month the report lacks a day, or eight.

![Above, on Friday the log holds seven days, Saturday to Friday, and the bookmark is at the end. Below, eight days later, the log holds Sunday to Saturday. The first Saturday is gone, and the bookmark was deleted after 7 days. earliest goes on at Sunday, latest behind the last Saturday](./figures/overtaken.svg)
*Figure 17: One day is lost for certain. The other seven are still in the log, and with the default the reader jumps over them.*

```text
$ python3 overtaken.py
kept  down  policy     never seen          read twice
   7     3  earliest    0 days =   0 M     0 days =   0 M
   7     3  latest      0 days =   0 M     0 days =   0 M
   7     3  none        0 days =   0 M     0 days =   0 M
   7     8  earliest    1 days =  16 M     0 days =   0 M
   7     8  latest      8 days = 125 M     0 days =   0 M
   7     8  none       stops with an error
  30     8  earliest    0 days =   0 M    22 days = 344 M
  30     8  latest      8 days = 125 M     0 days =   0 M
  30     8  none       stops with an error
```

**By hand**: 8 days down, 7 kept, so 1 day is gone in any case = 15.6 million clicks in this partition. With `latest`, which is the default, all 8 days are missing = 125 million. With `none`, as in [`LM-06`](#lm-06), the program would have stopped with an error on Saturday. The first Saturday would be lost all the same, but somebody would know, and would choose `earliest` for the other seven days.

Two things can disappear, and `auto.offset.reset` decides in both cases:

- **The bookmark.** That's what happened to `report`. 7 days after the last member has left, Kafka deletes the bookmarks of a group [[9]](#r9). (For a program that picks its partitions itself, without a group's help, the 7 days count from its last commit.) The group comes back like a new one. This happens even if the topic keeps its records for 30 days. Then `earliest` reads 22 days a second time, and `latest` skips 8 days that are all still there (the last rows of the output). Kafka's library notes "Found no committed offset for partition" [[18]](#r18).
- **The record.** The group is alive, but one of its partitions stands still for more than 7 days, in front of a poison record for example. Its bookmark stays, and points at a deleted file. The broker answers `OFFSET_OUT_OF_RANGE`, and the library notes "is out of range for partition" and "resetting offset" [[19]](#r19).

Both notes have the level INFO. They aren't even warnings.

What helps, sorted by how early it acts:

1. **An alarm on time, not on records**: "`report` is 24 hours behind" leaves six days for the repair. An alarm on the lag has to work without the reader, because a program that's down reports nothing. [Consumer Lag](../../delivery-guarantees/consumer-lag/README.md)
2. **`auto.offset.reset=none`** for readers that must not miss anything. The library raises an error instead of jumping.
3. **A bookmark of its own** next to the table. At the start, compare it with the oldest offset of the partition. If the oldest is larger, records are missing, and the program can say how many. Don't look for gaps between single offsets instead: compaction and transactions leave harmless ones.
4. **`offsets.retention.minutes` longer than the longest retention** of a topic in this cluster.

None of the four brings the lost day back. Only a second copy of the events does, in a warehouse for example.

Sources: [[4]](#r4)[[9]](#r9)[[18]](#r18)[[19]](#r19)

<a id="li-18"></a>
## `LI-18` Time per Click
<!-- Limits |  | How much time one partition leaves for each record, and what helps when it isn't enough -->
One book, one reader, one line after the other. So the speed of a partition sets a budget for each click.

| | Clicks/s in one partition | Time for each (**calc**) |
|---|---:|---:|
| Average | 181 | 1,000 / 180.84 = 5.53 ms |
| Yearly peak | 1,808 | 1,000 / 1,808 = 0.55 ms |

`fraud` asks another service for each click and needs 2 ms. On average that's fine. At the peak 64 readers manage 32,000 a second, 116,000 arrive, and the group falls behind by 84,000 clicks every second. A 65th reader gets no partition. What does help, with the case in which it doesn't:

| Cure | What it brings here | Where it fails |
|---|---|---|
| **Ask for 100 clicks at once**, 10 ms for one request | 100 / 10 ms = 10,000/s in each partition | the other service must offer such a request |
| **Lanes inside the reader**: each customer's clicks go to one lane | 5 lanes x 500 = 2,500/s, 72 % busy at the peak | one customer who fills a lane, such as a robot |
| **More partitions** | 320 instead of 64 do the same as 5 lanes | the key leads to another partition afterwards, so the order of a customer's clicks breaks at the change. And with `latest` every group can miss the first clicks of a new partition, before it has noticed it [[4]](#r4) |
| **A second key**, such as customer and hour | spreads the robot too | the order for each customer is given up on purpose |

Lanes change the meaning of the bookmark. If click 815 is done before 814, the bookmark has to stay at 814, or a crash loses it. It moves only up to the oldest click that isn't finished. Exercise 3 builds that in ten lines. The sum for the lanes counts on equal lanes, and a lane that waits holds back the bookmark of all five.

What happens to the order when partitions are added: [Message Ordering](../../delivery-guarantees/message-ordering/README.md). One key that's too big: [Hash Partitioning](../../sharding-strategies/hash-partitioning/README.md).

Sources: [[4]](#r4)

<a id="li-19"></a>
## `LI-19` Share Groups
<!-- Limits |  | How Kafka lets several readers work on one partition, and what it has to remember for it -->
What if Dr. Amadi could bring colleagues, each of whom takes some lines and reports them one by one? Then somebody has to keep a list of who has which line, and the bike shop's tags are back. A **share group** in Kafka does that, for a small part of the log.

| | Consumer group | Share group, defaults of Kafka 4.4 |
|---|---|---|
| Members with work, 64 partitions | 64 | more than 64 [[1]](#r1) |
| Confirm | one offset for all records before it | each record: accept, release or reject |
| A silent member | its partition moves to another member | its records are free again after 30 s [[20]](#r20) |
| Attempts | aren't counted | 5 [[20]](#r20) |
| Order in a partition | kept | not guaranteed [[21]](#r21) |
| State in the broker | one number for each partition | a state for each record inside a window, at most 2,000 locked records for each partition [[20]](#r20) |

The window is the trick and the limit. Everything before it is done, everything behind it is untouched, and only inside does the broker remember single records. For receipts of 200 ms, 2,000 locks allow 2,000 / 0.2 s = 10,000/s in each partition, far more than needed. For yearly statements of 30 s it's 67/s, and there the lock of 30 s is too short as well. A member can renew it since version 4.2 [[22]](#r22).

Share groups were a first try in 4.0 [[23]](#r23) and are meant for production since 4.2 of February 2026 [[22]](#r22). Since 4.4 they can move failed records into a dead-letter topic by themselves, if the feature `share.version` is at 2 and the group names such a topic [[24]](#r24).

Sources: [[1]](#r1)[[20]](#r20)[[21]](#r21)[[22]](#r22)[[23]](#r23)[[24]](#r24)

<a id="li-20"></a>
## `LI-20` Log as a Database
<!-- Limits |  | What a log can't answer, can't refuse and can't forget -->
If every table can be made again from the log, then the log is the real database and the tables are copies. That's true, and it says where the truth lives. It doesn't mean that you can ask a log a question.

- **It can't find.** "Show me the clicks of c42": there's no index for customers. The program has to read all of partition 12, which is 7 TB / 64 = 109 GB, and at 10 MB/s that takes 3 hours. The table next to the log answers in milliseconds.
- **It can't refuse.** A table says no to an order for the last kettle that's already sold. A log takes both orders, and the reader finds out later. Some logs can append under the condition "only if the end is still at 812". An ordinary Kafka producer can't ask for that.
- **It can't forget one person.** The right to be deleted meets a file that's never changed. The usual ways are a short retention, compaction by key, or a key for each customer with which their records are encrypted. Throw away the key, and nobody can read the records.

Systems whose truth is a log of events: [Event Sourcing](../../../system-design/event-patterns/event-sourcing/README.md). It works best where everything is small, in one order and read as a whole, and the second case below is an example.

<a id="rc-21"></a>
## `RC-21` LinkedIn's Second Mails, 2015
<!-- Real Cases | One bookmark too old, one book kept forever | Why developers got mails about deployments that were long done -->
**What people saw.** At LinkedIn a program mails developers when a service has been deployed. In early July 2015 a number of developers got such mails a second time. The slides of the talk show one: sent on Friday, July 10, about a deployment of Wednesday, July 8 [[25]](#r25)[[26]](#r26).

**What happened inside.** The events went through a topic that a program called mirror maker copied from one Kafka cluster to another. This copying program is a reader with bookmarks like any other. In the night of July 10 its group changed three times. After the first two changes it went on at the right offsets. After the third it was given bookmarks from June 1. The slides show two of its partitions [[26]](#r26):

| Partition | Right bookmark | Bookmark it was given | Was that still in the log? | What followed |
|---|---:|---:|---|---|
| `some-log_event`, 13 | 9,581,223 | 6,811,737 | no | "out of range", on at the end: nothing repeated |
| `crt-event`, 12, the deployments | 11,464 | 9,539 | yes, everything from 0 on | 11,464 - 9,539 = 1,925 old events were copied again (**calc**) |

**The first suspicion was wrong.** Such a jump often means that a server without the newest records had taken over a partition. The team looked, and no such takeover had happened in that time.

**The cause.** Bookmarks lie in a log of their own, `__consumer_offsets`, and the server that's responsible keeps the newest one for each group in memory. When another server took over this job, it read the log from the front to fill its memory. A change of the format of these records had brought in a bug, and the loading stopped early, shortly after it had met the bookmarks of June 1. The newer ones stood behind them.

![The log of the bookmarks has six entries. The first, 9,539, is of June 1, the last, 11,464, is of July 10. Only the first is loaded into memory before the loading stops. The mirror program asks for its bookmark, starts there and reads again, and the deployment mails go out again](./figures/linkedin.svg)
*Figure 18: A table made from half a log is an old table. The number of entries is only drawn, the report doesn't give it.*

**Why two protections didn't help.** The copying program was set to `latest`, which should rule out repeats. For the first partition it did. But `latest` only counts if the bookmark points at nothing, and 9,539 was still valid. Records were kept for four days, so an offset of June 1 should have been gone. The topic with the deployments had so few events that its file never filled up, and at that time the age of a file was the time of its last change. An old record in a file that's still being written didn't count as old.

**What was changed.** The bug was fixed. For the age of records the report names two proposals for Kafka, KIP-32 and KIP-33, as being worked on in 2016. As signs for an alarm it names a jump of the lag, and much more traffic out of a cluster without more traffic into it.

**What it teaches.** A program that acts on the world must expect old events again, whatever the settings say. The offset doesn't help it here: a copied record gets a new one in the second cluster. The mail program needs an ID that the event brings along.

In the harbor: a new keeper of the bookmarks reads the old list only halfway, and hands Dr. Amadi the bookmark of last month.

<a id="rc-22"></a>
## `RC-22` The New York Times' Monolog, 2017
<!-- Real Cases |  | Why a newspaper keeps every article since 1851 in one partition -->
**The problem.** The website, the apps, the search and the recommendations of the New York Times all need the published articles. They fetched them from several systems, each with its own interface and names for its fields. New articles were easy to get. Old ones weren't, and the search needs all of them whenever its index gets a new form [[27]](#r27).

**What they built.** One topic in Kafka, called the Monolog, which contains everything published since 1851 and never deletes. Its retention is "forever". Whoever needs everything starts at 1851. A service that shows the latest articles goes back a few hours at each start and keeps its list in memory.

```mermaid
flowchart TB
    C["editors' systems"] --> G["gateway<br/>checks the format"]
    G --> M["Monolog<br/>1 partition, since 1851"]
    M --> L["lists by author<br/>and section"]
    M --> D["Denormalizer<br/>bundles article and images"]
    D --> P["second log<br/>many partitions"]
    P --> E["search index"]
```
*Figure 19: The first log has the order, the second has the speed.*

**The decision that surprises: one partition.** An image is published before the article that shows it, and a reader must meet them in this order. Across partitions nobody could promise that. One partition has to fit on one disk, and all the text was less than 100 GB. At this page's 10 MB/s, reading it all takes 100,000 / 10 = 10,000 s = 2.8 hours (**calc**, their own time isn't given).

**What it cost.** One partition means one reader for each group. So a program reads the Monolog and writes a second log in which each article stands together with its images. There the order of different articles no longer matters, it can have many partitions, and filling a new search index goes fast. During such a replay they switch off the copies of the index, and switch them on again before it goes live.

When the article appeared, in September 2017, the system was in production, and a good number of systems still had to be moved.

In the harbor: all ships write into one book, because it matters who came first. And next to it lies a second set of books, sorted by ship, for those who are in a hurry.

Sources: [[25]](#r25)[[26]](#r26)[[27]](#r27)

# Build your own
The logbook of the Aurora in Python, with nothing but the standard library. Five steps, then line 821. Make an empty folder, and save each program there under the name that stands in the command below it (`step1.py`, `step2.py`, later `break1.py` and `ex1.py`), because the later ones use the earlier ones. Python 3.9 or newer is enough. Then type the command in a terminal in this folder, without the `$`.

<a id="by-23"></a>
## `BY-23` Logbook in Five Steps
<!-- Build Your Own | Python, no installation | A file that grows, bookmarks, a crash, a table and two ships -->
**Step 1: the book.** A line is stored as its number, the length of its text, and the text. New lines go to the end of the file.

```python
# Step 1: a log is a file that grows at its end. Every line gets the next number, and no line is ever changed.
import os, struct, tempfile
HEAD = struct.Struct(">QI")                        # the number of the line (8 bytes), the length of its text (4 bytes)

class Log:
    def __init__(self, path, first=0):
        self.path, self.next, end = path, first, 0
        open(path, "ab").close()
        for number, text, end in self.scan():      # read once to find out where the book ends
            self.next = number + 1
        os.truncate(path, end)                     # half a line at the end, left by a crash, goes away

    def scan(self, position=0):                    # gives number, text and the position behind the line
        with open(self.path, "rb") as f:
            f.seek(position)
            while len(head := f.read(HEAD.size)) == HEAD.size:
                number, length = HEAD.unpack(head)
                text = f.read(length)
                if len(text) < length:
                    return
                position += HEAD.size + length
                yield number, text.decode(), position

    def append(self, text):
        data = text.encode()
        with open(self.path, "ab") as f:           # "a" = append: the file can only grow at its end
            f.write(HEAD.pack(self.next, len(data)) + data)
        self.next += 1
        return self.next - 1

EVENTS = {812: "port left Bergen", 813: "crew Maja fever", 814: "fuel +40", 817: "fuel -6", 819: "port back in Bergen",
          821: "crew M~~~ ~~~~~", 825: "fuel -7", 830: "crew Maja well", 833: "storm 9", 838: "fuel -8",
          845: "crew Mikkel broken-arm", 849: "fuel -5", 851: "port back in Bergen"}

def week():                                        # 40 lines, eight a day from Monday to Friday
    return [EVENTS.get(number, "watch all quiet") for number in range(812, 852)]

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        book = Log(folder + "/812.log", first=812)
        for text in week()[:3]:
            print("Osman writes line", book.append(text), "=", text)
        data = open(book.path, "rb").read()
        print("the file has", len(data), "bytes, and its last 20 are", data[-20:].hex(" "))
        again = Log(book.path)                     # another program opens the same file
        print("opened again, the next line will be", again.next)
```

```text
$ python3 step1.py
Osman writes line 812 = port left Bergen
Osman writes line 813 = crew Maja fever
Osman writes line 814 = fuel +40
the file has 75 bytes, and its last 20 are 00 00 00 00 00 00 03 2e 00 00 00 08 66 75 65 6c 20 2b 34 30
opened again, the next line will be 815
```

The last 20 bytes are line 814: `03 2e` is 814, `08` is the length, and the rest is `fuel +40`. A program that opens the file finds the next number by itself. Everything that this file will ever do is `append` and `scan`.

**Step 2: bookmarks and an index.** Reading from the front is slow in a long book, so every eighth line gets an entry in an index. And each reader gets a file with one number.

```python
# Step 2: three people read one book, each with a bookmark of their own. An index finds the place of a line.
import bisect, os, tempfile
from step1 import Log, week

def save(path, text):                              # a small file is replaced as a whole, or not at all
    with open(path + ".new", "w") as f:
        f.write(text)
    os.replace(path + ".new", path)

class Book(Log):
    EVERY = 8                                      # one entry in the index for every eighth line

    def __init__(self, path, first=0):
        super().__init__(path, first)
        self.index, position = [], 0
        for number, text, behind in self.scan():
            self.note(number, position)
            position = behind

    def note(self, number, position):
        if number % self.EVERY == 0:
            self.index.append((number, position))

    def append(self, text):
        self.note(self.next, os.path.getsize(self.path))
        return super().append(text)

    def read(self, start, limit=500):
        place = bisect.bisect_right(self.index, (start, float("inf"))) - 1
        position = self.index[place][1] if place >= 0 else 0
        lines, self.passed = [], 0
        for number, text, _ in self.scan(position):
            if number < start:
                self.passed += 1                   # between the entry of the index and the line we want
            elif len(lines) < limit:
                lines.append((number, text))
            else:
                break
        return lines

class Bookmark:                                    # one number in one file: the next line this reader wants
    def __init__(self, folder, name, first):
        self.path, self.first = folder + "/" + name + ".bookmark", first

    def get(self):
        return int(open(self.path).read()) if os.path.exists(self.path) else self.first

    def put(self, number):
        save(self.path, str(number))

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        book, lines = Book(folder + "/812.log", 812), week()
        doctor, insurance = Bookmark(folder, "doctor", 812), Bookmark(folder, "insurance", 812)
        for day in range(5):
            for text in lines[day * 8:day * 8 + 8]:
                book.append(text)
            new = book.read(doctor.get())          # Dr. Amadi comes every evening
            print(["Mon", "Tue", "Wed", "Thu", "Fri"][day], "Dr. Amadi reads", new[0][0], "to", new[-1][0], end="")
            doctor.put(new[-1][0] + 1)
            print(", the insurance's bookmark is at", insurance.get())
        size = os.path.getsize(book.path)
        new = book.read(insurance.get())           # Mr. Pereira comes on Friday
        insurance.put(new[-1][0] + 1)
        print("Fri Mr. Pereira reads", new[0][0], "to", new[-1][0], "and finds", [line for line in new if "storm" in line[1]])
        print("bytes of the book before and after his visit:", size, os.path.getsize(book.path))
        print("line 845:", book.read(845, 1), "with", book.passed, "lines passed instead of", 845 - 812)
```

```text
$ python3 step2.py
Mon Dr. Amadi reads 812 to 819, the insurance's bookmark is at 812
Tue Dr. Amadi reads 820 to 827, the insurance's bookmark is at 812
Wed Dr. Amadi reads 828 to 835, the insurance's bookmark is at 812
Thu Dr. Amadi reads 836 to 843, the insurance's bookmark is at 812
Fri Dr. Amadi reads 844 to 851, the insurance's bookmark is at 812
Fri Mr. Pereira reads 812 to 851 and finds [(833, 'storm 9')]
bytes of the book before and after his visit: 1048 1048
line 845: [(845, 'crew Mikkel broken-arm')] with 5 lines passed instead of 33
```

Mr. Pereira comes once, on Friday, and finds the storm of Wednesday. His visit doesn't change a byte of the book. For line 845 the index leads to line 840, and only 5 lines are passed over.

**Step 3: the telephone rings.** Solveig's program ends in the middle of line 814, once with sum and bookmark in two files, once in one.

```python
# Step 3: Solveig adds up the fuel. Her telephone rings at line 814, between her sum and her bookmark.
# apart: sum and bookmark are two files. together: one file holds both.
import json, os, subprocess, sys, tempfile
from step1 import week
from step2 import Book, Bookmark, save

def load(folder):
    path = folder + "/fuel.json"                   # 60 tons were on board when this book began
    return json.load(open(path)) if os.path.exists(path) else {"fuel": 60, "next": 812}

def owner(folder, together, rings):
    book, bookmark = Book(folder + "/812.log"), Bookmark(folder, "owner", 812)
    note = load(folder)
    for number, text in book.read(note["next"] if together else bookmark.get()):
        if text.startswith("fuel"):
            note["fuel"] += int(text.split()[1])
        note["next"] = number + 1
        save(folder + "/fuel.json", json.dumps(note))
        if number == 814 and rings:
            print("  line 814 is in the sum, the telephone rings:", note["fuel"], "tons", flush=True)
            os._exit(1)                            # the program is gone, without a word
        if not together:
            bookmark.put(number + 1)

if __name__ == "__main__":
    if len(sys.argv) == 4:
        owner(sys.argv[1], sys.argv[2] == "together", sys.argv[3] == "rings")
        sys.exit()
    for way in ("apart", "together"):
        with tempfile.TemporaryDirectory() as folder:
            book = Book(folder + "/812.log", 812)
            for text in week()[:8]:                # Monday, lines 812 to 819
                book.append(text)
            print(way, flush=True)
            for telephone in ("rings", "silent"):
                subprocess.run([sys.executable, __file__, folder, way, telephone])
            print("  the second visit ends with", load(folder)["fuel"], "tons. Right is 60 + 40 - 6 = 94")
```

```text
$ python3 step3.py
apart
  line 814 is in the sum, the telephone rings: 100 tons
  the second visit ends with 134 tons. Right is 60 + 40 - 6 = 94
together
  line 814 is in the sum, the telephone rings: 100 tons
  the second visit ends with 94 tons. Right is 60 + 40 - 6 = 94
```

`save` writes a new file and then puts it in the place of the old one, so another program sees the old note or the new one, never half of each. That protects against a program that dies. Against a power cut the file would also have to be forced onto the disk (`fsync`), see [Write-Ahead Log](../../../data-storage/engine-internals/write-ahead-log/README.md).

**Step 4: a table from the book.** Who is ill? The word `well` takes a name off the list, as a tombstone does.

```python
# Step 4: a table made from the book. The new clerk starts at the first line and gets the same table as everybody else.
import json, tempfile
from step1 import week
from step2 import Book

def fold(table, lines):                            # the sick list: who has what. "well" takes a name off it
    for number, text in lines:
        kind, *words = text.split()
        if kind == "crew" and "~" not in text:
            who, what = words
            if what == "well":
                table["sick"].pop(who, None)
            else:
                table["sick"][who] = what
        table["next"] = number + 1
    return table

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        book, evening = Book(folder + "/812.log", 812), {"sick": {}, "next": 812}
        for day in range(5):
            for text in week()[day * 8:day * 8 + 8]:
                book.append(text)
            evening = fold(evening, book.read(evening["next"]))
            print(["Mon", "Tue", "Wed", "Thu", "Fri"][day], "the sick list", evening)
            if day == 2:
                photograph = json.dumps(evening)   # list and line number together
        clerk = fold({"sick": {}, "next": 812}, book.read(812))
        print("the new clerk, from line 812:", clerk)
        rest = fold(json.loads(photograph), book.read(json.loads(photograph)["next"]))
        print("Wednesday's list and the lines after it:", rest)
        assert clerk == rest == evening
        tuesday = [line for line in book.read(820) if line[0] < 828]
        print("Tuesday's lines alone, Monday's are gone:", fold({"sick": {}, "next": 820}, tuesday))
        storms = [number for number, text in book.read(812) if text.startswith("storm")]
        print("a question nobody had asked before, the storms:", storms)
```

```text
$ python3 step4.py
Mon the sick list {'sick': {'Maja': 'fever'}, 'next': 820}
Tue the sick list {'sick': {'Maja': 'fever'}, 'next': 828}
Wed the sick list {'sick': {}, 'next': 836}
Thu the sick list {'sick': {}, 'next': 844}
Fri the sick list {'sick': {'Mikkel': 'broken-arm'}, 'next': 852}
the new clerk, from line 812: {'sick': {'Mikkel': 'broken-arm'}, 'next': 852}
Wednesday's list and the lines after it: {'sick': {'Mikkel': 'broken-arm'}, 'next': 852}
Tuesday's lines alone, Monday's are gone: {'sick': {}, 'next': 828}
a question nobody had asked before, the storms: [833]
```

Three ways lead to the same list: keeping it up to date every evening, reading everything from the start, and taking Wednesday's list with its number and reading on. The line about Tuesday shows what doesn't work. If Monday's lines are gone and nobody has kept a list, Maja's fever is unknown, and no error says so. (This program leaves out line 821. What to do with it comes below.)

**Step 5: two ships.** The name of the ship decides which book a line goes into.

```python
# Step 5: two ships, two books. The name of the ship decides which book, so each ship keeps its order.
import tempfile, zlib
from step2 import Book

class Topic:
    def __init__(self, folder, partitions):
        self.books = [Book("%s/%d.log" % (folder, p)) for p in range(partitions)]

    def append(self, key, text):
        p = zlib.crc32(key.encode()) % len(self.books)       # the same key always gives the same book
        return p, self.books[p].append(key + ": " + text)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        topic = Topic(folder, 2)
        for key, text in [("Borealis", "our engine is broken"), ("Aurora", "we come and help"), ("Aurora", "we tow the Borealis"),
                          ("Borealis", "we are being towed"), ("Aurora", "both ships are in Bergen")]:
            print("written: book %d, line %d" % topic.append(key, text), "|", key + ":", text)
        for p, book in enumerate(topic.books):               # one reader takes one book after the other
            for number, text in book.read(0):
                print("   read: book %d, line %d |" % (p, number), text)
        for readers in (1, 2, 3):
            share = [[p for p in range(2) if p % readers == r] for r in range(readers)]
            print("readers:", readers, "their books:", share)
```

```text
$ python3 step5.py
written: book 0, line 0 | Borealis: our engine is broken
written: book 1, line 0 | Aurora: we come and help
written: book 1, line 1 | Aurora: we tow the Borealis
written: book 0, line 1 | Borealis: we are being towed
written: book 1, line 2 | Aurora: both ships are in Bergen
   read: book 0, line 0 | Borealis: our engine is broken
   read: book 0, line 1 | Borealis: we are being towed
   read: book 1, line 0 | Aurora: we come and help
   read: book 1, line 1 | Aurora: we tow the Borealis
   read: book 1, line 2 | Aurora: both ships are in Bergen
readers: 1 their books: [[0, 1]]
readers: 2 their books: [[0], [1]]
readers: 3 their books: [[0], [1], []]
```

Every ship's story is in order. But the reader learns that the Borealis is being towed before anybody has come to help. If the order between the two matters, both ships need the same key. And the third reader has an empty list of books.

<a id="by-24"></a>
## `BY-24` Break It
<!-- Build Your Own |  | Line 821, first without and then with a separate sheet -->
```python
# Break it: line 821 can't be read. stop: Dr. Amadi waits in front of it. sheet: she copies it onto a sheet and goes on.
import sys, tempfile
from step1 import week
from step2 import Book, Bookmark

def note(sick, seen, number, text):                          # one line about one person
    who, what = text.split()[1:]                             # raises an error if a word is missing
    if "~" in text:
        raise ValueError("line %d can't be read: %s" % (number, text))
    if number > seen.get(who, 0):                            # an older line never overwrites a newer one
        sick[who], seen[who] = what, number

def visit(book, bookmark, sick, seen, sheet, way):
    for number, text in book.read(bookmark.get()):
        try:
            if text.startswith("crew"):
                note(sick, seen, number, text)
        except ValueError as error:
            if way == "stop":
                return str(error)
            sheet.append((number, text))
        bookmark.put(number + 1)
    return "reads to the end"

if __name__ == "__main__":
    way = sys.argv[1] if len(sys.argv) > 1 else "stop"
    with tempfile.TemporaryDirectory() as folder:
        book, bookmark = Book(folder + "/812.log", 812), Bookmark(folder, "doctor", 812)
        sick, seen, sheet = {}, {}, []
        for day in range(5):
            for text in week()[day * 8:day * 8 + 8]:
                book.append(text)
            result = visit(book, bookmark, sick, seen, sheet, way)
            waiting = max(0, book.next - bookmark.get() - 1) if way == "stop" else 0
            print(["Mon", "Tue", "Wed", "Thu", "Fri"][day], result + ".", waiting, "lines wait behind it. She knows:", sick)
        for number, text in sheet:
            print("on the sheet:", number, text)
            note(sick, seen, number, "crew Maja worse")      # Osman remembers what he wrote
            print("repaired on Friday, and still:", sick)
```

Without the sheet:

```text
$ python3 break1.py stop
Mon reads to the end. 0 lines wait behind it. She knows: {'Maja': 'fever'}
Tue line 821 can't be read: crew M~~~ ~~~~~. 6 lines wait behind it. She knows: {'Maja': 'fever'}
Wed line 821 can't be read: crew M~~~ ~~~~~. 14 lines wait behind it. She knows: {'Maja': 'fever'}
Thu line 821 can't be read: crew M~~~ ~~~~~. 22 lines wait behind it. She knows: {'Maja': 'fever'}
Fri line 821 can't be read: crew M~~~ ~~~~~. 30 lines wait behind it. She knows: {'Maja': 'fever'}
```

On Friday 30 lines wait, and Dr. Amadi doesn't know about the broken arm. She also still believes that Maja has a fever. The book is in perfect order, and all other readers are done.

With the sheet:

```text
$ python3 break1.py sheet
Mon reads to the end. 0 lines wait behind it. She knows: {'Maja': 'fever'}
Tue reads to the end. 0 lines wait behind it. She knows: {'Maja': 'fever'}
Wed reads to the end. 0 lines wait behind it. She knows: {'Maja': 'well'}
Thu reads to the end. 0 lines wait behind it. She knows: {'Maja': 'well'}
Fri reads to the end. 0 lines wait behind it. She knows: {'Maja': 'well', 'Mikkel': 'broken-arm'}
on the sheet: 821 crew M~~~ ~~~~~
repaired on Friday, and still: {'Maja': 'well', 'Mikkel': 'broken-arm'}
```

The last line is the interesting one. The repaired line 821 says "worse", and Maja stays well, because the program remembers that it has already used line 830 for her. That's right for a list in which the newest word counts, and would be wrong for a sum of fuel ([`LI-16`](#li-16)). Take out the check `number > seen.get(who, 0)`, and the late line wins. The sheet lives only in memory here. A real one has to be stored before the bookmark moves.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Retention, replay time and four helpers with one bookmark -->
**1. (easy)** The oldest line that's left is 852, the last one is 931. Two readers come back, one with the bookmark 900 and one with 815. Where does each go on, with `earliest`, `latest` and `none`, and how many lines does it never see?

<details><summary>Answer</summary>

```python
# Exercise 1: the owner was away for two weeks, and the oldest lines are gone. Where does her program go on?
class Gone(Exception):
    pass

def start(bookmark, oldest, end, policy):          # the first line this reader gets, and how many it never sees
    if oldest <= bookmark <= end:
        return bookmark, 0
    if policy == "none":
        raise Gone("line %d is gone, the book has %d to %d" % (bookmark, oldest, end - 1))
    new = {"earliest": oldest, "latest": end}[policy]
    return new, max(0, new - bookmark)

if __name__ == "__main__":
    for bookmark in (900, 815):
        for policy in ("earliest", "latest", "none"):
            try:
                print("bookmark %d, %-8s: goes on at %d, never sees %d lines" % ((bookmark, policy) + start(bookmark, 852, 932, policy)))
            except Gone as error:
                print("bookmark %d, %-8s: stops, %s" % (bookmark, policy, error))
    assert start(815, 852, 932, "earliest") == (852, 37) and start(815, 852, 932, "latest") == (932, 117)
```

```text
$ python3 ex1.py
bookmark 900, earliest: goes on at 900, never sees 0 lines
bookmark 900, latest  : goes on at 900, never sees 0 lines
bookmark 900, none    : goes on at 900, never sees 0 lines
bookmark 815, earliest: goes on at 852, never sees 37 lines
bookmark 815, latest  : goes on at 932, never sees 117 lines
bookmark 815, none    : stops, line 815 is gone, the book has 852 to 931
```

The setting doesn't matter at all while the bookmark points into the book. That's why it goes unnoticed for years. For the second reader 37 lines are lost for certain, 852 - 815. `latest` adds the 80 that are still there.

</details>

**2. (medium)** 100,000 old lines lie on the shelf, and the ships write 100 new ones an hour. How long does a new clerk need who reads 100, 110, 200 or 1,100 lines an hour?

<details><summary>Answer</summary>

```python
# Exercise 2: how long does a new clerk need for old books, while the ship goes on writing?
def hours(old, reads, writes):                     # lines, lines an hour, lines an hour
    return None if reads <= writes else old / (reads - writes)

if __name__ == "__main__":
    old, writes = 100_000, 100
    for reads in (100, 110, 200, 1100):
        t = hours(old, reads, writes)
        print("%5d lines an hour:" % reads, "never" if t is None else "%6.0f hours, and %d lines were read" % (t, reads * t))
        if t:                                      # everything written until then has been read
            assert abs(reads * t - (old + writes * t)) < 1e-6
```

```text
$ python3 ex2.py
  100 lines an hour: never
  110 lines an hour:  10000 hours, and 1100000 lines were read
  200 lines an hour:   1000 hours, and 200000 lines were read
 1100 lines an hour:    100 hours, and 110000 lines were read
```

At 110 lines an hour the clerk is faster than the ships and still needs 10,000 hours, more than a year. In that time they read 1,100,000 lines, eleven times the old shelf. If old books are thrown away meanwhile, that's no problem for a clerk who's faster than the ships: the end that's thrown away moves at the speed of the ships too.

</details>

**3. (hard)** Four helpers work on lines at the same time, and they finish in the order 813, 815, 812, 814. Someone also reports 812 twice. How far may the bookmark move after each report?

<details><summary>Answer</summary>

```python
# Exercise 3: four helpers work on lines at the same time. How far may the bookmark move?
class Window:
    def __init__(self, bookmark):
        self.bookmark, self.done = bookmark, set()

    def finish(self, number):
        if number >= self.bookmark:                # an old line that's reported twice changes nothing
            self.done.add(number)
        while self.bookmark in self.done:          # move over finished lines, and stop at the first open one
            self.done.remove(self.bookmark)
            self.bookmark += 1
        return self.bookmark

if __name__ == "__main__":
    window = Window(812)
    for number in (813, 815, 812, 812, 814):
        print("line %d is finished: the bookmark is at %d, finished behind it: %s" % (number, window.finish(number), sorted(window.done)))
    assert window.bookmark == 816 and not window.done
```

```text
$ python3 ex3.py
line 813 is finished: the bookmark is at 812, finished behind it: [813]
line 815 is finished: the bookmark is at 812, finished behind it: [813, 815]
line 812 is finished: the bookmark is at 814, finished behind it: [815]
line 812 is finished: the bookmark is at 814, finished behind it: [815]
line 814 is finished: the bookmark is at 816, finished behind it: []
```

After two finished lines the bookmark hasn't moved, because 812 is open. If everything stops now, 813 and 815 are done again. That's the price of working side by side in a log: the bookmark waits for the slowest. And if 812 never finishes, the list of finished lines grows without end, so a real program stops taking new lines at some limit.

</details>

The page's other programs print the tables of Level 2 and 3: `readers.py`, `replay.py`, `overtaken.py`, `timeline.py`, `wire.py` and `sums.py`.

# Reference
For looking things up: common mistakes, words and sources.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference |  | Nine sentences that sound right -->
| Often said | Better |
|---|---|
| "A message is deleted when everybody has read it" | The clock deletes it, read or not. The log doesn't know who has read what |
| "Kept for 7 days means gone after 7 days" | At least 7 days. Whole files are deleted, when their newest record is old enough |
| "More readers make it faster" | Only in steps, up to the number of partitions. 33 to 63 readers on 64 partitions leave somebody with two |
| "We can always replay" | Back to the oldest record that's left, and only if the reader is faster than the writers |
| "A replay is harmless" | It sends mails again, fills disks and slows other readers down, unless it's kept apart |
| "The offset tells me what happened first" | Inside one partition. Between two partitions it says nothing |
| "The reader would tell us if it missed something" | With `earliest` and `latest` it goes on without an error |
| "`latest` means that nothing comes twice" | It only counts if there's no valid bookmark. An old bookmark that still points into the log repeats everything behind it |
| "A log is a faster queue" | It's another agreement: order and a second reading, but no confirmation for a single record |

<a id="rf-27"></a>
## `RF-27` Glossary
<!-- Reference |  | The other words of this page, besides those of Level 1 -->
| Term | Meaning | On the ship |
|---|---|---|
| Topic | several partitions under one name | all logbooks of the harbor |
| Key | the part of a record that decides about its partition | the name of the ship |
| Consumer group | readers who share the partitions and one set of bookmarks | a team with one bookmark for each book |
| Commit | to save the number of the next record | moving the bookmark |
| Lag | end of the log minus the reader's offset | unread lines |
| Batch | records with one common head | |
| Segment | one file of a partition, named after its first offset | book 812 |
| Tombstone | a record with a key and no value: remove this key | "Maja is well" |
| Compaction | throwing away older records of the same key | |
| Dead-letter topic | the place for records that somebody has to look at | the separate sheet |
| Share group | readers who confirm single records | |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Apache Kafka 4.4 documentation, Design [link](https://kafka.apache.org/44/design/design/) | `read` |
| <a id="r2"></a>2 | RabbitMQ 4.4 documentation, Quorum Queues, memory per message [link](https://www.rabbitmq.com/docs/quorum-queues) | `read` |
| <a id="r3"></a>3 | Apache Kafka 4.4.0, `KafkaConsumer.java`, "Storing Offsets Outside Kafka" [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/clients/consumer/KafkaConsumer.java) | `read` |
| <a id="r4"></a>4 | Apache Kafka 4.4 documentation, Consumer Configs [link](https://kafka.apache.org/44/configuration/consumer-configs/) | `read` |
| <a id="r5"></a>5 | Apache Kafka 4.4 documentation, Basic Kafka Operations, managing consumer groups and quotas [link](https://kafka.apache.org/44/operations/basic-kafka-operations/) | `read` |
| <a id="r6"></a>6 | Kreps, "The Log: What every software engineer should know about real-time data's unifying abstraction", LinkedIn Engineering, 2013, archived copy [link](https://web.archive.org/web/2020/https://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying) | `read` |
| <a id="r7"></a>7 | Amazon SQS Developer Guide, Message quotas, message timer, read in December 2026 [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html) | `read` |
| <a id="r8"></a>8 | Apache Kafka 3.9.0 Release Announcement, 6 November 2024 [link](https://kafka.apache.org/blog/2024/11/06/apache-kafka-3.9.0-release-announcement/) | `read` |
| <a id="r9"></a>9 | Apache Kafka 4.4 documentation, Broker Configs [link](https://kafka.apache.org/44/configuration/broker-configs/) | `read` |
| <a id="r10"></a>10 | Amazon Kinesis Data Streams Developer Guide, Quotas and limits, read in December 2026 [link](https://docs.aws.amazon.com/streams/latest/dev/service-sizes-and-limits.html) | `read` |
| <a id="r11"></a>11 | Amazon Kinesis Data Streams Developer Guide, Data retention period [link](https://docs.aws.amazon.com/streams/latest/dev/kinesis-extended-retention.html) | `read` |
| <a id="r12"></a>12 | Redpanda documentation, How Redpanda Works [link](https://docs.redpanda.com/current/get-started/architecture/) | `read` |
| <a id="r13"></a>13 | Redis documentation, Redis Streams [link](https://redis.io/docs/latest/develop/data-types/streams/) | `read` |
| <a id="r14"></a>14 | Apache Kafka 4.4 documentation, Message Format [link](https://kafka.apache.org/44/implementation/message-format/) | `read` |
| <a id="r15"></a>15 | Apache Kafka 4.4.0, `OffsetCommitRequest.json` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/resources/common/message/OffsetCommitRequest.json) | `read` |
| <a id="r16"></a>16 | Kreps, Narkhede, Rao, "Kafka: a Distributed Messaging System for Log Processing", *NetDB* 2011 [link](https://notes.stephenholiday.com/Kafka.pdf) | `read` |
| <a id="r17"></a>17 | Apache Kafka 4.4 documentation, Kafka Connect Configs, `errors.tolerance` [link](https://kafka.apache.org/44/configuration/kafka-connect-configs/) | `read` |
| <a id="r18"></a>18 | Apache Kafka 4.4.0, `ConsumerCoordinator.java` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/clients/consumer/internals/ConsumerCoordinator.java) | `read` |
| <a id="r19"></a>19 | Apache Kafka 4.4.0, `FetchCollector.java` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/clients/consumer/internals/FetchCollector.java) | `read` |
| <a id="r20"></a>20 | Apache Kafka 4.4 documentation, Group Configs [link](https://kafka.apache.org/44/configuration/group-configs/) | `read` |
| <a id="r21"></a>21 | KIP-932: Queues for Kafka [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-932%3A+Queues+for+Kafka) | `read` |
| <a id="r22"></a>22 | Apache Kafka 4.2.0 Release Announcement, 17 February 2026 [link](https://kafka.apache.org/blog/2026/02/17/apache-kafka-4.2.0-release-announcement/) | `read` |
| <a id="r23"></a>23 | Apache Kafka 4.0.0 Release Announcement, 18 March 2025 [link](https://kafka.apache.org/blog/2025/03/18/apache-kafka-4.0.0-release-announcement/) | `read` |
| <a id="r24"></a>24 | Apache Kafka 4.4.0 Release Announcement, 22 October 2026, KIP-1191 [link](https://kafka.apache.org/blog/2026/10/22/apache-kafka-4.4.0-release-announcement/) | `read` |
| <a id="r25"></a>25 | Koshy, "Kafkaesque Days at LinkedIn, Part 1", LinkedIn Engineering, May 24, 2016 [link](https://engineering.linkedin.com/blog/2016/05/kafkaesque-days-at-linkedin--part-1) | `read` |
| <a id="r26"></a>26 | Koshy, "Kafkaesque days at LinkedIn in 2015", slides, Kafka Summit 2016 [link](https://www.slideshare.net/jjkoshy/kafkaesque-days-at-linked-in-in-2015) | `read` |
| <a id="r27"></a>27 | Svingen, "Publishing with Apache Kafka at The New York Times", Confluent, September 6, 2017 [link](https://www.confluent.io/blog/publishing-apache-kafka-new-york-times/) | `read` |
