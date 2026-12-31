<!-- AD-07.11 | deep | S -->
# Latency vs Throughput
`AD-07.11` [System Design](../../README.md) › Design Process › Core Trade-offs · about 52 minutes

Latency is how long one waits. Throughput is how many are served in an hour or a second. They sound like the same thing, and often you pay for one with the other. After this page you can say when it's right to let somebody wait for company, set the two limits that every shared trip needs, and find the wait that nobody asked for.

**Needs**: [Latency Numbers](../../capacity-estimation/latency-numbers/README.md). **Leads to**: [Queueing & Utilization](../../../reliability-performance/performance-laws/queueing-utilization/README.md), [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md), [Group Commit](../../../data-storage/read-vs-write-trade-offs/group-commit/README.md), [Batching](../../../machine-learning/serving-optimization/batching/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 8 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Three Ways up a Mountain</a></td><td>Why three rides of ten minutes carry 24, 300 or 1,920 people an hour</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Eight People in a Cabin for Sixty</a></td><td>How a rule that's right in the morning leaves people sitting in the evening</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Cable Car to Database</a></td><td>Which part of a computer system is the cabin, the ride and the narrow door</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Batches -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Batches</h3>
    <h8>Sharing a ride</h8></td>
    <td nowrap><code>BA-04</code></td><td><a href="#ba-04">Batch Cost Model</a></td><td>How many rows per flush are enough, and where more stops helping</td></tr>
    <tr><td nowrap><code>BA-05</code></td><td><a href="#ba-05">Size & Time Limits of a Batch</a></td><td>The two limits every batch needs, what each one protects, and how to choose them</td></tr>
    <!-- In Flight -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>In Flight</h3>
    <h8>A rope full of cabins</h8></td>
    <td nowrap><code>FL-06</code></td><td><a href="#fl-06">Pipelining</a></td><td>Why the next request doesn't wait for the last answer</td></tr>
    <tr><td nowrap><code>FL-07</code></td><td><a href="#fl-07">Parallelization</a></td><td>Why four writers are 1.3 times or 3.5 times as fast as one</td></tr>
    <tr><td nowrap><code>FL-08</code></td><td><a href="#fl-08">Interactive vs Bulk Work</a></td><td>How to tell which of the two a caller needs, and what happens if both share a line</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 18 minutes</td></tr>
    <!-- The Batch -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Batch</h3>
    <h8>Row by row</h8></td>
    <td nowrap><code>SM-09</code></td><td><a href="#sm-09">Shared Flush in Slow Motion</a></td><td>Pilar, Enzo, Mei and the family as eight rows, with measured times</td></tr>
    <tr><td nowrap><code>WA-10</code></td><td><a href="#wa-10">Log Records of a Batch</a></td><td>What a flush carries, byte by byte, and what happens to a batch with one bad row</td></tr>
    <!-- The Database -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Database</h3>
    <h8>Measured</h8></td>
    <td nowrap><code>GC-11</code></td><td><a href="#gc-11">Group Commit</a></td><td>How a database fills its cabins without making anybody wait</td></tr>
    <tr><td nowrap><code>LW-12</code></td><td><a href="#lw-12">Waiting or Not Waiting</a></td><td>Which batch gives the lowest latency when rows come at random</td></tr>
    <!-- Two Clocks -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Two Clocks</h3>
    <h8>When rules meet</h8></td>
    <td nowrap><code>TW-13</code></td><td><a href="#tw-13">Nagle's Algorithm & Delayed Acknowledgments</a></td><td>How two sensible rules for batches wait for each other</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>It happened</h8></td>
    <td nowrap><code>RC-14</code></td><td><a href="#rc-14">GoCardless, 200 ms per POST</a></td><td>How a payment company found a fifth of a second in almost every internal request</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>It runs</h8></td>
    <td nowrap><code>BY-15</code></td><td><a href="#by-15">Writer in Four Steps</a></td><td>From a ride for everybody to several cabins on the rope</td></tr>
    <tr><td nowrap><code>BY-16</code></td><td><a href="#by-16">Break It & Extend It</a></td><td>A crash, a night at a bank, a bad row, and a drive that never rests</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-17</code></td><td><a href="#rf-17">What People Get Wrong</a></td><td>Seven sentences about speed that sound right</td></tr>
    <tr><td nowrap><code>RF-18</code></td><td><a href="#rf-18">Formulas</a></td><td>Seven short sums for a batch, a pipeline and a shared step</td></tr>
    <tr><td nowrap><code>RF-19</code></td><td><a href="#rf-19">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A mountain with a restaurant on top. No computer needed.

<a id="id-01"></a>
## `ID-01` Three Ways up a Mountain
<!-- The Idea | A scene | Why three rides of ten minutes carry 24, 300 or 1,920 people an hour -->
There's a restaurant on top of a mountain, and three ways to get there. A jeep, an old cable car and a gondola lift. Each ride takes ten minutes. So which one is the fastest?

![A large blue and white cabin with many windows hangs from its rope beside the platform of a mountain station](./figures/cable-car.jpg)
*Figure 1: One big cabin for many people. The motor pulls it up the mountain whether it's full or nearly empty. That's the whole story of this page. Photo: Ingo Mehling, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Teide_Cable_Car_Carriage.jpg). Scaled down.*

For one person who gets in now, none of them is. Ten minutes are ten minutes. But count the people who arrive at the top in an hour:

- **The jeep** has 8 seats. Ten minutes up, ten minutes down, so three trips an hour: 24 people.
- **The cable car** has two big cabins for 60 people. While one goes up, the other comes down. At the top everybody leaves the big cabin through its one narrow door, two seconds each, so a full cabin is empty twelve minutes after it left. Five trips an hour: 300 people.
- **The gondola lift** has small cabins with 8 seats, and one leaves every 15 seconds. That's 240 cabins an hour: 1,920 people.

![Three ways up the same mountain. A jeep with 8 seats, a big cabin with 60 places, and a rope with many small cabins. Below each stands ten minutes, and 24, 300 and 1,920 people an hour](./figures/three-ways.svg)
*Figure 2: The same ride of ten minutes, and eighty times as many people. How long one takes and how many arrive are two different questions.*

How long one person takes is called **latency**. How many people arrive per hour is called **throughput**. The figure shows two tricks that raise the second without a faster ride:

- **Share a ride.** The big cabin costs one trip of the motor, for 60 people or for one. If everybody insisted on a cabin of their own, it would bring up 6 people an hour instead of 300.
- **Don't wait for the last one to arrive.** On the rope of the gondola lift, 40 cabins are on their way up at any moment. Nobody rides faster, but the rope is never empty.

The second trick costs the passenger nothing. The first one often does, as Rosa's guests are about to find out.

<a id="id-02"></a>
## `ID-02` Eight People in a Cabin for Sixty
<!-- The Idea |  | How a rule that's right in the morning leaves people sitting in the evening -->
Rosa runs the cable car, and she has one rule: *the cabin leaves when it's full*. In the morning it's a good rule. Four guests come every minute, so sixty are together after a quarter of an hour, and no trip is wasted.

Then it's evening, and the gondola lift and the jeep have stopped for the day.

![Four pictures. At six Pilar gets into the big empty cabin. At four past six Enzo and Mei sit there too. At seven past six a family of five joins them. At a quarter to seven all eight still sit in the cabin and the kitchen at the top closes](./figures/evening.svg)
*Figure 3: The cabin works, the rope works, Rosa does what the rule says. And nobody gets any dinner.*

1. At 18:00 Pilar gets in. She's hungry.
2. Enzo comes at 18:02 and Mei at 18:04.
3. At 18:07 a family of five gets in. Now they're eight.
4. At 18:45 they're still eight, and the kitchen at the top closes. They were waiting for 52 others, who are at home.

Nothing is broken, so no alarm rings. The rule was made for a busy morning, and it says nothing about a quiet evening.

Rosa adds half a sentence to it: the cabin leaves when it's full, **or five minutes after the first passenger came**.

![Four pictures. At five past six the cabin leaves with Pilar, Enzo and Mei. The family of five waits for the other cabin. At a quarter past six the three are at the top, and the family leaves at once in the other cabin. At 18:25 they are at the top too](./figures/five-minutes.svg)
*Figure 4: Two trips for eight people instead of one for sixty. The motor works more for each of them, and everybody eats.*

The family is the interesting part. When they come at 18:07, the first cabin is under way, so they have to wait for its twin anyway. At 18:15 it's there. They've waited longer than five minutes already, so it leaves at once, with all five. **The time in which no cabin is there gathers people by itself.** Nobody had to sit and wait for company.

