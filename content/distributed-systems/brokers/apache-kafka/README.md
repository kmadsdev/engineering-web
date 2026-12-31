<!-- AD-08.90 | deep | L -->
# Apache Kafka
`AD-08.90` [Distributed Systems](../../README.md) › Messaging › Brokers · about 86 minutes

Kafka is a program that takes in events, such as clicks, orders or measurements, writes them down in the order in which they come, and lets any number of other programs read them. A handful of ordinary servers move hundreds of megabytes a second that way. After this page you can say why it's so fast, size a cluster, read its requests byte by byte, and you know which reader can slow everybody down.

**Needs**: [Log-Based Streaming](../../messaging-models/log-based-streaming/README.md), [Page Cache](../../../operating-systems-virtualization/input-output/page-cache/README.md). **Leads to**: [In-Sync Replicas & the High Watermark](../../log-internals/in-sync-replicas-the-high-watermark/README.md), [Log Segments & Offsets](../../log-internals/log-segments-offsets/README.md), [Consumer Groups](../../messaging-models/consumer-groups/README.md), [Design a Message Broker (Kafka)](../../../system-design/hard-system-problems/design-a-message-broker/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Sixty-Four Watch Posts</a></td><td>Why three telephones lose 84 birds out of 85</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">An Envelope Instead of a Call</a></td><td>What changes when nobody calls, nobody copies out and nobody delivers</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">October from the Cellar</a></td><td>How one reader who asks for old birds keeps everybody else waiting</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Bird Station to Cluster</a></td><td>The same people as programs, and the words of this page</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 19 minutes</td></tr>
    <!-- Cluster -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Cluster</h3>
    <h8>Who does what</h8></td>
    <td nowrap><code>CL-05</code></td><td><a href="#cl-05">Brokers, Leaders & Controllers</a></td><td>What a broker, a leader, a follower and a controller each decide</td></tr>
    <tr><td nowrap><code>CL-06</code></td><td><a href="#cl-06">Producer Code & Settings</a></td><td>The few lines that every producer needs, and the one accident that nobody sees</td></tr>
    <tr><td nowrap><code>CL-07</code></td><td><a href="#cl-07">Consumer Fetch Settings</a></td><td>How asking can be as fast as being called, and when to wait for more</td></tr>
    <tr><td nowrap><code>CL-08</code></td><td><a href="#cl-08">acks & min.insync.replicas</a></td><td>Three settings that decide whether a yes can be lost</td></tr>
    <!-- Capacity Planning -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Capacity Planning</h3>
    <h8>What it needs</h8></td>
    <td nowrap><code>CP-09</code></td><td><a href="#cp-09">Network Bandwidth</a></td><td>Why each click passes the port of a broker five times on its way out</td></tr>
    <tr><td nowrap><code>CP-10</code></td><td><a href="#cp-10">Disk & Retention</a></td><td>21 TB, and why the memory holds only the last hours</td></tr>
    <tr><td nowrap><code>CP-11</code></td><td><a href="#cp-11">Partition Count</a></td><td>From the slowest reader, not from the producers</td></tr>
    <tr><td nowrap><code>CP-12</code></td><td><a href="#cp-12">Cross-Zone Traffic</a></td><td>The line of the bill that's larger than anybody expected</td></tr>
    <!-- Choices -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Choices</h3>
    <h8>When to take it</h8></td>
    <td nowrap><code>CH-13</code></td><td><a href="#ch-13">Kafka or Something Else</a></td><td>When 116 orders a second don't need this machine</td></tr>
    <tr><td nowrap><code>CH-14</code></td><td><a href="#ch-14">Compatible Brokers & Managed Kafka</a></td><td>Three other ways to build the station behind the same counter</td></tr>
    <tr><td nowrap><code>CH-15</code></td><td><a href="#ch-15">Connect, Streams & Schema Registry</a></td><td>The tools around the broker, and what each of them saves you from writing</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 36 minutes</td></tr>
    <!-- Request Path -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Request Path</h3>
    <h8>From tap to reader</h8></td>
    <td nowrap><code>RP-16</code></td><td><a href="#rp-16">One Click in Slow Motion</a></td><td>Where 6.7 ms go, and why most of them are waiting on purpose</td></tr>
    <tr><td nowrap><code>RP-17</code></td><td><a href="#rp-17">Produce Request Bytes</a></td><td>What's written on the envelope, and which twelve bytes the broker adds</td></tr>
    <tr><td nowrap><code>RP-18</code></td><td><a href="#rp-18">Broker Threads & Purgatory</a></td><td>How eleven threads serve thousands of connections</td></tr>
    <tr><td nowrap><code>RP-19</code></td><td><a href="#rp-19">sendfile & TLS</a></td><td>How bytes reach the network without passing through the broker's program</td></tr>
    <!-- Performance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Performance</h3>
    <h8>What makes it fast</h8></td>
    <td nowrap><code>PE-20</code></td><td><a href="#pe-20">Batching Gain</a></td><td>How many clicks a second one connection carries, measured with batches of 1 to 1,000</td></tr>
    <tr><td nowrap><code>PE-21</code></td><td><a href="#pe-21">Real Batch Sizes</a></td><td>Why batches in production hold two clicks and not sixteen</td></tr>
    <tr><td nowrap><code>PE-22</code></td><td><a href="#pe-22">Replication Instead of fsync</a></td><td>Why Kafka trusts three machines more than one disk</td></tr>
    <!-- Operation -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Operation</h3>
    <h8>What operators meet</h8></td>
    <td nowrap><code>OP-23</code></td><td><a href="#op-23">Cold Reads</a></td><td>How one replay makes a third of the clients wait</td></tr>
    <tr><td nowrap><code>OP-24</code></td><td><a href="#op-24">Replica Rebuild & Throttles</a></td><td>The disk change after which every client was slow for hours</td></tr>
    <tr><td nowrap><code>OP-25</code></td><td><a href="#op-25">Broker Failure</a></td><td>Nine seconds for most clicks, thirty for some, and when the producers run full</td></tr>
    <tr><td nowrap><code>OP-26</code></td><td><a href="#op-26">Disk Exhaustion</a></td><td>Why a full disk stops a broker, and what to do before and after</td></tr>
    <tr><td nowrap><code>OP-27</code></td><td><a href="#op-27">Client Quotas</a></td><td>How one team is kept from using up the station for all</td></tr>
    <tr><td nowrap><code>OP-28</code></td><td><a href="#op-28">Broker Dashboard</a></td><td>Seven numbers that show a problem before the users do</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What happened to others</h8></td>
    <td nowrap><code>RC-29</code></td><td><a href="#rc-29">PagerDuty, 28 August 2025</a></td><td>What 4.2 million new producers an hour do inside a broker</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">Parse.ly's Kafkapocalypse, 2015</a></td><td>Brokers at the limit of their ports, and a failure that moved on to the next one</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">LinkedIn, 2011 to 2025</a></td><td>From a billion a day to 32 trillion, and why the inventor moved on</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 17 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A small broker</h8></td>
    <td nowrap><code>BY-32</code></td><td><a href="#by-32">Station in Seven Steps</a></td><td>From a file with numbers to a leader that dies</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Break It</a></td><td>Send the student, and see who waits</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Exercises</a></td><td>Four tasks with answers, from a sum to a new feature</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 4 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-35</code></td><td><a href="#rf-35">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Key Settings by Version</a></td><td>What changed between versions, and what this page would set</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Formulas</a></td><td>Seven sums that size a cluster</td></tr>
    <tr><td nowrap><code>RF-38</code></td><td><a href="#rf-38">Glossary</a></td><td>The words of this page with an everyday image</td></tr>
    <tr><td nowrap><code>RF-39</code></td><td><a href="#rf-39">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A coast in autumn. No computer needed.

<a id="id-01"></a>
## `ID-01` Sixty-Four Watch Posts
<!-- The Idea | A scene | Why three telephones lose 84 birds out of 85 -->
In autumn millions of birds fly south along the coast. Somebody wants to know how many, and so 64 watch posts stand in the dunes, each with one person and a pair of binoculars.

![Hundreds of gulls in the evening sky above a beach, with a large rock in the background](./figures/gulls.jpg)
*Figure 1: Try to count them. Now imagine a telephone call for each. Photo: Mike Baird from Morro Bay, USA, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Gulls_on_Morro_Strand_State_Beach.jpg). Scaled down.*

Ragnhild sits at post 17. In the first year the rule was simple: whoever sees a bird calls the station. There Jarle has three telephones, one pen and a thick book.

![Ragnhild calls for one gull. Jarle has three ringing telephones. A quarter of an hour later Ragnhild has seen 60 gulls and the line is busy. Jarle has 45 birds in his book, although 3,840 flew past](./figures/telephones.svg)
*Figure 2: Nobody is lazy here. The work around each bird is much larger than the bird.*

A call takes 20 seconds: ringing, hello, post 17, one gull, thank you, goodbye. So Jarle manages three birds a minute. On a great morning four birds a minute fly past each post, which makes 64 × 4 = 256. He writes down one bird in 85, and he believes that it's a quiet morning.

More telephones don't help, because Jarle still has one pen. Faster talking helps a little. What helps a lot is to ask what the 20 seconds are spent on: hardly any of it is the gull.

<a id="id-02"></a>
## `ID-02` An Envelope Instead of a Call
<!-- The Idea |  | What changes when nobody calls, nobody copies out and nobody delivers -->
In the second year Ragnhild makes a list. When it has 16 birds, or when the first bird on it is five minutes old, she puts it into an envelope, writes "16 birds" on the outside and gives it to the messenger.

![Ragnhild sends an envelope with 16 birds. Jarle stamps it with 5,440 and puts it into folder 17 as it is. Mr. Wendell asks for folder 17 from bird 5,440 on. In the evening Kerstin gets the same envelopes from bird 5,200 on](./figures/envelopes.svg)
*Figure 3: Four people, and each does very little. The numbers on the notes belong to the readers, not to Jarle.*

Look at what Jarle **doesn't** do any more:

- **He doesn't take a call for each bird.** One envelope, one movement of the hand, 16 birds. 64 posts send 16 envelopes a minute now, and a stamp takes him two seconds: 32 seconds of work in each minute.
- **He doesn't copy the list out.** He holds the envelope against the light: 16 lines, nothing torn. Which birds they are is none of his business. The last number was 5,439, so he stamps 5,440 on the outside, and he knows that the next envelope for folder 17 gets 5,456. What's inside stays as Ragnhild wrote it.
- **He doesn't look for a place.** Every envelope goes to the end of its folder.
- **He doesn't deliver, and he doesn't remember who has read what.** Three people want the birds. Mr. Wendell from the airport comes every few minutes, because a flock near the runway is dangerous. Kerstin studies the routes and comes in the evening. A newspaper prints a map of the day. Each of them comes when they have time, says "folder 17, from bird 5,200 on", gets the envelopes as they are, and notes the next number.

One more thing protects them from a fire. Two other stations, on the island and at the lighthouse, send somebody by who copies the new envelopes into a folder 17 of their own.

![Embla copies envelope 5,440 for the island. When she comes back and asks from 5,456 on, Jarle knows that the island has it. Then he tells Ragnhild that her envelope is safe](./figures/copies.svg)
*Figure 4: Nobody reports "copied". The next question says it. (Mr. Wendell in the picture before came at 8:10, a minute later.)*

Ragnhild gets her "thank you, it's safe" only when both copies are made. And no reader gets a bird before that, because one that only Jarle has could still burn.

All this has a price. Mr. Wendell learns of a gull up to five minutes later than by telephone. On a great morning it's four at most, because the envelope is full by then. On a quiet day he waits the whole five minutes for a single gull.

<a id="id-03"></a>
## `ID-03` October from the Cellar
<!-- The Idea |  | How one reader who asks for old birds keeps everybody else waiting -->
It's 2 November. The envelopes since yesterday lie on Jarle's table. Everything older is in the cellar, in boxes, one for each day.

![Tuva asks for all of October. Jarle goes down to the cellar and nobody is at the counter. Mr. Wendell waits, although his envelope lies on the table. At 9:40 a flock sits on the runway](./figures/cellar.svg)
*Figure 5: Tuva did nothing wrong, and the answer that Mr. Wendell needed was a step away.*

Tuva is a student, and what she wants is what the station is for. But the same person who hands envelopes over the table also walks to the cellar. While he's on the stairs, the shortest errand waits as long as the longest. The messenger with Ragnhild's next envelope stands there too, and so Ragnhild waits for her thank-you.

That night a truck takes the old boxes to a warehouse in the next town. Somebody else works there: Pim.

![The old boxes are in a warehouse now, and Pim fetches them for Tuva. Jarle stays at the counter and gives Mr. Wendell his envelope at once](./figures/helper.svg)
*Figure 6: Fetching October is as slow as before. It's only in nobody's way any more.*

It helps for what has been moved. A box that's still in his own cellar Jarle fetches himself, and then the counter is empty again.

There are other cures. Tuva could be told "one box an hour", and then the others would rarely meet her. Or she could go to one of the other stations, which has the same envelopes. Level 3 says what each of them brings, and what it doesn't.

<a id="id-04"></a>
## `ID-04` From Bird Station to Cluster
<!-- The Idea |  | The same people as programs, and the words of this page -->
A web shop has the same problem. Every tap in its app is a small event: customer 86 opened the page `/checkout`. On an ordinary day there are a billion of them. Three teams want them: one looks for fraud and is in a hurry, one feeds the search, one writes a report in the evening. And now and then somebody is Tuva: a new program that wants to read everything again from the oldest click on. While the disk fetches that, others wait.

![A collector sends a batch to broker 6, which keeps it in memory and writes it to disk later. Brokers 1 and 2 fetch copies. The programs fraud, search and report ask for new data, the program replay for the oldest, which is on the disk](./figures/computer.svg)
*Figure 7: The bird station as a computer. The arrows of the readers and of the copies point to broker 6, because they ask and it answers. Only `replay` needs the disk.*

| Word | At the coast | In plain words |
|---|---|---|
| **Record** | one bird on the list | one event, a few hundred bytes |
| **Batch** | the envelope | records that travel and are stored together |
| **Producer** | Ragnhild | a program that sends records |
| **Broker** | Jarle's station | a server that stores them and hands them out |
| **Cluster** | all stations of the coast | several brokers that work as one |
| **Partition** | folder 17 | one of the parts into which the stream is divided. New records go to its end |
| **Offset** | the stamp, 5,440 | the number of a record in its partition |
| **Consumer** | Mr. Wendell, Kerstin, the newspaper | a program that reads and remembers its own offset |
| **Replay** | Tuva | reading old records once more, often all of them |
| **Replica** | the folders 17 in the two other stations | a copy on another broker |
| **Page cache** | the table | the memory in which the computer keeps what it wrote or read lately. The disk is the cellar |

**Where the picture stops being true**

- Jarle hands out paper, and then it's gone from his table. A broker gives everybody a copy, and the original stays.
- The cellar holds only old things. In a broker, new data is written to the disk soon as well. The operating system does that, the program that runs a computer (Windows, macOS, Linux). It just keeps it in memory, too, so that recent data can be read without the disk.
- One minute at the coast is about one millisecond (a thousandth of a second) in the computer. The way of the messenger isn't drawn to that scale.
- A station has one Jarle at the counter. A broker has three, and each of them serves a third of the visitors.

**Where you've met it.** Probably today. LinkedIn, where Kafka was invented, reported 32 trillion records a day in 2025. The foundation that runs Wikipedia uses it too. On one of its clusters most of the records are requests to its web servers.

**In one breath**: Kafka is a set of servers that write events to the end of a file and let everybody read from there. It's fast because events travel in batches, because nobody rewrites a batch on the way, and because the readers keep track of themselves. What slows it down is somebody who asks for old data, if the one who has to fetch it is also the one at the counter.

How many stations does the coast need, what can each of them carry, and what does the whole thing cost? That's Level 2.

