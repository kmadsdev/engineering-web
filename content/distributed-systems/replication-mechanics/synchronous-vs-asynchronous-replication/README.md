<!-- AD-08.48 | deep | M -->
# Synchronous vs Asynchronous Replication
`AD-08.48` [Distributed Systems](../../README.md) › Replication › Replication Mechanics · about 65 minutes

A database keeps a copy of everything on a second machine. When it tells you "saved", has the second machine got it already, or will it get it in a moment? The first answer costs waiting, the second one loses the last moments when a machine dies. This matters for every payment, order and message that somebody has been promised. After this page you can say for each kind of data what a "yes" should wait for, compute what the waiting costs and what the haste loses, and notice when a system has quietly stopped waiting.

**Needs**: [Single-Leader Replication](../../replication-topologies/single-leader-replication/README.md), [fsync & Write Durability](../../../operating-systems-virtualization/input-output/fsync-write-durability/README.md). **Leads to**: [Failover & Promotion](../failover-promotion/README.md), [RPO & RTO](../../../reliability-performance/disaster-recovery/rpo-rto/README.md), [Geo-Replication](../geo-replication/README.md), [Group Commit](../../../data-storage/read-vs-write-trade-offs/group-commit/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Splash at the Finish</a></td><td>How a picture that somebody has seen can exist nowhere</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">"I Have It"</a></td><td>What it costs to lose nothing</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Sleeping Laptop</a></td><td>How a safe setting turns into the other one without a word</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Camera to Database</a></td><td>The same choice behind every "saved" that you read on a screen</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Choosing a Level -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Choosing a Level</h3>
    <h8>What a yes stands for</h8></td>
    <td nowrap><code>CL-05</code></td><td><a href="#cl-05">Commit Levels</a></td><td>Five moments at which PostgreSQL can say yes</td></tr>
    <tr><td nowrap><code>CL-06</code></td><td><a href="#cl-06">Data Loss by Level</a></td><td>Which accident takes which confirmed commits</td></tr>
    <tr><td nowrap><code>CL-07</code></td><td><a href="#cl-07">Choosing per Transaction</a></td><td>Payments that wait and page views that don't, in one database</td></tr>
    <!-- Followers & Failures -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Followers & Failures</h3>
    <h8>Who has to answer</h8></td>
    <td nowrap><code>SF-08</code></td><td><a href="#sf-08">One Follower, Any or All</a></td><td>Why a second listener is worth more than a better first one</td></tr>
    <tr><td nowrap><code>SF-09</code></td><td><a href="#sf-09">When Nobody Answers</a></td><td>Stop writing or stop promising: there's no third way</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 29 minutes</td></tr>
    <!-- The Commit Wait -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Commit Wait</h3>
    <h8>From picture 300 to T1</h8></td>
    <td nowrap><code>CW-10</code></td><td><a href="#cw-10">One Commit in Slow Motion</a></td><td>Who has a yes when the building dies after one millisecond</td></tr>
    <tr><td nowrap><code>CW-11</code></td><td><a href="#cw-11">The Wait Inside PostgreSQL</a></td><td>Three queues, one position in the log, and locks that stay</td></tr>
    <tr><td nowrap><code>CW-12</code></td><td><a href="#cw-12">Canceled Waits & Silence</a></td><td>Why "not replicated" never means "not done"</td></tr>
    <tr><td nowrap><code>CW-13</code></td><td><a href="#cw-13">Vanished Reads</a></td><td>When others may see a change that only one machine has</td></tr>
    <!-- Costs in Numbers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Costs in Numbers</h3>
    <h8>What the waiting costs</h8></td>
    <td nowrap><code>ME-14</code></td><td><a href="#me-14">Measured: Time per Commit</a></td><td>Five levels on two real servers, and why medians don't add up</td></tr>
    <tr><td nowrap><code>ME-15</code></td><td><a href="#me-15">Throughput & Hot Rows</a></td><td>Waiting costs connections, and throughput only when these or one row run out</td></tr>
    <tr><td nowrap><code>ME-16</code></td><td><a href="#me-16">Loss Window in a Stall</a></td><td>Why the follower falls behind without limit only when nobody waits for it</td></tr>
    <!-- Production -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Production</h3>
    <h8>Safe settings that quietly stop being safe</h8></td>
    <td nowrap><code>PR-17</code></td><td><a href="#pr-17">Follower Lost at 3 a.m.</a></td><td>How a protection turns into an outage, and then into a loss</td></tr>
    <tr><td nowrap><code>PR-18</code></td><td><a href="#pr-18">Cross-Region Synchronous Commit</a></td><td>When 91.8 ms per commit is right</td></tr>
    <tr><td nowrap><code>PR-19</code></td><td><a href="#pr-19">Levels by Database</a></td><td>What other systems call it, and what each does when nobody answers</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two companies and one question</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">GitHub, 2018</a></td><td>Half a second of patience, chosen and measured</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Meta, 2023</a></td><td>The waiting was fine, and everything around it wasn't</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>In four steps</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">A Leader That Waits</a></td><td>From three kinds of yes to a leader that loses patience</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It</a></td><td>The night in which nobody hears the alarm</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>From a sum to a double payment</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>The words of this page, with a picture from the lake</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A lake, a sailing race and a camera. No computer needed, apart from the one in the camera.

<a id="id-01"></a>
## `ID-01` Splash at the Finish
<!-- The Idea | A scene | How a picture that somebody has seen can exist nowhere -->
Noemi photographs a regatta, a race of sailing boats. She stands in a small motorboat, and Wim steers. Her camera can send its pictures by radio to a laptop in the harbor, so that there are two of each: one in the camera and one ashore.

![Old postcard. Two small sailing boats lean in the wind, almost side by side. Behind them more white sails, a shore with a pier and houses](./figures/regatta.jpg)
*Figure 1: Which bow is in front? At the finish that's decided in less than a second, and then only a picture knows. Photo: Boston Public Library, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Sailing_regatta_at_Great_Wildwood_by-the-Sea_Yacht_Club,_Wildwood_Crest,_N._J._%288574623787%29.jpg). Scaled down.*

On the first Saturday the camera is set to **quick**. After each click it's ready again at once, and the picture goes to the laptop when the radio has time. So she can take ten pictures a second. The radio needs a whole second for each.

From ten past three the boats come in, close together. In less than two minutes Noemi takes 300 pictures. Number 300 is the finish: Ilka's boat and another one, bow beside bow.

Ilka sails past and calls: "Did I win?" Noemi holds up the camera. On its little display Ilka sees picture 300, and her bow is in front. She throws her arms up and tells everybody. Then a wave hits the motorboat.

![Four pictures. At the finish Noemi takes picture 300, the laptop has 105. Ilka sees picture 300 on the display and cheers, the laptop has 115. The camera falls into the lake, the laptop has 120. In the evening the laptop ends at picture 120](./figures/splash.svg)
*Figure 2: The camera said "I have it", and that was true. It didn't say that nobody else had it.*

It's 3:12, and the camera is at the bottom of the lake. The radio has worked for two minutes, one picture a second, so the laptop has 120. The other 180 went down with the camera, and the newest are always among them. Picture 300 exists nowhere, and yet Ilka has seen it. The judges ask for it. There's nothing to show.

<a id="id-02"></a>
## `ID-02` "I Have It"
<!-- The Idea |  | What it costs to lose nothing -->
On the second Saturday Noemi has another camera and sets it to **wait**. Now it stops after every click until the laptop answers by radio: "I have it." Only then can she press again. If this camera sinks, every picture that it called finished is ashore.

![Three pictures. Noemi clicks while both boats are just before the line. The camera waits one second for the laptop's answer. When it's ready again, both boats are behind the line](./figures/missed.svg)
*Figure 3: Nothing is lost this time, and the picture that everybody wants was never taken.*

The answer takes a second. The two bows cross the line in less than half of one. She has a picture from before, and one from after.

Wim, who likes gadgets, shows her a camera that writes each picture onto two memory cards at once. That takes hardly any time, and it helps when a card breaks. But both cards are in the same camera, and the lake takes them together. **What counts isn't how many copies there are. It's what they have in common.**

So "saved" isn't one thing. It has steps. Each step up the ladder takes one thing away that could go wrong, and each costs a little more waiting:

![A ladder with five steps. On the display: a flat battery is enough to lose it. On the card: safe from a flat battery. On a second card in the same camera: safe from a broken card. On the laptop ashore: safe from the lake. On a computer in another town: safe from a fire in the harbor](./figures/ladder.svg)
*Figure 4: Whoever says "saved" should say up to which step.*

<a id="id-03"></a>
## `ID-03` The Sleeping Laptop
<!-- The Idea |  | How a safe setting turns into the other one without a word -->
For the third Saturday Noemi finds a setting that sounds like the best of both: wait for the laptop, **but for ten seconds at most**. If no answer comes by then, the camera goes on alone, so that a dead laptop can't stop the whole day.

At noon the laptop falls asleep. The camera waits ten seconds, once. Then it shows a tiny x in the corner of the display, and from there on it's as quick as on the first Saturday. Noemi enjoys it. She thinks all day that everything is there twice.

![Three pictures. At noon the laptop falls asleep and the camera waits for its answer. After ten seconds the camera goes on alone and shows a tiny icon. In the evening Noemi finds that the laptop's last picture is from noon](./figures/asleep.svg)
*Figure 5: The camera did tell her, with an icon as large as a grain of rice.*

This time the camera comes home dry, so nothing is missing. That was luck and not the setting. Had a wave come at 3:12, as on the first Saturday, more than three hours of pictures would have been gone.

In the evening Noemi and Wim make three rules, and they've used them ever since:

![Three pictures. The camera sends to the laptop and to a tablet on the judges' boat, and one answer is enough. The display hides a picture until it's ashore. When both have been silent for a minute, the camera beeps until somebody comes](./figures/rules.svg)
*Figure 6: Two that listen, nothing shown too early, and a noise that nobody can miss.*

- **Two listeners, one answer is enough.** Besides the laptop there's a tablet on the judges' boat. The camera waits for whichever answers first. If one falls asleep, nobody has to wait for it.
- **Nothing is shown before it's ashore.** Until then the display says "sending". So nobody can cheer about a picture that may still vanish.
- **A beep instead of an icon.** When both are silent, the camera still goes on alone after ten seconds. But after a minute of that it beeps until somebody does something about it.

And Noemi doesn't wait for every picture. A test shot of the clouds can be lost, so for these she switches the waiting off. For the finish she wants both, quick and safe. That needs a better radio and not a better setting.

<a id="id-04"></a>
## `ID-04` From Camera to Database
<!-- The Idea |  | The same choice behind every "saved" that you read on a screen -->
Ana sends Bruno 100 euros, and her phone says "done". Somewhere a computer has written this down. That one is called the **leader**, because all changes go to it first. A second computer in another building, the **follower**, gets a copy of every change. Keeping such copies up to date is called **replication**. The leader has to decide when it tells Ana's phone "done": as soon as it has the change on its own disk, or only when the follower has answered "I have it".

If it doesn't wait, that's **asynchronous** replication: Noemi's first Saturday. If it waits, that's **synchronous**: her second. Bruno is in Ilka's place. He looks at his account, sees the 100 euros, and hands over the bicycle that Ana has bought from him. If the leader's building burns down in that moment, the follower takes over, and in its books the 100 euros may never have come.

![Two panels, each with a phone, the leader and the follower. Above, the leader answers done at once and sends the copy afterwards. Below, it sends the copy, waits for I have it, and then answers done](./figures/twoways.svg)
*Figure 7: The same change travels the same way in both cases. The only difference is when the "yes" goes out.*

| Word | On the lake | In plain words |
|---|---|---|
| **Leader** | the camera | the computer that takes in every change first |
| **Follower** | the laptop, the tablet | a computer with a copy, ready to take over |
| **Commit** | picture 300 | one finished change, for example a transfer of 100 euros |
| **Acknowledgment** | "I have it" | the follower's answer that the change has arrived |
| **Asynchronous** | quick | "yes" goes out first, the copy follows |
| **Synchronous** | wait | "yes" goes out when the copy is there |
| **Loss window** | the 180 pictures | what's confirmed already and exists only once |
| **Fallback** | the icon | a system that should wait has stopped waiting |

**Where the picture stops being true.** Noemi's camera does one thing at a time. While it waits, nothing else happens. A database goes on with thousands of others while one customer waits, so waiting makes each change slower and hardly lowers how many it can do in total, as long as enough of them can wait at the same time. There are two exceptions. A database can only hold a certain number of waiting customers at once, and when that's reached, the next ones have to stay outside. And when all want to change the same thing, such as the last pair of shoes, they do stand in line, one after the other, as Noemi's pictures did. And a follower can do something that no laptop can: it takes over the leader's work.

**Where you've met it.** A chat message with one check mark has reached the company's computer, and with two it has reached your friend's phone: two steps of the same ladder. A text document in the browser says "Saving ..." and then "Saved", and the interesting question is where. And when you pull a USB stick out too early, you've believed a "done" that came before the last step.

**In one breath**: a computer that says "saved" can mean "I have it" or "somebody else has it too". The first is fast and loses the last moments when the computer dies. The second costs a wait and can stop everything when the other one is silent. So you decide for each kind of thing what losing it would cost, and you make sure that a system that stops waiting makes a noise.

How long is that wait in a real database, and what exactly can you wait for?

# Level 2: How it works
The camera is a database now, and it takes 5,000 changes a second instead of ten pictures. The radio is a cable, and its second has become 0.6 thousandths of a second to the next building and 90 to another continent.

These words come up from here on:

- A **server** is a computer that works for others over a network. The leader is called **L**. **F1** is the follower in another building of the same city (the laptop), **F2** the one in Frankfurt, on another continent. **F3** is a second follower in the city, in a third building (the tablet). It joins later.
- A **client** is the program that asks, for example the bank's app. It holds a **connection** to L, a line that serves one question at a time, so a client that waits occupies it. A program keeps a fixed number of them ready, the **pool**.
- A **transaction** is a group of changes that count all together or not at all. **Commit** is the command that finishes it. Ours is **T1**: Ana sends Bruno 100.00.
- The **log** is the file into which L writes every change before anything else, one record behind the other (in PostgreSQL: WAL, [write-ahead log](../../../data-storage/engine-internals/write-ahead-log/README.md)). Followers get this log and nothing else. To **apply** a record means to make the change in one's own tables, so that others can read it.
- **Memory** is fast and empty after a power cut. A **flush** forces the last records from memory onto the **disk**, where they stay. In code it's `fsync`.
- **ms** is a thousandth of a second. A **round trip** is the way to another server and back.
- **Median** means that half of the cases are faster. **p99** is the time that 99 of 100 stay under.
- **PostgreSQL** and **MySQL** are two widely used databases. The examples are PostgreSQL's.

This is the way of T1. The times are those of the table below, with a normal flush:

1. The client sends `COMMIT`. L writes T1's record into its log and flushes it: 0.9 ms.
2. L sends the record to all followers. PostgreSQL never sends anything that isn't on its own disk yet, because a follower must not know more than a leader that crashes and comes back. [[5]](#r5)
3. The record reaches F1 after 0.3 ms and is in its **memory**. F1 says so, and L hears it at 1.5 ms.
4. F1 flushes. Now the record is on its **disk**. F1 says so again, and L hears it at 2.4 ms.
5. The same happens in Frankfurt, only the way is 45 ms long. L hears "on disk" at 91.8 ms.
6. At one of these moments L tells the client "yes". **Which one is a setting, and that's the whole subject.**

![The leader L in building A, F1 in building B and F3 in building C of the same city, F2 in Frankfurt. The client asks L. Round trips of 0.6 ms in the city and 90 ms to Frankfurt](./figures/parts.svg)
*Figure 8: The log goes to all followers all the time. What differs is for whose answer the client has to wait.*

## Reference database
| Parameter | Value | Origin |
|---|---|---|
| Leader L and followers F1, F3 | three buildings of one city, 0.6 ms round trip | set |
| Follower F2 | Frankfurt, 90 ms round trip | set |
| Flush on every server | 0.9 ms at the median, 12 ms at p99 | set |
| Writes | 5,000 commits/s, 2 KB of log each = 10 MB/s | set |
| How far F1 is behind | 2 ms on a normal day, 200 ms when it stalls, which means that it stands still for a moment | set |
| How far F2 is behind | 45 ms at the least, the way there | calc |
| Pool | 100 connections to L | set |
| Each server | up 99.9 % of the time | set |
| T1 | Ana sends Bruno 100.00 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="cl-05"></a>
## `CL-05` Commit Levels
<!-- Choosing a Level | What a yes stands for | Five moments at which PostgreSQL can say yes -->
Noemi's ladder has a name in PostgreSQL: `synchronous_commit`. Its five values are five moments on the way of T1. [[1]](#r1)

| Value | "Yes" goes out when | After, with normal flushes (**calc**) | The yes survives |
|---|---|---:|---|
| `off` | the record is in L's memory | about 0 ms | that the client goes away |
| `local` | it's on L's disk | 0.9 ms | also a restart of L |
| `remote_write` | F1's operating system has it, in memory | 0.9 + 0.6 = 1.5 ms | also the loss of L, unless F1 loses power at the same moment |
| `on` | it's on F1's disk | 1.5 + 0.9 = 2.4 ms | also the loss of L together with a power cut at F1 |
| `remote_apply` | F1 has also applied it | 2.4 + 0.2 = 2.6 ms | the same. In addition everybody who reads at F1 after the yes sees it |

The 0.2 ms for applying it are a set value of [Single-Leader Replication](../../replication-topologies/single-leader-replication/README.md). With Frankfurt instead of F1, `on` takes 0.9 + 90 + 0.9 = **91.8 ms**. All these times are sums of normal steps, the medians. Now and then a flush is much slower, and `on` has two of them. So over many commits its median isn't 2.4 but 2.9 ms ([Measured: Time per Commit](#me-14)).

Two settings belong together: the level, and the names of the followers that count.

```ini
# postgresql.conf on L
synchronous_commit = on                   # which moment
synchronous_standby_names = 'f1'          # whose answer

# postgresql.conf on F1: how it reaches L, and under which name
primary_conninfo = 'host=leader user=replicator application_name=f1'
```

**The trap is the default.** `synchronous_commit` is `on` from the start, which sounds safe. But `synchronous_standby_names` is empty, and then `remote_apply`, `on`, `remote_write` and `local` all do the same: they wait for L's disk and for nobody else. [[1]](#r1) A PostgreSQL that was set up with a follower and nothing more is on Noemi's first Saturday.

`off` is a different kind of haste. It skips even L's own flush, so a crash of L alone loses up to three times `wal_writer_delay` of confirmed commits. [[1]](#r1) At its default of 200 ms that's 600 ms, or 5,000 × 0.6 = 3,000 commits (**calc**). The database stays consistent, only its newest page is missing.

<a id="cl-06"></a>
## `CL-06` Data Loss by Level
<!-- Choosing a Level |  | Which accident takes which confirmed commits -->
A level is a promise about accidents, so it's best read from the accident's side. The question is always the same: **a client was told "yes", and afterwards the database doesn't know about it. Can that happen?**

![A table of five accidents and five levels. Rows from a crash of L's program to the loss of the whole city, columns from off to on with Frankfurt. The further right, the more fields are safe. Only on with Frankfurt is safe in all five rows](./figures/matrix.svg)
*Figure 9: Every step to the right makes at least one more row safe, and the last one costs an ocean. `remote_apply` is as safe as `on`.*

The yellow field is a gap of 0.6 ms: under `remote_write` L hears F1's answer at 1.5 ms, and F1's own flush ends at 2.1 ms. What was confirmed in between is only in the memory of F1.

The last column has a condition. If only `f2` is waited for, F1 is asynchronous, and it can lack a commit that Frankfurt has confirmed. So before F1 takes over, somebody has to compare its position with F2's.

How much is lost when L is gone for good and nobody had waited? That's the **loss window**: writes per second × how far the follower is behind.

| The follower that takes over | Behind by | Commits lost (**calc**) | Log |
|---|---:|---:|---:|
| F1 on a normal day | 2 ms | 5,000 × 0.002 = 10 | 20 KB |
| F1 while it stalls | 200 ms | 5,000 × 0.2 = 1,000 | 2 MB |
| F2, at best | 45 ms | 5,000 × 0.045 = 225 | 450 KB |

The middle row is the one to plan with. A follower seldom falls behind on quiet days. It falls behind when everything is busy, and a leader under load is also more likely to break. On the lake it was the same: the camera had 180 pictures left to send because so many boats came in at once.

<a id="cl-07"></a>
## `CL-07` Choosing per Transaction
<!-- Choosing a Level |  | Payments that wait and page views that don't, in one database -->
Noemi doesn't wait for a test shot of the clouds. A database can make that difference too: in PostgreSQL the level isn't a property of the server but of each transaction.

```sql
BEGIN;
SET LOCAL synchronous_commit = local;     -- only until the end of this transaction
INSERT INTO page_view (page, at) VALUES ('/boats/7', now());
COMMIT;
```

Ask one question per kind of data: **if we confirm it and then lose it, who notices, and what does it cost to put it right?**

| Data | If the last 200 ms vanish (**calc**) | Level |
|---|---|---|
| Transfers | 1,000 people were told "paid". With 100.00 each that's 100,000.00 to be found again by hand | `on`, F1 or F3 |
| Orders | customers have a confirmation, the warehouse knows nothing | `on` |
| Chat messages | a message has vanished that others may have read already | `on` |
| A "last seen" time | the next visit writes it again | `local` |
| Page views | 1,000 of 18 million an hour are missing | `off` or `local` |

Three things to know before you mix:

- **The log is one line.** F1 confirms a position in the log and everything before it. If T1 was written with `local`, and a later T2 with `on` got its yes, then T1 is at F1 too. It works backwards only: a page view that's written with `local` after T2 isn't covered by T2's yes.
- **The level is chosen by the writer, and the reader doesn't know it.** Whoever reads a row that was written with `local` and does something about it, such as sending a parcel, stands where Ilka stood ([Vanished Reads](#cw-13)).
- **A default is chosen once, and exceptions a thousand times.** Make `on` the default and mark what may be lost. The other way round, the one transfer that somebody forgot to mark is found on the day of the fire.

<a id="sf-08"></a>
## `SF-08` One Follower, Any or All
<!-- Followers & Failures | Who has to answer | Why a second listener is worth more than a better first one -->
With one follower that everybody waits for, there are two machines that may not fail. **Waiting for one named follower makes writing less available (possible for a smaller part of the year) than having no follower at all.** (A follower that takes over shortens the time without L, but it's not there for that while L waits for it.) Noemi's laptop could stop her whole day, and without a laptop it couldn't.

```text
synchronous_standby_names = 'f1'                 wait for F1
synchronous_standby_names = 'FIRST 2 (f1, f3)'   wait for both
synchronous_standby_names = 'FIRST 1 (f1, f3)'   wait for F1. If it's gone, for F3
synchronous_standby_names = 'ANY 1 (f1, f3)'     wait for whichever answers first
```

```text
$ python3 sums.py uptime
Writes possible with
  the leader alone (nobody waits)       99.9000 %     8.8 h a year without
  leader and F1 (wait for F1)           99.8001 %    17.5 h a year without
  leader, F1 and F3 (wait for all)      99.7003 %    26.3 h a year without
  leader and any 1 of F1, F3            99.8999 %     8.8 h a year without
```

By hand for the second line: 0.999 × 0.999 = 0.998, so 0.2 % of 8,760 hours = 17.5 hours. In the last line writing stops only if L is down or both followers are at once: 0.999 × (1 − 0.001 × 0.001). This assumes that servers fail independently of each other. A bad update that goes to all of them at once doesn't.

`ANY` has a second advantage. F1 sometimes needs 12 ms for a flush, and F3 too, but rarely both for the same commit. Whoever waits for the first answer rarely sees a slow flush of a follower ([Measured: Time per Commit](#me-14)). This is a **quorum commit**: a quorum is a number of answers that was agreed to be enough, whoever they come from. [Raft](../../consensus/raft/README.md), a method by which a group of servers agrees on one log and picks its own leader, waits for a majority in the same way.

It also has a duty. After `ANY 1`, one follower has T1 for sure, and nobody knows which one. When L dies, the new leader has to be the follower with the longest log, and not the one that answers first. [Failover & Promotion](../failover-promotion/README.md) is about that, and exercise 3 plays it through.

Common layouts, from cheap to expensive:

| Layout | Yes after, with normal flushes (**calc**) | Survives without losing a yes | Writing stops when |
|---|---:|---|---|
| L, F1 asynchronous | 0.9 ms | a restart of L | L is down |
| L, `f1` synchronous | 2.4 ms | the loss of L's building | L or F1 is down |
| **L, `ANY 1 (f1, f3)`, F2 asynchronous** | 2.4 ms | the loss of any one building in the city. If the city goes, F2 has all but the last 45 ms or more | L is down, or F1 and F3 are |
| L, `f2` synchronous | 91.8 ms | the loss of the city | L, F2 or the line to Frankfurt is down |

The third one is what many teams end up with when money is involved: three buildings close to each other for the yes, and a distant copy for the catastrophe. A cloud region offers just that: separate groups of buildings, close together, that are made to fail one at a time, its [availability zones](../../../cloud/cloud-models/regions-availability-zones/README.md).

<a id="sf-09"></a>
## `SF-09` When Nobody Answers
<!-- Followers & Failures |  | Stop writing or stop promising: there's no third way -->
F1 is the only follower that counts, and it's silent. L can't know whether F1 is dead, slow or cut off. It has two choices, and they're Noemi's second and third Saturday:

```mermaid
stateDiagram-v2
    [*] --> Waiting
    Waiting: Commits wait for F1
    Stopped: Commits hang,<br/>nothing is promised
    Alone: Commits go on alone,<br/>the promise is broken
    Waiting --> Stopped: F1 is silent<br/>(PostgreSQL)
    Waiting --> Alone: F1 is silent for 10 s<br/>(MySQL semi-sync)
    Stopped --> Waiting: F1 is back
    Alone --> Waiting: F1 has caught up
    Stopped --> Alone: somebody clears<br/>the setting
```
*Figure 10: The arrow in the middle, downward, is made by a person at three in the morning. PostgreSQL has no arrow back from there, because the setting stays cleared.*

- **Stop.** PostgreSQL waits for as long as it takes. Its manual says that such commits "may never be completed". [[2]](#r2) No yes is ever wrong, and no yes is given. With 5,000 commits a second and a pool of 100, all connections hang after 100 / 5,000 = 20 ms (**calc**). Then even those who only want to read get no connection from this pool.
- **Go on alone.** In MySQL's **semi-synchronous** mode the leader waits for at least one follower to have the change on disk, for 10 seconds by default. Then it "reverts to asynchronous replication", and it returns when a follower has caught up. [[6]](#r6)[[7]](#r7) The shop stays open, and from that moment each yes is worth less than the customer thinks. The leader says so only in a counter and a status that somebody has to ask for: `Rpl_semi_sync_source_status` is `OFF`. [[8]](#r8)

Neither is wrong. A bank's transfers may stop for a few minutes and mustn't vanish. A shop's baskets are the other way round. What's wrong is not to know which one you have. With `ANY 1 (f1, f3)` the question comes up a lot less often, which is the real reason for the second follower.

**Synchronous is not the same as "all copies are equal".** Only the yes waits. F2 is behind all the time. And at the level `on` F1 has T1 on disk before anybody can read it there: usually a moment, but there's no limit. A follower that flushes quickly and applies slowly can be minutes behind for its readers. `remote_apply` closes this gap, but only at the followers that L has waited for: with `ANY 1 (f1, f3)` that's one of the two, and the reader doesn't know which. Under `on` nothing is lost by the gap, but if F1 has to take over, it first works through all of that, and writing stands still for as long. What readers see of this is in [Replication Lag](../replication-lag/README.md). It's also another question than [Synchronous vs Asynchronous Communication](../../../system-design/core-trade-offs/synchronous-vs-asynchronous-communication/README.md): there a program waits for the answer of another service, here for a copy.

What happens inside L while it waits, can others see T1 already, and what does the client know when the line goes dead?

# Level 3: Under the hood
Inside PostgreSQL's wait, with real servers that lose their follower, and inside two companies that had to choose.

| Object | Value | Origin |
|---|---|---|
| PostgreSQL | 17.10, `xact.c`, `syncrep.c`, `walsender.c`, `postgres.c` at the tag REL_17_10 | [[3]](#r3)[[4]](#r4) |
| MySQL | 8.4, manual | [[6]](#r6)[[7]](#r7) |
| Machine of the measurements | Apple M1 Max, macOS 27.3, low-power mode | |
| Both servers of the measurements | on this machine, connected by a proxy, a small program that holds every byte back for half a round trip | |
| How fast F1 takes in log when it catches up | 20,000 commits/s | set |
| A second region, for comparison | 10 ms round trip | set |
| Way inside L's own building | the first 0.15 of the 0.3 ms to F1 | set |

<a id="cw-10"></a>
## `CW-10` One Commit in Slow Motion
<!-- The Commit Wait | From picture 300 to T1 | Who has a yes when the building dies after one millisecond -->
We play the same commit, T1, four times, each time with another setting: `local`, `remote_write` and `on` with `f1` as the follower that counts, and `on` with `f2`. The picture lays the four runs on top of each other. Watch the way of the record, and when the client gets its yes in each run.

![Slow motion in nine steps. T1's record goes from L's memory to L's disk at 0.9 ms, to F1's memory at 1.2, to F1's disk at 2.1, to Frankfurt's disk at 46.8. The client gets its yes at 0.9, 1.5, 2.4 or 91.8 ms, depending on the run](./figures/commit.svg)
*Figure 11: One record, four moments to say yes. Times from build/step1.py.*

| ms | What happens | Yes in the run with |
|---:|---|---|
| 0.0 | `COMMIT`, T1's record is in L's memory | (`off`) |
| 0.9 | it's on L's disk, and it leaves for F1 and F2 | `local` |
| 1.2 | it's in F1's memory | |
| 1.5 | L hears that | `remote_write` |
| 2.1 | it's on F1's disk | |
| 2.4 | L hears that | `on`, F1 |
| 45.9 | it's in F2's memory | |
| 46.8 | it's on F2's disk | |
| 91.8 | L hears that | `on`, F2 |

Now the splash. The power of L's building fails at **1.0 ms**. T1's record has been on its way for 0.1 ms and is in a switch in the cellar, which goes dark too.

![Slow motion in five steps. At 0.9 ms the record is on L's disk, the run with local has its yes and the record leaves. At 1.0 ms the building fails, the record dies in the switch. F1 becomes the leader and has no T1. In the other three runs there was no yes](./figures/crash.svg)
*Figure 12: In one of the four runs Ana holds a yes for something that's gone. In the other three she holds nothing, and nobody has lied to her. The first three are computed by build/step2.py.*

- **With `local`** Ana was told "yes" at 0.9 ms. F1 takes over, and T1 isn't there. This is Noemi's first Saturday: the camera said "done", and nobody else had it.
- **In the other three runs** she got no answer. T1 is gone there too, but nobody had promised it.

On a calm day this window is tiny: from 0.90 to 1.05 ms, as long as the record is inside L's building. A single commit would need a lot of bad luck to be in it. That's why asynchronous replication goes well for years. The window opens when F1 stalls ([Loss Window in a Stall](#me-16)), and then it holds a thousand.

The opposite case is as important. If the building dies at 1.3 ms, in the runs with `remote_write`, `on` and Frankfurt there's still no answer, but the record has reached F1. After the takeover T1 **exists**. **Silence doesn't mean "no".**

<a id="cw-11"></a>
## `CW-11` The Wait Inside PostgreSQL
<!-- The Commit Wait |  | Three queues, one position in the log, and locks that stay -->
The camera has a rule "don't be ready before the laptop answers". In PostgreSQL that's one function call at a certain place in the commit. This is the way through the code, shortened: [[3]](#r3)[[4]](#r4)

```text
COMMIT
  flush the log up to my last record              0.9 ms, own disk
  mark the transaction as committed               in the server's own books
  SyncRepWaitForLSN(my position)                  <- the wait
  take me off the list of running transactions    only now others see T1
  release my locks                                only now the next one gets the row

SyncRepWaitForLSN(position):
  kind = write, flush or apply                    from synchronous_commit
  if a follower has confirmed this position already:  return
  get in line in the queue of this kind, sorted by position
  sleep until somebody wakes me
      woken because the position is confirmed:    return
      woken because somebody cancels me:          WARNING, return
```

- **It waits for a position and not for "its" transaction.** T1 ends at a certain byte of the log. When F1 reports "on disk up to here", the process that talks to F1 wakes everybody in the queue whose position isn't beyond that. One answer can free fifty commits.
- **There are three queues**, for `remote_write`, `on` and `remote_apply`, because each answer of a follower names three positions: written, flushed, applied.
- **Its own disk comes first, and for good.** When the wait begins, T1 is committed on L. It can't be undone any more. The comment in the source says it plainly: the server can neither confirm the commit nor report an error, because an error would make the client believe that nothing had happened. [[3]](#r3)
- **While it waits, it looks unfinished to all others.** They don't see its rows, and its locks stay. [[4]](#r4) The first is a protection, the second has a price ([Throughput & Hot Rows](#me-15)).

And this is how it looks from outside. A program starts two real servers, takes the follower away and tries what an operator would try:

```text
$ python3 waiting.py
1. The follower is there
application_name |   state   | sync_state | sync_priority
------------------+-----------+------------+---------------
 f1               | streaming | sync       |             1
(1 row)
INSERT 0 1

2. The follower dies, and the next commit waits
wait_event_type | wait_event | state  |                 query
-----------------+------------+--------+----------------------------------------
 IPC             | SyncRep    | active | insert into transfer values (2, 10000)
(1 row)
rows that others see: 0

3. Somebody cancels the waiting
SET
WARNING:  canceling wait for synchronous replication due to user request
DETAIL:  The transaction has already committed locally, but might not have been replicated to the standby.
INSERT 0 1
rows that others see: 1

4. The leader crashes while a commit waits, and starts again
connection to server was lost
rows that others see: 1

5. One commit that doesn't want to wait, then the way out at three in the morning
BEGIN, SET, INSERT 0 1, COMMIT
INSERT 0 1
application_name |   state   | sync_state | sync_priority
------------------+-----------+------------+---------------
 f1               | streaming | async      |             0
(1 row)
followers that a commit waits for: 0

6. A contract that nobody waits for asks for its copy itself (the way to the follower takes a second now)
committed on L. Is it on the follower's disk? f
asked again and again until the answer was: t
```

**Part 1**: `pg_stat_replication` on L has one row per follower. `sync_state` says whether commits wait for it: `sync` for a named one, `quorum` in an `ANY` list, `potential` for a substitute, `async` for the rest. [[17]](#r17)

**Part 2**: the commit hangs in the event `SyncRep`. That's the word to look for when "the database is slow" and its processor has nothing to do. Its row isn't visible to anybody. And the time limit that we gave this statement, 500 ms, did nothing, although we looked after 1.5 s: PostgreSQL turns the `statement_timeout` off before it begins the commit. [[18]](#r18)

Parts 3 to 5 are the next topic, and part 6 belongs to [Cross-Region Synchronous Commit](#pr-18).

<a id="cw-12"></a>
## `CW-12` Canceled Waits & Silence
<!-- The Commit Wait |  | Why "not replicated" never means "not done" -->
Noemi switches the waiting camera off and on again. Is the last picture gone? No, it's on the card. It just isn't ashore. A commit that's interrupted while it waits is in the same state, and the run above shows three ways to get there.

- **Part 3, somebody cancels it.** That's rarely a person. A time limit in the client's own program sends the same cancel, and unlike the server's it does end the wait. While F1 is gone, that can happen to every waiting commit. The client gets `INSERT 0 1`, the normal answer for success, with a warning in front. "The transaction has already committed locally, but might not have been replicated to the standby." Many programs never look at warnings. From that moment everybody sees the row, and it exists once.
- **Part 4, L crashes and comes back.** The client only sees a dead connection. After the restart the row is there. The manual says so: transactions that were waiting are marked as committed once L has recovered. [[2]](#r2)
- **Part 5, `local` goes through at once** while others hang. And when somebody clears `synchronous_standby_names`, all who waited get their yes in the same moment, without a warning. They're told "saved", and it's saved once.

So a client that waits for a commit can end up in four states, and it can tell only two of them apart:

| The client heard | T1 after the takeover | What it means |
|---|---|---|
| yes | there | the normal case |
| yes | gone | a broken promise. The level was too low, the wait was canceled, there was a fallback, the wrong follower took over, or all copies burned |
| nothing | gone | sending it again is right |
| nothing | there | sending it again **pays twice** |

From inside, the last two look the same. The cure isn't a higher level. It's a number that the client gives to its transfer and sends again with each try, so that the database can say "I have that one already" ([Two Generals' Problem](../../fundamental-limits/two-generals-problem/README.md), and exercise 4).

**What to do in an application**: treat a lost connection during `COMMIT` as "unknown" and never as "failed". Treat the warning of part 3 the same way. Its text is all there is, because it comes without an error code of its own.

<a id="cw-13"></a>
## `CW-13` Vanished Reads
<!-- The Commit Wait |  | When others may see a change that only one machine has -->
Ilka never waited for a yes. She looked at the display, and so she's a different case: a **reader** who acts on something that vanishes afterwards.

```mermaid
sequenceDiagram
    autonumber
    participant A as Ana's client
    participant L as Leader L
    participant B as Bruno's client
    participant F as Follower F1
    A->>L: COMMIT T1
    Note over L: on L's disk,<br/>not at F1 yet
    B->>L: how much do I have?
    L-->>B: 100.00 more
    Note over B: hands over<br/>the bicycle
    Note over L: building fails
    Note over F: takes over,<br/>knows no T1
    B->>F: how much do I have?
    F-->>B: nothing has come
```
*Figure 13: Ana never got a yes, so nobody lied to her. Bruno acted on what he saw.*

Whether step 3 can happen is decided by the order of two things inside the leader: show it to others, and wait for the follower.

| System and setting | Others see T1 | Can Bruno see what later vanishes? |
|---|---|---|
| PostgreSQL, T1 with `on` | after F1's answer | no, if a follower is named. Exceptions: a canceled wait, a restart of L, or somebody clears the name |
| PostgreSQL, T1 with `local` or `off` | at once | yes |
| MySQL semi-sync, `AFTER_SYNC` (default) | after the follower's answer | no, while the mode is on |
| MySQL semi-sync, `AFTER_COMMIT` | before the follower's answer | yes: "other clients can see the committed transaction before the committing client" [[7]](#r7) |

**Bruno can protect himself**, and he doesn't need to know how T1 was written. Before he hands over the bicycle, his own program writes "bicycle given for T1" and commits that with `on`. The log is one line, and everything that he has seen stands before his own record. When his commit gets its yes, F1 has all of it. If L dies before that, he gets no yes and keeps the bicycle. This works for each program that reads something and then does something in the real world: write down the decision first, at the level that the deed is worth.

It only works on L, or on a server that got what he saw from L: whoever reads at a follower sees what that follower has.

<a id="me-14"></a>
## `ME-14` Measured: Time per Commit
<!-- Costs in Numbers | What the waiting costs | Five levels on two real servers, and why medians don't add up -->
What does each step of the ladder cost on real software? One client, one row per commit, on two PostgreSQL servers. A flush of this Mac's drive takes about 5 ms instead of the 0.9 of our reference servers. We expect 5 ms for `local`, 0.6 more for the levels that wait for a follower in the next building, and 90 more for Frankfurt.

```text
$ python3 levels.py
PostgreSQL 17.10, wal_sync_method fsync_writethrough on the leader, open_datasync on the follower

Control: the follower is switched off, one client
synchronous_commit   commits   fastest    median   slowest  ms
local                    150      3.47      5.02     32.33

Follower set to 0.6 ms away and back (measured 0.72 ms), one client
synchronous_commit   commits   fastest    median   slowest  ms
off                      150      0.03      0.03      0.37
local                    150      3.44      4.49      7.85
remote_write             150      4.33      5.09     10.47
on                       150      4.37      5.12      8.14
remote_apply             150      4.23      5.50     10.82

Follower set to 90 ms away and back (measured 90.28 ms), one client
synchronous_commit   commits   fastest    median   slowest  ms
off                      150      0.02      0.03      0.43
local                    150      3.43      4.42      7.71
remote_write              15     94.40     95.22     96.20
on                        15     94.31     95.44     96.49
remote_apply              15     94.51     95.58     96.46

Commits per second               1 client            8           32  32 on 1 row
local                                 220          825        2,648          163
on, 0.6 ms                            158          778        2,498          168
on, 90 ms                              10           82          323           10
```

![Bars of the median time per commit for the five levels, for a follower 0.6 ms away and one 90 ms away](./figures/levels.svg)
*Figure 14: The distance is the price. In the next building the wait disappears next to the flush, on another continent it's nearly everything. Measured by levels.py.*

- **`local` with a follower takes as long as without one**: 4.49 ms against 5.02 in the control. Asynchronous copying costs the commit nothing that we could measure.
- **The next building**: `on` takes 5.12 ms.
- **Frankfurt**: 95.44 ms, that's the flush plus the way.
- **`off`** answers in 0.03 ms, because it waits for no disk at all.

The difference between `remote_write` and `on` is F1's flush, and here it's nearly invisible for a reason that lies in our setup: both servers share one drive. So that they don't stand in each other's way, the follower's flush goes only as far as the drive's own memory, which takes about 0.05 ms here by PostgreSQL's own test program `pg_test_fsync`. On two real servers it costs a second full flush.

**Medians don't add up.** We've said "2.4 ms at `on`" and computed with the normal flush. But a flush sometimes takes 12 ms, and `on` needs two of them. A simulation draws each flush by chance, with our 0.9 ms at p50 and 12 ms at p99:

```text
$ python3 sums.py latency
level              at medians     p50     p99  ms
local                     0.9     0.9    12.2
remote_write, F1          1.5     1.5    12.5
on, F1                    2.4     2.9    18.5
on, all of F1 F3          2.4     3.7    21.0
on, any of F1 F3          2.4     2.3    13.5
on, F2                   91.8    92.3   107.7
```

The column "at medians" is what the timeline shows. The real p50 of `on` is 2.9 ms, because two chances for a slow flush are more than one. And look at the last three lines before Frankfurt, at p99: one follower 18.5 ms, all of two 21.0, any of two **13.5**. The second listener makes the slow commits faster, and that comes on top of the better uptime.

To Frankfurt, the disks hardly matter. A drive that flushes in no time would save about 2 of 92 ms.

<a id="me-15"></a>
## `ME-15` Throughput & Hot Rows
<!-- Costs in Numbers |  | Waiting costs connections, and throughput only when these or one row run out -->
Here the camera and the database part ways. Noemi's camera waits, and nothing else happens. When a commit waits, its process sleeps and the processor works for others. The last table of the measurement shows how far that goes:

![Commits per second for 1, 8 and 32 clients, at three levels. All curves rise with the number of clients. Dots mark 32 clients on one row: to Frankfurt it's about 10 a second](./figures/throughput.svg)
*Figure 15: With 32 clients in different rows, even Frankfurt reaches hundreds of commits a second. On one row it stays at ten, however many clients there are. Measured by levels.py.*

- **Different rows.** With `on` and Frankfurt, 32 clients do 323 commits a second and one client does 10. Each client waits by itself, so they add up. To the next building the loss against `local` is small: 2,498 against 2,648.
- **One row.** All 32 want the last pair of shoe number 7. The one that has the row keeps it locked until its commit has its answer. The others stand in line, and there are 10 a second. One commit took about 95 ms here, and 1 / 0.095 s = 10.5. No larger machine changes that. (To the next building it's the 5 ms of this Mac's flush that keep the line slow, with and without a follower.)

With the same 32 clients, Frankfurt does about an eighth of `local`. To reach the same rate it needs many more of them. So the price is **open connections**, because each waiting commit holds one, and the rate only falls when these run out. How many are open at once is the rate times the time ([Little's law](../../../reliability-performance/performance-laws/littles-law/README.md)):

```text
$ python3 sums.py pool
           yes after   open at 5,000/s   100 connections     one row
Every flush takes its normal 0.9 ms
  local       0.9 ms               4.5         111,111/s     1,111/s
  on, F1      2.4 ms              12.0          41,667/s       417/s
  on, F2     91.8 ms             459.0           1,089/s        11/s
With the slow flushes in it, on average 1.7 ms each
  local       1.7 ms               8.4          59,777/s       598/s
  on, F1      3.9 ms              19.7          25,344/s       253/s
  on, F2     93.3 ms             466.7           1,071/s        11/s
No answer at all: 100 connections are taken after 20 ms
```

By hand: 5,000 × 0.0918 s = 459 commits are on their way to Frankfurt and back at any moment. A pool of 100 does 100 / 0.0918 = 1,089 a second and turns the rest into a queue.

The second half of the output is the one to plan with. Little's law counts with the average, and a few slow flushes pull the average far above the median: from 0.9 to 1.7 ms per flush. (For the distribution of our simulation it's 0.9 × e^(σ²/2), with σ = ln(12 / 0.9) / 2.326 = 1.11.) To Frankfurt that hardly matters, 467 connections instead of 459. In the city it's a lot. Whoever switches a busy system to a distant synchronous follower without looking at the pool has built an outage. And the hot row has its own column: with F1 it could change 417 times a second if every flush were normal, and really does about 250 on average. With Frankfurt it's 11 in both cases.

**What helps with a hot row**: fewer commits that touch it. Collect 50 changes of the stock and write them in one transaction. Or split the row into ten and add them up when reading. A lower level only for this row would help too, but then the shoe is sold with a yes that may vanish.

<a id="me-16"></a>
## `ME-16` Loss Window in a Stall
<!-- Costs in Numbers |  | Why the follower falls behind without limit only when nobody waits for it -->
On the first Saturday the camera ran away from the radio: ten pictures a second against one. On the second Saturday it couldn't, because it stopped after every click. The same holds for a leader. F1 stands still for 200 ms, perhaps because its disk is busy:

![Two graphs over 500 ms. Above: confirmed commits that only L has, asynchronous up to 1,000 at 300 ms, synchronous flat at zero. Below: commits that wait for their yes, synchronous up to 100, asynchronous zero](./figures/stall.svg)
*Figure 16: The same stall, seen twice. Without waiting it becomes a risk that nobody feels, with waiting it becomes a delay that everybody feels. Computed by sums.py stall.*

```text
$ python3 sums.py stall
    ms   async: told yes, F1 hasn't got it   sync: waiting, not told
   100                   0                             0
   120                 100                           100
   200                 500                           100
   300               1,000                           100
   350                 250                             0
   400                   0                             0
```

- **Asynchronous**: L goes on confirming, 5,000 a second for 0.2 s, so 1,000 commits exist once. Afterwards F1 takes in 20,000 a second (**set**) while 5,000 new ones arrive, so it needs 1,000 / 15,000 = 67 ms to catch up. For the clients nothing happened at all.
- **Synchronous**: after 20 ms all 100 connections wait, and L gets no new work. Never are more than 100 commits on the way, and none of them has been confirmed. The clients feel 200 ms of standstill.

That's the second effect of waiting, and it's often forgotten: **a synchronous follower slows the writers down to its own speed.** With `on` that's the speed of its disk. How far it is behind with applying has no limit even then, only `remote_apply` has one. An asynchronous one that's slower than the writers falls behind for as long as that lasts, for minutes or hours, and the loss window grows with it. Asynchronous replication has no built-in limit. If you want one, you have to measure how far F1 is behind and slow the writers down yourself.

<a id="pr-17"></a>
## `PR-17` Follower Lost at 3 a.m.
<!-- Production | Safe settings that quietly stop being safe | How a protection turns into an outage, and then into a loss -->
This is Noemi's third Saturday with a pager. The setup is `synchronous_standby_names = 'f1'`, one follower, `on`. The story is **set**, each step of it is one that the program above has shown.

![Commits per second over the weeks after 3 a.m., in three colored parts. Until 3:00 5,000 a second with two copies. From 3:00 to 3:25 zero. After that 5,000 again with one confirmed copy, and nobody notices](./figures/night.svg)
*Figure 17: The outage lasted 25 minutes, and everybody talks about it. The part on the right lasts three weeks, and nobody knows about it. The axis isn't to scale.*

| When | What happens | What the monitoring shows |
|---|---|---|
| 3:00:00.000 | the machine of F1 dies | one follower less, a mail |
| 3:00:00.020 | all 100 connections wait in `SyncRep` | the shop is down, L is healthy, its processor is idle |
| 3:25 | the person on call empties `synchronous_standby_names` and reloads. All waiting commits get their yes | all green |
| 4:10 | F1 is back and catches up, because L has kept the log for it. Its `sync_state` is `async` | all green, two servers |
| three weeks later | L's building fails while F1 is 200 ms behind | 1,000 confirmed commits are missing |

At 3:25 the decision was right: 25 minutes × 60 × 5,000 = 7.5 million commits had not been possible. What was missing is the way back. **A fallback that a person or a program can take needs an alarm that rings until it's undone.**

| Cure | What it saves | What it doesn't |
|---|---|---|
| Two followers, `ANY 1 (f1, f3)` | the whole night: F1 dies, and nobody waits a moment longer | a bug or an update that hits both |
| A manager program that takes a dead follower off the list and puts it back, such as Patroni | the 25 minutes and the forgotten setting. Commits still hang until it notices, at worst for its `ttl` | from the manual of version 5.0, not tried here: with `synchronous_mode` alone Patroni turns the waiting off when no follower is left. `synchronous_mode_strict` forbids that, and then writing stops [[13]](#r13) |
| An alarm on the state and not on the event | the three weeks | the 25 minutes |

**F1 can only catch up if L has kept the log.** From 3:25 to 4:10 that's 45 × 60 s × 10 MB/s = 27 GB (**calc**). With a replication slot, a bookmark that L keeps for F1, PostgreSQL keeps it without limit by default (`max_slot_wal_keep_size` is −1), until L's disk is full and the next outage begins. Without a slot L may delete what F1 still needs, and F1 has to be copied anew. [[16]](#r16) So the free space on L's disk needs an alarm too. More is in [Single-Leader Replication](../../replication-topologies/single-leader-replication/README.md).

The alarm on the state asks one question, the one that part 5 of the run above has answered with 0:

```sql
-- on L: how many followers does a commit wait for? Ring when it's less than 1 for a minute
SELECT count(*) FROM pg_stat_replication
WHERE state = 'streaming' AND sync_state IN ('sync', 'quorum');

-- and the other half: does anybody hang? Ring when it's more than 0 in three checks in a row
SELECT count(*) FROM pg_stat_activity WHERE wait_event = 'SyncRep' AND now() - state_change > interval '1 second';
```

**Run them as a user with the role `pg_monitor`** (`GRANT pg_monitor TO monitoring`). Other users get empty fields for foreign sessions, so both queries answer 0: the first alarm rings all the time, and the second never does. We've tried both.

The first query finds both, the dead follower and the emptied setting. It doesn't find a transaction that was written with `local` by mistake: that only shows in the code. In MySQL the same alarm looks at `Rpl_semi_sync_source_status` and at `Rpl_semi_sync_source_no_tx`, which counts the commits that no follower has confirmed. [[8]](#r8)

**The way back**, in this order: wait until F1 is `streaming` and hardly behind, set the names again, reload, and look whether `sync_state` is `sync`. Then run the first query once more. Nobody has to stop writing for it.

<a id="pr-18"></a>
## `PR-18` Cross-Region Synchronous Commit
<!-- Production |  | When 91.8 ms per commit is right -->
A copy on another continent survives what no second building does. The price can't be bargained down, because it's a distance.

![A large gray ship at sea, with cranes on deck and a wide frame with rollers sticking out over the bow](./figures/cable-ship.jpg)
*Figure 18: Ships like this one lay and mend the glass fibers between the continents. Of the 91.8 ms that T1 waits for Frankfurt, 90 are spent in such cables and the devices at their ends. Photo: tom jervis, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Cable_Ship_Niwa,_offshore_Mumbai_-_April_2005.jpg). Scaled down.*

Light in glass runs about 200 km in a millisecond (**typ**). In the 45 ms of one way that's 45 × 200 = 9,000 km, if the devices on the way took no time. No faster disk and no better database shortens this.

| With F2 synchronous | Value (**calc**) | Follows from |
|---|---:|---|
| One commit with normal flushes | 91.8 ms | 0.9 + 90 + 0.9 |
| Changes of one row | 11/s | 1 / 0.0918 |
| Connections for 5,000/s | 459, and 467 with the slow flushes in it | 5,000 × 0.0918, and 5,000 × 0.0933 |
| Lost when the city fails | no confirmed commit | the yes comes from Frankfurt |

**It's right** when there are few commits, they don't touch the same row, and losing one costs more than anybody's patience: a signed contract, a settlement between banks, a key that can't be made again. **It's wrong** as the default for everything, and also for a shop with a counter of the last pair of shoes.

Three ways in between:

- **A nearer second region.** At 10 ms round trip (**set**) a commit takes 0.9 + 10 + 0.9 = 11.8 ms, and a row allows 1 / 0.0118 = 85 changes a second at most. With the average flush of 1.7 ms it's 1 / 0.0134 = 75. It survives the loss of a city, though not of everything that two cities 1,000 km apart share.
- **Per transaction.** Frankfurt for the contract, F1 for the rest. PostgreSQL has only one list of names for all, and the level can't choose between F1 and F2. So the contract has to ask for itself, as in part 6 of the run in [The Wait Inside PostgreSQL](#cw-11): commit with `on`, read `pg_current_wal_lsn()` on L, and look into `pg_stat_replication` until the `flush_lsn` of `f2` has got there. Only then say "done". It needs a time limit, and after that the honest answer is "accepted, not in Frankfurt yet".
- **A yes in two steps**, like the two check marks of a chat. "Accepted" after 2.4 ms, "safe" when Frankfurt has it. That's Noemi's display with the word "sending", and it's honest without making anybody wait.

What several leaders on several continents do is in [Geo-Replication](../geo-replication/README.md).

<a id="pr-19"></a>
## `PR-19` Levels by Database
<!-- Production |  | What other systems call it, and what each does when nobody answers -->
Every database has this choice, and each hides it behind another word. The last column is the one to read first. Only PostgreSQL ran for this page. The other rows are from the manuals: MySQL 8.4, and for SQL Server, MongoDB and Redis the current ones of December 2026.

| System | Setting that waits | A follower's "yes" means | If no follower answers |
|---|---|---|---|
| PostgreSQL 17 [[1]](#r1)[[2]](#r2) | `synchronous_commit` and a non-empty `synchronous_standby_names` | in memory, on disk or applied, by level | the commit waits without limit |
| MySQL 8.4 semi-sync [[6]](#r6)[[7]](#r7) | `rpl_semi_sync_source_enabled`, off by default | written to its relay log and flushed | after 10 s by default it goes on alone |
| SQL Server, availability groups [[12]](#r12) | synchronous-commit mode | the log is hardened on disk | after the session timeout, 10 s by default, it marks the follower and goes on. Since SQL Server 2017, `REQUIRED_SYNCHRONIZED_SECONDARIES_TO_COMMIT` of 1 or more makes it stop instead (default 0) [[19]](#r19) |
| MongoDB [[14]](#r14)[[20]](#r20) | write concern `w: "majority"` | a majority has it. Since 8.0: on disk in the log, before it's applied | waits. With `wtimeout` it returns an error and doesn't undo the write |
| Redis [[15]](#r15) | the command `WAIT n ms` after a write | received, in memory | returns the number that answered, and the write stays |

Two traps in this table:

- **An error isn't an undo.** MongoDB's time limit and Redis's `WAIT` end the waiting and not the write. That's part 3 of our run in other words. Redis's manual adds that `WAIT` doesn't make it a strongly consistent store: a write that several followers have can still be lost in a failover. [[15]](#r15)
- **Two systems in this table go on alone by default.** For these, "we use synchronous replication" is only half a sentence. The other half is the time limit, and who gets to know when it's over.

<a id="rc-20"></a>
## `RC-20` GitHub, 2018
<!-- Real Cases | Two companies and one question | Half a second of patience, chosen and measured -->
**The question.** GitHub keeps in MySQL everything that isn't Git itself, and the site, its programming interface and the login depend on it. When a leader dies, how much may be lost, and how long may writing stand still? In June 2018 its engineers described what they had set. [[9]](#r9)

**What they set.** Semi-synchronous replication, with followers in the **same** data center as the ones that count. The leader waits for the first of them, and its patience is **500 ms** instead of MySQL's default of 10 s. They write that this is more than enough for the followers in the building, and that they saw no fallback with it.

```mermaid
flowchart LR
    C["Client"] --> L["Leader"]
    L -- "waits, 500 ms at most" --> R["Followers in the<br/>same data center"]
    L -. "doesn't wait" .-> W["Followers in other<br/>data centers"]
```
*Figure 19: The solid arrow decides about the yes. What the dotted one hasn't delivered yet is the loss window for the case that the whole data center goes.*

**The decision behind it.** In the 500 ms lie both sides of this page. If no follower answers, users wait for half a second and not for ten. After that GitHub prefers going on to standing still. They say what they get for it: when a leader dies, they expect that nothing is lost, "though do not strictly enforce" it. And if a whole data center fails, they don't expect it at all, because a lossless switch there would be too costly.

**What happened four months later.** On October 21, 2018, GitHub's main data center on the East Coast lost its connection for 43 seconds, and leaders on the West Coast took over. What hadn't been copied across the country was missing there: in one of the busiest clusters, 954 writes. [[10]](#r10) For 24 hours and 11 minutes users saw a degraded service with partly outdated information. The writes were still in the logs of the old side, and the report says that in the end no user data was lost, though some had to be reconciled by hand. GitHub announced that it would keep its failover program from moving leaders across regions. The whole day is told in [Failover & Promotion](../failover-promotion/README.md).

**On the lake**: the camera waits half a second for a second device in the same boat. That helps when the camera breaks. It was never meant to help when the whole boat goes down.

<a id="rc-21"></a>
## `RC-21` Meta, 2023
<!-- Real Cases |  | The waiting was fine, and everything around it wasn't -->
**What they had.** Meta runs one of the largest MySQL deployments, with millions of shards. A leader used semi-synchronous replication, and the ones that answered were two machines in its own region that keep only the log and no tables. Commits took less than a millisecond. Copies in other regions followed asynchronously. [[11]](#r11)

**What went wrong.** Not the data path. Semi-sync only answers "does somebody else have it?" It doesn't answer "who leads now?" or "who may answer?" Programs outside of the database did that: they found the dead leader, shut the old line down so that it couldn't confirm anything more, and appointed a new one, with locks and many steps. The report says that this automation became more complex and harder to maintain as more corner cases were patched, and that promotions and changes of members were the trigger of most issues.

**What they changed.** They built Raft into MySQL, so that the change of leaders goes through the same log as the data. The waiting stayed where it was: the leader and its two log-only machines form a group, and **two of these three** have to have a record, all in one region. Other regions get the log too, and their answers don't count for the yes. When the report appeared in May 2023, a large part of the fleet had been moved, and the rest was planned.

| | Semi-sync and automation | MySQL Raft |
|---|---|---|
| A change of leader after a failure | 20 to 40 s | typically within 2 s |
| How it notices | from outside, in many steps | a sign of life every 500 ms, three missing ones start an election |
| Speed of writes | | "equal or comparable" |

By hand: three missed signs × 500 ms = 1.5 s, and the election fits into the rest of the 2 s.

**The lesson.** Waiting for a second copy makes sure that the change exists somewhere. Somebody still has to find it and to make sure that the old leader confirms nothing more. If that part is made of scripts, it's the part that breaks.

**On the lake**: the tablet has picture 300, and that was never in doubt. The quarrel was about who tells the judges which of the devices to believe.

# Build your own
A leader, followers and a clock of our own in about 180 lines, in four steps. Python 3.9 or later is enough. Save the steps as `step1.py` to `step4.py` in one folder, because each uses the ones before it. We compute the times instead of waiting for them, so that we can stop the world at every hundredth of a millisecond and break something.

<a id="by-22"></a>
## `BY-22` A Leader That Waits
<!-- Build Your Own | In four steps | From three kinds of yes to a leader that loses patience -->
**Step 1: three kinds of yes.** `World` is our clock. It holds a list of things that will happen, each with its time and the function to call. `heapq` is Python's tool for a list from which you always take the smallest, here the earliest. So `run` takes the next event, sets the clock to its time, and calls the function, which may plan new events. A follower answers twice: once when it has the record in memory, and once when it's on disk. The leader compares each answer with what the client waits for.

```python
# Step 1: a leader, a follower, and the moments at which a client can get its "yes". A clock of our own, in ms.
import heapq

FLUSH, WAY = 0.9, 0.3                          # one flush, one way over the network

class World:
    def __init__(self): self.now, self.todo, self.n = 0.0, [], 0
    def after(self, ms, what, *args):
        self.n += 1                            # what is planned first comes first, if two times are equal
        heapq.heappush(self.todo, (round(self.now + ms, 3), self.n, what, args))
    def run(self, until=10_000):
        while self.todo and self.todo[0][0] <= until:
            self.now, _, what, args = heapq.heappop(self.todo)
            what(*args)
        self.now = until

class Follower:
    def __init__(self, world, name="F1", way=WAY, flush=FLUSH):
        self.world, self.name, self.way, self.flush = world, name, way, flush
        self.memory, self.disk, self.alive = [], [], True
    def receive(self, tx, leader):
        if not self.alive: return
        self.memory.append(tx)
        self.world.after(self.way, leader.heard, tx, self.name, "remote_write")
        self.world.after(self.flush, self.flushed, tx, leader)
    def flushed(self, tx, leader):
        if not self.alive: return
        self.disk.append(tx)
        self.world.after(self.way, leader.heard, tx, self.name, "on")

class Leader:
    def __init__(self, world, followers):
        self.world, self.followers = world, followers
        self.disk, self.told, self.waiting, self.alive = [], {}, {}, True
    def commit(self, tx, level):
        self.waiting[tx] = level
        self.world.after(FLUSH, self.flushed, tx)
    def flushed(self, tx):
        if not self.alive: return
        self.disk.append(tx)
        for f in self.followers: self.send(tx, f)
        self.heard(tx, "L", "local")
    def send(self, tx, f): self.world.after(f.way, f.receive, tx, self)
    def heard(self, tx, who, what):            # somebody has T1: is that what its client waits for?
        if self.alive and self.waiting.get(tx) == what: self.yes(tx)
    def yes(self, tx):
        del self.waiting[tx]
        self.told[tx] = self.world.now

if __name__ == "__main__":
    for level, way, name in (("local", 0.3, "nobody else"), ("remote_write", 0.3, "F1's memory"), ("on", 0.3, "F1's disk"), ("on", 45, "F2's disk")):
        world = World()
        leader = Leader(world, [Follower(world, way=way)])
        leader.commit("T1", level)
        world.run()
        print(f"{level:<13} waits for {name:<12} yes after {leader.told['T1']:5.1f} ms")
    assert leader.told["T1"] == 91.8 == round(0.9 + 45 + 0.9 + 45, 1)
```

```text
$ python3 step1.py
local         waits for nobody else  yes after   0.9 ms
remote_write  waits for F1's memory  yes after   1.5 ms
on            waits for F1's disk    yes after   2.4 ms
on            waits for F2's disk    yes after  91.8 ms
```

These are the times of the slow motion, and the `assert` adds up the last one by hand.

**Step 2: the splash, at every moment once.** The leader's building dies and never comes back. The way to F1 now has two halves, and what's in the first one dies too. The second table also takes the power from F1 at the same moment: what it had only in memory is lost, and what's on its disk stays. A `lambda` is a small function without a name, here for "empty the memory and stop".

```python
# Step 2: the leader's building dies, at every moment once. What was the client told, and what's left of T1?
from step1 import FLUSH, Follower, Leader, World

class DyingLeader(Leader):
    def send(self, tx, f):                     # the first half of the way lies in the leader's own building
        def gone_out():
            if self.alive: self.world.after(f.way / 2, f.receive, tx, self)
        self.world.after(f.way / 2, gone_out)
    def die(self): self.alive = False

def play(level, dies, restart=False):
    """The leader never comes back. With restart, F1 loses its memory at the same moment."""
    world = World()
    f1 = Follower(world)
    leader = DyingLeader(world, [f1])
    world.after(dies, leader.die)              # planned first, so at equal times the crash wins
    if restart: world.after(dies, lambda: (f1.memory.clear(), setattr(f1, "alive", False)))
    leader.commit("T1", level)
    world.run()
    return "T1" in leader.told, "T1" in f1.disk

WORDS = {(True, True): "yes, kept", (True, False): "YES, GONE", (False, True): "silence, kept", (False, False): "silence, gone"}

if __name__ == "__main__":
    for restart in (False, True):
        print("The leader dies" + (", and F1 loses power with it" if restart else ""))
        print(f"{'at ms':>6}  " + "".join(f"{level:<16}" for level in ("local", "remote_write", "on")))
        for dies in (0.5, 1.0, 1.1, 1.3, 1.8, 2.2, 2.6):
            print(f"{dies:>6}  " + "".join(f"{WORDS[play(level, dies, restart)]:<16}" for level in ("local", "remote_write", "on")).rstrip())
        print()
    every = [n / 100 for n in range(0, 400)]   # and now every hundredth of a millisecond
    for restart in (False, True):
        for level in ("local", "remote_write", "on"):
            bad = [t for t in every if play(level, t, restart) == (True, False)]
            print(f"{'both die' if restart else 'leader dies':<12} {level:<13} a broken yes " +
                  (f"from {bad[0]:.2f} to {bad[-1]:.2f} ms" if bad else "never"))
            assert level != "on" or not bad
```

```text
$ python3 step2.py
The leader dies
 at ms  local           remote_write    on
   0.5  silence, gone   silence, gone   silence, gone
   1.0  YES, GONE       silence, gone   silence, gone
   1.1  yes, kept       silence, kept   silence, kept
   1.3  yes, kept       silence, kept   silence, kept
   1.8  yes, kept       yes, kept       silence, kept
   2.2  yes, kept       yes, kept       silence, kept
   2.6  yes, kept       yes, kept       yes, kept

The leader dies, and F1 loses power with it
 at ms  local           remote_write    on
   0.5  silence, gone   silence, gone   silence, gone
   1.0  YES, GONE       silence, gone   silence, gone
   1.1  YES, GONE       silence, gone   silence, gone
   1.3  YES, GONE       silence, gone   silence, gone
   1.8  YES, GONE       YES, GONE       silence, gone
   2.2  yes, kept       yes, kept       silence, kept
   2.6  yes, kept       yes, kept       yes, kept

leader dies  local         a broken yes from 0.91 to 1.05 ms
leader dies  remote_write  a broken yes never
leader dies  on            a broken yes never
both die     local         a broken yes from 0.91 to 2.10 ms
both die     remote_write  a broken yes from 1.51 to 2.10 ms
both die     on            a broken yes never
```

Read the capital letters. In the first table they stand only under `local`, and only at 1.0 ms. In the second one `remote_write` has them too: F1 had said "I have it" and meant its memory. Under `on` there are none in either table, and the last part tries 400 moments and not only seven. "Silence, kept" is the case that makes a client pay twice.

**Step 3: two listeners.** The leader counts who has answered. A set makes sure that nobody counts twice.

```python
# Step 3: two followers in two other buildings. The leader waits for any one of them, or for all.
from step1 import Follower, World
from step2 import DyingLeader

class CountingLeader(DyingLeader):
    def __init__(self, world, followers, need):
        super().__init__(world, followers)
        self.need, self.have = need, {}
    def heard(self, tx, who, what):
        if what != "on" or not self.alive: return
        self.have.setdefault(tx, set()).add(who)            # a set: the same follower counts once
        if len(self.have[tx]) >= self.need and tx in self.waiting: self.yes(tx)

def play(need, f3_flush=0.9, f3_alive=True):
    world = World()
    f1, f3 = Follower(world, "F1"), Follower(world, "F3", flush=f3_flush)
    f3.alive = f3_alive
    leader = CountingLeader(world, [f1, f3], need)
    leader.commit("T1", "on")
    world.run()
    return f"yes after {leader.told['T1']:.1f} ms" if "T1" in leader.told else "waits for ever"

if __name__ == "__main__":
    print(f"{'':<26}{'any 1 of 2':<22}all 2")
    for words, how in (("both are well", {}), ("F3 needs 12 ms to flush", {"f3_flush": 12}), ("F3 is dead", {"f3_alive": False})):
        print(f"{words:<26}{play(1, **how):<22}{play(2, **how)}")
```

```text
$ python3 step3.py
                          any 1 of 2            all 2
both are well             yes after 2.4 ms      yes after 2.4 ms
F3 needs 12 ms to flush   yes after 2.4 ms      yes after 13.5 ms
F3 is dead                yes after 2.4 ms      waits for ever
```

**Step 4: a leader that loses patience.** After 500 ms it goes on alone and sets its status to `OFF`, as MySQL does. The method `look` is what the camera didn't have.

```python
# Step 4: the leader waits for F1, but only for so long. Then it goes on alone, and an alarm has to say so.
import sys
from step1 import Follower, World
from step2 import DyingLeader

LIMIT = 500                                    # ms of patience, as GitHub set it
ALARM = 60_000                                 # ring when the waiting has been off for a minute

class ImpatientLeader(DyingLeader):
    def __init__(self, world, followers):
        super().__init__(world, followers)
        self.status, self.alone, self.log, self.since = "ON", [], [], None
    def say(self, words): self.log.append(f"{self.world.now / 1000:8.1f} s  {words}")
    def flushed(self, tx):
        super().flushed(tx)
        if not self.alive: return
        if self.status == "OFF": self.go_alone(tx)
        else: self.world.after(LIMIT, self.patience_ends, tx)
    def patience_ends(self, tx):
        if not self.alive or tx not in self.waiting: return
        if self.status == "ON":
            self.status, self.since = "OFF", self.world.now
            self.say(f"nobody answered for {tx}: status OFF, going on alone")
            self.world.after(ALARM, self.look, self.since)
        self.go_alone(tx)
    def go_alone(self, tx):
        if tx in self.waiting:
            self.alone.append(tx)
            self.yes(tx)
    def look(self, since):                     # the part that the camera didn't have
        if self.alive and self.since == since: self.say(f"ALARM: {len(self.alone)} commits have only one copy")
    def back(self, f):                         # F1 is back: it gets what it missed, and only then counts again
        f.alive = True
        missing = [tx for tx in self.disk if tx not in f.disk]
        f.memory, f.disk = list(self.disk), list(self.disk)
        self.alone, self.status, self.since = [], "ON", None
        self.say(f"F1 is back and got {len(missing)} commits: status ON")

def night(comes_back=True, dies=None):
    """One commit every second for five minutes. F1 falls asleep after 9.5 s."""
    world = World()
    f1 = Follower(world)
    leader = ImpatientLeader(world, [f1])
    for n in range(300): world.after(n * 1000, leader.commit, f"T{n}", "on")
    world.after(9_500, setattr, f1, "alive", False)
    if comes_back: world.after(200_500, leader.back, f1)
    if dies: world.after(dies, leader.die)
    world.run(320_000)
    return leader, f1

if __name__ == "__main__":
    dies = 150_500 if "crash" in sys.argv else None
    leader, f1 = night(dies=dies, comes_back=not dies)
    print("\n".join(leader.log))
    gone = [tx for tx in leader.told if tx not in f1.disk]
    if dies: print(f"   150.5 s  the leader is gone. {len(leader.told)} clients have a yes, {len(gone)} of them for nothing")
    assert bool(gone) == bool(dies)
```

```text
$ python3 step4.py
    10.5 s  nobody answered for T10: status OFF, going on alone
    70.5 s  ALARM: 61 commits have only one copy
   200.5 s  F1 is back and got 191 commits: status ON
```

One commit a second comes in, and F1 falls asleep after 9.5 s. T10 waits for half a second in vain. After that nobody waits any more. A minute later the alarm counts 61 commits with a single copy, T10 to T70.

<a id="by-23"></a>
## `BY-23` Break It
<!-- Build Your Own |  | The night in which nobody hears the alarm -->
The same night, and nobody gets up. At 150.5 s the leader's building fails:

```text
$ python3 step4.py crash
    10.5 s  nobody answered for T10: status OFF, going on alone
    70.5 s  ALARM: 61 commits have only one copy
   150.5 s  the leader is gone. 151 clients have a yes, 141 of them for nothing
```

T0 to T9 are at F1. T10 to T150 have a yes and are gone, 141 commits. The leader was set to `on` all the time. In the settings it looked synchronous until its last second.

Real software shows the same with `python3 waiting.py` from this page's folder, if PostgreSQL is installed: it takes a follower away from a real leader, and you can read what it says. `python3 levels.py` measures the levels on your own disk. Both make their servers in a temporary folder and remove them afterwards.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | From a sum to a double payment -->
**1. The pool (easy).** A service writes 2,000 commits a second and is switched to Frankfurt, 91.8 ms per commit. Its pool has 100 connections. Is that enough?

<details><summary>Answer</summary>

No. 2,000 × 0.0918 s = 184 commits are open at once, and each holds a connection. The 100 that exist do 100 / 0.0918 = 1,089 commits a second. The rest waits in line, and the line grows by 911 a second.

```python
# Exercise 1: 2,000 commits a second, each waits 91.8 ms for Frankfurt, and the pool has 100 connections. Is that enough?
def answer(commits, wait_ms, pool): return commits * wait_ms / 1000, pool * 1000 / wait_ms

if __name__ == "__main__":
    needed, possible = answer(2_000, 91.8, 100)
    print(f"open at once: {needed:.0f}, so 100 connections aren't enough. They do {possible:,.0f} commits a second")
    assert (round(needed), round(possible)) == (184, 1089)
```

```text
$ python3 ex1.py
open at once: 184, so 100 connections aren't enough. They do 1,089 commits a second
```

</details>

**2. Bruno looks early (medium).** T1 is written with `on`. Bruno reads at 0.95 ms, and the building dies at 1.0. Build a leader that shows a commit after its own flush, and one that shows it only after the yes. What does Bruno see?

<details><summary>Answer</summary>

```python
# Exercise 2: Bruno looks at 0.95 ms, the leader's building dies at 1.0. May he see a commit that isn't confirmed yet?
from step1 import Follower, World
from step2 import DyingLeader

class Shown(DyingLeader):
    def __init__(self, world, followers, early):
        super().__init__(world, followers)
        self.early = early
    def read(self): return [tx for tx in self.disk if self.early or tx in self.told]

def play(early):
    world, seen = World(), []
    f1 = Follower(world)
    leader = Shown(world, [f1], early)
    leader.commit("T1", "on")
    world.after(0.95, lambda: seen.extend(leader.read()))
    world.after(1.0, leader.die)
    world.run()
    return seen, f1.disk

if __name__ == "__main__":
    for early in (True, False):
        seen, left = play(early)
        print(f"shown {'after the own flush' if early else 'after the yes':<20} Bruno saw {seen}, the new leader has {left}")
    assert play(True) == (["T1"], []) and play(False) == ([], [])
```

```text
$ python3 ex2.py
shown after the own flush  Bruno saw ['T1'], the new leader has []
shown after the yes        Bruno saw [], the new leader has []
```

The first leader is MySQL with `AFTER_COMMIT`, the second is PostgreSQL with `on`. Ana has no yes in either case. The level protects the one who writes. The reader is protected by the order of showing and waiting.

</details>

**3. The wrong heir (medium).** Any one of F1 and F3 is enough. F1's disk is slow today and needs 12 ms. The leader dies at 3.0 ms, after its yes. Which follower should take over?

<details><summary>Answer</summary>

```python
# Exercise 3: any 1 of 2 is enough. The leader dies at 3.0 ms. Which follower becomes the new leader?
from step1 import Follower, World
from step3 import CountingLeader

def play():
    world = World()
    f1, f3 = Follower(world, "F1", flush=12), Follower(world, "F3")      # F1's disk is slow today
    leader = CountingLeader(world, [f1, f3], need=1)
    leader.commit("T1", "on")
    world.after(3.0, leader.die)
    world.run(3.0)
    return leader, {f.name: list(f.disk) for f in (f1, f3)}

if __name__ == "__main__":
    leader, disks = play()
    print("told yes:", list(leader.told), " on the disks:", disks)
    print("the first one that answers, F1:", "T1 is lost" if "T1" not in disks["F1"] else "fine")
    best = max(disks, key=lambda name: len(disks[name]))
    print(f"the one with the longest log, {best}:", "fine" if "T1" in disks[best] else "T1 is lost")
    assert best == "F3" and disks == {"F1": [], "F3": ["T1"]}
```

```text
$ python3 ex3.py
told yes: ['T1']  on the disks: {'F1': [], 'F3': ['T1']}
the first one that answers, F1: T1 is lost
the one with the longest log, F3: fine
```

The yes came from F3. If F1 takes over because it answered first, a confirmed transfer is gone, although everybody waited as they should. So after `ANY 1` of two, the one who chooses has to ask **both** followers. If one of them can't be reached, nobody knows whether it has something that the other hasn't. In general: with N followers and `ANY k`, at least N − k + 1 of them have to be asked, so here 2 − 1 + 1 = 2.

</details>

**4. Silence (hard).** T1 is written with `on`, the leader dies, and Ana's client gets no answer. It sends the transfer again to the new leader. Ana had 500. What does she have now, if the leader died at 1.0 ms, and if it died at 1.3? Repair it.

<details><summary>Answer</summary>

```python
# Exercise 4: Ana's client got silence. It sends the transfer again, to the new leader. How often does she pay?
from step2 import play

class NewLeader:
    def __init__(self, kept, keys):
        self.keys, self.balance, self.seen = keys, 500, set()
        if kept: self.debit("T1")
    def debit(self, key):
        if self.keys and key in self.seen: return
        self.seen.add(key)
        self.balance -= 100

if __name__ == "__main__":
    for dies in (1.0, 1.3):
        told, kept = play("on", dies)
        for keys in (False, True):
            bank = NewLeader(kept, keys)
            if not told: bank.debit("T1")
            print(f"leader dies at {dies} ms, T1 {'kept' if kept else 'gone'}, {'with' if keys else 'no'} key: Ana has {bank.balance}")
            assert bank.balance == (300 if kept and not keys else 400)
```

```text
$ python3 ex4.py
leader dies at 1.0 ms, T1 gone, no key: Ana has 400
leader dies at 1.0 ms, T1 gone, with key: Ana has 400
leader dies at 1.3 ms, T1 kept, no key: Ana has 300
leader dies at 1.3 ms, T1 kept, with key: Ana has 400
```

At 1.0 ms T1 was gone, and sending it again was right. At 1.3 ms it had reached F1, and Ana pays twice. The client can't tell the two apart. With a key that travels with every try, the new leader recognizes T1. The key has to be stored in the same transaction as the debit, or a crash between the two brings the problem back.

</details>

The tables of Level 2 and 3 come from `python3 sums.py uptime`, `latency`, `pool` and `stall`.

# Reference
The errors that everybody makes once, the words, and where the facts come from.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | To look things up | Eight sentences that sound right -->
| What people say | What's true |
|---|---|
| "PostgreSQL's `synchronous_commit` is on, so we're synchronous" | It's on by default, and with an empty `synchronous_standby_names` it waits only for L's own disk |
| "We have a follower, so nothing gets lost" | An asynchronous follower lacks the newest commits. In our stall that's 1,000 |
| "Synchronous replication halves the throughput" | It makes each commit slower. With enough connections and different rows the total hardly changes. One hot row and a small pool are the exceptions |
| "Synchronous means that all copies are the same" | Only the yes waits. At the level `on` a reader at F1 can still miss T1, and there's no limit for how long |
| "One synchronous follower makes us more available" | It makes the data safer and writing less available: both have to be up |
| "The commit failed, because it wasn't replicated" | It's committed on L and stays. Canceling, an error of a time limit or a restart don't undo it |
| "Semi-synchronous is synchronous for one follower" | Until the time limit is over. Then it's asynchronous, and it says so only in a status |
| "In case of doubt always the highest level" | Frankfurt for every page view makes 11 changes a second out of a row, and fills the pool. The level belongs to the data |

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | The words of this page, with a picture from the lake -->
| Term | Meaning | On the lake |
|---|---|---|
| **Acknowledgment** | a follower's answer: I have the log up to here | "I have it" |
| **Asynchronous** | the yes goes out before a follower has the change | quick |
| **Fallback** | going on alone after the patience has run out | the tiny x |
| **Flush** | force records from memory to the disk (`fsync`) | from the camera's memory onto the card |
| **Loss window** | confirmed commits that no follower has yet | the 180 pictures |
| **Quorum commit** | enough followers have answered, whichever they are | laptop or tablet |
| **Round trip** | to another server and back | radio there and back |
| **Semi-synchronous** | MySQL's name for waiting with a time limit | the third Saturday |
| **Standby** | PostgreSQL's word for a follower | the laptop |
| **Synchronous** | the yes goes out when a follower has the change | wait |
| **Vanished read** | somebody acted on a change that a failover removed | Ilka's cheer |
| **WAL** | write-ahead log, the file that followers get | the row of pictures in the order of the clicks |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | PostgreSQL 17 manual, "19.5. Write Ahead Log" [link](https://www.postgresql.org/docs/17/runtime-config-wal.html) | `read` |
| <a id="r2"></a>2 | PostgreSQL 17 manual, "26.2. Log-Shipping Standby Servers", part "Synchronous Replication" [link](https://www.postgresql.org/docs/17/warm-standby.html) | `read` |
| <a id="r3"></a>3 | PostgreSQL 17.10, `src/backend/replication/syncrep.c` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/replication/syncrep.c) | `read` |
| <a id="r4"></a>4 | PostgreSQL 17.10, `src/backend/access/transam/xact.c` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/access/transam/xact.c) | `read` |
| <a id="r5"></a>5 | PostgreSQL 17.10, `src/backend/replication/walsender.c` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/replication/walsender.c) | `read` |
| <a id="r6"></a>6 | MySQL 8.4 manual, "Semisynchronous Replication" [link](https://dev.mysql.com/doc/refman/8.4/en/replication-semisync.html) | `read` |
| <a id="r7"></a>7 | MySQL 8.4 manual, "Replication Source Options and Variables" [link](https://dev.mysql.com/doc/refman/8.4/en/replication-options-source.html) | `read` |
| <a id="r8"></a>8 | MySQL 8.4 manual, "Server Status Variables" [link](https://dev.mysql.com/doc/refman/8.4/en/server-status-variables.html) | `read` |
| <a id="r9"></a>9 | GitHub, "MySQL High Availability at GitHub", June 20, 2018 [link](https://github.blog/engineering/infrastructure/mysql-high-availability-at-github/) | `read` |
| <a id="r10"></a>10 | GitHub, "October 21 post-incident analysis", 2018 [link](https://github.blog/news-insights/company-news/oct21-post-incident-analysis/) | `read` |
| <a id="r11"></a>11 | Meta, "Building and deploying MySQL Raft at Meta", May 16, 2023 [link](https://engineering.fb.com/2023/05/16/data-infrastructure/mysql-raft-meta/) | `read` |
| <a id="r12"></a>12 | Microsoft, "Availability modes for an Always On availability group" [link](https://learn.microsoft.com/en-us/sql/database-engine/availability-groups/windows/availability-modes-always-on-availability-groups) | `read` |
| <a id="r13"></a>13 | Patroni 5.0.0 documentation, "Replication modes" [link](https://patroni.readthedocs.io/en/latest/replication_modes.html) | `read` |
| <a id="r14"></a>14 | MongoDB manual, "Write Concern" [link](https://www.mongodb.com/docs/manual/reference/write-concern/) | `read` |
| <a id="r15"></a>15 | Redis, "WAIT" [link](https://redis.io/docs/latest/commands/wait/) | `read` |
| <a id="r16"></a>16 | PostgreSQL 17 manual, "19.6. Replication" [link](https://www.postgresql.org/docs/17/runtime-config-replication.html) | `read` |
| <a id="r17"></a>17 | PostgreSQL 17 manual, "27.2. The Cumulative Statistics System" [link](https://www.postgresql.org/docs/17/monitoring-stats.html) | `read` |
| <a id="r18"></a>18 | PostgreSQL 17.10, `src/backend/tcop/postgres.c` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/tcop/postgres.c) | `read` |
| <a id="r19"></a>19 | Microsoft, "CREATE AVAILABILITY GROUP" [link](https://learn.microsoft.com/en-us/sql/t-sql/statements/create-availability-group-transact-sql) | `read` |
| <a id="r20"></a>20 | MongoDB, "Release Notes for MongoDB 8.0", part "Majority Write Concern" [link](https://www.mongodb.com/docs/manual/release-notes/8.0/) | `read` |