In the morning the new rule does no harm. While a cabin is away, more than forty people gather, and the next one takes them all.

<a id="id-03"></a>
## `ID-03` From Cable Car to Database
<!-- The Idea |  | Which part of a computer system is the cabin, the ride and the narrow door -->
A web shop has a mountain too. When somebody buys the last tent, the shop has to write that down so that it survives a power cut. The place for it is a **drive**, the part of a computer that keeps things when the power is off. Handing something over to a drive for good is slow, and it takes nearly the same time for one line as for a hundred.

![Lines of text such as tent minus one stand in a row. Several of them ride together to a drive, and only then a slip that says saved comes back to each sender](./figures/lines.svg)
*Figure 5: The lines are the passengers, the trip to the drive is the ride. Nobody may say "saved" before the cabin is at the top.*

So the program that writes lets lines travel together, exactly like Rosa. And it has exactly her problem: at night, when hardly anybody buys, the first line may sit in the cabin for a long time.

| Word | On the mountain | In plain words |
|---|---|---|
| **Latency** | from coming to the station until you're at the top | how long one has to wait |
| **Throughput** | people at the top per hour | how many are done in a given time |
| **Batch** | the people in one cabin | things that make a trip together |
| **Fixed cost** | the ten minutes of the ride, for one or for sixty | what a trip costs, however many share it |
| **Cost per item** | two seconds at the narrow door | what each one adds |
| **Time limit** | five minutes after the first passenger | how long a batch may wait for company |
| **In flight** | 40 cabins on the way up at the same moment | started, and not finished yet |
| **Bottleneck** | the two big cabins: the door could let 1,800 people an hour through, and they bring only 300 | the one step that decides how many get through |

**Where the picture stops being true.** Passengers see that the cabin is empty and can walk away. Lines can't, they sit there until a program or a clock does something. If the power fails, Pilar simply gets out, but a line that was still waiting is gone. And the times are others: a ride to the drive takes about a thousandth of a second. One thing is easier than on a mountain: to send a second batch while the first is under way, nobody has to build another cabin. It's only a line in a program.