Sources: [[23]](#r23)[[30]](#r30)

# Level 2: How it works
The coast grows: a billion birds a day. One station can't be trusted with all of them, because a single fire would take everything. So there are six stations now, and each folder has its main place in one of them. In the web shop eight programs collect the clicks, and each of them sends to all 64 folders, the partitions.

Five more words first. A **topic** is a named stream, such as `clicks`, and it consists of partitions. The **leader** of a partition is the broker that accepts its new records. The brokers with the other copies are its **followers**. A **consumer group** is a team of readers that shares the partitions of a topic among its members, so that each record is read once by the team. `fraud` is such a group. A **zone** is a data center building (or a few of them) with its own power and network. And **p99** is the time that 99 of 100 requests stay below.

![Six brokers in three zones and three controllers. Broker 6 leads partition 17, brokers 1 and 2 hold its copies in the other zones. Producers and readers of partition 17 talk to broker 6](./figures/cluster.svg)
*Figure 8: Partition 17 lives in all three zones, and one broker leads it. Each of the 64 partitions has such a leader, and every broker leads 10 or 11 of them.*

One click takes this way:

1. A **collector**, the program that receives the taps of the app, asks any broker once: "who leads which partition of `clicks`?" It remembers the answer until something changes.
2. It computes the partition from the customer number, the **key**: `c86` belongs to partition 17. It puts the click into the open batch for 17.
3. After at most 5 ms (the setting `linger.ms`) the batch goes to broker 6, with all the other open batches for this broker.
4. Broker 6 checks that the batch isn't damaged, writes the next number on it and appends it to the file of partition 17.
5. Brokers 1 and 2 fetch it, just as readers do. When both have it, the collector gets its "yes".
6. `fraud`, `search` and `report` fetch it from broker 6 when they want, each from its own offset.

The **controllers** aren't on this way. They keep the list of who leads what, and choose a new leader when a broker fails.

## Reference cluster
| Parameter | Value | Origin |
|---|---|---|
| Events | clicks of the web shop, 1 KB each, 1 billion a day | set |
| Rate | 11,574/s = 11.6 MB/s on average, 116 MB/s in the yearly peak | calc, set |
| Topic `clicks` | 64 partitions, 3 copies, kept for 7 days | set |
| Producers | 8 collectors, each with an eighth of the clicks: 14,500/s at the peak | set, calc |
| Batches | at most 5 ms old (`linger.ms`) and 16,384 bytes large (`batch.size`): both defaults. 16 clicks fill one | set |
| Consumer groups | `fraud` (in a hurry), `search` (in larger lots), `report` (at 20:00, reads the whole day) | set |
| Replay of all partitions | 10 MB/s from each of the 64, so 640 MB/s | set |
| Brokers | 6, two in each of 3 zones, and 3 controllers | set |
| A broker | 64 GB of memory, about 50 GB of it as page cache. 4 hard disks of 2 TB, 150 MB/s each. A network port of 10 Gbit/s = 1,250 MB/s in each direction | set |
| Network, one way | 0.5 ms between a client and a broker, 0.3 ms between two brokers in different zones | set |
| Example | customer `c86` opens `/checkout` on Monday at 00:00:30: partition 17, offset 5,440 | set, calc |
| Version | Kafka 4.4 (October 2026). All defaults on this page are of that version, for the Java client | |

**set** is a value chosen for this page, **calc** is computed here by [`sums.py`](sums.py), **typ** is a usual order of magnitude.

Why 5,440 at 00:00:30? The topic was created on Monday at 00:00. One partition gets 1,000,000,000 / 86,400 / 64 = 180.8 clicks a second, and 5,440 / 180.8 = 30.1 s.

<a id="cl-05"></a>
## `CL-05` Brokers, Leaders & Controllers
<!-- Cluster | Who does what | What a broker, a leader, a follower and a controller each decide -->
Every folder has one station that stamps. If two stamped, there would be two birds with the number 5,440. That's why each partition has exactly one leader, and why the partitions are spread: 64 leaders on 6 brokers share the work.

| Part | What it does | What it doesn't do |
|---|---|---|
| **Leader** of a partition | gives out offsets, appends, answers producers and readers | it doesn't know whether a reader has understood anything |
| **Follower** | fetches from the leader in a loop and appends the same bytes | it doesn't talk to producers. Readers may use it, if that's switched on ([`CP-12`](#cp-12)) |
| **Controller**, three of them, one is active | keeps the metadata (topics, partitions, leaders) in a log of its own, and names a new leader | it never sees a click |
| **Client library** | finds the leader, builds batches, keeps the reader's place, tries again | |

- **Half of Kafka runs in your program.** The library decides about batches, partitions and retries. Two services on the same cluster can behave very differently, only because of their settings.
- **Copies are placed by zone** if each broker is told where it stands: `broker.rack=zone-b` in the settings of broker 6. A rack is a cabinet full of servers. The setting has its name from there, but you may write any place into it, here the zone. Without that line Kafka doesn't know about buildings, and two copies can end up in the same one.
- **ZooKeeper is gone.** That was a second program which had to run beside Kafka and kept the list of brokers and leaders. Old instructions still begin with starting it. Since 4.0 Kafka's own controllers do this work alone, and a cluster with ZooKeeper has to be converted with a 3.x version before it can go on [[8]](#r8). The three controllers agree by majority: a change counts when two of three have written it down. This way is named KRaft: [Broker Metadata Quorum](../../log-internals/broker-metadata-quorum/README.md).

Sources: [[1]](#r1)[[2]](#r2)[[5]](#r5)[[8]](#r8)

<a id="cl-06"></a>
## `CL-06` Producer Code & Settings
<!-- Cluster |  | The few lines that every producer needs, and the one accident that nobody sees -->
Ragnhild needs one table and one stack of envelopes for the whole autumn. A producer object is that table. It holds the open batches, the connections and a number by which the brokers know it.

```java
// once, when the program starts
Properties p = new Properties();
p.put("bootstrap.servers", "b1:9092,b2:9092,b6:9092");   // any three. They tell it about the others
// Kafka stores bytes. These two turn the text of key and value into bytes
p.put("key.serializer", "org.apache.kafka.common.serialization.StringSerializer");
p.put("value.serializer", "org.apache.kafka.common.serialization.StringSerializer");
p.put("compression.type", "zstd");                        // make batches smaller. The default is none
Producer<String, String> producer = new KafkaProducer<>(p);

// for each click
producer.send(new ProducerRecord<>("clicks", "c86", "{\"page\":\"/checkout\"}"),
              (where, error) -> { if (error != null) lost.increment(); });

// when the program ends: sends what's still in the open batches
producer.close();
```

- **`send` returns at once.** The click is then in the memory of your program and nowhere else. The part with the arrow `->` is a **callback**, a piece of your program that the library runs later, when the answer has come. Whoever leaves it out never learns that a click failed. If you don't know Java, that's all you need from this block.
- **A new producer for each request is the most expensive accident.** Every batch has one record, and every broker has to remember another producer. In [`RC-29`](#rc-29) that made alerts late for customers of PagerDuty.
- **`batch.size` (16,384 bytes) is an upper limit** and `linger.ms` is a longest wait. The first that's reached sends the batch.
- **`compression.type` makes a batch smaller before it's sent.** Compression replaces what repeats by a short reference. A single click hardly repeats itself, and sixteen clicks repeat the same field names sixteen times. So it works on whole batches, and larger ones shrink better. The broker unpacks such a batch once to check it, and then stores the packed bytes as they came [[1]](#r1). So compression costs the broker some processor time as well. In [exercise 3](#by-34) single clicks keep about 90 % of their size and sixteen together about 10 %. Those clicks are very much alike. Try it with your own.
- **The library sends again by itself.** If no answer comes, the batch may be stored and only the "yes" got lost. So it sends the same batch once more, with the same number. The broker knows the last five batches of each producer and throws a repeat away. This is the **idempotent producer**, on by default (`enable.idempotence`). It covers the library's own repeats. If your program calls `send` twice, or starts again and sends the click anew, there are two: [At-Least-Once Delivery](../../delivery-guarantees/at-least-once-delivery/README.md), [Exactly-Once Processing](../../delivery-guarantees/exactly-once-processing/README.md).
- **If the brokers are slower than the program**, the library collects up to 32 MB (`buffer.memory`). After that `send` stands still for up to 60 seconds and then fails. A web server whose `send` stands still doesn't answer its customers any more.

![A collector has open batches for the partitions 5, 11, 17 and 23. All four leave in one request to broker 6, which leads all of them](./figures/batches.svg)
*Figure 9: One batch for each partition, one request for each broker. When the oldest batch is due, the others for the same broker travel along.*

Sources: [[1]](#r1)[[3]](#r3)[[11]](#r11)[[15]](#r15)

<a id="cl-07"></a>
## `CL-07` Consumer Fetch Settings
<!-- Cluster |  | How asking can be as fast as being called, and when to wait for more -->
Mr. Wendell would like to be called when there's a new envelope. Kafka never calls. It allows something nearly as good: he may ask before the envelope is there and stay at the counter.

A **fetch** says: "partition 17, from 5,440 on, at least so many bytes, and wait at most so long." If there's nothing, the broker keeps the question and answers when a record comes. That's **[long polling](../../../apis-backend/push-streaming-styles/long-polling/README.md)**.

| Setting | Default | `fraud` | `search` |
|---|---|---|---|
| `fetch.min.bytes` | 1: answer with the first record | 1 | 1,000,000 |
| `fetch.max.wait.ms` | 500 ms | 500 | 500 |
| `max.partition.fetch.bytes` | 1 MiB from each partition in one answer | default | default |
| `max.poll.records` | 500 records handed to your code at once | 500 | 5,000 |

- **`fraud` gets a click as soon as the broker may show it.** An empty partition costs it two questions a second for each broker, not a thousand.
- **`search` waits for a megabyte** and gets fewer, larger answers. In quiet hours the half second is over first.
- **Why don't the brokers push?** Because a broker would have to know how fast each reader is. One that asks can't be flooded. It falls behind and catches up.

Which member of a group reads which partition: [Consumer Groups](../../messaging-models/consumer-groups/README.md). Where the bookmark is kept: [Log-Based Streaming](../../messaging-models/log-based-streaming/README.md).

Sources: [[1]](#r1)[[4]](#r4)

<a id="cl-08"></a>
## `CL-08` acks & min.insync.replicas
<!-- Cluster |  | Three settings that decide whether a yes can be lost -->
Ragnhild's thank-you can mean three things: the messenger has left, Jarle has it, or all copies are made. In Kafka it's named an acknowledgment, and `acks` says which one the producer waits for.

| Setting of the producer | "Yes" means | What a dead leader takes along |
|---|---|---|
| `acks=0` | nothing, nobody answers | whatever was on its way, unnoticed |
| `acks=1` | the leader has it | what the followers hadn't fetched yet, although it was confirmed |
| `acks=all`, the default | every copy that's keeping up has it | nothing that was confirmed, as long as one of those copies lives |

A copy **keeps up** if it had everything that the leader has at some moment in the last 30 seconds. The leader sees that from what the copy asks for. One that's dead or too slow is taken off the list, so that it doesn't stop everybody. On a bad day the list can shrink to the leader alone. So the topic needs a lower limit: `min.insync.replicas=2`. The default is 1 [[2]](#r2), and then `acks=all` is satisfied with a single server on a bad day. With three copies and a limit of 2, one broker may fail and everybody goes on writing. If two of the three are gone, writes are refused and reading what's already there still works.

The list of copies that keep up, and what happens when it shrinks: [In-Sync Replicas & the High Watermark](../../log-internals/in-sync-replicas-the-high-watermark/README.md).

Sources: [[2]](#r2)[[3]](#r3)

<a id="cp-09"></a>
## `CP-09` Network Bandwidth
<!-- Capacity Planning | What it needs | Why each click passes the port of a broker five times on its way out -->
Each envelope comes in once and goes out many times: to two other stations, to Mr. Wendell, to Kerstin, to the newspaper. So look at the way out first.

By hand, at the peak: 116 MB/s arrive. With 3 copies the brokers together take in 3 × 116 = 348 MB/s, which is 348 / 6 = 58 MB/s for each. Out go 2 copies and 3 readers, so 5 × 116 = 580 MB/s, which is 96.7 MB/s for each. The last row adds a replay of all partitions, 640 MB/s: with four brokers left that's (4 × 116 + 640) / 4 = 276 MB/s for each.

```text
$ python3 sums.py network
one broker, MB/s at the peak            in    out   of its port
  six brokers                                58.0   96.7    7.7 %
  one broker down                            58.0  104.4    8.4 %
  one zone down                              58.0  116.0    9.3 %
  one zone down, a replay of all partitions  58.0  276.0   22.1 %
```

![Bars for one broker at the peak: 97 MB/s in calm times, 104 with one broker down, 116 with a zone down, 276 with a replay in addition. The port carries 1,250 MB/s](./figures/network.svg)
*Figure 10: For this shop the port is far from full. With 40 groups instead of 3 it wouldn't be. Computed by [`sums.py`](sums.py).*

- **Every new group adds the whole stream once more.** One more reader costs 116 / 6 = 19 MB/s for each broker, and nobody asks the operators. In [`RC-30`](#rc-30) that brought a company down.
- **Plan for the day on which a zone is missing.** Then 4 brokers do the work of 6. Kafka doesn't make new copies by itself, so less is copied and each broker reads out more to the groups.
- **An average hides the busiest.** 64 doesn't divide by 6, so four brokers lead 11 partitions and two lead 10. And one very active customer makes one partition larger than the others ([Hash Partitioning](../../sharding-strategies/hash-partitioning/README.md)).

<a id="cp-10"></a>
## `CP-10` Disk & Retention
<!-- Capacity Planning |  | 21 TB, and why the memory holds only the last hours -->
The cellar has to hold every box until its week is over. That's a plain product: 1 TB a day × 7 days × 3 copies = 21 TB.

```text
$ python3 sums.py disk
stored: 21 TB, 3.5 TB per broker = 44 % of 8 TB
after a broker is gone for good: 4.2 TB per broker = 52 %
written per broker, average: 5.8 MB/s. 50 GB of page cache hold the last 144 minutes
written per broker, yearly peak: 58.0 MB/s. 50 GB of page cache hold the last 14 minutes
```

- **Disks decide the number of brokers here**, together with the zones. Three brokers would need 7 TB each, and that's 88 % of their 8 TB.
- **Leave room for a loss.** If one broker never comes back and its partitions move to the other five, each holds 4.2 TB.
- **The memory is a window that moves along.** By hand for an average day: 11.574 MB/s × 3 copies / 6 brokers = 5.787 MB/s are written on each. 50 GB of page cache are full after 50,000 / 5.787 = 8,640 s = 144 minutes, and then the oldest goes. So whoever is less than 2.4 hours behind reads from memory. At the peak it's 14 minutes. `report`, which reads the whole day at 20:00, is mostly served by the disk. It's a small Tuva, every evening.
- **Tiered storage** puts the old part somewhere cheaper. A partition is a row of files of 1 GB, and when one is full, a new one begins. The full ones can move to an **object store**, a service such as S3 that keeps files for a price per gigabyte. Only the last hours or days stay on the brokers. It's ready for production since 3.9 [[25]](#r25), takes away most of the 21 TB, and makes a new broker quick to fill. It doesn't work for topics that keep only the newest record of each key ([log compaction](../../log-internals/key-based-log-compaction/README.md)) [[26]](#r26).

Sources: [[25]](#r25)[[26]](#r26)

<a id="cp-11"></a>
## `CP-11` Partition Count
<!-- Capacity Planning |  | From the slowest reader, not from the producers -->
How many folders? As many as the slowest reader needs, because a folder is read by one member of a group at a time.

```text
$ python3 sums.py partitions
clicks in one partition: 181 a second on average, 1,808 at the yearly peak
  search, stores              10,000/s in one partition: at least 12 partitions
  fraud, 2 ms for each click     500/s in one partition: at least 232 partitions
  fraud with 4 lanes           2,000/s in one partition: at least 58 partitions
copies on one broker: 32, leaders: 10 or 11
```

For `search` 12 partitions would be enough. `fraud` thinks 2 ms about each click, so one member manages 500 a second, and it would take 232 partitions. Or 58, if each member works on four customers at the same time ([Log-Based Streaming](../../messaging-models/log-based-streaming/README.md#li-18) shows such lanes). That's where the 64 come from.

- **Too few hurts later.** More partitions can be added at any time, but the key then leads to another partition, and a customer's order breaks at the change ([Message Ordering](../../delivery-guarantees/message-ordering/README.md)).
- **Too many hurts at once.** Clicks are spread over more open batches, so each batch is smaller ([`PE-21`](#pe-21)). Each copy has open files on its broker and an entry with the controllers. And when a broker dies, each partition that it led needs a new leader.
- **Fewer can't be had.** Partitions can be added, never removed. The way back is a new topic.

Sources: [[5]](#r5)

<a id="cp-12"></a>
## `CP-12` Cross-Zone Traffic
<!-- Capacity Planning |  | The line of the bill that's larger than anybody expected -->
In a cloud the messenger between two buildings sends an invoice. AWS takes $0.02 for a gigabyte that goes from one zone to another, Google $0.01, Azure nothing [[24]](#r24). In your own data center it costs nothing extra.

By hand: a collector finds the leader in its own zone one time in three, so 2/3 of the clicks cross. Both copies always cross, that's their purpose. Each of the three groups crosses with 2/3.

```text
$ python3 sums.py zones
producer to leader       0.67 x 30 TB =   20 TB = $  400
leader to two copies     2.00 x 30 TB =   60 TB = $1,200
leader to three groups   2.00 x 30 TB =   60 TB = $1,200
together                               140 TB = $2,800 a month
readers take the copy in their zone     80 TB = $1,600 a month
```

- **Let readers take the copy in their own zone.** It takes two settings. The brokers get the rule "send a reader to the copy nearby": `replica.selector.class=org.apache.kafka.common.replica.RackAwareReplicaSelector`. Each consumer says where it stands: `client.rack=zone-a`. That saves the third line. The price: a follower knows a little later than the leader what may be shown.
- **The copies are the rest of the bill.** They're the safety, so they can only be saved by keeping them somewhere else ([`CH-14`](#ch-14)).
- **Compression helps everywhere at once.** If the clicks shrink to a quarter, so do network, disk and this bill.

Sources: [[2]](#r2)[[4]](#r4)[[24]](#r24)

<a id="ch-13"></a>
## `CH-13` Kafka or Something Else
<!-- Choices | When to take it | When 116 orders a second don't need this machine -->
A bird station is a lot of building for somebody who gets three letters a day.

| Your problem | Take | Why |
|---|---|---|
| Many programs read the same events, some of them days later | Kafka | that's what a log is for |
| More than a few thousand events a second, in order for each customer | Kafka | batches and partitions |
| Jobs that are done once and then forgotten, some fail, some take minutes | a [message queue](../../messaging-models/message-queues/README.md) such as RabbitMQ or SQS | it knows the state of each job. Since 4.2 Kafka has share groups for this too |
| 116 orders a second at the yearly peak, one database, two readers | a table in that database, with the [outbox](../../transaction-protocols/transactional-outbox/README.md) pattern | an order and its event are saved in one transaction, and there's no cluster to run |
| Copy every change of a database to other systems | [change data capture](../../../data-engineering/pipelines/change-data-capture/README.md), often through Kafka | |
| Ask a question and wait for the answer | an ordinary call | a log has no return address |
| Look up one event by its content | a database | Kafka finds an offset or a time, nothing else |

- **What Kafka really costs** is people: upgrades, full disks, one team that floods the others. If nobody has time for it, that's an argument for a queue, for the table, or for a service that somebody else runs.

<a id="ch-14"></a>
## `CH-14` Compatible Brokers & Managed Kafka
<!-- Choices |  | Three other ways to build the station behind the same counter -->
Many programs speak Kafka's language, so its protocol has become a standard of its own. Behind the counter the stations differ.

| | Where a record is safe | What it saves | What it costs |
|---|---|---|---|
| **Apache Kafka** | in the memory of several brokers, later on their disks | | copies between zones, disks that have to be moved |
| **Redpanda** | a majority of the copies, which agree by the rules of [Raft](../../consensus/raft/README.md) (more than half have to have it). One thread for each processor core | no Java | another company's product with its own license |
| **WarpStream** and others without disks | in an object store such as S3. Any broker can take any partition | copies between zones, disks, moving data | each write waits for the object store, so it's slower |
| **A managed service** | as above, run by somebody else | the nights | a price for each gigabyte or broker, and limits that you can't change |

Kafka itself wants to offer the third row as well: topics whose records lie in an object store from the first moment. Changes to Kafka begin as a numbered proposal, a KIP. This one, KIP-1150, was accepted by March 2026 [[24]](#r24). The announcement of 4.4 from October 2026 doesn't mention it [[31]](#r31), so don't plan with it before you've seen it in a release. For clicks that nobody needs within 10 ms it would take away the largest line of [`CP-12`](#cp-12).

Sources: [[24]](#r24)[[29]](#r29)[[31]](#r31)[[32]](#r32)

<a id="ch-15"></a>
## `CH-15` Connect, Streams & Schema Registry
<!-- Choices |  | The tools around the broker, and what each of them saves you from writing -->
Jarle only stores envelopes. Around the station others have settled.

| Tool | What it does | Without it |
|---|---|---|
| **Kafka Connect**, part of Kafka | runs ready-made connectors: database into topic, topic into search index | every team writes the same loop with retries |
| **Kafka Streams**, part of Kafka | a Java library that counts, joins and filters streams and keeps its tables in topics | see [Stream Engines](../../../data-engineering/stream-processing/stream-engines/README.md) |
| **A schema registry**, not part of Apache Kafka | keeps the form of the records under a number and refuses a change that would break readers | the broker checks that a record is undamaged, not what it means, so it notices nothing. The first reader that crashes does |
| **MirrorMaker**, part of Kafka | copies topics from one cluster to another, for example across an ocean | |

- **After a move to the mirror the offsets differ.** Offsets are given out by the leader, and the mirror is another cluster with leaders of its own. If it began to copy at record 1,000,000, that one can be its number 0. MirrorMaker translates the bookmarks of the groups, a program of your own that notes offsets has to do that itself.
- **Wikimedia** gives every topic the name of its data center in front, such as `eqiad.`, so that two mirrors don't copy each other's copies forever [[30]](#r30).

Now you can order a cluster. But why does a single reader of old data make the others slow, why do batches in real life hold two clicks instead of sixteen, and what's really in that envelope? That's Level 3.

Sources: [[30]](#r30)

# Level 3: Under the hood
Jarle's counter with a clock that shows hundredths of a millisecond. First one click, then its bytes, then the things that go wrong at three in the morning.

| Settings of Kafka 4.4 that this level uses | Default |
|---|---|
| Threads that talk to the network, `num.network.threads` | 3 for each listener [[2]](#r2) |
| Threads that carry out requests, `num.io.threads` | 8 [[2]](#r2) |
| Requests that may wait for them, `queued.max.requests` | 500 [[2]](#r2) |
| A silent broker is taken off the lists after, `broker.session.timeout.ms` | 9 s, with a heartbeat every 2 s [[2]](#r2) |
| A follower that's behind leaves the list after, `replica.lag.time.max.ms` | 30 s [[2]](#r2) |
| A producer is remembered for, `producer.id.expiration.ms` | 1 day [[2]](#r2) |
| A producer's memory for open batches, `buffer.memory` | 32 MiB [[3]](#r3) |

<a id="rp-16"></a>
## `RP-16` One Click in Slow Motion
<!-- Request Path | From tap to reader | Where 6.7 ms go, and why most of them are waiting on purpose -->
Ragnhild waited up to five minutes for a full envelope. The collector waits up to 5 ms for a full batch. Everything after that takes 1.7 ms.

![Ten steps. The click waits 5 ms in the collector, reaches broker 6, is appended as 5,440, is fetched by brokers 1 and 2, whose next questions confirm it. Then the collector gets its thanks and fraud gets the click at 6.7 ms. search has it after half a second at the latest, report at 20:00](./figures/slowmo.svg)
*Figure 11: Nothing is pushed to anybody. Followers and readers have asked before the click was there. Times from [`timeline.py`](timeline.py).*

```text
$ python3 timeline.py
  0.00 ms | a collector puts the click into its open batch for partition 17
  5.00 ms | 5 ms are over: the batch leaves, in one request with those of the broker's other partitions
  5.50 ms | broker 6 has the request. A network thread hands it to a request handler
  5.55 ms | the batch is in memory, at the end of the file. Its first number: 5,440
  5.55 ms | the fetches of brokers 1 and 2 were waiting: both are answered with the same bytes
  5.90 ms | brokers 1 and 2 have appended it
  6.20 ms | their next fetch asks from 5,441 on: so both have 5,440. The high watermark moves
  6.20 ms | two answers leave: the thank-you to the collector, and the click to fraud, whose fetch was waiting
  6.70 ms | fraud has the click, the collector knows that it's safe
  500 ms | search has it at the latest: its fetch waits up to 500 ms for a larger lot
    20 h | report reads the day. Memory holds the last 2.4 hours, so this comes from the disk
```

- **The "thank you" of the followers is their next question.** Broker 1 asks "from 5,441 on", so it must have 5,440. No separate message is needed.
- **Producer and reader are served in the same moment.** The number up to which every copy that keeps up has everything is the **high watermark**. When it passes 5,440, two waiting answers leave.
- **The copies cost one round trip**, 0.3 + 0.05 + 0.3 = 0.65 ms, whether there are two followers or five, because they fetch at the same time. The slowest one on the list counts. ([Log-Based Streaming](../../messaging-models/log-based-streaming/README.md) rounds this stage up to 2 ms.)
- **A single click pays for the company it doesn't get.** 5 of 6.7 ms are `linger.ms`. A service that sends one record and waits for it should set it to 0. A stream shouldn't.
- **`report` gets it from the disk.** At 20:00 the click is 20 hours old, and on an average day the memory reaches back 2.4 hours ([`CP-10`](#cp-10)).

What each class of the source code does on this way, with the locks: [Apache Kafka in Systems](../../../systems/apache-kafka/README.md).

Sources: [[1]](#r1)[[5]](#r5)

<a id="rp-17"></a>
## `RP-17` Produce Request Bytes
<!-- Request Path |  | What's written on the envelope, and which twelve bytes the broker adds -->
The envelope has an address, and inside is a second envelope with the clicks. The broker needs the address only once. The inner one goes into the file.

```text
$ python3 wire.py
key c86 -> partition 17
request: length 00 00 00 92 = 146 bytes
    0  api key 0 = Produce        00 00
    2  version 13                 00 0d
    4  correlation id 7           00 00 00 07
    8  client id, 11 letters      00 0b 63 6f 6c 6c 65 63 74 6f 72 2d 33
   21  no tags                    00
   22  no transaction             00
   23  acks -1 = all              ff ff
   25  timeout 30,000 ms          00 00 75 30
   29  1 topic (1 + 1)            02
   30  topic id                   6b 1f 0c 52 1d 5e 4a 7b 9c 3e 2f 8a 90 d1 e4 17
   46  1 partition (1 + 1)        02
   47  partition 17               00 00 00 11
   51  91 bytes of records (+ 1)  5c
   52  the batch                  00 00 00 00 00 00 00 00 00 00 00 4f ... 91 bytes
  143  no tags, 3 levels          00 00 00
answer: length 00 00 00 3e = 62 bytes
    0  correlation id 7           00 00 00 07
    4  no tags                    00
    5  1 topic (1 + 1)            02
    6  topic id                   6b 1f 0c 52 1d 5e 4a 7b 9c 3e 2f 8a 90 d1 e4 17
   22  1 partition (1 + 1)        02
   23  partition 17               00 00 00 11
   27  error 0                    00 00
   29  base offset 5,440          00 00 00 00 00 00 15 40
   37  append time -1: not set    ff ff ff ff ff ff ff ff
   45  log starts at 0            00 00 00 00 00 00 00 00
   53  no record errors (0 + 1)   01
   54  no error message           00
   55  no tags, 2 levels          00 00
   57  throttle 0 ms              00 00 00 00
   61  no tags                    00
in the file of broker 6 only the first 8 and the 4 bytes of the epoch are new:
  sent     00 00 00 00 00 00 00 00 00 00 00 4f ff ff ff ff 02 e9 08 39 90
  stored   00 00 00 00 00 00 15 40 00 00 00 4f 00 00 00 07 02 e9 08 39 90
```

![A request of 146 bytes: 22 header, 30 address, 91 batch, 3 tags. Inside the batch the offset and the epoch are marked, 8 and 4 bytes](./figures/request.svg)
*Figure 12: The two marked fields are all that the broker writes. They stand in front of the checksum, so it stays right. "Rest" holds the time, the number of the producer and the number of the batch, by which a repeat is recognized. Sizes in bytes, from [`wire.py`](wire.py), the boxes aren't to scale.*

Read it with the program's output beside you:

- **Version 13 names the topic by a number of 16 bytes**, not by its name. A topic that's deleted and made again under the same name gets another number, so an old program can't write into it by accident.
- **`02` means one.** In this format a list says its length plus one, so that `00` is free for "no list at all". For the same reason the 91 bytes of the batch are announced as `5c`, which is 92.
- **`acks` is `ff ff`**, minus one, "all". The 30,000 ms are how long the broker may wait for the copies.
- **The answer carries only the base offset**, 5,440 = `15 40` in hexadecimal: 21 × 256 + 64. In a batch of 16 clicks the others would be 5,441 to 5,455, and nobody writes those numbers down.
- **146 bytes for a click of 30.** To fit on this page, the click is cut down to its key and the page. The clicks of the reference cluster have 1 KB, with browser, time and the rest. That's what [`PE-20`](#pe-20) is about: with a full batch the 116 other bytes are shared by all of it.

The fields inside the batch, bit by bit: [`RC-03` in Apache Kafka](../../../systems/apache-kafka/README.md#rc-03).

Sources: [[9]](#r9)[[10]](#r10)

<a id="rp-18"></a>
## `RP-18` Broker Threads & Purgatory
<!-- Request Path |  | How eleven threads serve thousands of connections -->
Behind Jarle's counter there are two kinds of people. Three stand in front and only take and give. Eight work in the back. No visitor has a person of their own.

```mermaid
flowchart TB
  C["Clients:<br/>each connection belongs<br/>to one network thread"] --> N["3 network threads"]
  N -->|"request"| Q["Queue,<br/>at most 500"]
  Q --> H["8 request handlers"]
  H -->|"append, read"| L["Files in the<br/>page cache"]
  H -->|"must wait for copies<br/>or for new records"| P["Purgatory"]
  P -->|"done or timed out"| R["Answers,<br/>one queue for<br/>each network thread"]
  H --> R
  R --> N
```
*Figure 13: A request never holds a thread while it waits for another machine. The word purgatory is Kafka's own.*

1. A network thread reads the request and puts it into the queue. New connections are dealt out to the network threads in turn, and stay there [[16]](#r16).
2. A handler takes it. For a produce request it appends the batch. For a fetch it finds the place in the file, but it doesn't read the bytes.
3. If the answer has to wait, for the copies or for a new record, the handler puts it into the **purgatory** and takes the next request. Whoever changes the situation finishes it: usually the thread that handles a follower's fetch.
4. The answer goes back to **the network thread of that connection**, and this thread sends the bytes.

When the queue is full, the network threads wait, too, and no request is read any more. That's intended: the clients feel it and slow down. The fourth step has a trap, though, and it's the subject of the next topic and of [`OP-23`](#op-23).

Sources: [[2]](#r2)[[16]](#r16)

<a id="rp-19"></a>
## `RP-19` sendfile & TLS
<!-- Request Path |  | How bytes reach the network without passing through the broker's program -->
Jarle doesn't copy the envelopes for a reader by hand. He tells the operating system: "from this file, from this place, so many bytes, into that connection." The call is named `sendfile`.

![Without TLS the bytes go from the page cache to the network card. With TLS the program reads 32 KB at a time into its own memory, encrypts them and writes them out](./figures/sendfile.svg)
*Figure 14: The upper way works because what's stored is exactly what's sent. The lower one is needed as soon as the line is encrypted.*

In Kafka's code the upper way is one line, and the lower one a loop:

```java
// PlaintextTransportLayer.java, 4.4.0
public long transferFrom(FileChannel fileChannel, long position, long count) throws IOException {
    return fileChannel.transferTo(position, count, socketChannel);
}

// SslTransportLayer.java, 4.4.0: reads 32 KB, encrypts, writes, and again
int transferSize = 32768;
```

- **Without `sendfile`** the same bytes are copied four times: disk to page cache, page cache to program, program to socket, socket to network card. With it, the two in the middle are gone [[1]](#r1). How the kernel does it: [Zero-Copy Transfer](../../../operating-systems-virtualization/input-output/zero-copy-transfer/README.md).
- **It only works because what's stored is what's sent.** When a batch arrives, the broker does go through its records, to see that their number and their form are right [[1]](#r1). But it doesn't repack them, and on the way out it never touches them. If it changed a single byte for a reader, it would have to hold the data itself.
- **With [TLS](../../../security/cryptography-in-practice/tls-https/README.md) it's off**, says the manual [[1]](#r1). The bytes have to be encrypted for each connection, so they pass through the program. Producers, readers and copies then cost processor time by the byte. Measure that before you switch it on for a cluster that's half full.
- **In both cases a network thread does it.** If the bytes aren't in memory, this thread stands still until the disk has them.

Sources: [[1]](#r1)[[12]](#r12)[[13]](#r13)

<a id="pe-20"></a>
## `PE-20` Batching Gain
<!-- Performance | What makes it fast | How many clicks a second one connection carries, measured with batches of 1 to 1,000 -->
The telephone call took 20 seconds, whatever was in it. How much of a request is telephone, and how much is gull?

The small broker from [Build your own](#by-32) can answer that. It's written in Python, so its numbers say nothing about Kafka's speed. They show the mechanism.

```text
$ python3 bench.py
clicks in a batch   sealed, clicks/s (slowest round)   calls/s   opened, clicks/s (slowest round)
                1         24,064 (9,500)       24,064         22,523 (12,757)
               10        196,085 (96,535)       19,608        160,754 (126,988)
              100      1,015,009 (662,963)       10,150        494,538 (379,461)
             1000      1,640,190 (832,681)        1,640        600,082 (479,080)
by hand: a call costs 41 us, and each click in it 0.57 us more
  so 10 clicks should take 47 us, and took 51
  so 100 clicks should take 98 us, and took 99
a batch of 1,000 brings 68 times as many clicks as single ones
```

![Clicks a second against the batch size, both axes with unequal steps. The line of the sealed batches climbs steeply up to about 100 clicks and then flattens. The line of the opened ones flattens earlier and lower](./figures/bench.svg)
*Figure 15: A batch with ten clicks costs hardly more than one with a single click. From about a hundred on the clicks themselves are the larger part. Measured by [`bench.py`](bench.py) on an Apple M1 Max with macOS 27.3, one connection on the same computer, no copies. Both axes are logarithmic.*

- **One subtraction gives the shape of the curve.** A call costs 41 µs before the first byte of a click counts, and each click adds 0.57 µs. With one click nearly everything is the call. With 1,000 it's hardly anything. The two lines below the table test the sum on the rows that it wasn't made from. Each row shows the fastest of 15 rounds and, in brackets, the slowest: other programs were running too. So don't trust the last digits. An earlier run took 144 µs for 100 clicks, where the sum said 102.
- **Past about a hundred the gain gets smaller.** There the clicks cost more than the call, so ten times the batch no longer brings anything near ten times as many clicks.
- **Repacking costs more, the larger the batch.** Unpacking every click and packing it again is work for each click, and no batch shares it. That's the second column. Kafka lies between the two: it checks each record and doesn't pack again. It would have to if the topic asked for another `compression.type` than the producer uses, so leave that setting at `producer`, its default.

What real Kafka reached: the paper of 2011 measured 50,000 messages a second with batches of one and 400,000 with batches of 50 [[19]](#r19). In 2014 Jay Kreps, one of its authors, wrote 2 million records of 100 bytes a second to three ordinary servers, with three copies each. Those copies were made afterwards (`acks=1`), and 193 MB/s was all that three producers sent [[18]](#r18). Why sharing a fixed cost raises the throughput, and what it does to the waiting time: [Latency vs Throughput](../../../system-design/core-trade-offs/latency-vs-throughput/README.md).

Sources: [[18]](#r18)[[19]](#r19)

<a id="pe-21"></a>
## `PE-21` Real Batch Sizes
<!-- Performance |  | Why batches in production hold two clicks and not sixteen -->
Ragnhild fills one list. A collector fills 64 at the same time, one for each folder, and there are eight collectors. So each list grows slowly.

```text
$ python3 batches.py
keys  linger   clicks per batch   batches per request   requests/s at one broker   mean wait
yes     5 ms            1.7                 7.6                   1478               2.7 ms
yes    20 ms            4.7                10.6                    392              10.2 ms
yes    50 ms           10.1                10.7                    179              22.4 ms
yes   100 ms           10.4                10.7                    175              23.1 ms
no      5 ms           16.0                 1.0                   1210               0.5 ms
no     20 ms           16.0                 1.0                   1210               0.5 ms
no     50 ms           16.0                 1.0                   1210               0.5 ms
no    100 ms           16.0                 1.0                   1210               0.5 ms
```

![Clicks per batch against linger.ms. Without keys the batch is full from 2 ms on. With keys it holds 1.7 clicks at the default of 5 ms and about 10 from 50 ms on](./figures/linger.svg)
*Figure 16: The same clicks, the same setting. Only the key makes the difference. Simulated by [`batches.py`](batches.py) for one of eight collectors at the peak.*

By hand, for 5 ms with keys: a collector sends 14,500 / 6 = 2,417 clicks a second to each broker. The first one opens the wait, and in 5 ms another 2.417 × 5 = 12.1 arrive. So 13.1 clicks leave in one request. But they're for 10 or 11 different partitions, and 7.6 of them have at least one click: 13.1 / 7.6 = 1.7 clicks per batch.

- **All open batches for a broker leave together**, also those that are one millisecond old. The sender goes through the partitions of that broker and takes the first batch of each [[11]](#r11). That keeps the number of requests small. It doesn't make the batches larger.
- **After 50 ms more patience brings nothing.** One of the eleven lists is full by then, and it takes the others along half empty.
- **Without a key the library stays with one partition** until about `batch.size` bytes are written there, and then takes another one [[3]](#r3). Use keys if the order for each customer matters, and only then.
- **What helps with keys**: fewer collectors in front of the cluster, fewer partitions, a longer `linger.ms`, and compression, which suffers most from small batches.

The metric is `batch-size-avg` of the producer. If it's near the size of one record, you're telephoning.

Sources: [[3]](#r3)[[11]](#r11)

<a id="pe-22"></a>
## `PE-22` Replication Instead of fsync
<!-- Performance |  | Why Kafka trusts three machines more than one disk -->
Jarle says "it's safe" when the envelope lies on three tables. In none of the three stations is it in the cellar yet.

A program that wants to be sure tells the disk "write it down now, and say when you're done" ([fsync](../../../operating-systems-virtualization/input-output/fsync-write-durability/README.md)). Kafka doesn't do that by default. By hand, for our brokers: a hard disk needs about 10 ms to move its arm, so it can do about 100 such orders a second, and four disks 400. At the peak 1,478 requests a second arrive at one broker. One order for each request is out of the question. One order for all that came in meanwhile would work, as databases do it. But a broker writes 32 files, 8 on each disk, so such a round takes about 8 × 10 = 80 ms (an estimate), and every "yes" would wait for it. The copies need 0.65 ms. Kafka's own manual says that an fsync for every write can make it slower by two to three orders of magnitude, which is a factor of 100 to 1,000 [[1]](#r1).

What Kafka relies on instead is that three computers in three buildings don't lose their power in the same second. So:

- **One broker crashes**: nothing that was confirmed is lost.
- **The power fails in one zone**: the same.
- **The power fails everywhere at once**: the last seconds can be gone on all three, although they were confirmed. How many, and what newer versions do about the case that all copies were off: [`AK-09` in Apache Kafka](../../../systems/apache-kafka/README.md#ak-09).
- **Two copies in the same building** take this reasoning away. That's why `broker.rack` isn't decoration.

Sources: [[1]](#r1)[[7]](#r7)

<a id="op-23"></a>
## `OP-23` Cold Reads
<!-- Operation | What operators meet | How one replay makes a third of the clients wait -->
This is Tuva's morning with numbers. Somebody starts a program that reads all clicks again. Tuva wanted October, this one gets the seven days that the cluster keeps. It asks for data that's no longer in memory, and it does so through the same three network threads as everybody else.

The network thread calls `sendfile`. The kernel finds that the bytes aren't in memory, orders them from the disk, and **puts the thread to sleep** until they're there: about 10 ms for the arm of a [hard disk](../../../hardware-silicon/storage-hardware/hard-disks/README.md), then 0.67 ms for each 100 KB. In that time the thread answers nobody. Behind it wait answers that lie ready in memory, and also the thank-yous for producers.

![Three network threads on a line of milliseconds. Thread 1 sleeps 10.7 ms because it waits for the disk. An answer for fraud and a thank-you for a collector are ready after 2 and 5 ms and leave only when it wakes up. Threads 2 and 3 answer at once](./figures/asleep.svg)
*Figure 17: The moment in which Mr. Wendell stands at the empty counter. His click is ready after 2 ms and leaves after 10.7.*

![The same with a fourth thread that waits for the disk. All answers of the three network threads leave at once](./figures/awake.svg)
*Figure 18: With Pim. The disk is as slow as before, but the thread that waits for it has nothing else to do.*

```text
$ python3 student.py
connections that read old data      median       p99   waits over 2 ms   MB/s for the student
0                                   0.04 ms   0.04 ms           0.0 %              0
1                                   0.04 ms  11.13 ms          15.4 %             46
3                                   1.79 ms  11.58 ms          45.6 %            138
6                                   9.01 ms  32.68 ms          85.2 %            127
12                                 25.71 ms  66.74 ms          98.6 %            100
24                                 49.36 ms 112.69 ms         100.0 %             99
64                                126.14 ms 269.44 ms         100.0 %            102
64, 12 network threads             52.58 ms 124.82 ms         100.0 %            240
1, 12 network threads               0.04 ms   9.23 ms           3.9 %             46
64, limit 10 MB/s                   0.04 ms   9.46 ms           3.8 %             10
by hand for 1 connection: 13 % wait over 2 ms, without those that queue behind others
```

![The waiting time of all others grows with the number of connections that read old data. With 24 connections the p99 is above 100 ms, with 64 it is 269 ms](./figures/student.svg)
*Figure 19: What a hot answer waits while cold ones are fetched. Simulated by [`student.py`](student.py) with 3 network threads and 4 hard disks.*

By hand for one connection: 10 ms for the arm, 6.7 ms for 1 MB, 5 ms until the student asks again. That's 21.7 ms a round, so 46 MB/s. Only the first sleep of the thread is long, 10 ms for the arm and 0.67 for the first piece. A request that arrives in the first 8.67 ms of it waits more than 2 ms. That's 8.67 of 21.7 ms, 40 % of the time, but only on one thread of three: 13 % of all requests. The simulation also counts those that queue behind others, and finds 15.4 %.

**It's known and still open.** Yuto Kawamura reported it in 2018 as KAFKA-7504, with the same picture on real brokers: the p99 of produce requests was usually below 20 ms and rose to 50 to 200 ms while a consumer read old data [[17]](#r17). At the end of December 2026 the entry is unresolved. That was version 0.10.2.1, but the call is in the 4.4 code as you've seen it in [`RP-19`](#rp-19).

| Cure | Median and p99 of the others (64 connections) | What it costs, and when it fails |
|---|---|---|
| **Old data is read by other threads.** That's Pim: tiered storage has 10 threads of its own by default (`remote.log.reader.threads`) | as without a student | only for what has already left the local disk. Between "out of memory" and "moved to the object store" the old way stays |
| **A limit for the student**: 10 MB/s for each broker ([`OP-27`](#op-27)) | 0.04 and 9.46 ms | the waits become rare, not shorter. And the student needs 32 hours for the 7 TB of a week |
| **More network threads**, 12 instead of 3 | 52.58 and 124.82 ms | with one connection only 4 % wait over 2 ms instead of 15. With 64 the times are halved, but they stay high, because now twelve threads stand in front of four disks. And the student reads more than twice as fast |
| **Reading from a copy in the student's zone** ([`CP-12`](#cp-12)) | not computed here | the wait moves to the clients of that broker. It helps if that's a broker whose clients don't mind |
| **Fast disks (SSD)** | not computed here | an arm of 10 ms becomes about 0.1 ms. The mechanism stays, the wait shrinks a hundred times |

- **The cure that isn't one**: more memory. It moves the border from 2.4 hours to 5. October is still in the cellar.
- **What you see first** is `NetworkProcessorAvgIdlePercent`. The manual wants it above 0.3 [[6]](#r6). It falls while the processor is idle, and that's the sign: threads that wait don't compute.
- **A follower that comes back is a student as well.** It asks for hours of old data, through the same threads. That's the next topic.

Sources: [[2]](#r2)[[6]](#r6)[[17]](#r17)[[25]](#r25)

<a id="op-24"></a>
## `OP-24` Replica Rebuild & Throttles
<!-- Operation |  | The disk change after which every client was slow for hours -->
A server's disks are replaced, and it comes back with empty ones under its old number. Nothing seems to be wrong: its followers simply notice that they've nothing, and fetch everything. 3.5 TB, as fast as they can, from the five others, out of their cellars.

| Hour | What the team sees | What happens |
|---|---|---|
| 0:00 | broker 1 is back, "all green soon" | 32 partitions fetch from the oldest offset that's still kept |
| 0:05 | checkouts are fine, but the p99 of the collectors is ten times as high | the old data comes from the disks of the other brokers, and their network threads wait for it |
| 0:20 | somebody suspects the new disks and restarts broker 1 | it goes on where it was. Nothing is gained |
| 1:40 | it's over by itself | 3.5 TB at 600 MB/s, all that four disks can write |

This table is an example with the values of the reference cluster, not a report. The cure is one command, before the broker starts:

```bash
# at most 50 MB/s in and out for copies that aren't in sync
bin/kafka-configs.sh --bootstrap-server b2:9092 --alter --entity-type brokers --entity-default \
  --add-config leader.replication.throttled.rate=50000000,follower.replication.throttled.rate=50000000
bin/kafka-configs.sh --bootstrap-server b2:9092 --alter --entity-type topics --entity-name clicks \
  --add-config 'leader.replication.throttled.replicas=*,follower.replication.throttled.replicas=*'
```

This page hasn't run these two commands on a cluster. Their names and forms come from the manual [[5]](#r5), which sets the rate for each broker alone. That `--entity-default` reaches all of them is in the code of 4.4.0 [[35]](#r35). `kafka-reassign-partitions.sh --throttle` sets the same values when you move partitions on purpose.

```text
$ python3 sums.py rebuild
limit MB/s    average traffic    all day at the yearly peak
     25           50.6 h            never
     50           22.0 h            never
    100           10.3 h           23.1 h
    200            5.0 h            6.8 h
    600            1.6 h            1.8 h
```

![Hours until the new broker has everything against the limit. At 50 MB/s it takes 22 hours with average traffic. At the yearly peak 58 MB/s of new data arrive, so below that limit it never ends](./figures/rebuild.svg)
*Figure 20: A limit that's too low doesn't make it slow, it makes it endless. Computed by [`sums.py`](sums.py).*

By hand: new clicks keep arriving, 5.8 MB/s for each broker on average. Of 50 MB/s, 44.2 are left for the old ones, and 3,500,000 MB / 44.2 = 79,200 s = 22 hours.

- **The limit has to be above what comes in**, or the new broker never catches up. The manual gives the same rule: the largest `BytesInPerSec` has to stay below the limit [[5]](#r5).
- **Copies that are in sync aren't held back**: the leader applies the limit only to those that aren't [[14]](#r14). But their bytes count towards it.
- **Take the limit away afterwards**, with the same two commands and `--delete-config leader.replication.throttled.rate,follower.replication.throttled.rate` or `--delete-config leader.replication.throttled.replicas,follower.replication.throttled.replicas` instead of `--add-config ...`. A forgotten limit does nothing for months. Then a broker falls behind on a busy day, and can't come back.
- **While it runs, one copy is missing.** With `min.insync.replicas=2` nobody may restart another broker that holds the same partitions. 22 hours is a long time for that, so choose the limit by the clock as well: exercise 4.

Sources: [[5]](#r5)[[14]](#r14)

<a id="op-25"></a>
## `OP-25` Broker Failure
<!-- Operation |  | Nine seconds for most clicks, thirty for some, and when the producers run full -->
Jarle faints. Who stamps now? The two others have the folder, but first somebody has to be sure that he won't get up and go on stamping.

Nobody tried what follows on a cluster. The times are the defaults of 4.4 [[2]](#r2)[[3]](#r3), and the amounts are computed from them and from the source code.

| Time | What happens |
|---|---|
| 0 s | broker 6 loses its power. It can't say goodbye |
| 0 to 9 s | the controllers miss its heartbeats and wait until the last one is 9 s old. It came up to 2 s before the failure, so this ends after 7 to 9 s. Its 10 or 11 partitions have no leader. In 21 or 22 others it's a follower that's still on the list, so with `acks=all` nothing is confirmed there either |
| 9 s at the latest | the active controller takes it off all lists. Broker 1 leads partition 17 now |
| 9 s and shortly after | what the healthy brokers lead is confirmed again, now with one copy less |
| up to 30 s | the requests that were on their way to broker 6 get no answer and no refusal, because its power is off. After `request.timeout.ms`, 30 s, the collectors give up on them, ask who leads now, and send the batches to broker 1. If only the program had crashed, the operating system would have refused at once, and this would be over at 9 s |
| hours later | broker 6 is back, fetches what it missed and is a follower everywhere. Every 5 minutes (`leader.imbalance.check.interval.seconds`) a check gives it back the partitions for which it's the first choice, the **preferred leader** |

Nine seconds sound harmless. Follow the clicks that are waiting:

```text
$ python3 sums.py failover
a request is answered when all its partitions are. Only the broker in the same zone shares none with the dead one
average        9.6 MB/s wait. In 9 s:   87 MB. The buffers hold 268 MB = 27.8 s
yearly peak   96.7 MB/s wait. In 9 s:  870 MB. The buffers hold 268 MB =  2.8 s
what broker 6 led waits 30 s, 19.3 MB/s. At 9 s it holds 54 MB of the buffers, 11 s later all 268 MB
  with larger buffers: 72 MB for each collector in 30 s
enough for 9 s at the peak: 109 MB for each collector
```

By hand: broker 6 holds 32 of 64 partitions, so you'd expect half of the clicks to wait. It's more. A request carries batches for several partitions, and it's answered only when all of them are safe [[37]](#r37). Kafka spreads the copies, so nearly every request to brokers 1, 2, 4 and 5 has at least one partition with a copy on broker 6. Only broker 3 stands in the same zone and shares none with it. After five requests without an answer a connection sends no more (`max.in.flight.requests.per.connection`). So 5/6 of the 116 MB/s wait, 97 MB/s. Eight collectors have 8 × 33.6 MB = 268 MB of buffers, and 268 / 97 = 2.8 s. (A little less in truth, because each batch reserves its whole 16 KB, full or not.) **After that `send` stands still for all partitions**, also for those of broker 3, because they share the buffer. At 9 s the queue moves again. But the clicks for the partitions that broker 6 led, a sixth of all or 19.3 MB/s, go on waiting. They're a fifth of what lies in the full buffers, 54 MB. The other 214 MB get free and fill with them again: 214 / 19.3 = 11 s, so everything stands still once more from about second 20 to second 30. With the defaults no click is given up in that time: `send` waits up to 60 s (`max.block.ms`), and a batch may be 120 s old (`delivery.timeout.ms`).

- **Size the buffer for the failure**: 109 MB for each collector at the peak, so 128 MB is just enough and 256 MB is calm. Or decide what a full buffer means. For clicks it may be right to throw some away and answer the customer.
- **A broker that's slow and not dead is worse.** Its heartbeats still arrive, so the controllers leave it alone. Where it's a follower, the leaders take it off the list only when it has been behind for 30 s (`replica.lag.time.max.ms`). They look every 15 s, so it can be 45 s [[14]](#r14). Until then the requests to the healthy brokers wait for it. Where it's the leader, it stays the leader: Kafka doesn't replace one for being slow.
- **A planned restart is different.** The broker says goodbye, its leaders move first, and nobody waits nine seconds. So always stop it in an orderly way (`controlled.shutdown.enable` is on by default).
- **Restart one broker at a time**, and wait until `UnderReplicatedPartitions` is 0 before the next.

How the new leader is chosen and what happens to clicks that only broker 6 had: [In-Sync Replicas & the High Watermark](../../log-internals/in-sync-replicas-the-high-watermark/README.md).

Sources: [[2]](#r2)[[3]](#r3)[[5]](#r5)[[6]](#r6)[[14]](#r14)[[37]](#r37)

<a id="op-26"></a>
## `OP-26` Disk Exhaustion
<!-- Operation |  | Why a full disk stops a broker, and what to do before and after -->
If the cellar is full, Jarle can't put today's envelopes anywhere. He can't throw away old ones quickly either, because the rule says "after a week".

When a write fails, the broker declares that directory broken and takes all copies in it offline. When its last directory is broken, the broker stops [[33]](#r33). With a single directory over all disks, one full file system is the end of the broker. And because every broker holds about the same amount, the others are nearly full on the same day.

- **It fills faster than planned** when one topic grows, when the traffic of a sale lasts for days, or when a broker is gone for good and the others take its copies (44 % become 52 % here).
- **Before**: an alarm at 70 %, and `retention.bytes` for topics that others write to. It counts for one partition, so multiply it by the partitions and copies.
- **On the day**: lower `retention.ms` of the largest topic that can be spared. The broker looks for old files every 5 minutes and removes them a minute after that. Only closed files go, never the one that's being written.
- **Don't delete files by hand** in the folder of a running broker. It has them open, and its indexes point into them.

How a partition consists of files, and when one is closed: [Log Segments & Offsets](../../log-internals/log-segments-offsets/README.md).

Sources: [[2]](#r2)[[33]](#r33)

<a id="op-27"></a>
## `OP-27` Client Quotas
<!-- Operation |  | How one team is kept from using up the station for all -->
"One box an hour" is a rule for Tuva alone. In Kafka it's a **quota**: a limit in bytes a second for writing or reading, or in processor time, for a user, a program, or both together.

```bash
bin/kafka-configs.sh --bootstrap-server b2:9092 --alter --entity-type clients --entity-name replay-october \
  --add-config consumer_byte_rate=10000000
```

- **There's none by default** [[5]](#r5). Each new program may take everything.
- **It counts for each broker.** 10 MB/s on six brokers are 60 MB/s for the program.
- **The broker doesn't refuse, it slows down.** It computes how long the client has to wait to be within its limit, says so in the answer, and doesn't read from that connection until then. In the answer of [`RP-17`](#rp-17) that's the field `throttle`.
- **`client.id` is a name that the client chooses.** A quota on it is a help for friendly teams. Against others it has to be on a user who signs in.
- **What no quota counts: the number of producers.** Each one costs memory on every broker that leads one of its partitions, whether it sends one byte or a million. A proposal for such a limit, KIP-936, was still under discussion when its page was last changed in 2024 [[27]](#r27). The next topic but one shows what that means.

Sources: [[1]](#r1)[[5]](#r5)[[27]](#r27)

<a id="op-28"></a>
## `OP-28` Broker Dashboard
<!-- Operation |  | Seven numbers that show a problem before the users do -->
One look at the station tells an old hand how the day goes: is anybody at the counter, and how long is the line?

| Metric | Healthy | What it says if it isn't |
|---|---|---|
| `UnderReplicatedPartitions` | 0 | a broker is gone, or a follower doesn't keep up |
| `UnderMinIsrPartitionCount` | 0 | writes with `acks=all` are being refused **now** |
| `NetworkProcessorAvgIdlePercent` | above 0.3 | too many requests, or threads that wait for the disk ([`OP-23`](#op-23)) |
| `RequestHandlerAvgIdlePercent` | above 0.3 | too much work for each request, often tiny batches |
| Bytes out of the port, from the operating system | below what's left when a broker fails: 83 % with six | [`RC-30`](#rc-30) |
| `ProducerIdCount` | steady | somebody makes producers in a loop ([`RC-29`](#rc-29)) |
| `records-lag-max` of each group | steady or falling | that group is too slow. The brokers are fine |

The limits of 0.3 and 0 are the manual's [[6]](#r6). The first and the last two have something in common: their absolute size says little, their change says a lot.

Sources: [[6]](#r6)

<a id="rc-29"></a>
## `RC-29` PagerDuty, 28 August 2025
<!-- Real Cases | What happened to others | What 4.2 million new producers an hour do inside a broker -->
**What people saw.** PagerDuty wakes engineers when their systems fail. On 28 August 2025 some customers got their alerts late, twice in one day. For 38 minutes part of the events sent to it was refused with an error, at the worst moment about 95 %. The trigger was a new feature. It had been switched on in steps since 21 August, for 1, 5 and then 25 % of the traffic. The first failure began at 3:53 UTC. When that was over, the feature went to 75 %, and at 16:38 it began again. At 20:24 the feature was off and everything restored. The whole story, with its timeline and what it means for a design with events, is in [Event-Driven Architecture](../../../system-design/distributed-styles/event-driven-architecture/README.md#rc-21). Here is only what happened inside the brokers.

**What happened inside.** A new feature sent an event for each call of the company's interface. By mistake it made a new producer for each of them, instead of one for all [[20]](#r20).

| | One producer for all | One for each request |
|---|---|---|
| Records in a batch | many | 1 |
| Number that the broker gives the producer | 1 | a new one each time |
| What the leader remembers for each producer and partition | the last five batches, to recognize repeats [[15]](#r15) | the same, for a producer that never comes back |
| How long | a day after its last batch, by default [[28]](#r28) | a day |

At the peak there were nearly 4.2 million new producers an hour, 84 times as many as usual. That's 1,167 a second (**calc**). With a memory of one day nothing is forgotten before the first day is over, so the table only grows. The brokers' Java memory filled up, they spent their time searching for something to throw away, and then ran out. It began on one broker and went through the whole cluster.

**The cause** in one line: a new producer for each request. Nobody saw it in the code, because there was no `new`. The library that the feature used had been given the settings of a producer instead of a finished one, and so it made one at every call [[20]](#r20). A quota on bytes wouldn't have seen it, since the events were small. The report also says that a shorter memory (`producer.id.expiration.ms`) wouldn't have helped at that speed. How many bytes a producer took isn't in it.

**What was changed**: the feature was rolled back. More monitoring of producers was announced.

**The rule**: one producer for each program, and an alarm on `ProducerIdCount` ([`OP-28`](#op-28)).

At the coast: instead of filling her list, Ragnhild opens a new watch post for every gull. Jarle has to enter each post in his register and keep it there until tomorrow. The birds are no problem, the register is.

Sources: [[15]](#r15)[[20]](#r20)[[28]](#r28)

<a id="rc-30"></a>
## `RC-30` Parse.ly's Kafkapocalypse, 2015
<!-- Real Cases |  | Brokers at the limit of their ports, and a failure that moved on to the next one -->
**What people saw.** Parse.ly shows publishers who is reading their pages at this moment. On Thursday night, 26 March 2015, and again on Friday, the live numbers stopped, together for several hours [[21]](#r21). The raw data was also being saved elsewhere, so nothing was lost for good.

![Two network switches in a rack, with blue and green cables](./figures/switches.jpg)
*Figure 21: What a broker runs out of first is often such a cable. These switches stand in a rack of the Wikimedia Foundation, not at Parse.ly. Photo: Helpameout, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Wikimedia_Servers-0001_42.jpg). Scaled down.*

**What happened inside.** The cluster ran Kafka 0.7.2, a version from before Kafka had copies: the paper of 2011 still names them as future work [[19]](#r19). So there was no follower to take over. What a failed broker had was out of reach, and the others got more readers.

| When | What |
|---|---|
| in the months before | new customers, and several complete copies of the whole system (production, preview and others) read from the same brokers. The team watches processor and disk, and both are calm |
| by March | about 20 Mbit/s are written and more than 250 Mbit/s read, for a long time and with peaks above that |
| Thursday night | a broker reaches the limit of its network and can't be reached any more. Its readers go to the others, which are also near their limit. One after the other fails |
| Friday | it happens a second time. The team decides to add brokers |
| then | the new brokers announce themselves with a wrong name, because of a mistake in the tool that sets them up. The programs believe that the whole cluster is gone, and all processing stops |
| about 3 hours later | the names are right, the load for each broker falls, and the readers are switched on again one by one |

**The cause.** For each byte that came in, at least 12.5 went out: 250 / 20. The disk and the processor didn't notice, because of `sendfile` and the page cache. The network did. Which limit it was exactly, the system's, the hypervisor's or the card's, the report leaves open.

**The rule** that this page draws from it is arithmetic. If a broker fails and the others take its load evenly:

```text
$ python3 sums.py cascade
brokers   each may carry at most   at 80 %, after one failure
    3                67 %                     120 %
    4                75 %                     107 %
    6                83 %                      96 %
   12                92 %                      87 %
```

By hand for three brokers at 80 %: 80 × 3 / 2 = 120 %. So with three brokers each may carry two thirds at most, and with six 83 %. How many brokers Parse.ly had isn't in the report.

**What was changed**: more brokers. As a lesson the team names the limits of host and operating system, which it hadn't watched closely enough.

At the coast: a second and a third newspaper come, and nobody asks Jarle. His pen is fine, his cellar is fine. The door is too narrow.

Sources: [[19]](#r19)[[21]](#r21)

<a id="rc-31"></a>
## `RC-31` LinkedIn, 2011 to 2025
<!-- Real Cases |  | From a billion a day to 32 trillion, and why the inventor moved on -->
**What people saw.** Nothing, and that's the point. Kafka was built at LinkedIn, and the company has told several times how large it has become there.

| Year | A day | On | Source |
|---|---|---|---|
| 2011 | close to a billion messages | | the paper [[19]](#r19) |
| 2019 | 7 trillion messages | more than 100 clusters, more than 4,000 brokers, 7 million partitions | [[22]](#r22) |
| 2025 | more than 32 trillion records, 17 PB | about 150 clusters, more than 10,000 machines, 400,000 topics | [[23]](#r23) |

Divide the last row, and it gets smaller: 17 PB / 32 trillion = 531 bytes a record. 17 PB / 10,000 machines = 1.7 TB a day for each, or 20 MB/s on average (**calc**). Whether the 17 PB contain the copies, the text doesn't say. On average that's modest for one machine. What the busiest ones carry isn't in the text. What's certainly large is the number of machines, topics and clusters.

**What happened inside.** At this size it wasn't the bytes that hurt. In 2019 the larger clusters had more than 140 brokers and a million copies in one cluster, and the controllers became slow or ran out of memory [[22]](#r22). In 2025 the company lists: metadata and the size of a cluster as a limit, so there were always more clusters. Load that had to be balanced by hand and by tools of its own. And the partition, which is copied as a whole, as a unit that's too heavy [[23]](#r23).

**What was changed.** LinkedIn wrote a new system, Northguard. In it a stream is cut into short pieces, and each piece lies on other brokers. A new broker gets its share of the new pieces at once, and nobody has to move 3.5 TB. In June 2025 it was moving its topics there, with a layer in between so that programs don't notice.

**The rule**: the first limit of a cluster is bytes, the second is the number of things that it has to keep in mind. For six brokers the second is far away.

At the coast: with ten thousand stations nobody runs out of envelopes. They run out of people who know where folder 17 is.

Sources: [[19]](#r19)[[22]](#r22)[[23]](#r23)

# Build your own
A bird station in Python, in seven steps. It's a real broker with a real protocol on your own computer, only small: one file for each folder, sheets that are passed on as they came, readers who wait, two copies, and a crash.

<a id="by-32"></a>
## `BY-32` Station in Seven Steps
<!-- Build Your Own | A small broker | From a file with numbers to a leader that dies -->
You need Python 3.9 or later and nothing else. Type `python3 --version` into a terminal, the window in which you give a computer written commands, to see whether you have it. Make a new folder and go there with `cd` and its name. Save the first program there as `step1.py`, the second as `step2.py` and so on, because each uses the ones before it. Under each program stands the command that starts it and what it prints. The `$` only marks the line that you type, without the `$` itself. You don't have to understand every line of `step3.py` to go on: most of it is the conversation between two programs, and what matters is `put` and `fetch`.

**Step 1: a folder.** Three small things: `sheet` packs birds, `birds` unpacks them, and `put` writes 8 bytes and appends the rest as it came.

```python
# Step 1: a folder. Jarle stamps a number on a sheet and puts it at the end. He uses the outside of the sheet, not the birds.
import os, struct, tempfile, zlib

OUTSIDE = struct.Struct(">qHII")          # number of the first bird, how many birds, how many bytes, checksum of the inside


def sheet(birds):                         # Ragnhild's work: the outside with an empty number, then the birds
    inside = b"".join(struct.pack(">H", len(b.encode())) + b.encode() for b in birds)
    return OUTSIDE.pack(-1, len(birds), len(inside), zlib.crc32(inside)) + inside


def birds(raw):                           # a reader's work: open the sheets and number the birds
    at = 0
    while at < len(raw):
        number, count, size, _ = OUTSIDE.unpack_from(raw, at)
        at += OUTSIDE.size
        for i in range(count):
            n, = struct.unpack_from(">H", raw, at)
            yield number + i, raw[at + 2:at + 2 + n].decode()
            at += 2 + n


class Folder:
    def __init__(self, path):
        self.file, self.next = open(path, "a+b"), 0

    def put(self, raw):
        first, count = self.next, int.from_bytes(raw[8:10], "big")
        self.file.write(struct.pack(">q", first) + raw[8:])               # the stamp: 8 bytes. The rest goes in as it came
        self.file.flush()
        self.next += count
        return first

    def everything(self):
        self.file.seek(0)
        return self.file.read()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as home:
        folder = Folder(os.path.join(home, "17"))
        for n in range(3):
            raw = sheet([f"gull {n * 16 + i}" for i in range(16)])
            print(f"sheet {n + 1}: 16 birds, {len(raw)} bytes, stamped {folder.put(raw)}. The next bird is {folder.next}")
        print("a reader opens them:", list(birds(folder.everything()))[-1])
        print("the last sheet without its stamp is as Ragnhild sent it:", folder.everything().endswith(raw[8:]))
```

```text
$ python3 step1.py
sheet 1: 16 birds, 152 bytes, stamped 0. The next bird is 16
sheet 2: 16 birds, 162 bytes, stamped 16. The next bird is 32
sheet 3: 16 birds, 162 bytes, stamped 32. The next bird is 48
a reader opens them: (47, 'gull 47')
the last sheet without its stamp is as Ragnhild sent it: True
```

One line does the stamping, `struct.pack(">q", first) + raw[8:]`. Nothing else in a sheet changes between Ragnhild and the reader.

**Step 2: find, refuse, recover.** `places` is an index: the first number of each sheet and where it lies. To find bird 20, `read` looks for the last sheet that begins at 20 or before. The same walk from sheet to sheet cleans up after a crash.

```python
# Step 2: find a place in the folder, refuse a damaged sheet, and open the folder again after a crash.
import os, struct, tempfile, zlib
from bisect import bisect_right
from step1 import OUTSIDE, birds, sheet


class Folder:
    def __init__(self, path):
        self.file, self.places, self.next = open(path, "a+b"), [], 0      # places: (first number, place in the file)
        size, at = os.path.getsize(path), 0
        while at + OUTSIDE.size <= size:                                  # after a restart: walk from sheet to sheet
            self.file.seek(at)
            number, count, length, _ = OUTSIDE.unpack(self.file.read(OUTSIDE.size))
            if at + OUTSIDE.size + length > size:
                break
            self.places.append((number, at))
            self.next, at = number + count, at + OUTSIDE.size + length
        self.file.truncate(at)                                            # half a sheet at the end is cut off
        self.end = at

    def put(self, raw):
        if len(raw) < OUTSIDE.size:
            raise ValueError("not a sheet")
        _, count, size, check = OUTSIDE.unpack_from(raw)
        if count == 0 or OUTSIDE.size + size != len(raw) or zlib.crc32(raw[OUTSIDE.size:]) != check:
            raise ValueError("damaged sheet")
        first = self.next
        self.file.write(struct.pack(">q", first) + raw[8:])               # the stamp: 8 bytes. The rest goes in as it came
        self.file.flush()
        self.places.append((first, self.end))
        self.next, self.end = first + count, self.end + len(raw)
        return first

    def read(self, number, limit=None, most=1 << 20):                     # whole sheets, from the one that holds this number
        limit = self.next if limit is None else limit
        if not 0 <= number < limit:
            return b""
        i = bisect_right(self.places, (number, self.end)) - 1
        stop = i + 1
        while stop < len(self.places) and self.places[stop][0] < limit and self.places[stop][1] - self.places[i][1] < most:
            stop += 1
        till = self.places[stop][1] if stop < len(self.places) else self.end
        self.file.seek(self.places[i][1])
        return self.file.read(till - self.places[i][1])


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as home:
        path = os.path.join(home, "17")
        folder = Folder(path)
        for n in range(3):
            folder.put(sheet([f"gull {n * 16 + i}" for i in range(16)]))
        got = list(birds(folder.read(20)))
        print("asked for bird 20 on: got", len(got), "birds, the first is", got[0])
        try:
            folder.put(sheet(["gull"])[:-1] + b"?")
        except ValueError as no:
            print("one letter changed on the way:", no)
        with open(path, "ab") as torn:
            torn.write(sheet(["a stork"])[:20])                           # the power fails in the middle of a write
        again = Folder(path)
        print("opened again: the next bird is", again.next, "and the file has", os.path.getsize(path), "bytes, as before:", folder.end)
```

```text
$ python3 step2.py
asked for bird 20 on: got 32 birds, the first is (16, 'gull 16')
one letter changed on the way: damaged sheet
opened again: the next bird is 48 and the file has 476 bytes, as before: 476
```

You asked for 20 and got everything from 16 on, because the station hands out whole sheets. Throwing away the first four is the reader's work. A Kafka consumer does the same.

**Step 3: a counter.** The station listens on a port of your own computer, and other programs can ask it.

```python
# Step 3: a station with a counter. Programs send it questions over the network, and it answers.
import os, socket, socketserver, struct, tempfile, threading
from step1 import birds, sheet
from step2 import Folder

ASK = struct.Struct(">cIqII")             # what (P = put, F = fetch), folder, number, wait in ms, bytes that follow
OK, NO = 0, 1


def receive(sock, n):
    data = b""
    while len(data) < n:
        part = sock.recv(min(n - len(data), 1 << 20))
        if not part:
            raise ConnectionError("the line is dead")
        data += part
    return data


class Station:
    def __init__(self, home, folders=(17,)):
        self.folders = {n: Folder(os.path.join(home, str(n))) for n in folders}
        self.news = {n: threading.Condition() for n in folders}           # one lock for each folder
        self.calls = 0

        class Counter(socketserver.BaseRequestHandler):
            def handle(handler):
                try:
                    while True:
                        what, n, number, wait, size = ASK.unpack(receive(handler.request, ASK.size))
                        if size > 1 << 22:
                            return                                        # nobody needs a sheet of more than 4 MB
                        raw = receive(handler.request, size)
                        code, value, data = self.answer(what, n, number, wait, raw)
                        handler.request.sendall(struct.pack(">BqI", code, value, len(data)) + data)
                except OSError:
                    pass

        socketserver.ThreadingTCPServer.daemon_threads = True
        self.server = socketserver.ThreadingTCPServer(("127.0.0.1", 0), Counter)
        self.port = self.server.server_address[1]
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def answer(self, what, n, number, wait, raw):
        if n not in self.folders:
            return NO, -1, b"no such folder"
        if what == b"P":
            return self.put(n, wait, raw)
        if what == b"F":
            return self.fetch(n, number, wait, raw)
        return NO, -1, b"unknown request"

    def put(self, n, wait, raw):
        with self.news[n]:
            try:
                first = self.folders[n].put(raw)
            except ValueError as why:
                return NO, -1, str(why).encode()
            self.calls += 1
            self.news[n].notify_all()
        return OK, first, b""

    def fetch(self, n, number, wait, who):
        with self.news[n]:
            return OK, self.folders[n].next, self.folders[n].read(number)


class Line:                               # one connection to a station
    def __init__(self, port):
        self.sock = socket.create_connection(("127.0.0.1", port))
        self.sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)

    def ask(self, what, folder, number=0, wait=0, raw=b""):
        self.sock.sendall(ASK.pack(what, folder, number, wait, len(raw)) + raw)
        code, value, size = struct.unpack(">BqI", receive(self.sock, 13))
        data = receive(self.sock, size)
        if code == NO:
            raise ValueError(data.decode())
        return value, data


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as home:
        jarle = Station(home)
        post, reader = Line(jarle.port), Line(jarle.port)
        for i in range(40):
            post.ask(b"P", 17, raw=sheet([f"gull {i}"]))
        new, raw = reader.ask(b"F", 17, 38)
        print(f"{jarle.calls} calls for 40 birds. From 38 on:", list(birds(raw)), "and next time from", new)
        for folder, raw in ((18, sheet(["gull"])), (17, b"hello")):
            try:
                post.ask(b"P", folder, raw=raw)
            except ValueError as no:
                print(f"to folder {folder}, {len(raw)} bytes:", no)
```

```text
$ python3 step3.py
40 calls for 40 birds. From 38 on: [(38, 'gull 38'), (39, 'gull 39')] and next time from 40
to folder 18, 24 bytes: no such folder
to folder 17, 5 bytes: not a sheet
```

40 calls for 40 birds: this is still the first year.

**Step 4: a producer.** Ragnhild collects. `patience` is `linger.ms`, and `full` stands for `batch.size`.

```python
# Step 4: a producer. Ragnhild sends a sheet when it's full or when it has waited long enough.
import tempfile, threading, time
from step1 import sheet
from step3 import Line, Station


class Ragnhild:                           # a producer: her sheet leaves when it's full, or `patience` after its first bird
    def __init__(self, port, full=16, patience=1.0):
        self.line, self.full, self.patience = Line(port), full, patience
        self.birds, self.since, self.sent = [], None, []
        self.lock, self.open = threading.Condition(), True
        self.thread = threading.Thread(target=self.watch, daemon=True)
        self.thread.start()

    def see(self, bird):
        with self.lock:
            self.birds.append(bird)
            self.since = self.since or time.monotonic()
            if len(self.birds) >= self.full:
                self.send("full")

    def send(self, why):
        first, _ = self.line.ask(b"P", 17, wait=5000, raw=sheet(self.birds))
        self.sent.append((first, len(self.birds), why))
        self.birds, self.since = [], None
        self.lock.notify_all()

    def watch(self):
        with self.lock:
            while self.open:
                if self.birds and time.monotonic() - self.since >= self.patience:
                    self.send("waited")
                self.lock.wait(0.02)

    def close(self):
        with self.lock:
            while self.birds:
                self.lock.wait()
            self.open = False
        self.thread.join()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as home:
        jarle = Station(home)
        ragnhild = Ragnhild(jarle.port)
        for i in range(40):
            ragnhild.see(f"gull {i}")
        ragnhild.close()
        print(f"{jarle.calls} calls for 40 birds")
        for first, count, why in ragnhild.sent:
            print(f"  stamped {first:2}, {count:2} birds, {why}")
```

```text
$ python3 step4.py
3 calls for 40 birds
  stamped  0, 16 birds, full
  stamped 16, 16 birds, full
  stamped 32,  8 birds, waited
```

Three calls instead of 40. The last eight birds left because the patience was over.

**Step 5: readers who wait.** Two small classes. `Patient.fetch` is the whole of long polling: wait on a condition, answer when it's true or when the time is up.

```python
# Step 5: readers. Each comes when they like and says a number. If there's nothing new, they wait at the counter for a while.
import sys, tempfile, threading
from step1 import birds, sheet
from step3 import OK, Line, Station


class Patient(Station):
    def limit(self, n):                   # readers get everything below this number
        return self.folders[n].next

    def fetch(self, n, number, wait, who):
        with self.news[n]:
            self.news[n].wait_for(lambda: self.limit(n) > number, wait / 1000)
            return OK, self.limit(n), self.folders[n].read(number, self.limit(n))


class Reader:                             # a consumer: its bookmark is one number, and it keeps it itself
    def __init__(self, port, name):
        self.line, self.name, self.bookmark, self.fetches, self.seen = Line(port), name, 0, 0, []

    def fetch(self, wait=0):
        self.fetches += 1
        _, raw = self.line.ask(b"F", 17, self.bookmark, wait)
        new = [b for b in birds(raw) if b[0] >= self.bookmark]            # the first sheet can begin before the bookmark
        self.seen += new
        self.bookmark += len(new)
        return len(new)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as home:
        jarle = Patient(home)
        post = Line(jarle.port)
        kerstin, wendell, paper = (Reader(jarle.port, n) for n in ("Kerstin", "Mr. Wendell", "the newspaper"))
        for n in range(4):
            post.ask(b"P", 17, raw=sheet([f"gull {n * 16 + i}" for i in range(16)]))
        print("Mr. Wendell gets", wendell.fetch(), "birds and is up to date")
        print("he asks again and waits 0.3 s in vain:", wendell.fetch(300), "birds")
        waiting = threading.Thread(target=wendell.fetch, args=(20000,))
        waiting.start()                                                   # he's at the counter before the birds are there
        post.ask(b"P", 17, raw=sheet([f"gull {64 + i}" for i in range(16)]))
        waiting.join()
        print(f"he waits again, a sheet comes, and he has it: {len(wendell.seen)} birds after {wendell.fetches} fetches")
        print("Kerstin comes for the first time in the evening:", kerstin.fetch(), "birds in 1 fetch")
        paper.bookmark = 70
        print("the newspaper only wants the end:", paper.fetch(), "birds, the first is", paper.seen[0])
        print("the folder was written once, 5 sheets, and nobody's visit changed it:", jarle.folders[17].next, "birds")
```

```text
$ python3 step5.py
Mr. Wendell gets 64 birds and is up to date
he asks again and waits 0.3 s in vain: 0 birds
he waits again, a sheet comes, and he has it: 80 birds after 3 fetches
Kerstin comes for the first time in the evening: 80 birds in 1 fetch
the newspaper only wants the end: 10 birds, the first is (70, 'gull 70')
the folder was written once, 5 sheets, and nobody's visit changed it: 80 birds
```

Mr. Wendell was at the counter before the fifth sheet was there. And the station has no list of its readers: the bookmark is a field of `Reader`.

**Step 6: two copies.** A copy is a reader that keeps the sheets. The leader looks at what each copy asks for, and from that it knows what they have, as in Embla's case.

```python
# Step 6: two other stations copy the folder. They're readers too. Ragnhild's thank-you waits until both have her sheet.
import os, sys, tempfile, threading, time
from step1 import birds, sheet
from step2 import Folder
from step3 import NO, OK, Line
from step5 import Patient, Reader


class Leader(Patient):
    def __init__(self, home, copies=(b"island", b"lighthouse")):
        self.has = {c: 0 for c in copies}                                 # up to which number each copy has everything
        super().__init__(home)

    def limit(self, n):                                                   # the high watermark
        return min([self.folders[n].next, *self.has.values()])

    def put(self, n, wait, raw):
        code, first, why = super().put(n, wait, raw)
        if code == OK:
            with self.news[n]:
                need = first + int.from_bytes(raw[8:10], "big")
                if not self.news[n].wait_for(lambda: self.limit(n) >= need, wait / 1000):
                    return NO, -1, b"no answer from the copies in time. Nobody knows yet whether it will count"
        return code, first, why

    def fetch(self, n, number, wait, who):
        if who not in self.has:
            return super().fetch(n, number, wait, who)
        with self.news[n]:                                                # a copy asks from 48 on: so it has everything below 48
            self.has[who] = number
            self.news[n].notify_all()
            self.news[n].wait_for(lambda: self.folders[n].next > number, wait / 1000)
            return OK, self.folders[n].next, self.folders[n].read(number)


class Copy:
    def __init__(self, port, name, home):
        self.folder, self.line, self.name, self.on = Folder(os.path.join(home, "17")), Line(port), name, True
        self.thread = threading.Thread(target=self.run, daemon=True)
        self.thread.start()

    def run(self):
        while self.on:
            try:
                _, raw = self.line.ask(b"F", 17, self.folder.next, 200, self.name)
            except (OSError, ValueError):
                return
            at = 0
            while at < len(raw) and self.on:                              # sheet by sheet, the same bytes with the same stamp
                size = 18 + int.from_bytes(raw[at + 10:at + 14], "big")
                self.folder.put(raw[at:at + size])
                at += size

    def stop(self):
        self.on = False
        self.thread.join()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b, tempfile.TemporaryDirectory() as c:
        jarle = Leader(a)
        island, lighthouse = Copy(jarle.port, b"island", b), Copy(jarle.port, b"lighthouse", c)
        post, wendell = Line(jarle.port), Reader(jarle.port, "Mr. Wendell")
        for n in range(3):
            post.ask(b"P", 17, wait=20000, raw=sheet([f"gull {n * 16 + i}" for i in range(16)]))
        print("3 thank-yous. Island and lighthouse have", island.folder.next, "and", lighthouse.folder.next, "birds")
        files = [open(os.path.join(d, "17"), "rb").read() for d in (a, b, c)]
        print("the three files are the same, byte for byte:", files[0] == files[1] == files[2])
        lighthouse.stop()
        try:
            post.ask(b"P", 17, wait=500, raw=sheet(["the eagle"]))
        except ValueError as no:
            print("the lighthouse sleeps:", no)
        print("Jarle has", jarle.folders[17].next, "birds. Mr. Wendell gets", wendell.fetch(), "of them")
```

```text
$ python3 step6.py
3 thank-yous. Island and lighthouse have 48 and 48 birds
the three files are the same, byte for byte: True
the lighthouse sleeps: no answer from the copies in time. Nobody knows yet whether it will count
Jarle has 49 birds. Mr. Wendell gets 48 of them
```

The eagle is in Jarle's folder, and nobody is told about it: Ragnhild gets no thank-you and Mr. Wendell no bird. Its place is behind the high watermark, `limit` in the program.

**Step 7: the fire.** The leader is a program of its own now, and it's killed.

```python
# Step 7: Jarle's station burns down (kill -9). The island goes on with its copy.
import atexit, os, signal, subprocess, sys, tempfile, threading
from step1 import sheet
from step3 import Line
from step5 import Patient, Reader
from step6 import Copy, Leader

if sys.argv[1:2] == ["station"]:                                          # the leader is a program of its own
    signal.signal(signal.SIGTERM, lambda *_: os._exit(0))
    print(Leader(sys.argv[2]).port, flush=True)
    sys.stdin.read()                                                      # ends when the parent is gone
    os._exit(0)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b, tempfile.TemporaryDirectory() as c:
        child = subprocess.Popen([sys.executable, __file__, "station", a], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        atexit.register(child.kill)
        port = int(child.stdout.readline())
        island, lighthouse = Copy(port, b"island", b), Copy(port, b"lighthouse", c)
        post, thanked = Line(port), 0
        for n in range(12):
            post.ask(b"P", 17, wait=20000, raw=sheet([f"gull {n * 16 + i}" for i in range(16)]))
            thanked += 16
        island.stop(), lighthouse.stop()                                  # the line to the coast is cut first
        try:
            post.ask(b"P", 17, wait=300, raw=sheet(["the eagle"]))
        except ValueError:
            print("the eagle got no thank-you")
        child.send_signal(signal.SIGKILL)
        child.wait()
        with open(os.path.join(a, "17"), "ab") as torn:
            torn.write(sheet(["a stork"])[:20])                           # what a crash in the middle of a write leaves behind
        print(f"Jarle's station is gone. Thanked for {thanked} birds, the island has {island.folder.next}")
        new = Patient(b)
        first, _ = Line(new.port).ask(b"P", 17, raw=sheet(["a crane"]))
        print("the island goes on. The crane gets the number", first)
        kerstin = Reader(new.port, "Kerstin")
        kerstin.fetch()
        print("Kerstin reads", len(kerstin.seen), "birds. The last:", kerstin.seen[-1])
        assert [b for _, b in kerstin.seen[:thanked]] == [f"gull {i}" for i in range(thanked)]
        old = Patient(a).folders[17]
        print("Jarle's folder, opened again: next number", old.next, "- half a sheet was cut off, and his bird 192 is an eagle")
```

```text
$ python3 step7.py
the eagle got no thank-you
Jarle's station is gone. Thanked for 192 birds, the island has 192
the island goes on. The crane gets the number 192
Kerstin reads 193 birds. The last: (192, 'a crane')
Jarle's folder, opened again: next number 193 - half a sheet was cut off, and his bird 192 is an eagle
```

All 192 birds that were thanked for are there. The eagle isn't, and nobody was promised that it would be. Ragnhild has to send it again. (If Jarle had only been slow, it would then be in his folder twice. This toy can't recognize a repeat. Kafka can: [`CL-06`](#cl-06).) In Jarle's old folder, number 192 is an eagle, on the island it's a crane. If he comes back, he has to throw the eagle away before he may be a copy: that's in [In-Sync Replicas & the High Watermark](../../log-internals/in-sync-replicas-the-high-watermark/README.md).

**What's missing compared with Kafka**: files that are closed and deleted, controllers that choose the new leader (here the program did), a list of copies that may shrink (exercise 2), groups, the recognition of repeats, and the look at each record: this station believes the number on the outside.

<a id="by-33"></a>
## `BY-33` Break It
<!-- Build Your Own |  | Send the student, and see who waits -->
Now Tuva comes. Save this one as `break1.py` in the same folder. The table holds the last 160 birds, and a way to the cellar takes half a second. Each time she sends Jarle down, Mr. Wendell, Ragnhild and Kerstin come to the counter.

```python
# Break it: Tuva wants last October. The table holds the newest birds, everything older lies in the cellar.
#   one: a single Jarle.  three: three people at the counter.  helper: somebody else goes down, Jarle stays.
import sys, tempfile, threading, time
from step1 import sheet
from step3 import OK, Line
from step5 import Patient, Reader

TABLE, TRIP = 160, 0.5                                                    # birds on the table, seconds for one way to the cellar


class Busy(Patient):
    def __init__(self, home, way):
        self.way, self.desks, self.seats = way, [threading.Lock() for _ in range(3 if way == "three" else 1)], {}
        self.trips, self.going = 0, [threading.Semaphore(0) for _ in range(3)]
        super().__init__(home)

    def desk(self):                                                       # each line stays with one person at the counter
        me = threading.get_ident()
        return self.desks[self.seats.setdefault(me, len(self.seats)) % len(self.desks)]

    def cellar(self):
        for visitor in self.going:                                        # everybody comes just now
            visitor.release()
        time.sleep(TRIP)
        self.trips += 1

    def put(self, n, wait, raw):
        with self.desk():
            return super().put(n, wait, raw)

    def fetch(self, n, number, wait, who):
        old = number < self.folders[n].next - TABLE
        if old and self.way == "helper":
            self.cellar()
        with self.desk():
            if old and self.way != "helper":
                self.cellar()
            with self.news[n]:                                            # reading and writing share one file handle
                return OK, self.folders[n].next, self.folders[n].read(number, most=1500)


def play(way):
    with tempfile.TemporaryDirectory() as home:
        jarle = Busy(home, way)
        tuva, wendell, kerstin = (Reader(jarle.port, n) for n in ("Tuva", "Mr. Wendell", "Kerstin"))
        post = Line(jarle.port)
        for n in range(40):
            jarle.folders[17].put(sheet([f"gull {n * 16 + i}" for i in range(16)]))
        wendell.bookmark = kerstin.bookmark = 600
        tuva.fetch(), wendell.fetch(), post.ask(b"P", 17, raw=sheet(["gull"])), kerstin.fetch()      # now each has a place
        for visitor in jarle.going:
            visitor.acquire()
        visits = {"Mr. Wendell": wendell.fetch, "Ragnhild": lambda: post.ask(b"P", 17, raw=sheet(["gull"])), "Kerstin": kerstin.fetch}
        waited = dict.fromkeys(visits, 0)

        def visit(name, begun):
            begun.acquire()
            before = jarle.trips
            visits[name]()
            waited[name] += jarle.trips > before

        for _ in range(3):
            people = [threading.Thread(target=visit, args=a) for a in zip(visits, jarle.going)]
            for p in people:
                p.start()
            tuva.fetch()
            for p in people:
                p.join()
        return waited


for way in sys.argv[1:] or ["one", "three", "helper"]:
    if way not in ("one", "three", "helper"):
        sys.exit("one, three or helper")
    print(f"{way:6}  3 ways to the cellar. Had to wait:", ", ".join(f"{name} {n} times" for name, n in play(way).items()))
```

```text
$ python3 break1.py
one     3 ways to the cellar. Had to wait: Mr. Wendell 3 times, Ragnhild 3 times, Kerstin 3 times
three   3 ways to the cellar. Had to wait: Mr. Wendell 0 times, Ragnhild 0 times, Kerstin 3 times
helper  3 ways to the cellar. Had to wait: Mr. Wendell 0 times, Ragnhild 0 times, Kerstin 0 times
```

- **`one`**: everybody waits for every walk, although what they want takes no time at all.
- **`three`**: like a broker with three network threads. The connections are dealt out in turn, and Kerstin has the same person as Tuva. She waits, the others don't. If you have three groups and one of them is always slow while somebody reads old data, this is why.
- **`helper`**: somebody else walks, as Pim does. Nobody waits except Tuva. Kafka has such a helper only for data that was moved to a separate store ([`OP-23`](#op-23)).

Run one alone with `python3 break1.py three`.

<a id="by-34"></a>
## `BY-34` Exercises
<!-- Build Your Own |  | Four tasks with answers, from a sum to a new feature -->
**1. The night.** At night there's a tenth of the peak's clicks. How many clicks does a batch hold with keys and 5 ms, and does 50 ms change much?

<details><summary>Answer</summary>

By hand: 1,450 / 6 = 242 clicks a second for each broker. In 5 ms another 1.2 arrive after the first one, so 2.2 clicks in a request, and nearly each has a partition of its own.

```text
$ python3 batches.py night
a tenth of the clicks,  5 ms: 1.1 clicks per batch, 2.2 per request
a tenth of the clicks, 20 ms: 1.3 clicks per batch, 5.8 per request
a tenth of the clicks, 50 ms: 1.7 clicks per batch, 13.1 per request
```

At 50 ms it's 1.7 clicks: as many as at the peak with 5 ms. At night that doesn't matter, because there's little to do. Batches grow by themselves when they're needed most.

</details>

**2. The list.** In step 6 one sleeping copy stops everybody. Change `Leader`: a copy that hasn't asked for a second is taken off the list. But if fewer than two are left, Jarle included, a new sheet is refused before it's written.

<details><summary>Answer</summary>

```python
# Exercise 2: a copy that hasn't asked for a second is taken off the list. With fewer than two on the list nothing new is accepted.
import tempfile, threading, time
from step1 import sheet
from step3 import NO, Line
from step5 import Reader
from step6 import Copy, Leader


class List(Leader):
    def __init__(self, home, silence=1.0, least=2):
        self.last, self.silence, self.least = {}, silence, least
        super().__init__(home)
        self.last = dict.fromkeys(self.has, time.monotonic())             # both begin on the list

    def limit(self, n):
        now = time.monotonic()
        on = [self.has[c] for c in self.has if now - self.last[c] < self.silence]
        if len(on) + 1 >= self.least:
            self.high = max(self.high, min([self.folders[n].next, *on]))  # it never goes back: what was shown stays shown
        return self.high

    high = 0

    def fetch(self, n, number, wait, who):
        if who in self.has:                                               # a reader is no copy
            self.last[who] = time.monotonic()
        return super().fetch(n, number, wait, who)

    def put(self, n, wait, raw):
        now = time.monotonic()
        if 1 + sum(now - t < self.silence for t in self.last.values()) < self.least:
            return NO, -1, b"refused, nothing was written: too few copies"
        end = now + wait / 1000
        answer = threading.Thread(target=self.nudge, args=(n, end), daemon=True)
        answer.start()
        return super().put(n, wait, raw)

    def nudge(self, n, end):                                              # time passes without a message: look again
        while time.monotonic() < end:
            time.sleep(0.1)
            with self.news[n]:
                self.news[n].notify_all()


with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b, tempfile.TemporaryDirectory() as c:
    jarle = List(a)
    island, lighthouse = Copy(jarle.port, b"island", b), Copy(jarle.port, b"lighthouse", c)
    post = Line(jarle.port)
    print("three on the list:", post.ask(b"P", 17, wait=20000, raw=sheet(["gull"]))[0])
    lighthouse.stop()
    print("the lighthouse sleeps, a second later it's off the list:", post.ask(b"P", 17, wait=20000, raw=sheet(["tern"]))[0])
    island.stop()
    time.sleep(1.2)
    try:
        post.ask(b"P", 17, wait=2000, raw=sheet(["crane"]))
    except ValueError as no:
        print("the island too:", no)
    print("birds in Jarle's folder:", jarle.folders[17].next, "- and Mr. Wendell still gets", Reader(jarle.port, "Mr. Wendell").fetch())
```

```text
$ python3 ex2.py
three on the list: 0
the lighthouse sleeps, a second later it's off the list: 1
the island too: refused, nothing was written: too few copies
birds in Jarle's folder: 2 - and Mr. Wendell still gets 2
```

The tern waited about a second, until the lighthouse was off the list. The crane was refused at once, and it isn't in the folder. In Kafka these are `replica.lag.time.max.ms` and `min.insync.replicas`. And the last line shows a rule that's easy to break: what a reader was once given can't disappear only because the list gets shorter. So `limit` never goes back.

</details>

**3. Squeezed sheets.** Let Ragnhild compress the inside of a sheet. How much of the station's code do you have to change? What does the size of a sheet do to the result?

<details><summary>Answer</summary>

None. `Folder` reads the number of birds on the outside, and the checksum is made over the squeezed bytes. The price: if the outside says 16 and inside are 15, the station doesn't notice. Kafka's broker unpacks each batch once, counts, and then stores the squeezed bytes.

```python
# Exercise 3: Ragnhild squeezes the inside of a sheet. Jarle's code stays as it is, because he passes on what he got.
import json, os, struct, tempfile, zlib
from step1 import OUTSIDE, birds, sheet
from step2 import Folder


def squeezed(clicks):
    _, count, _, _ = OUTSIDE.unpack_from(sheet(clicks))
    inside = zlib.compress(sheet(clicks)[OUTSIDE.size:], 6)
    return OUTSIDE.pack(-1, count, len(inside), zlib.crc32(inside)) + inside


def opened(raw):                                                          # the reader's side, one sheet
    number, count, size, _ = OUTSIDE.unpack_from(raw)
    inside = zlib.decompress(raw[OUTSIDE.size:OUTSIDE.size + size])
    return list(birds(OUTSIDE.pack(number, count, len(inside), 0) + inside))


clicks = [json.dumps({"customer": f"c{i * 7919 % 100003}", "page": "/product/" + str(i * 104729 % 1000003), "at": 1797850000000 + i * 5,
                      "agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 26_1 like Mac OS X)", "country": "PT", "referrer": "/search?q=shoes"})
          for i in range(1600)]
plain = sum(len(sheet([c])) for c in clicks)
with tempfile.TemporaryDirectory() as home:
    for full in (1, 16, 100):
        folder = Folder(os.path.join(home, str(full)))
        for i in range(0, 1600, full):
            folder.put(squeezed(clicks[i:i + full]))
        first = opened(folder.read(0, most=1))
        assert folder.next == 1600 and first == list(enumerate(clicks[:full]))
        print(f"{full:3} clicks on a sheet: {round(100 * folder.end / plain, -1):3.0f} % of the bytes, rounded to tens")
```

```text
$ python3 ex3.py
  1 clicks on a sheet:  90 % of the bytes, rounded to tens
 16 clicks on a sheet:  10 % of the bytes, rounded to tens
100 clicks on a sheet:  10 % of the bytes, rounded to tens
```

One click alone has little in it that repeats. Sixteen have the same names of fields, the same browser and the same country sixteen times. These clicks are made up and very much alike, so real ones shrink less. The order stays: larger batches compress better.

</details>

**4. The limit.** Broker 1 has to be complete again within 12 hours. Which limit do you set on an average day, and which on the day of the yearly peak?

<details><summary>Answer</summary>

By hand: 3,500,000 MB in 43,200 s are 81 MB/s, and what's new comes on top: 5.8 or 58 MB/s.

```text
$ python3 sums.py limit
done in 12 hours, average: at least 87 MB/s
done in 12 hours, yearly peak: at least 139 MB/s
```

On the peak day that's also what the five others have to read from their disks in addition, 81 / 5 = 16 MB/s each. That isn't much for the disks. Whether the network threads can bear it, the p99 of the producers shows after a minute.

</details>

The programs behind the tables of Level 2 and 3 are `sums.py`, `batches.py`, `student.py`, `timeline.py`, `wire.py` and `bench.py`.

# Reference
For looking up: wrong sentences, settings, sums, words and sources.

<a id="rf-35"></a>
## `RF-35` What People Get Wrong
<!-- Reference | To look up | Nine sentences that sound right -->
| What people say | What's true |
|---|---|
| "Kafka is fast because it keeps everything in memory" | It writes everything to files. The memory is the operating system's page cache, and it holds the last hours ([`CP-10`](#cp-10)) |
| "`acks=all` means that three copies have it" | It means all that keep up right now. Without `min.insync.replicas=2` that can be one ([`CL-08`](#cl-08)) |
| "`acks=all` means that it's on a disk" | It's in the memory of several computers ([`PE-22`](#pe-22)) |
| "Our batches are 16 KB, that's the default" | 16 KB is the upper limit. With keys and many partitions a batch often holds one or two records ([`PE-21`](#pe-21)) |
| "Readers don't disturb each other" | Not in the log. But they share the network threads and the port ([`OP-23`](#op-23), [`RC-30`](#rc-30)) |
| "If a broker dies, Kafka makes new copies elsewhere" | It doesn't. It chooses new leaders. The third copy is missing until the broker is back or somebody moves the partitions |
| "More partitions make it faster" | For the readers, up to a point. For the batches it's the other way round ([`CP-11`](#cp-11)) |
| "A slow producer means slow brokers" | Often it's `linger.ms`, a full buffer, or a broker that failed seconds ago ([`OP-25`](#op-25)) |
| "Kafka needs ZooKeeper" | Not since 4.0 ([`CL-05`](#cl-05)) |

<a id="rf-36"></a>
## `RF-36` Key Settings by Version
<!-- Reference |  | What changed between versions, and what this page would set -->
| Setting | Default in 4.4 | Was | For the reference cluster |
|---|---|---|---|
| `acks` (producer) | all | 1 before 3.0 | all |
| `enable.idempotence` (producer) | true | false before 3.0. A bug left it off in 3.0.0 and 3.1.0 [[34]](#r34) | true |
| `linger.ms` (producer) | 5 | 0 before 4.0 | 5. With 20 a batch would hold 4.7 clicks instead of 1.7, and a click would wait 10.2 ms on average instead of 2.7 ([`PE-21`](#pe-21)) |
| `compression.type` (producer) | none | | zstd |
| `buffer.memory` (producer) | 32 MiB | | 256 MiB ([`OP-25`](#op-25)) |
| `min.insync.replicas` (topic) | 1 | | 2 |
| `broker.rack` (broker) | not set | | the zone |
| `retention.ms` (topic) | 7 days | | 7 days |
| `num.network.threads` (broker) | 3 | | more, if the idle value falls below 0.3 |
| `client.rack` (consumer) | empty | | the zone, together with the selector of [`CP-12`](#cp-12) |

Other libraries have defaults of their own. librdkafka, on which Confluent's clients for Python, Go and C# are built, leaves idempotence off [[36]](#r36).

Sources: [[2]](#r2)[[3]](#r3)[[4]](#r4)[[8]](#r8)[[34]](#r34)

<a id="rf-37"></a>
## `RF-37` Formulas
<!-- Reference |  | Seven sums that size a cluster -->
With W = MB/s written, C = copies, G = groups, B = brokers, D = days:

| What | Formula | Reference cluster at the peak |
|---|---|---|
| Into each broker | W × C / B | 116 × 3 / 6 = 58 MB/s |
| Out of each broker | W × (C − 1 + G) / B | 116 × 5 / 6 = 96.7 MB/s |
| Highest load that survives one failure | (B − 1) / B | 83 % |
| Disk for each broker | TB a day × D × C / B | 1 × 7 × 3 / 6 = 3.5 TB |
| How far the memory reaches back | page cache / (W × C / B) | 50,000 / 58 = 862 s = 14 min |
| Hours to fill a new broker | disk / (limit − into each broker) | 3,500,000 / (100 − 58) = 83,333 s = 23.1 h |
| Buffer that survives a failure, two brokers in each zone | W × (B − 1) / B × 9 s / producers | 97 × 9 / 8 = 109 MB |

<a id="rf-38"></a>
## `RF-38` Glossary
<!-- Reference |  | The words of this page with an everyday image -->
| Word | Meaning | At the coast |
|---|---|---|
| Batch | records that are sent, stored and read as one piece | the envelope |
| Controller | keeps the list of leaders and chooses new ones | the office that names the head of each station |
| Follower | broker with a copy that fetches from the leader | the messenger from the island |
| High watermark | number up to which all copies that keep up have everything | the last bird for which "it's safe" was said |
| `linger.ms` | longest wait for company in a batch | five minutes |
| Long polling | asking before something is there, and waiting at the server | Mr. Wendell at the counter |
| Page cache | files that the operating system keeps in memory | the table |
| Purgatory | place for requests that wait for something | the bench beside the counter |
| Quota | limit for one client on each broker | one box an hour |
| Throttle | limit for the traffic between brokers | how many envelopes the messenger may carry at once |
| Tiered storage | old files lie in an object store | a warehouse in the next town, with staff of its own |
| Zone | building with its own power and network | a stretch of the coast |

Who owns what in this archive: the idea of a log in [Log-Based Streaming](../../messaging-models/log-based-streaming/README.md), groups in [Consumer Groups](../../messaging-models/consumer-groups/README.md), copies in [In-Sync Replicas](../../log-internals/in-sync-replicas-the-high-watermark/README.md), transactions in [Exactly-Once Processing](../../delivery-guarantees/exactly-once-processing/README.md), and the source code with the state of each release in [Apache Kafka](../../../systems/apache-kafka/README.md).

<a id="rf-39"></a>
## `RF-39` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Apache Kafka 4.4 documentation, Design [link](https://kafka.apache.org/44/design/design/) | `read` |
| <a id="r2"></a>2 | Apache Kafka 4.4 documentation, Broker Configs [link](https://kafka.apache.org/44/configuration/broker-configs/) | `read` |
| <a id="r3"></a>3 | Apache Kafka 4.4 documentation, Producer Configs [link](https://kafka.apache.org/44/configuration/producer-configs/) | `read` |
| <a id="r4"></a>4 | Apache Kafka 4.4 documentation, Consumer Configs [link](https://kafka.apache.org/44/configuration/consumer-configs/) | `read` |
| <a id="r5"></a>5 | Apache Kafka 4.4 documentation, Basic Kafka Operations [link](https://kafka.apache.org/44/operations/basic-kafka-operations/) | `read` |
| <a id="r6"></a>6 | Apache Kafka 4.4 documentation, Monitoring [link](https://kafka.apache.org/44/operations/monitoring/) | `read` |
| <a id="r7"></a>7 | Apache Kafka 4.4 documentation, Hardware and OS [link](https://kafka.apache.org/44/operations/hardware-and-os/) | `read` |
| <a id="r8"></a>8 | Apache Kafka 4.4 documentation, Upgrading [link](https://kafka.apache.org/44/getting-started/upgrade/) | `read` |
| <a id="r9"></a>9 | Apache Kafka 4.4.0, `ProduceRequest.json` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/resources/common/message/ProduceRequest.json) | `read` |
| <a id="r10"></a>10 | Apache Kafka 4.4.0, `ProduceResponse.json` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/resources/common/message/ProduceResponse.json) | `read` |
| <a id="r11"></a>11 | Apache Kafka 4.4.0, `RecordAccumulator.java`, `drainBatchesForOneNode` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/clients/producer/internals/RecordAccumulator.java) | `read` |
| <a id="r12"></a>12 | Apache Kafka 4.4.0, `SslTransportLayer.java` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/common/network/SslTransportLayer.java) | `read` |
| <a id="r13"></a>13 | Apache Kafka 4.4.0, `PlaintextTransportLayer.java` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/common/network/PlaintextTransportLayer.java) | `read` |
| <a id="r14"></a>14 | Apache Kafka 4.4.0, `ReplicaManager.scala`, `shouldLeaderThrottle` and `isr-expiration` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/core/src/main/scala/kafka/server/ReplicaManager.scala) | `read` |
| <a id="r15"></a>15 | Apache Kafka 4.4.0, `ProducerStateEntry.java` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/storage/src/main/java/org/apache/kafka/storage/internals/log/ProducerStateEntry.java) | `read` |
| <a id="r16"></a>16 | Apache Kafka 4.4.0, `SocketServer.scala` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/core/src/main/scala/kafka/network/SocketServer.scala) | `read` |
| <a id="r17"></a>17 | Yuto Kawamura, KAFKA-7504, "Broker performance degradation caused by call of sendfile reading disk in network thread", 14 October 2018, open [link](https://issues.apache.org/jira/browse/KAFKA-7504) | `read` |
| <a id="r18"></a>18 | Jay Kreps, "Benchmarking Apache Kafka: 2 Million Writes Per Second (On Three Cheap Machines)", LinkedIn, 27 April 2014 [link](https://engineering.linkedin.com/kafka/benchmarking-apache-kafka-2-million-writes-second-three-cheap-machines) | `read` |
| <a id="r19"></a>19 | Kreps, Narkhede, Rao, "Kafka: a Distributed Messaging System for Log Processing", NetDB 2011 [link](https://notes.stephenholiday.com/Kafka.pdf) | `read` |
| <a id="r20"></a>20 | PagerDuty, "August 28 Kafka Outages: What Happened and How We're Improving", 4 September 2025 [link](https://www.pagerduty.com/eng/august-28-kafka-outages-what-happened-and-how-were-improving/) | `read` |
| <a id="r21"></a>21 | Parse.ly, "Kafkapocalypse: a postmortem on our service outage", March 2015 [link](https://blog.parse.ly/kafkapocalypse/) | `read` |
| <a id="r22"></a>22 | Jon Lee, Wesley Wu, "How LinkedIn customizes Apache Kafka for 7 trillion messages per day", 8 October 2019 [link](https://www.linkedin.com/blog/engineering/open-source/apache-kafka-trillion-messages) | `read` |
| <a id="r23"></a>23 | Onur Karaman, Xiongqi Wu, "Introducing Northguard and Xinfra: scalable log storage at LinkedIn", 25 June 2025 [link](https://www.linkedin.com/blog/engineering/infrastructure/introducing-northguard-and-xinfra) | `read` |
| <a id="r24"></a>24 | KIP-1150: Diskless Topics, state of 2 March 2026: accepted [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-1150%3A+Diskless+Topics) | `read` |
| <a id="r25"></a>25 | KIP-405: Kafka Tiered Storage, state of 11 June 2025 [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-405%3A+Kafka+Tiered+Storage) | `read` |
| <a id="r26"></a>26 | Apache Kafka 4.4 documentation, Tiered Storage [link](https://kafka.apache.org/44/operations/tiered-storage/) | `read` |
| <a id="r27"></a>27 | KIP-936: Throttle number of active PIDs, state of 13 June 2024: under discussion [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-936%3A+Throttle+number+of+active+PIDs) | `read` |
| <a id="r28"></a>28 | KIP-854: Separate configuration for producer ID expiry [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-854+Separate+configuration+for+producer+ID+expiry) | `read` |
| <a id="r29"></a>29 | WarpStream documentation, Architecture, opened December 2026 [link](https://docs.warpstream.com/warpstream/overview/architecture) | `read` |
| <a id="r30"></a>30 | Wikitech (Wikimedia Foundation), Kafka, opened December 2026 [link](https://wikitech.wikimedia.org/wiki/Kafka) | `read` |
| <a id="r31"></a>31 | Apache Kafka 4.4.0 Release Announcement, 22 October 2026 [link](https://kafka.apache.org/blog/2026/10/22/apache-kafka-4.4.0-release-announcement/) | `read` |
| <a id="r32"></a>32 | Redpanda documentation, Architecture, opened December 2026 [link](https://docs.redpanda.com/current/get-started/architecture/) | `read` |
| <a id="r33"></a>33 | KIP-112: Handle disk failure for JBOD [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-112%3A+Handle+disk+failure+for+JBOD) | `read` |
| <a id="r34"></a>34 | Apache Kafka 3.9 documentation, Upgrading, notes on 3.0 to 3.2 [link](https://kafka.apache.org/39/getting-started/upgrade/) | `read` |
| <a id="r35"></a>35 | Apache Kafka 4.4.0, `ConfigHandler.scala`, `BrokerConfigHandler` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/core/src/main/scala/kafka/server/ConfigHandler.scala) | `read` |
| <a id="r36"></a>36 | librdkafka 2.16.0, `CONFIGURATION.md` [link](https://raw.githubusercontent.com/confluentinc/librdkafka/v2.16.0/CONFIGURATION.md) | `read` |
| <a id="r37"></a>37 | Apache Kafka 4.4.0, `DelayedProduce.java` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/server/src/main/java/org/apache/kafka/server/purgatory/DelayedProduce.java) | `read` |
