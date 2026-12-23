<!-- AD-07.11 | base | S -->
# Latency vs Throughput
`AD-07.11` [System Design](../../README.md) › Design Process › Core Trade-offs

Latency is how long one item takes. Throughput is how many items get done per second. This page starts with one row that waits 5 ms for company before it's written to disk, and shows when waiting together, overlapping or splitting the work makes the whole faster, and who pays for it.

**Needs**: [Latency Numbers](../../capacity-estimation/latency-numbers/README.md). **Leads to**: [Queueing & Utilization](../../../reliability-performance/performance-laws/queueing-utilization/README.md), [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md), [Group Commit](../../../data-storage/read-vs-write-trade-offs/group-commit/README.md), [Batching](../../../machine-learning/serving-optimization/batching/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Fixed & Variable Cost -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Fixed & Variable Cost</h3>
    <h8>Where the gain comes from</h8></td>
    <td><code>FV-01</code></td><td><a href="#fv-01">Batch Cost Model</a></td><td>How many rows per flush are enough, and where more stops helping</td></tr>
    <tr><td><code>FV-02</code></td><td><a href="#fv-02">Batch Fill Delay</a></td><td>How long the first passenger waits for the bus to fill</td></tr>
    <!-- Techniques -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Techniques</h3>
    <h8>Three ways to more per second</h8></td>
    <td><code>TE-03</code></td><td><a href="#te-03">Batching</a></td><td>More per trip, later for the first, and all in one boat</td></tr>
    <tr><td><code>TE-04</code></td><td><a href="#te-04">Pipelining</a></td><td>Same delay for each, more in flight</td></tr>
    <tr><td><code>TE-05</code></td><td><a href="#te-05">Parallelization</a></td><td>Shorter for one, more work in total, and a limit that one shared step sets</td></tr>
    <!-- Decisions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Decisions</h3>
    <h8>Choosing on purpose</h8></td>
    <td><code>DE-06</code></td><td><a href="#de-06">Interactive vs Bulk Work</a></td><td>How to tell which of the two a caller needs</td></tr>
    <tr><td><code>DE-07</code></td><td><a href="#de-07">Size & Time Limits of a Batch</a></td><td>The two limits every batch needs, and what each one protects</td></tr>
    <tr><td><code>DE-08</code></td><td><a href="#de-08">Unfilled Batch Delay</a></td><td>How a quiet night delayed payments by an hour</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td><a href="#rf-09">Code Lab</a></td><td>Batch sizes 1 to 1,000 against a real PostgreSQL, and how well the model fits</td></tr>
    <tr><td><code>RF-10</code></td><td><a href="#rf-10">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Operation**: A fixed cost plus a cost per item: 1 ms + 20 µs.
    - Topics: [FV-01](#fv-01)
- [L1] **Batch**: The fixed cost shared by many, paid with waiting.
    - Topics: [FV-02](#fv-02), [TE-03](#te-03), [DE-07](#de-07)
- [L2] **Pipeline**: The next one starts before the last one ends.
    - Topics: [TE-04](#te-04), [TE-05](#te-05)
- [L3] **Service**: A target for each of the two, and one of them wins.
    - Topics: [DE-06](#de-06), [DE-08](#de-08)
- [L4] **Product**: A person waits, a report doesn't.
    - Topics: [DE-06](#de-06), [DE-08](#de-08)

## Conventions
- **Fixed cost** F: paid once per batch. **Variable cost** V: paid once per row. **n**: rows in a batch.
- **Busy**: share of the time in which the writer works. Above 100 % a queue grows without end.
- **Flush**: the drive confirms that the data survive a power cut. Its price per device is in [Latency Numbers](../../capacity-estimation/latency-numbers/README.md).

## Reference writer
One writer for one PostgreSQL 17 table at Maré, an invented online shop.

| Parameter | Value | Origin |
|---|---|---|
| Fixed cost F | 1 ms, one flush of the log per commit | set |
| Variable cost V | 20 µs of database work per row | set |
| Rows | 2 M in the nightly stock import, arriving at 5,000/s for 400 s | set, calc |
| Distance | worker and database in two zones, 0.6 ms round trip (used from [TE-04](#te-04) on) | set |

## Running example
The row "article 4711, warehouse 1, 37 pieces" arrives in the nightly import. Written alone it needs 1 + 0.02 = 1.02 ms, so the writer manages 980 rows/s while 5,000/s arrive. If the row waits up to 5 ms, 24 others join it. The 25 share one flush: 1 + 25 × 0.02 = 1.5 ms of work every 5 ms, so the writer is 30 % busy.

<a id="fv-01"></a>
## `FV-01` Batch Cost Model
<!-- Fixed & Variable Cost | Where the gain comes from | How many rows per flush are enough, and where more stops helping -->
A batch of n rows takes F + n × V. Per row that's F / n + V. The first part shrinks with every row that joins, the second never does. So throughput rises steeply at first and then runs against a ceiling of 1 / V.

| Rows n | Time per batch | Per row | Most rows/s | Busy at 5,000/s | Of the ceiling (**calc**) |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.02 ms | 1,020 µs | 980 | 510 %, falls behind | 2 % |
| 5 | 1.10 ms | 220 µs | 4,545 | 110 %, falls behind | 9 % |
| 6 | 1.12 ms | 187 µs | 5,357 | 93 % | 11 % |
| 25 | 1.50 ms | 60 µs | 16,667 | 30 % | 33 % |
| 50 | 2.00 ms | 40 µs | 25,000 | 20 % | 50 % |
| 100 | 3.00 ms | 30 µs | 33,333 | 15 % | 67 % |
| 450 | 10.0 ms | 22.2 µs | 45,000 | 11 % | 90 % |
| 1,000 | 21.0 ms | 21 µs | 47,619 | 10.5 % | 95 % |
| ∞ | | 20 µs | 50,000 | 10 % | 100 % |

```text
rows/s
50,000 |- - - - - - - - - - - - - - - - - - - - -  ceiling 1 / V
       |                          *        *
33,333 |                 *
25,000 |            *        <- n = F / V = 50: half of the ceiling
16,667 |        *
 5,000 |---*-----------------------------------  what arrives
   980 | *
       +-1---6--25---50---100-----450----1,000  rows per batch (not to scale)
```

- **The number to remember is F / V.** Here 1 ms / 20 µs = 50 rows. At that size the fixed and the variable part are equal and you have half of the ceiling. Nine times that size gives 90 %. Everything after it is waiting for nothing.
- **The smallest batch that keeps up**: n / (F + n × V) must reach the arrival rate. 5,000 × (0.001 + 0.00002 n) = n gives n = 5.6, so 6 rows.
- **What single rows would do to the night**: 2 M × 1.02 ms = 2,040 s. The last row arrives after 400 s and is written after 34 minutes. With 25 rows the import ends a few milliseconds after its last row.
- **Beyond 450 rows look at V instead**: fewer indexes, `COPY` instead of `INSERT`, cheaper checks. The flush has nothing left to give.
- **Everyday image**: a bus costs the driver's hour, empty or full. It's cheap per person from about half full on.
<!-- deepen: a third term that grows with n (locks held, memory, a spill), the best n when such a term exists, the same curve for disk seeks, network packets, GPU batches and trucks, V split into parse, heap and index -->

<a id="fv-02"></a>
## `FV-02` Batch Fill Delay
<!-- Fixed & Variable Cost |  | How long the first passenger waits for the bus to fill -->
The price of the batch is paid by its first row. At 5,000 rows/s a new one comes every 0.2 ms, so a batch of n waits (n - 1) × 0.2 ms before it's full.

| Rows n | First row waits | plus the batch itself | First row is safe after (**calc**) |
|---:|---:|---:|---:|
| 6 | 1.0 ms | 1.12 ms | 2.1 ms |
| 25 | 4.8 ms | 1.50 ms | 6.3 ms |
| 100 | 19.8 ms | 3.00 ms | 22.8 ms |
| 1,000 | 199.8 ms | 21.0 ms | 220.8 ms |

- From 100 to 1,000 rows, throughput rises by 43 % and the wait by a factor of 10.
- **Batches can also lower latency.** With single rows this writer has a queue that grows by 4,020 rows every second. Near its limit, a system gets faster for everyone when the work per row falls.
- **A batch without waiting**: write whatever has arrived during the last flush. At 5,000/s that settles at 5.6 rows every 1.1 ms. Under more load the batches grow by themselves. That's the idea behind [Group Commit](../../../data-storage/read-vs-write-trade-offs/group-commit/README.md).
<!-- deepen: random instead of regular arrivals, average instead of first row (half the fill time), p99 of a row over the batch size, how waiting and queueing add up to a U-shaped curve -->

<a id="te-03"></a>
## `TE-03` Batching
<!-- Techniques | Three ways to more per second | More per trip, later for the first, and all in one boat -->
Batching is worth it wherever F is large against V. The same pattern appears at every distance.

| Fixed cost | Per item | What's batched |
|---|---|---|
| Flush, 1 ms (**set**) | 20 µs | rows per commit |
| Round trip to the next zone, 0.6 ms (**set**) | 20 µs | keys per query |
| 40 bytes of headers per packet | 1 byte typed by a person: "4000% overhead" [[1]](#r1) | bytes per packet |
| One pass of a model through a GPU | a little more per request | requests, see [Batching](../../../machine-learning/serving-optimization/batching/README.md) |

- **All in one boat**: one bad row makes the transaction of 25 fail. Then write the batch again in halves, until the bad row is alone: about 2 × log2(25) = 9 extra tries (**calc**). Or check rows before they enter.
- **A crash loses the batch that was still filling.** Confirm a row to its sender after the flush, never when it enters the batch.
<!-- deepen: multi-row INSERT, COPY and unnest() measured, a dead-letter table for bad rows, batches that deadlock because they lock rows in different orders, memory per open batch -->

<a id="te-04"></a>
## `TE-04` Pipelining
<!-- Techniques |  | Same delay for each, more in flight -->
Pipelining sends the next request before the last answer is back. No single request gets faster. The line between the two sides stops being empty.

```text
one at a time   send 1 ........ answer 1   send 2 ........ answer 2   send 3 ........ answer 3
pipelined       send 1 send 2 send 3 ..... answer 1 answer 2 answer 3
```

PostgreSQL's manual counts it: 100 statements to a server 300 ms away take 30 s one at a time, and as little as 0.3 s of waiting in pipeline mode [[2]](#r2). For Maré's 25 rows over 0.6 ms, sent as 25 statements and a commit:

| | Waiting for trips | Work and flush | One batch | Rows/s, batch after batch (**calc**) |
|---|---:|---:|---:|---:|
| One statement at a time | 26 × 0.6 = 15.6 ms | 1.5 ms | 17.1 ms | 1,462, falls behind |
| Pipelined | 0.6 ms | 1.5 ms | 2.1 ms | 11,905 |
| Pipelined, next batch sent without waiting | hidden | 1.5 ms | 2.1 ms | 16,667, the database is the limit |

- **The third row is the point**: latency stays at 2.1 ms while throughput rises, because two batches are on their way at once.
- **It needs independence.** If statement 2 uses the result of statement 1, there's nothing to send early.
- **What breaks**: after an error the server skips the rest of the pipeline, and a client that only sends and never reads can block both sides. In HTTP, answers in fixed order made the idea fail: [HTTP/1.1](../../../networking/http-versions/http-1-1/README.md).
<!-- deepen: libpq calls in order with sync points, how many batches in flight (bandwidth-delay product), pipelining inside a CPU as the same idea, out-of-order answers in HTTP/2 -->

<a id="te-05"></a>
## `TE-05` Parallelization
<!-- Techniques |  | Shorter for one, more work in total, and a limit that one shared step sets -->
Pipelining keeps one worker busy. Parallelization adds workers. It shortens a single large job, which the other two can't, but every split adds work, and what must happen in a row stays in a row.

Tonight the 2 M rows lie in a file, so nobody waits for arrivals. Assume that writers share the CPU work, but flushes of the one log go one after the other (**set**, a simplification without group commit):

| Rows per batch | Flushes, in a row | Row work, can be split | 1 writer | 4 writers | Any number (**calc**) |
|---:|---:|---:|---:|---:|---:|
| 25 | 80,000 × 1 ms = 80 s | 40 s | 120 s | 90 s | 80 s |
| 1,000 | 2,000 × 1 ms = 2 s | 40 s | 42 s | 12 s | 2 s |

- **Batch first, then split.** With small batches four writers are 1.3 times faster than one. With large ones they're 3.5 times faster. The limit is [Amdahl's Law](../../../reliability-performance/performance-laws/amdahls-law/README.md).

**Which of the three?**

| | Batching | Pipelining | Parallelization |
|---|---|---|---|
| Removes | fixed cost per item | waiting for trips | waiting for a worker |
| Latency of one item | up, by the fill time | same | down, if it can be split |
| Total work | down | same | up: more connections, more coordination |
| Order of items | kept | kept | lost, unless you split by key |
| Limited by | 1 / V | slowest stage | shared steps |
| Fails with | one bad row | dependent requests | contention |
| Choose it if | F is larger than V | the other side is far away | processors are idle |

They combine. The import's best form is batches of 1,000, from 4 writers split by article number, each with one batch on the way while the next one fills.
<!-- deepen: measured writers 1 to 16 against one PostgreSQL, splitting by key and what a hot key does, parallel index build, the price of coordination in the Universal Scalability Law -->

<a id="de-06"></a>
## `DE-06` Interactive vs Bulk Work
<!-- Decisions | Choosing on purpose | How to tell which of the two a caller needs -->
Ask what the caller does while it waits. If a person or a locked resource waits, latency counts. If only the end of the whole counts, throughput does. The same table often serves both.

| Work at Maré | Who waits | Target (**set**) | Batch |
|---|---|---|---|
| "Buy" button | a customer | 200 ms for all steps | none, at most group commit |
| Stock change shown in the shop | nobody notices one second | fresh within 1 s | up to 200 ms |
| Nightly import | the morning | done by 06:00 | 1,000 rows |
| Rebuild of the search index | nobody | cheapest | as large as memory allows |

- **What breaks: both in one queue.** An order that lands behind an import batch of 1,000 rows waits 21 ms (**calc**) before its own 1 ms starts. Behind ten such batches it's 210 ms, and the button has missed its target. Give each kind its own queue, and let the bulk work take small steps that yield.
- **An average of both says nothing.** 99 imports of 21 ms and one order of 210 give a mean of 23 ms.
<!-- deepen: priorities and weighted queues, a rate limit for bulk jobs, throughput targets as a deadline (rows left / time left), latency targets per percentile -->

<a id="de-07"></a>
## `DE-07` Size & Time Limits of a Batch
<!-- Decisions |  | The two limits every batch needs, and what each one protects -->
A batch is sent when it's full **or** when its oldest row has waited long enough. The size limit protects memory, locks and the receiver on busy days. The time limit protects the row on quiet ones. A batch with only one of them fails at the other end.

```python
def writer(queue, write, max_rows=1000, max_wait=0.005):
    while True:
        batch = [queue.get()]                       # sleep until there is a first row
        deadline = time.monotonic() + max_wait      # the clock starts with that row
        while len(batch) < max_rows:
            left = deadline - time.monotonic()
            if left <= 0: break
            try: batch.append(queue.get(timeout=left))
            except Empty: break
        write(batch)                                # one transaction, then confirm to the senders
```

With at most 1,000 rows and 5 ms, the batch adapts to the load:

| Arriving | Rows in 5 ms | Which limit ends it | Batches/s | Busy (**calc**) |
|---:|---:|---|---:|---:|
| 2/s | 1 | time | 2 | 0.2 % |
| 5,000/s | 25 | time | 200 | 30 % |
| 40,000/s | 200 | time | 200 | 100 %: too short |
| 40,000/s, with 25 ms | 1,000 | both | 40 | 84 % |

The third row by hand: 200 rows take 1 + 200 × 0.02 = 5 ms, exactly the time in which the next 200 arrive.

1. **Time limit**: take the latency you may add and subtract the batch's own duration. For a fresh shop within 1 s, 200 ms are generous.
2. **Size limit**: about 9 × F / V, here 450 to 1,000 rows. More only raises memory and the time for which locks are held.
3. **Check the quiet hour and the worst minute**, not the average.

- **Kafka's producer has both**: `batch.size` of 16,384 bytes and `linger.ms`. The default of `linger.ms` went from 0 to 5 in Kafka 4.0, because larger batches usually give "similar or lower producer latency despite the increased linger" [[3]](#r3). With rows of 200 bytes (**set**) 5,000/s fill 5 KB in 5 ms, so there too the clock ends the batch.
- **PostgreSQL** can delay the flush of a commit for others with `commit_delay` [[4]](#r4).
<!-- deepen: a byte limit next to the row limit, flush on shutdown, jitter so that a thousand writers don't flush together, limits that adapt to the measured flush time, defaults of six libraries in one table -->

<a id="de-08"></a>
## `DE-08` Unfilled Batch Delay
<!-- Decisions |  | How a quiet night delayed payments by an hour -->
An invented night at the bank Ipê. A service sends payments to the clearing house in batches of 500, with no time limit. It was tested at 800 payments/s, where a batch fills in 0.6 s. At 03:00 on a holiday 8 payments a minute arrive: 500 / 8 = 62.5 minutes (**calc**). No alarm rings, because nothing fails, and the throughput chart looks like any other quiet night.

- **The cure** is one line: send after 200 ms at the latest. At 8 payments a minute that's 8 batches of one, which nobody notices.
- **The alarm** to add: age of the oldest item that waits, not length of the queue. 499 waiting payments look harmless.

**The same trap is built into TCP.** Nagle's algorithm of 1984 holds a small piece of data back while earlier data is unconfirmed [[1]](#r1). The receiver may delay its confirmation, hoping to put it into an answer, by less than 0.5 s [[5]](#r5). A program that writes a header, then a body, then waits, gets both: the sender waits for the confirmation, the receiver waits for more data. Each batching rule is sensible, and together they stand still until a clock runs out. The cures: write header and body with one call, or switch Nagle's algorithm off with `TCP_NODELAY`.
<!-- deepen: a packet trace of Nagle and delayed ACK with times, delay per system (40 ms on Linux, to be sourced), a public incident of a batch without a time limit, log shippers that lose the last lines -->

<a id="rf-09"></a>
## `RF-09` Code Lab
<!-- Reference |  | Batch sizes 1 to 1,000 against a real PostgreSQL, and how well the model fits -->
[batch.sh](batch.sh) makes its own PostgreSQL 17 cluster in `/tmp`, commits 1, 25, 100 and 1,000 rows at a time from a procedure inside the database, and deletes the cluster. On an Apple M1 Max, run alone:

```text
sync method            batch  commits  ms per commit   us per row    rows/s
fsync_writethrough         1      400          4.722       4721.9       212
fsync_writethrough        25      400          4.540        181.6      5506
fsync_writethrough       100      400          4.764         47.6     20989
fsync_writethrough      1000      200          7.286          7.3    137253
open_datasync              1      400          0.044         44.1     22690
open_datasync             25      400          0.114          4.6    219635
open_datasync            100      400          0.336          3.4    298058
open_datasync           1000      200          2.802          2.8    356863
```

Expected were a few milliseconds per flush and a straight line. A least-squares line through the first four rows gives F = 4.56 ms and V = 2.71 µs:

| Rows | Model F + n × V (**calc**) | Measured | Difference |
|---:|---:|---:|---:|
| 1 | 4.57 ms | 4.72 ms | +3 % |
| 25 | 4.63 ms | 4.54 ms | -2 % |
| 100 | 4.84 ms | 4.76 ms | -2 % |
| 1,000 | 7.28 ms | 7.29 ms | 0 % |

- **The shape holds, the constants don't travel.** This laptop's flush costs 4.6 times the reference's 1 ms. Its rows cost a seventh, because the loop runs inside the server: no network, no parsing, one small index. F / V is 1,683 rows here and 50 there. Measure your own two numbers before you copy a batch size.
- **The lower half is a trap.** `open_datasync` is the default on macOS, and it doesn't empty the drive's cache. PostgreSQL's manual names `fsync_writethrough` for that [[6]](#r6). A laptop that commits 22,690 single rows per second isn't fast, it's unsafe: 107 times the honest number.
<!-- deepen: the same through a client with 0.6 ms of added delay, pipelined with pgbench \startpipeline, 1 to 16 writers with group commit, COPY, a batch with one bad row -->

<a id="rf-10"></a>
## `RF-10` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | J. Nagle, RFC 896, "Congestion Control in IP/TCP Internetworks", 1984 [link](https://www.rfc-editor.org/rfc/rfc896.txt) | `read` |
| <a id="r2"></a>2 | PostgreSQL 17 documentation, 32.5 "Pipeline Mode" [link](https://www.postgresql.org/docs/17/libpq-pipeline-mode.html) | `read` |
| <a id="r3"></a>3 | Apache Kafka 4.1 documentation, "Producer Configs", `linger.ms` and `batch.size` [link](https://kafka.apache.org/41/configuration/producer-configs/) | `read` |
| <a id="r4"></a>4 | PostgreSQL 17 documentation, 19.5 "Write Ahead Log" [link](https://www.postgresql.org/docs/17/runtime-config-wal.html) | `read` |
| <a id="r5"></a>5 | R. Braden (ed.), RFC 1122, "Requirements for Internet Hosts", 1989, section 4.2.3.2 [link](https://www.rfc-editor.org/rfc/rfc1122.txt) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17 documentation, 28.1 "Reliability" [link](https://www.postgresql.org/docs/17/wal-reliability.html) | `read` |