**Where you've met it.** A bus against a taxi. A dishwasher that runs when it's full. A phone that shows five messages in one notification. And a web page that hesitates for a fifth of a second for no visible reason: Level 3 tells how two computers [each waited politely for the other](#rc-14).

**In one breath**: latency is how long one waits, throughput is how many get done. Letting many share a trip gets more done, but whoever sits and waits for company pays with their own time. So a shared trip needs two rules: go when it's full, or when the first has waited long enough. And if the way is long, send the next one before the last has arrived.

How full should a cabin be, how long may it wait, and when is a second cabin the better answer?

# Level 2: How it works
The mountain becomes a shop. Maré is an invented web shop with 2 million products. Every night the warehouse sends the new stock of each one: "article 4711, warehouse 1, 37 pieces". That's 2 million passengers, and instead of four a minute, 5,000 come every second.

The words that this level needs:

- **Database**: a program that keeps tables for other programs and looks after the drive for them. PostgreSQL is a widely used one.
- **Row**: one line of such a table, here the 37 pieces of article 4711.
- **Index**: a sorted list next to the table with which the database finds a row quickly. Each new row has to be entered there too.
- **Log**: a file to which the database only ever adds at the end. A change counts once it's in the log.
- **Flush**: the order "put away everything you still hold, and tell me when it would survive a power cut", sent to the drive. This is the ride.
- **Commit**: the end of a group of changes that count together. The database flushes the log and then says yes.
- **Round trip**: the way to another computer and back. **ms** is a thousandth of a second, **µs** a millionth, so 20 µs are 0.02 ms.
- **Busy**: the share of the time in which the writer works. Whoever gets more work per second than a second holds is above 100 %. Then the line grows without end, and we say the writer *can't keep up*.

![The way of a row. Rows wait in line in a program, the writer gathers them into a batch, the database adds them to its log, and the drive confirms the flush. The answer saved goes back to the sender of each row](./figures/parts.svg)
*Figure 6: The same parts as on the mountain. The line is the station, the writer is Rosa, the batch is the cabin, the flush is the ride.*

1. A row arrives and gets in line.
2. The writer takes the first row, and then more, until the batch is full or its time is up.
3. It sends the batch to the database, which writes the rows into its tables and its log.
4. It commits. The database orders one flush for all of them and waits.
5. The drive confirms, and every row's sender hears "saved".

## Reference writer
| Parameter | Value | Origin |
|---|---|---|
| Fixed cost F | 1 ms, one flush per commit | set |
| Cost per row V | 20 µs of work in the database | set |
| Nightly import | 2 M rows, 5,000/s for 400 s | set, calc |
| Limits of a batch | 1,000 rows, 5 ms | set |
| Way to the database | another building of the same region, 0.6 ms for a round trip | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="ba-04"></a>
## `BA-04` Batch Cost Model
<!-- Batches | Sharing a ride | How many rows per flush are enough, and where more stops helping -->
A cabin with one passenger needs ten minutes and two seconds. One with sixty needs twelve minutes. A batch of n rows is the same sum: F + n × V. Per row that's F / n + V. The first part shrinks with every row that joins, the second never does. So throughput climbs steeply and then runs against a ceiling, 1 / V = 50,000 rows/s.

Each line of this table is one batch size. *Most rows/s* is what the writer manages if it never rests. *Busy* is how much of its time it needs for the 5,000 rows that come each second.

```text
$ python3 model.py batch
rows    batch ms   per row us   most rows/s   busy at 5,000/s   first row waits ms   and is safe after ms
   1        1.02       1020.0           980           510.0 %                  0.0                    1.0
   5        1.10        220.0         4,545           110.0 %                  0.8                    1.9
   6        1.12        186.7         5,357            93.3 %                  1.0                    2.1
  25        1.50         60.0        16,667            30.0 %                  4.8                    6.3
  50        2.00         40.0        25,000            20.0 %                  9.8                   11.8
 100        3.00         30.0        33,333            15.0 %                 19.8                   22.8
 450       10.00         22.2        45,000            11.1 %                 89.8                   99.8
1000       21.00         21.0        47,619            10.5 %                199.8                  220.8
```

By hand for 25 rows: 1 + 25 × 0.02 = 1.5 ms per batch, so 25 / 0.0015 = 16,667 rows/s. 5,000 arrive each second, and 5,000 / 16,667 = 30 % busy. The first of the 25 waits for 24 others that come 0.2 ms apart, which is 4.8 ms. It's safe after 6.3 (**calc**).

**The way isn't in this table.** That's right as long as the writer sends the next batch without waiting for the last answer, which [Pipelining](#fl-06) shows. If it does wait, each batch costs 0.6 ms more and F is 1.6 ms. Then 25 rows keep the writer 42 % busy instead of 30, and nine rows are the least that keep up, not six.

![Two graphs over the rows per batch. Above, throughput climbs steeply, reaches half of the ceiling at 50 rows and is almost flat from 450 on. Below, the wait of the first row climbs in a straight line to 221 ms at 1,000 rows](./figures/batch.svg)
*Figure 7: The gain flattens out, the wait doesn't. From 450 to 1,000 rows the writer gains 6 % and the first row waits more than twice as long. Computed by `model.py`.*

- **The number to remember is F / V.** Here 1 ms / 20 µs = 50 rows. At that size both parts are equal, and you have half of the ceiling. Nine times that size, 450 rows, gives 90 %: the rows take 9 ms and the flush 1, so nine tenths of the time go into rows. On the mountain F / V is 10 minutes / 2 seconds = 300 people, so even a cabin for sixty is a small one.
- **One row per flush can't keep up at all.** 2 M × 1.02 ms = 2,040 s. The last row arrives after 400 s and is written after 34 minutes. Here batches lower the latency too, because the line in front of the writer disappears.
- **Six rows are the least that keep up** with F = 1 ms, in a world where rows come like clockwork. [Waiting or Not Waiting](#lw-12) shows what happens to them in a real one.
- **Beyond 450 rows look at V instead**: fewer indexes, or `COPY`, PostgreSQL's command for loading many rows at once. The flush has nothing left to give.

The same sum fits wherever a trip costs more than a passenger: keys per question to a distant server, bytes per packet, [requests per pass of a graphics processor](../../../machine-learning/serving-optimization/batching/README.md).

<a id="ba-05"></a>
## `BA-05` Size & Time Limits of a Batch
<!-- Batches |  | The two limits every batch needs, what each one protects, and how to choose them -->
Rosa's rule in a program: a batch leaves when it's full, or when its first row has waited long enough. The size limit protects the program's memory, where rows wait, and the receiver on a busy morning. The time limit protects the row on a quiet evening.

```python
def fill(line, size=60, limit=5 * MINUTE):
    row = line.get()                           # sleep until somebody comes
    batch = []
    while row is not None:
        batch.append(row)
        if len(batch) == size: return batch
        left = batch[0].came + limit - now()   # the clock runs since the first one CAME
        try: row = line.get(timeout=max(0, left))
        except queue.Empty: return batch
    line.put(None)                             # closing time, for the next call too
    return batch
```

`line.get(timeout=...)` sleeps until a row comes or the time is up. The clock starts when the first row *came*, not when the writer picked it up. Otherwise a row that has already waited for the writer waits a second time.

With at most 1,000 rows and 5 ms, or 25 ms in the last line, the batch follows the load:

```text
$ python3 model.py limits
rows/s   time limit ms   rows in a batch   ended by   batches/s   busy
     2               5                 1   time               2    0.2 %
 5,000               5                25   time             200   30.0 %
40,000               5               200   time             200  100.0 %
40,000              25             1,000   both              40   84.0 %
```

At 40,000 rows/s and 5 ms, 200 rows gather and need 1 + 200 × 0.02 = 5 ms, exactly the time in which the next 200 arrive. The writer has no spare, so a longer limit helps here: more rows share the flush. And without a time limit, the first line would be the evening on the mountain: at 2 rows/s, the first of 1,000 waits 999 × 0.5 s = 499.5 s, more than eight minutes (**calc**).

How to choose them:

1. **Time limit**: take the latency you may add, and subtract the time of the batch itself. If nothing else needs the drive, start with zero: the writer takes what's there and leaves. [Waiting or Not Waiting](#lw-12) shows why.
2. **Size limit**: about 9 × F / V, here 450 rows. Up to 1,000 is fine. More only raises memory, and the time for which the database lets nobody else change these rows.
3. **Check both ends**: the quietest hour and the worst minute, not the average.

Kafka, a system through which programs send each other streams of messages, has the same two limits in the program that sends, the *producer*. `batch.size` says how large a batch may get (each part of a stream, a *partition*, has its own), `linger.ms` how long it may wait for company:

```properties
# Kafka 4.1 producer, the defaults
batch.size=16384
linger.ms=5
```

16,384 is a number of bytes, 5 a number of milliseconds. Until version 3.9 `linger.ms` was 0. It became 5 in Kafka 4.0, because larger batches usually give "similar or lower producer latency despite the increased linger" [[3]](#r3). With rows of 200 bytes (**set**), 5,000/s for one partition make 5,000 bytes in 5 ms, so there too the clock ends the batch.

Sources: [[3]](#r3)

<a id="fl-06"></a>
## `FL-06` Pipelining
<!-- In Flight | A rope full of cabins | Why the next request doesn't wait for the last answer -->
The gondola lift sends the next cabin while forty are still on their way. **Pipelining** does it with requests: send the second before the answer to the first is back. No single one gets faster. The way between the two sides just isn't empty any more.

![Two time lines of six requests. One at a time, each request waits for the answer before it, and six take 3.72 ms. Pipelined, they leave one behind the other, and all six are done after 0.72 ms](./figures/pipeline.svg)
*Figure 8: Each request is under way for the same 0.6 ms. In the lower half the ways overlap. Computed from 0.6 ms of way and 20 µs of work.*

Leave the flush aside for a moment: all rows belong to one large group of changes with a single commit at the end. If the writer now sends one row at a time over the 0.6 ms and waits for each answer, the drive isn't the problem, the way is. With k rows in flight:

```text
$ python3 model.py flight
in flight   rows/s   one row takes ms
        1    1,613           0.62
        2    3,226           0.62
        4    6,452           0.62
        8   12,903           0.62
       16   25,806           0.62
       31   50,000           0.62
       62   50,000           1.24
      124   50,000           2.48
```

By hand: one row is back after 0.6 + 0.02 = 0.62 ms, so one at a time makes 1 / 0.00062 = 1,613 rows/s. With 31 in flight, 31 × 1,613 = 50,000, and the database is never idle. With a commit for each row it would be 1 / (0.6 + 1.02 ms) = 617 rows/s one at a time, and more in flight would help only as far as one flush can confirm several commits at once, which [Group Commit](#gc-11) shows.

![Two graphs over the number of rows in flight. Throughput climbs in a straight line up to 31 and is flat after it. The time of one row is flat up to 31 and climbs after it](./figures/flight.svg)
*Figure 9: Left of 31 more in flight costs nothing. Right of it brings nothing, and everybody waits longer. Computed by `model.py`.*

**The corner is the number to look for.** It's the trip divided by the slowest step: 0.62 ms / 0.02 ms = 31. On the gondola's rope it's 10 minutes / 15 seconds = 40 cabins. Beyond it more rows in flight only wait in front of the database. [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md) is the rule behind it: how many are inside is how many come per second, times how long each one stays. 50,000/s × 0.62 ms = 31.

Batches and pipelines work together. A *statement* is one command to the database. Here are 26 of them, one for each of 25 rows and the commit, with 0.6 ms of way:

| | Waiting for trips | Work and flush | One batch | Rows/s, batch after batch (**calc**) |
|---|---:|---:|---:|---:|
| One statement at a time | 26 × 0.6 = 15.6 ms | 1.5 ms | 17.1 ms | 1,462, falls behind |
| 26 statements pipelined | 0.6 ms | 1.5 ms | 2.1 ms | 11,905 |
| And the next batch sent without waiting | 0.6 ms, but the next batch is already on its way | 1.5 ms | 2.1 ms | 16,667, the database is the limit |

By hand: 25 rows every 17.1 ms are 25 / 0.0171 = 1,462 a second, and 5,000 arrive, so the line grows. In the last row a batch still takes 2.1 ms, but one is finished every 1.5 ms, because the ways overlap: 25 / 0.0015 = 16,667.

PostgreSQL's manual has the same sum for a long way: 100 statements to a server 300 ms away take 30 s one at a time, and as little as 0.3 s of waiting in pipeline mode [[2]](#r2).

- **Read while you send.** If the client only sends, the answers fill the memory between the two sides, the server stops reading, and both wait forever. PostgreSQL's manual warns of this [deadlock](../../../low-level-design/concurrency-challenges/deadlock/README.md) and recommends the *non-blocking* mode of its library, in which a program that can't send at the moment goes on and reads answers instead [[2]](#r2).
- **It needs independent requests.** If the second uses the result of the first, there's nothing to send early.
- **After an error** PostgreSQL skips the rest of the pipeline up to the next point where the client asked for a fresh start.
- **Answers in a fixed order** let one slow answer hold up all others. That's one reason why browsers gave the idea up in an older version of the rules by which they talk to servers, [HTTP/1.1](../../../networking/http-versions/http-1-1/README.md).

Sources: [[2]](#r2)

<a id="fl-07"></a>
## `FL-07` Parallelization
<!-- In Flight |  | Why four writers are 1.3 times or 3.5 times as fast as one -->
Pipelining keeps one worker busy. Parallelization adds workers. A second cable car doubles the seats, as long as the restaurant's door lets that many people in. Each step that everybody has to go through one after the other sets a limit, and here it's the flush of the one log.

Say the 2 M rows lie ready in a file, so nobody waits for arrivals. The writers share the row work. The flushes go one after the other (**set**, a simplification: in a real database one flush can confirm the commits of several writers, see [Group Commit](#gc-11)):

```text
$ python3 model.py split
rows per batch   flushes s   row work s   1 writer   4 writers   any number
            25          80           40      120 s        90 s         80 s
           250           8           40       48 s        18 s          8 s
         1,000           2           40       42 s        12 s          2 s
```

By hand for 25 rows per batch: 80,000 flushes × 1 ms = 80 s, and 2 M × 20 µs = 40 s of row work. Four writers: 80 + 40 / 4 = 90 s, which is 1.3 times as fast as one. With 1,000 rows it's 42 against 12 s, 3.5 times. **Batch first, then split.** The rule behind it is [Amdahl's Law](../../../reliability-performance/performance-laws/amdahls-law/README.md): the part that can't be split decides how much more workers can bring.

| | Batching | Pipelining | Parallelization |
|---|---|---|---|
| On the mountain | the big cabin | the gondola's rope | a second cable car |
| Removes | fixed cost per row | waiting for trips | waiting for a worker |
| Latency of one row | up by the wait for company, down if there was a line | same, up to the corner | down, if the job can be split |
| Total work | less | same | more: connections, coordination |
| Order of rows | kept | kept | lost, unless all rows of one article go to the same writer |
| Limited by | 1 / V | the slowest step | the shared step |
| Fails with | one bad row | requests that need each other | writers that lock the same rows |
| Choose it if | F is larger than V | the other side is far away | processors are idle |

The import's best form is all three: batches from four writers, split by article number, each with one batch on the way while the next one fills.

<a id="fl-08"></a>
## `FL-08` Interactive vs Bulk Work
<!-- In Flight |  | How to tell which of the two a caller needs, and what happens if both share a line -->
Ask what the caller does while it waits. If a person waits, or something stays locked, latency counts. If only the end of the whole job counts, throughput does. The same table often serves both.

| Work at Maré | Who waits | Target (**set**) | Batch |
|---|---|---|---|
| "Buy" button | a customer | 200 ms for all steps | none that waits |
| Stock change shown in the shop | nobody notices one second | visible within 1 s | time limit up to 200 ms |
| Nightly import | the morning | done by 06:00 | 1,000 rows |
| New search index | nobody | cheapest | as large as memory allows |

**What breaks is both in one line.** An order that lands behind an import batch of 1,000 rows waits up to 21 ms before its own 1 ms starts. Behind ten such batches it's 210 ms, and the button has missed its target. Two cures:

- **A line for each kind**, and the orders go first.
- **Smaller steps for the bulk work.** With 250 rows an order waits for 6 ms instead of 21. The table above has the price: the import takes 48 s instead of 42.

An average of both hides it: 99 imports of 21 ms and one order of 210 ms have a mean of 23 (**calc**).

What do these milliseconds look like from inside, and does a real database behave like the sum F + n × V?

# Level 3: Under the hood
Rosa's evening in milliseconds, then the bytes of a batch, three measurements in a real database, and a payment company that lost 200 ms on almost every internal POST request.

| Parameter | Value | Origin |
|---|---|---|
| Computer of all measurements | Apple M1 Max, macOS, PostgreSQL 17.10, one internal drive | |
| `fsync_writethrough` | the setting with which PostgreSQL on a Mac really empties the drive's cache | |
| Toy in `build/` | a minute on the mountain is 20 ms: ride 200 ms, door 0.67 ms, time limit 100 ms | set |

<a id="sm-09"></a>
## `SM-09` Shared Flush in Slow Motion
<!-- The Batch | Row by row | Pilar, Enzo, Mei and the family as eight rows, with measured times -->
The evening on the mountain once more, now as eight rows, one writer, and a drive as slow as a cable car. Follow the family: their rows wait for the drive, not for company.

![Slow motion in eight steps. Pilar, Enzo and Mei get into the batch one after the other. At 100 ms it leaves with three rows. Five family rows wait in line. When the first flush is confirmed, the five leave together at once, and are confirmed 200 ms later](./figures/shared-flush.svg)
*Figure 10: Two flushes for eight rows. The first batch waited for its time limit, the second for nothing but the drive. Times from one run of `build/step3.py`.*

| ms, about | What happens | On the mountain |
|---:|---|---|
| 0 | Row Pilar comes. The writer opens a batch, and its clock starts | 18:00 |
| 40 | Enzo joins | 18:02 |
| 80 | Mei joins | 18:04 |
| 100 | The time is up. Three rows leave, 57 places stay empty | 18:05 |
| 140 | Five rows of the family come. The writer is standing at the drive, so they stay in line | 18:07 |
| 310 | The drive confirms, and three senders hear "saved". The family's limit ran out at 240, so all five leave at once | 18:15 |
| 520 | The drive confirms the five | 18:25 |

A few milliseconds are the toy's own: a program that asks to sleep for 200 ms is woken a little later.

Each rule, for the same eight rows (**calc**, from the values of the toy: time from coming until safe):

| Rule | Flushes | Pilar | Last of the family | Program |
|---|---:|---:|---:|---|
| Each row alone | 8 | 201 ms | 1,465 ms | `step1.py` |
| Only when 60 are there | none | never | never | `step2.py` |
| Full, or 100 ms | 2 | 302 ms | 365 ms | `step3.py` |
| Full, or 100 ms, with two flushes in flight | 2 | 302 ms | 303 ms | `step4.py` |
| Take what's there | 2 | 201 ms | 265 ms | `answer2.py` in [exercise 2](#by-16) |

The last of the family by hand. Alone: eight rides of 200.67 ms end at 1,605, and they came at 140. With the limit: the first batch ends at 100 + 200 + 3 × 0.67 = 302, theirs 200 + 5 × 0.67 = 203 later, at 505, and 505 − 140 = 365.

**With the time limit Pilar pays 101 ms, and the family gains 1,100.** That's the trade in one line: the first one into an empty system waits for company, and those behind gain.

The last row has no such wait. Pilar leaves at once, and the other seven gather while she rides. They leave at 201 and are safe at 201 + 200 + 7 × 0.67 = 405, for the family 405 − 140 = 265. Now Enzo pays: he just misses Pilar's flush and needs 365 ms instead of 262. [Waiting or Not Waiting](#lw-12) compares the two rules with 400,000 rows.

<a id="wa-10"></a>
## `WA-10` Log Records of a Batch
<!-- The Batch |  | What a flush carries, byte by byte, and what happens to a batch with one bad row -->
What rides in the cabin? The end of the log of a real PostgreSQL, after eight rows and one commit. The tool `pg_waldump` prints it, and `postgres.py` shortens the lines:

```text
$ python3 postgres.py wal
0/01541DC0  tx 749  Heap          79 bytes  INSERT off: 10
0/01541E10  tx 749  Btree         72 bytes  INSERT_LEAF off: 10
0/01541E58  tx 749  Heap          79 bytes  INSERT off: 11
0/01541EA8  tx 749  Btree         72 bytes  INSERT_LEAF off: 11
0/01541EF0  tx 749  Heap          79 bytes  INSERT off: 12
0/01541F40  tx 749  Btree         72 bytes  INSERT_LEAF off: 12
0/01541F88  tx 749  Heap          79 bytes  INSERT off: 13
0/01541FD8  tx 749  Btree         72 bytes  INSERT_LEAF off: 13
0/01542038  tx 749  Heap          79 bytes  INSERT off: 14
0/01542088  tx 749  Btree         72 bytes  INSERT_LEAF off: 14
0/015420D0  tx 749  Heap          79 bytes  INSERT off: 15
0/01542120  tx 749  Btree         72 bytes  INSERT_LEAF off: 15
0/01542168  tx 749  Heap          79 bytes  INSERT off: 16
0/015421B8  tx 749  Btree         72 bytes  INSERT_LEAF off: 16
0/01542200  tx 749  Heap          79 bytes  INSERT off: 17
0/01542250  tx 749  Btree         72 bytes  INSERT_LEAF off: 17
0/01542298  tx 749  Transaction   34 bytes  COMMIT
8 rows, one commit each      24 records, 1,480 bytes
8 rows, one commit for all   17 records, 1,242 bytes
```

- **The first column** is the place in the log, counted in bytes, in hexadecimal (base 16). From one record to the next it grows by the size of the record, rounded up to 8 bytes, and by 24 more where a new page of 8 KB begins.
- **Each row makes two records**: 79 bytes for the table (`Heap`) and 72 for the index of its primary key (`Btree`). This is a part of V.
- **`off`** is the place within the page, of the table or of the index.
- **The commit** is one record of 34 bytes: 24 for the header that every record has, 2 that say "a short piece of data follows, 8 bytes long", and 8 for the time of the commit [[7]](#r7)[[8]](#r8).

The last two lines are the surprise. With a commit for each row the log is 1,480 bytes, with one for all it's 1,242: 7 × 34 = 238 less. The log hardly gets shorter. **What a batch saves is seven rides.** Eight commits one after the other order eight flushes, and each one is a full wait for the drive, though it adds only 185 bytes. The drive gets less to do as well. PostgreSQL writes its log in whole pages of 8 KB [[9]](#r9), so each small commit writes the page that they share once more: at least 8 × 8 = 64 KB for the eight. One commit for all writes 8 KB, or 16 if its records cross into the next page, as they do here.

In a busy database something larger rides along. The first change of a table's page after a checkpoint, the moment when the database has brought its tables on the drive up to date, puts the whole page into the log (`full_page_writes`, on by default [[4]](#r4)). `postgres.py` keeps that out of the listing with one insert beforehand.

**All in one boat.** The eight rows have one number, `tx`, and one `COMMIT`. If the server dies before that last record is safe, none of the eight exists. That has two consequences:

- **One bad row fails the whole batch.** Write the batch again in halves until the bad one is alone: for 25 rows about 2 × log2(25) = 9 extra tries ([exercise 3](#by-16)). Or check rows before they get in.
- **Say "saved" after the flush, never when a row gets in.** [Break it](#by-16) loses 20 rows that had been promised.

Sources: [[4]](#r4)[[7]](#r7)[[8]](#r8)[[9]](#r9)

<a id="gc-11"></a>
## `GC-11` Group Commit
<!-- The Database | Measured | How a database fills its cabins without making anybody wait -->
Now a real drive. First one writer that commits 1, 25, 100 or 1,000 rows at a time, from a procedure inside the database, so that no way to the database disturbs the picture. Expected: a few milliseconds for each flush, and a straight line.

```text
$ python3 postgres.py batch
sync method          rows per commit   ms per commit   us per row    rows/s
fsync_writethrough                 1           4.659       4659.3       215
fsync_writethrough                25           4.483        179.3     5,577
fsync_writethrough               100           4.951         49.5    20,198
fsync_writethrough             1,000           7.711          7.7   129,684
  best line: F = 4.56 ms, V = 3.15 us
open_datasync                      1           0.061         60.6    16,500
open_datasync                     25           0.113          4.5   220,575
open_datasync                    100           0.348          3.5   287,356
open_datasync                  1,000           3.174          3.2   315,014
  best line: F = 0.04 ms, V = 3.13 us
```

![Measured time per commit against the rows per commit, on two logarithmic axes. The four points lie close to the line F plus n times V. Up to 100 rows it's almost flat](./figures/measured.svg)
*Figure 11: Up to 100 rows a commit costs nearly the same, with one passenger or a hundred. Measured by `postgres.py batch` on an Apple M1 Max. Both axes are logarithmic: each grid line is ten times the one before.*

- **The shape holds, the constants don't travel.** This laptop's flush takes 4.56 ms, not 1. Its rows cost 3.15 µs, not 20, because the loop runs inside the server: no network, nothing to parse, one small index. A server's own drive with power-loss protection confirms in 20 to 50 µs, a network disk in about 0.9 ms ([Latency Numbers](../../capacity-estimation/latency-numbers/README.md)). With 20 µs per row, F / V is then 1 to 2.5 rows on the first and 45 on the second (**calc**): on the fast drive a batch saves trips to the database, hardly any time at the drive. Measure your own F and V before you copy a batch size.
- **The lower half is a trap.** `open_datasync` is PostgreSQL's default on macOS, and it doesn't empty the drive's own cache. The manual names `fsync_writethrough` for that [[6]](#r6). A laptop that commits 16,500 single rows a second isn't fast. It says "saved" too early.

Second, many clients that each commit one row and never form a batch themselves. Expected, if every commit needed its own flush: the same number of commits per second in every line. What happens instead:

```text
$ python3 postgres.py group
clients   commits/s   ms per commit   commits per flush
      1         214             4.7                 1.0
      2         220             9.1                 1.0
      4         421             9.5                 2.0
      8         906             8.8                 4.0
     16       1,497            10.7                 8.0
     32       3,479             9.2                15.7
     64       6,671             9.6                29.8
```

![Two graphs over the number of clients. Commits per second climb steadily from two clients on, up to thousands with 64 clients. The time of one commit doubles between one and two clients and then stays flat](./figures/group.svg)
*Figure 12: From 2 to 64 clients the throughput grows about thirtyfold, and a commit takes about as long as before. Measured by `postgres.py group` on an Apple M1 Max.*

That's the family on the mountain. While a flush is running, everybody who wants to commit gathers. When it's over, one of them orders the next flush, for all. The lines of PostgreSQL's source that do it, shortened [[9]](#r9):

```c
/* If we can't get it immediately, wait until it's released, and recheck
 * if we still need to do the flush or if the backend that held the lock
 * did it for us already. */
if (!LWLockAcquireOrWait(WALWriteLock, LW_EXCLUSIVE))
    continue;                               /* back to the top: look again */
...
if (record <= LogwrtResult.Flush)           /* somebody took me along */
```

**Why half of the clients per flush, and why two flushes of time?** A client that has just been confirmed sends its next row while the following flush is already running. It has missed that one and rides with the one after. So at any moment one half rides and the other half gathers: 16 clients make about 8 commits per flush, and each commit takes two flushes, twice the time that a client has alone. That's also why the second client adds almost nothing: two clients take turns.

PostgreSQL can wait for company on top of it. `commit_delay` holds the flush back by a set number of microseconds, but only if at least `commit_siblings` other transactions are open, 5 by default. The delay itself is 0 by default [[4]](#r4). The details belong to [Group Commit](../../../data-storage/read-vs-write-trade-offs/group-commit/README.md).

Sources: [[4]](#r4)[[6]](#r6)[[9]](#r9)

<a id="lw-12"></a>
## `LW-12` Waiting or Not Waiting
<!-- The Database |  | Which batch gives the lowest latency when rows come at random -->
Level 2 let the rows come like clockwork. Real ones come in clumps and gaps. So let 400,000 rows come at random, 5,000 a second on average, and give the writer of Level 2 different rules. **p99** is the time that 99 of 100 rows stay below.

```text
$ python3 load.py
rule                        median ms    p99 ms    busy   rows per flush
wait for 6                        2.4       7.6     93 %          6.0
wait for 7                        1.9       3.6     81 %          7.0
wait for 8                        1.9       3.6     73 %          8.0
wait for 12                       2.2       4.5     52 %         12.0
wait for 16                       2.7       5.5     41 %         16.0
wait for 25                       3.8       7.6     30 %         25.0
wait for 50                       6.8      13.4     20 %         50.0
wait for 100                     12.8      24.7     15 %        100.0
wait for 250                     30.8      58.0     12 %        250.0
wait for 1000                   120.9     222.2     11 %       1000.0
take what's there                 1.7       2.3    100 %          5.6
1,000 rows or 2 ms                2.3       3.3     55 %         11.0
1,000 rows or 5 ms                4.1       6.6     29 %         26.0
```

![Median and p99 of the time until a row is safe, against a fixed batch size from 6 to 1,000 rows, on logarithmic axes. Both curves fall from 6 to 7 rows and then climb. A dashed line at 2.3 ms shows the p99 of the rule take what's there, below every point of the p99 curve](./figures/wait.svg)
*Figure 13: Too small a batch makes a line in front of the writer, too large a one makes a line inside the batch. Taking what's there beats every fixed size. Computed by `load.py`. Both axes are logarithmic.*

Three things to read from it:

- **Six rows "keep up" and are a bad choice.** The writer is 93 % busy, and each clump makes a line that it can hardly work off. That's [queueing](../../../reliability-performance/performance-laws/queueing-utilization/README.md). With seven rows the p99 is less than half.
- **Large batches wait for themselves.** By hand for 1,000 rows: a typical row waits for half of the others, 499.5 × 0.2 = 99.9 ms, plus 21 ms for the batch, together 120.9.
- **The best rule for latency has no waiting at all**: when the drive is free, take whatever is there. The batch size finds itself. In the time of a batch, 1 ms + n × 0.02 ms, 5,000 rows/s bring n new ones, and that fits for n = 5.6.

**Why is 100 % busy harmless here, when 93 % was too much for batches of six?** Because this batch grows with the line. Six rows per flush never make more than 6 / 1.12 ms = 5,357 rows/s, so a clump is worked off slowly. Whoever takes what's there takes the whole clump along, up to 1,000 / 21 ms = 47,619 rows/s. "Busy" says here only that the writer never sits still, not that it's at its limit.

The order stays the same if the writer waits 0.6 ms for each answer, so F is 1.6 ms (`python3 load.py 1.6`). Eight rows no longer keep up. Taking what's there has a p99 of 3.6 ms, the best fixed size in the list, twelve, 5.2 ms.

So what is a time limit above zero good for? Look at the column "busy". Without waiting the writer never rests: about 900 flushes a second for 5,000 rows. With 5 ms it's 29 % busy and makes 192. **The wait buys work, not speed.** It's worth it if the drive, the network or the other side's processor has something else to do, or if each request costs money. Less work can also bring the latency down, if the receiver is so busy that requests stand in line there. `load.py` has no such receiver. Kafka's reason for its 5 ms goes in this direction: larger batches are more efficient, and that typically makes up for the wait [[3]](#r3).

<a id="tw-13"></a>
## `TW-13` Nagle's Algorithm & Delayed Acknowledgments
<!-- Two Clocks | When rules meet | How two sensible rules for batches wait for each other -->
Two people stand at a door, and each says "after you". TCP, the protocol under most of the web, has two rules of that kind, one at each end. TCP cuts data into packets, and the receiver confirms what arrived with an **acknowledgment**, or ACK.

**Rule 1, at the sender.** In 1984 a person who typed over the network sent one packet for each key:

```text
|<------------ 20 bytes ------------>|<------------ 20 bytes ------------>|< 1 byte >|
|  IP header: from, to, length ...   |  TCP header: ports, numbers ...    |  "a"     |
```

41 bytes for one letter.

![A computer terminal from the late 1970s, a screen and a keyboard in one beige case, on a table in a museum](./figures/vt100.jpg)
*Figure 14: A terminal has no programs of its own. It sent each key to a computer elsewhere and showed what came back. Both rules had people in front of screens like this one in mind. Photo: Jason Scott, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:DEC_VT100_terminal.jpg). Scaled down.*

John Nagle called it a "4000% overhead" [[1]](#r1). His rule: while something is unconfirmed, hold new data back and collect it. When the ACK comes, send. The standard of 1989 adds: or when a full packet is together [[5]](#r5). It's a batch without a clock: the way itself gathers the letters, like the cabin that's away.

**Rule 2, at the receiver.** An ACK of its own is a packet of 40 bytes without any data. So wait a little: perhaps the program answers, and the ACK can ride along. This one has a clock. The standard allows less than 0.5 s, and asks for an ACK at least at every second full packet, so a large file hardly notices the rule [[5]](#r5). When Linux 6.12 delays an ACK, it's by 40 to 200 ms [[10]](#r10).

Now a program sends a request in two small pieces, first the head, then the body, and waits for the answer:

![Two time lines. The client sends the head at 0 ms. It holds the body back because the head isn't confirmed. The server has only the head and holds the ACK back. After 200 ms the server's clock runs out, the ACK goes, the body comes, and the answer follows](./figures/nagle.svg)
*Figure 15: After the first packet nothing happens for 200 ms. The client has the body and waits for an ACK. The server has the ACK and waits for the body. Shown with a delay of 200 ms and a way of 1 ms (**set**). The steps are drawn evenly, the times aren't.*

Neither side is wrong, and no log shows an error. The wait ends only because rule 2 has a time limit. Rule 1 has none.

The cures, best first:

1. **One call** for head and body (`writev`, or a buffer that's flushed once). One packet, nothing to wait for, and fewer packets.
2. **`TCP_NODELAY`** at the sender turns rule 1 off. But a program that writes byte by byte then sends 41-byte packets again.
3. **`TCP_QUICKACK`** at a Linux receiver sends the ACK at once. It isn't permanent [[14]](#r14), and you often don't own that end.

Nagle's own opinion, in 2015: "The real problem is ACK delays". He recommends the third cure. As he tells it, his rule and Berkeley's delayed ACK went into TCP around the same time and independently, and when he heard of the other one, he no longer worked on networks [[11]](#r11).

Sources: [[1]](#r1)[[5]](#r5)[[10]](#r10)[[11]](#r11)[[14]](#r14)

<a id="rc-14"></a>
## `RC-14` GoCardless, 200 ms per POST
<!-- Real Cases | It happened | How a payment company found a fifth of a second in almost every internal request -->
**What people saw.** GoCardless collects payments for other companies. Searches in its dashboard took about 300 ms, and colleagues who had used [Elasticsearch](../../../data-storage/database-families/search-engines/README.md), the search engine behind it, for much more data were surprised that it was so slow [[12]](#r12).

**What happened inside.** The same request took 250 ms from their Ruby program and 50 ms from `curl`, a tool for the command line. Same server, same question.

| Step | What they found |
|---:|---|
| 1 | Ruby takes 250 ms, `curl` 50 |
| 2 | The test system is fast, production is slow. Between them differs the version of HAProxy, the program that hands requests on to the servers: 1.4.24 against 1.4.18 |
| 3 | One patch from the versions in between, built into 1.4.18, takes about 200 ms away |
| 4 | A recording of the packets shows why: Ruby's `Net::HTTP` sends head and body as two packets, `curl` as one |

**The cause.** `Net::HTTP` didn't set `TCP_NODELAY`, so the body waited for the ACK of the head. HAProxy 1.4.18 delayed that ACK. Neither program shows the wait alone: `curl` was fast with the same HAProxy, and Ruby was fast with the newer one.

**What was changed.** HAProxy since 1.4.19 turns on `TCP_QUICKACK` when it has received only the first part of a POST, and so confirms it at once. GoCardless rolled out the newer version and measured before and after:

| | Before | After | Saved (**calc**) |
|---|---:|---:|---:|
| `POST /endpointA` | 271.13 ms | 19.08 ms | 252 ms |
| `POST /endpointB` | 323.78 ms | 66.47 ms | 257 ms |

Both save about 50 ms more than one clock of 200 ms. The report doesn't say why. How many requests a day were affected isn't in it either, only that it was almost every POST between their own services.

Another team met the same pair with the other end of Linux's range: a message to a queue *on the same computer* took 40 ms, and turning on `TCP_NODELAY` ended it [[13]](#r13).

On the mountain: Rosa sends the first half of a party up and holds the other half back until the kitchen phones that the first has arrived. The kitchen doesn't phone yet. It's waiting for the other half, so that one call will do for them all.

Sources: [[12]](#r12)[[13]](#r13)

# Build your own
Rosa's cable car in about 100 lines. You need Python 3.9 or later (`python3 --version` in a terminal tells you). Put the files into one folder and name them `step1.py` to `step4.py`, because each one uses the ones before it.

<a id="by-15"></a>
## `BY-15` Writer in Four Steps
<!-- Build Your Own | It runs | From a ride for everybody to several cabins on the rope -->
**Step 1: a ride for everybody.** The file is the log, and `ride` writes rows and waits until they're safe. A real flush would be over too fast to watch, so `sleep` makes the drive as slow as a cable car. `run` sends the evening's eight guests and prints who is up when the kitchen closes.

```python
# Step 1: a ride for everybody. A minute on the mountain is 20 ms here. Run: python3 step1.py
import os, queue, sys, tempfile, threading, time
MINUTE, RIDE, DOOR = 0.020, 0.200, 0.00067     # ten minutes of ride, two seconds at the door
EVENING = [(0, "Pilar"), (2, "Enzo"), (4, "Mei")] + [(7, f"family, {i} of 5") for i in range(1, 6)]
MORNING = [(i / 4, "guest") for i in range(240)]                    # four a minute for an hour
now = time.monotonic

class Row:
    def __init__(self, name): self.name, self.came, self.up = name, now(), None

class Log:                                     # a file on a drive that's as slow as a cable car
    def __init__(self): self.file, self.rides = tempfile.NamedTemporaryFile("w"), 0
    def ride(self, rows):
        time.sleep(RIDE + DOOR * len(rows))
        self.file.write("".join(row.name + "\n" for row in rows))
        self.file.flush(); os.fsync(self.file.fileno())             # the flush: the drive has the rows
        self.rides += 1
        for row in rows: row.up = now()        # only now may anybody say "saved"

def writer(line, log):
    while True:
        row = line.get()
        if row is None: return                 # closing time
        log.ride([row])

def run(writer, people, closing=45):
    line, log, rows, start = queue.Queue(), Log(), [], now()
    at_work = threading.Thread(target=writer, args=(line, log)); at_work.start()
    for minute, name in people:
        time.sleep(max(0, start + minute * MINUTE - now()))
        rows.append(Row(name)); line.put(rows[-1])
    if people is EVENING: time.sleep(max(0, start + closing * MINUTE - now()))
    in_time = [row.up for row in rows]         # who is up at closing time?
    line.put(None); at_work.join()
    if people is EVENING:
        for row, up in zip(rows, in_time):
            clock = f"up at 18:{int((up - start) / MINUTE):02}, {1000 * (up - row.came):4.0f} ms after coming" if up else "not up yet at 18:45"
            print(f"{1000 * (row.came - start):4.0f} ms  {row.name:15} {clock}")
    else:
        waits = [1000 * (row.up - row.came) for row in rows]
        print(f"240 guests: mean {sum(waits) / 240:.0f} ms, slowest {max(waits):.0f} ms")
    print("rides:", log.rides)

if __name__ == "__main__": run(writer, EVENING)
```

`os.fsync` is the flush. On a Mac it hands the rows to the drive, which may keep them in its own cache for a while, the trap from [Group Commit](#gc-11). A real program there calls `fcntl.fcntl(file, fcntl.F_FULLFSYNC)` instead [[15]](#r15). For a toy whose slowness comes from `sleep` it makes no difference.

```text
$ python3 step1.py
   0 ms  Pilar           up at 18:10,  206 ms after coming
  45 ms  Enzo            up at 18:20,  367 ms after coming
  84 ms  Mei             up at 18:30,  534 ms after coming
 140 ms  family, 1 of 5  up at 18:41,  682 ms after coming
 140 ms  family, 2 of 5  not up yet at 18:45
 140 ms  family, 3 of 5  not up yet at 18:45
 140 ms  family, 4 of 5  not up yet at 18:45
 140 ms  family, 5 of 5  not up yet at 18:45
rides: 8
```

Pilar is happy. Behind her everybody waits for every ride before theirs.

**Step 2: leave when it's full.** Try the morning first, with four guests a minute for an hour:

```python
# Step 2: leaves when it's full. Run: python3 step2.py   or   step2.py morning
import sys
from step1 import EVENING, MORNING, run

def writer(line, log, size=60):
    batch = []
    while True:
        row = line.get()
        if row is None: break
        batch.append(row)
        if len(batch) == size: log.ride(batch); batch = []
    if batch: log.ride(batch)                  # closing time: never drop what's still waiting

if __name__ == "__main__": run(writer, MORNING if "morning" in sys.argv else EVENING)
```

```text
$ python3 step2.py morning
240 guests: mean 391 ms, slowest 541 ms
rides: 4
```

240 guests in 4 rides. Step 1 would need 240 rides of 0.2 s, 48 seconds for a morning that lasts 1.2. Now the evening:

```text
$ python3 step2.py
   0 ms  Pilar           not up yet at 18:45
  45 ms  Enzo            not up yet at 18:45
  85 ms  Mei             not up yet at 18:45
 145 ms  family, 1 of 5  not up yet at 18:45
 145 ms  family, 2 of 5  not up yet at 18:45
 145 ms  family, 3 of 5  not up yet at 18:45
 145 ms  family, 4 of 5  not up yet at 18:45
 145 ms  family, 5 of 5  not up yet at 18:45
rides: 1
```

The one ride happens after closing time, when the program ends and empties the cabin. Without that last line of `writer` the eight would be lost.

**Step 3: or after five minutes.** `fill` gathers one batch, and it's the only new idea:

```python
# Step 3: leaves when it's full, or five minutes after the first one came. Run: python3 step3.py   or   step3.py morning
import queue, sys
from step1 import EVENING, MINUTE, MORNING, now, run

def fill(line, size=60, limit=5 * MINUTE):
    row = line.get()                           # sleep until somebody comes
    batch = []
    while row is not None:
        batch.append(row)
        if len(batch) == size: return batch
        left = batch[0].came + limit - now()   # the clock runs since the first one CAME
        try: row = line.get(timeout=max(0, left))
        except queue.Empty: return batch
    line.put(None)                             # closing time, for the next call too
    return batch

def writer(line, log):
    while True:
        batch = fill(line)
        if not batch: return
        log.ride(batch)

if __name__ == "__main__": run(writer, MORNING if "morning" in sys.argv else EVENING)
```

```text
$ python3 step3.py
   0 ms  Pilar           up at 18:15,  307 ms after coming
  41 ms  Enzo            up at 18:15,  266 ms after coming
  85 ms  Mei             up at 18:15,  222 ms after coming
 145 ms  family, 1 of 5  up at 18:25,  369 ms after coming
 145 ms  family, 2 of 5  up at 18:25,  369 ms after coming
 145 ms  family, 3 of 5  up at 18:25,  369 ms after coming
 145 ms  family, 4 of 5  up at 18:25,  369 ms after coming
 145 ms  family, 5 of 5  up at 18:25,  369 ms after coming
rides: 2
```

```text
$ python3 step3.py morning
240 guests: mean 345 ms, slowest 471 ms
rides: 6
```

The morning got better too. The cabin no longer waits for the sixtieth guest, it takes whoever is there.

**Step 4: several cabins on the way.** Step 3 was Rosa's cable car: only one cabin goes up at a time, and its twin is at the bottom only when the first is at the top. Step 4 is the gondola's trick: the next one leaves while the last is still on its way up. The number behind the command says how many may be going up at once. The writer doesn't wait at the drive any more. Each ride gets a thread of its own, a helper that runs at the same time, and `Semaphore` is a counter of free cabins: `acquire` takes one or waits until there is one, `release` gives it back.

```python
# Step 4: several cabins on the way at the same time. Run: python3 step4.py 2   or   step4.py 4 morning
import sys, threading
from step1 import EVENING, MORNING, run
from step3 import fill

def writer(line, log):
    free, under_way = threading.Semaphore(cabins), []
    while True:
        free.acquire()                         # first a cabin at the bottom, then its passengers
        batch = fill(line)
        if not batch: break
        def go(batch=batch): log.ride(batch); free.release()
        under_way.append(threading.Thread(target=go)); under_way[-1].start()
    for ride in under_way: ride.join()

if __name__ == "__main__":
    cabins = int(sys.argv[1])
    run(writer, MORNING if "morning" in sys.argv else EVENING)
```

```text
$ python3 step4.py 2
   0 ms  Pilar           up at 18:15,  311 ms after coming
  44 ms  Enzo            up at 18:15,  267 ms after coming
  85 ms  Mei             up at 18:15,  226 ms after coming
 144 ms  family, 1 of 5  up at 18:22,  311 ms after coming
 144 ms  family, 2 of 5  up at 18:22,  311 ms after coming
 144 ms  family, 3 of 5  up at 18:22,  311 ms after coming
 144 ms  family, 4 of 5  up at 18:22,  311 ms after coming
 144 ms  family, 5 of 5  up at 18:22,  311 ms after coming
rides: 2
```

The family doesn't wait for the first cabin to arrive, only for its own five minutes. And the morning with four cabins:

```text
$ python3 step4.py 4 morning
240 guests: mean 269 ms, slowest 324 ms
rides: 12
```

Compare it with step 3: a guest is up earlier, and there are more rides. The ride itself is 200 ms in every version, so the mean can't fall below that.

A real log needs one more rule here. If the second batch is safe before the first, its senders may not hear "saved" yet. After a crash the log is read from the beginning and ends at the first gap, so everything behind the gap would be lost.

<a id="by-16"></a>
## `BY-16` Break It & Extend It
<!-- Build Your Own |  | A crash, a night at a bank, a bad row, and a drive that never rests -->
**Break it.** Two hundred rows come, sixty fit into a batch, and then the program is killed. Once it says "saved" when a row gets in, once after the flush:

```python
# Break it: the program dies while a cabin fills. Run: python3 crash.py
import os, subprocess, sys, tempfile
CHILD = """
import os, signal, sys
early, file, batch = sys.argv[1] == "early", open(sys.argv[2], "a"), []
for number in range(1000):
    batch.append(number)
    if early: print("saved", number, flush=True)               # says yes at the door of the cabin
    if len(batch) == 60:
        file.write("".join(f"{n}\\n" for n in batch)); file.flush(); os.fsync(file.fileno())
        if not early: print("\\n".join(f"saved {n}" for n in batch), flush=True)      # says yes at the top
        batch = []
    if number == 199: os.kill(os.getpid(), signal.SIGKILL)     # 200 have come, and here the program dies
"""
for when in "early", "after the flush":
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "log")
        child = subprocess.Popen([sys.executable, "-c", CHILD, when, path], stdout=subprocess.PIPE, text=True)
        promised = len(child.communicate()[0].splitlines())     # what it said until it died
        kept = len(open(path).readlines())
    print(f"confirms {when:16} promised {promised}, in the file {kept}, lost {max(0, promised - kept)}")
```

```text
$ python3 crash.py
confirms early            promised 200, in the file 180, lost 20
confirms after the flush  promised 180, in the file 180, lost 0
```

3 × 60 = 180 rows were in the file, and 20 were still in the cabin. Both versions lose those 20. The second never claimed to have them, so their senders haven't heard "saved" and send them again.

That needs one more rule, because **no answer doesn't mean "not saved"**. The program may die between the flush and the word "saved". Then the rows are in the file, their senders don't know it, and the second sending would sell the tent twice. So each row carries a number of its own, and the receiver ignores a number that it already has: [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).

Killing a program loses only what it held in its own memory. A power cut also takes what the operating system and the drive still hold, and that's what the flush is there for. This program can't show that part.

**Exercise 1, easy.** The invented bank Ipê sends payments to other banks in batches of 500, without a time limit. By day 800 come per second. On a holiday at three in the morning it's 8 a minute. How long does the first payment wait in each case, and which alarm would have rung?

<details><summary>Answer</summary>

By day 499 / 800 = 0.62 s. At night 499 / 8 = 62 minutes. No alarm on errors or on the length of the line rings: nothing fails, and 499 waiting payments are fewer than one second of the day. The alarm to add is the **age of the oldest row that waits**. The cure is a time limit, such as 200 ms: at 8 a minute that's nearly always a batch of one, and nobody notices the extra work.
</details>

**Exercise 2, medium.** Set the time limit in step 3 to zero. What happens to Pilar, and how many rides does the evening take?

<details><summary>Answer</summary>

```python
# Exercise 2: nobody waits for company. Run: python3 answer2.py
from step1 import EVENING, run
from step3 import fill

def writer(line, log):
    while batch := fill(line, limit=0): log.ride(batch)

run(writer, EVENING)
```

```text
$ python3 answer2.py
   0 ms  Pilar           up at 18:10,  205 ms after coming
  45 ms  Enzo            up at 18:20,  369 ms after coming
  83 ms  Mei             up at 18:20,  330 ms after coming
 144 ms  family, 1 of 5  up at 18:20,  270 ms after coming
 144 ms  family, 2 of 5  up at 18:20,  270 ms after coming
 144 ms  family, 3 of 5  up at 18:20,  270 ms after coming
 144 ms  family, 4 of 5  up at 18:20,  270 ms after coming
 144 ms  family, 5 of 5  up at 18:20,  270 ms after coming
rides: 2
```

Pilar leaves at once and alone. Enzo, Mei and the family gather while she rides, and take the second cabin together at 18:10. Pilar and the family are up five minutes earlier than with the time limit, Enzo and Mei five minutes later, because they missed Pilar's cabin. In minutes from coming to the top, the mean of the eight is (10 + 18 + 16 + 5 × 13) / 8 = 13.6 instead of (15 + 13 + 11 + 5 × 18) / 8 = 16.1 (**calc**). It's still two rides, so here the wait saved no work. It only moved time from some guests to others.
</details>

**Exercise 3, medium.** One of 25 rows is bad, and the database refuses every batch that contains it. Write the other 24 with as few tries as you can.

<details><summary>Answer</summary>

```python
# Exercise 3: one bad row among 25. Run: python3 answer3.py
tries = 0
def write(rows):                               # a database that takes all rows or none
    global tries; tries += 1
    if 17 in rows: raise ValueError("bad row in this batch")

def save(rows):
    try: write(rows)
    except ValueError:
        if len(rows) == 1: print("put aside:", rows[0]); return
        half = len(rows) // 2
        save(rows[:half]); save(rows[half:])

save(list(range(1, 26)))
print("tries:", tries)
```

```text
$ python3 answer3.py
put aside: 17
tries: 11
```

The first try fails. After it each halving costs two tries, one that works and one that doesn't, and 25 rows can be halved four or five times. One row at a time would be 25 tries, each with its own flush. With several bad rows in one batch the advantage shrinks quickly.
</details>

The page's other programs print the tables above: `model.py` (Level 2), `load.py` and `postgres.py` (Level 3, needs PostgreSQL 17, with its path in `BIN` near the top).

# Reference
The wrong sentences, the sums, and where every number comes from.

<a id="rf-17"></a>
## `RF-17` What People Get Wrong
<!-- Reference | To look up | Seven sentences about speed that sound right -->
| People say | What's true |
|---|---|
| "Low latency means high throughput" | Only if one thing is under way at a time. Three rides of ten minutes carry 24, 300 and 1,920 people an hour |
| "Batching always makes a single request slower" | Only if the batch waits for company. Taking what's there costs the first one nothing. And in a full system a batch removes the line: with single rows the last row of the import is written 27 minutes late |
| "Bigger batches are faster" | Up to about 9 × F / V. After that at most a ninth more is to be had, and the wait keeps growing |
| "We send when 500 are together" | Then a quiet night decides how long the first one waits. Each batch needs a time limit |
| "A few milliseconds of waiting make the batches efficient, and so everything faster" | Waiting saves work. If the receiver isn't close to its limit, taking what's there has the lower latency |
| "More requests in flight, more throughput" | Up to the corner, trip / slowest step. Beyond it only the line grows |
| "It's slow, so something must be busy" | At GoCardless both sides were idle for 200 ms. Look for clocks, not only for load |

<a id="rf-18"></a>
## `RF-18` Formulas
<!-- Reference |  | Seven short sums for a batch, a pipeline and a shared step -->
| What | Formula | Example (**calc**) |
|---|---|---|
| Time of a batch | F + n × V | 1 + 25 × 0.02 = 1.5 ms |
| Most rows per second | n / (F + n × V), never above 1 / V | 25 / 1.5 ms = 16,667 |
| Half of the ceiling | n = F / V | 50 rows |
| 90 % of the ceiling | n = 9 × F / V | 450 rows |
| Batch that forms by itself at rate r | r × F / (1 − r × V) | 5 / 0.9 = 5.6 rows |
| Wait of the first row | (n − 1) / r | 24 / 5,000 = 4.8 ms |
| Useful number in flight | trip with work / slowest step | 0.62 / 0.02 = 31 |

<a id="rf-19"></a>
## `RF-19` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | J. Nagle, RFC 896, "Congestion Control in IP/TCP Internetworks", 1984 [link](https://www.rfc-editor.org/rfc/rfc896.txt) | `read` |
| <a id="r2"></a>2 | PostgreSQL 17 documentation, 32.5 "Pipeline Mode" [link](https://www.postgresql.org/docs/17/libpq-pipeline-mode.html) | `read` |
| <a id="r3"></a>3 | Apache Kafka 4.1 documentation, "Producer Configs", `linger.ms` and `batch.size` [link](https://kafka.apache.org/41/configuration/producer-configs/) | `read` |
| <a id="r4"></a>4 | PostgreSQL 17 documentation, 19.5 "Write Ahead Log" [link](https://www.postgresql.org/docs/17/runtime-config-wal.html) | `read` |
| <a id="r5"></a>5 | R. Braden (ed.), RFC 1122, "Requirements for Internet Hosts", 1989, section 4.2.3.2 [link](https://www.rfc-editor.org/rfc/rfc1122.txt) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17 documentation, 28.1 "Reliability" [link](https://www.postgresql.org/docs/17/wal-reliability.html) | `read` |
| <a id="r7"></a>7 | PostgreSQL 17, `xlogrecord.h`, the header of a log record [link](https://raw.githubusercontent.com/postgres/postgres/3777cd1a47a08a17d8548fa7d6bb55bf880f5d97/src/include/access/xlogrecord.h) | `read` |
| <a id="r8"></a>8 | PostgreSQL 17, `xact.h`, the data of a commit record [link](https://raw.githubusercontent.com/postgres/postgres/3777cd1a47a08a17d8548fa7d6bb55bf880f5d97/src/include/access/xact.h) | `read` |
| <a id="r9"></a>9 | PostgreSQL 17, `xlog.c`, function `XLogFlush` [link](https://raw.githubusercontent.com/postgres/postgres/3777cd1a47a08a17d8548fa7d6bb55bf880f5d97/src/backend/access/transam/xlog.c) | `read` |
| <a id="r10"></a>10 | Linux 6.12, `tcp.h`, `TCP_DELACK_MIN` and `TCP_DELACK_MAX` [link](https://raw.githubusercontent.com/torvalds/linux/v6.12/include/net/tcp.h) | `read` |
| <a id="r11"></a>11 | John Nagle in two comments on Hacker News, 14 February and 21 November 2015 [link](https://news.ycombinator.com/item?id=9048947), [link](https://news.ycombinator.com/item?id=10608356) | `read` |
| <a id="r12"></a>12 | Chris Sinjakli, "In search of performance - how we shaved 200ms off every POST request", GoCardless [link](https://gocardless.com/blog/in-search-of-performance-how-we-shaved-200ms-off-every-post-request/) | `read` |
| <a id="r13"></a>13 | Julia Evans, "Why you should understand (a little) about TCP", 21 November 2015 [link](https://jvns.ca/blog/2015/11/21/why-you-should-understand-a-little-about-tcp/) | `read` |
| <a id="r14"></a>14 | Linux manual, tcp(7), `TCP_QUICKACK` [link](https://man7.org/linux/man-pages/man7/tcp.7.html) | `read` |
| <a id="r15"></a>15 | Apple, manual page fsync(2) [link](https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man2/fsync.2.html) | `read` |
