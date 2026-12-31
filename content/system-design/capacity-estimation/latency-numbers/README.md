<!-- AD-07.07 | deep | M -->
# Latency Numbers
`AD-07.07` [System Design](../../README.md) › Design Process › Capacity Estimation · about 62 minutes

How long does a computer wait for each thing it needs, and which of those waits does a person notice? Some things lie a billionth of a second away, others on another continent, and most slow apps are slow because they make one of the long trips too often. After this page you can take a slow request apart, name the wait worth removing, and measure the same waits on your own laptop.

**Needs**: [CPU Caches (L1, L2, L3)](../../../hardware-silicon/memory-hierarchy/cpu-caches/README.md) helps in Level 3. **Leads to**: [Back-of-the-Envelope Math](../back-of-the-envelope-math/README.md), [Latency vs Throughput](../../core-trade-offs/latency-vs-throughput/README.md), [Tail Latency (p95, p99)](../../../reliability-performance/performance-laws/tail-latency/README.md), [Regions & Availability Zones](../../../cloud/cloud-models/regions-availability-zones/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Nina's Kitchen</a></td><td>Why a cook decides what stands next to the pan</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Twenty Spices</a></td><td>How the same dish takes three days or two months</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Letter Across the Ocean</a></td><td>Why a faster cook doesn't help a customer who lives far away</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Kitchen to Computer</a></td><td>Which part of a computer is the salt, the cellar and the ship</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 20 minutes</td></tr>
    <!-- Numbers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Numbers</h3>
    <h8>From parts to sums</h8></td>
    <td nowrap><code>NU-05</code></td><td><a href="#nu-05">Path of a Request</a></td><td>Which stations a request visits, and which ones it waits for</td></tr>
    <tr><td nowrap><code>NU-06</code></td><td><a href="#nu-06">Latency Table</a></td><td>What one step costs at every distance, and who owns the number</td></tr>
    <tr><td nowrap><code>NU-07</code></td><td><a href="#nu-07">Request Latency Budget</a></td><td>Where the 153 ms of Lia's feed go, and what each repair would save</td></tr>
    <!-- Removing Trips -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Removing Trips</h3>
    <h8>One list</h8></td>
    <td nowrap><code>RT-08</code></td><td><a href="#rt-08">Batching</a></td><td>What twenty single questions cost at every distance</td></tr>
    <tr><td nowrap><code>RT-09</code></td><td><a href="#rt-09">Serial vs Parallel Calls</a></td><td>When waits add up, and when only the slowest one counts</td></tr>
    <tr><td nowrap><code>RT-10</code></td><td><a href="#rt-10">Caching & Moving Closer</a></td><td>Which cure fits which wait, and what each one costs</td></tr>
    <tr><td nowrap><code>RT-11</code></td><td><a href="#rt-11">TCP, TLS & DNS Handshakes</a></td><td>How many trips happen before the first byte of the request</td></tr>
    <tr><td nowrap><code>RT-12</code></td><td><a href="#rt-12">Measuring Latency (ping, perf, fio)</a></td><td>Which tool shows which step, on the machine you have</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- Inside a Wait -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Inside a Wait</h3>
    <h8>In slow motion</h8></td>
    <td nowrap><code>SM-13</code></td><td><a href="#sm-13">Feed Open in Slow Motion</a></td><td>What happens at which millisecond between Lia's touch and the last byte</td></tr>
    <tr><td nowrap><code>SM-14</code></td><td><a href="#sm-14">Cache Lines & DRAM</a></td><td>Why the salt takes 1 ns and the cellar 100</td></tr>
    <tr><td nowrap><code>SM-15</code></td><td><a href="#sm-15">System Calls, Page Cache & fsync</a></td><td>What it costs to ask the kernel, and to be sure that the data stays</td></tr>
    <tr><td nowrap><code>SM-16</code></td><td><a href="#sm-16">Data Center Round Trips</a></td><td>What rack, building and zone add to a call, and what the mean hides</td></tr>
    <tr><td nowrap><code>SM-17</code></td><td><a href="#sm-17">Speed of Light in Glass</a></td><td>Why an ordinary cable from São Paulo to Virginia can't beat 77 ms</td></tr>
    <tr><td nowrap><code>SM-18</code></td><td><a href="#sm-18">ICMP Echo Packet</a></td><td>How a ping measures a round trip without remembering anything</td></tr>
    <!-- Twenty Years -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Twenty Years</h3>
    <h8>The table everyone quotes</h8></td>
    <td nowrap><code>TW-19</code></td><td><a href="#tw-19">Classic Latency Table, Revised</a></td><td>Who wrote which number, what fell 100 times and what never moved</td></tr>
    <tr><td nowrap><code>TW-20</code></td><td><a href="#tw-20">Bandwidth vs Latency Trends</a></td><td>Why a faster line doesn't make a small call faster</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>The kitchen that moved away</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">GitHub, 21 October 2018</a></td><td>How programs failed because their healthy databases stood on the other coast</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Google's Delay Experiment, 2009</a></td><td>What 400 ms cost, measured by slowing down real people on purpose</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Measure it</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Ladder of Your Laptop</a></td><td>How long your own machine takes to ask, to write for certain, and to call a neighbor</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It & Extend It</a></td><td>What happens when the town moves away, and four cures to try yourself</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>What is often said about latency, and what is true</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas</a></td><td>The six sums that answer most latency questions</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A cook, twenty spices and a letter across the ocean. No computer needed.

<a id="id-01"></a>
## `ID-01` Nina's Kitchen
<!-- The Idea | A scene | Why a cook decides what stands next to the pan -->
Nina makes a spice paste, and people order it by letter from far away. While she cooks, she reaches for things. The salt stands next to the pan: one second. The butter is in the fridge at the other end of the kitchen: 13 seconds. For onions she goes down to the cellar: a minute and a half.

Other things aren't in the house. The supplier brings fish tomorrow. The spices come from another town, and a parcel takes almost three days. And some of her customers live across an ocean.

![Nina at her pan. To her right salt next to the pan, 1 second. Butter in the fridge, 13 seconds. Onions down in the cellar, 1.5 minutes. Fish on the supplier's truck, tomorrow. Spices from another town, almost 3 days. Lia's letter on a sailing ship, about 4 years](./figures/kitchen.svg)
*Figure 1: Each thing is much farther away than the one before it. Whoever cooks well decides what stands next to the pan.*

Nina can't make the cellar come closer. But she decides two things: *what* she keeps next to the pan, and *how often* she goes. If she needs five onions, she doesn't go down five times.

<a id="id-02"></a>
## `ID-02` Twenty Spices
<!-- The Idea |  | How the same dish takes three days or two months -->
The paste needs twenty spices, and all of them come from the other town.

![Rows of open boxes on a market stall, each full of a different spice and with a small sign: red, yellow, green and brown powders, seeds and leaves](./figures/spices.jpg)
*Figure 2: Each box has its own name. Whoever orders by name, one after the other, waits for each of them. Photo: Wilfredo Rodríguez (Wilfredor), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Spices_of_Sa%C3%BAde_flea_market,_S%C3%A3o_Paulo,_Brazil.jpg). Scaled down.*

João, who learns from Nina, orders the cumin. Almost three days later it's there. He opens the recipe again, reads "pepper", and orders the pepper.

![Four pictures. João orders one spice and waits almost three days. Then he orders the next. After almost two months he has all twenty. Nina writes one list and has all twenty after almost three days](./figures/spices.svg)
*Figure 3: Both get the same twenty spices from the same town by the same road. João goes twenty times, Nina once.*

João isn't slow, and neither is the road. Every single parcel arrives on time. If you asked him how long a parcel takes, he'd say "not even three days, that's normal", and he'd be right. The trouble is the number of times: 20 × 2.7 days = 54 days.

Nina reads the recipe to the end first. Then she writes **one list**, and one parcel brings everything. A second cure helps next time: she keeps a **jar** of each spice next to the pan.

<a id="id-03"></a>
## `ID-03` Letter Across the Ocean
<!-- The Idea |  | Why a faster cook doesn't help a customer who lives far away -->
Lia lives in São Paulo and orders a jar of the paste. Nina's kitchen is in Virginia, in North America. In this story the post still goes by sailing ship, and there and back takes four years. The first voyage around the world took almost three, from 1519 to 1522. [[21]](#r21)

![Four pictures. Lia's letter is two years at sea. Nina works twice as fast and saves one month of three. The jar is two more years at sea and needs two months to be unloaded, and Lia hardly notices a difference. With a kitchen in Lia's town everything takes about one year](./figures/ocean.svg)
*Figure 4: Nina's practice saves one month of four and a half years. The kitchen in Lia's town saves almost three and a half years.*

1. Lia's letter travels for two years.
2. Nina needs three months in the kitchen: she fetches, waits for the stove, and cooks. She has practiced and cooks twice as fast. Fetching and the stove take as long as before, so three months become two.
3. The jar travels for two years, and unloading the ship takes two months more. Lia waited 4.5 years before, and 4.4 now.
4. Then Nina opens a second kitchen in São Paulo. Same recipe, same work. Lia has her jar after about one year: eight months for the way through the city and the country, three in the kitchen and two for unloading.

So before you make anything faster, look at where the waiting is. Nina had improved the part that she could see, and Lia was waiting for a ship.

<a id="id-04"></a>
## `ID-04` From Kitchen to Computer
<!-- The Idea |  | Which part of a computer is the salt, the cellar and the ship -->
A computer cooks all day: it takes numbers, works on them, and takes the next ones. Most numbers aren't at hand, so it waits. The kitchen above is drawn from its real waits. Each of them was stretched by the same factor, about a billion, until the shortest one lasts a second.

| In Nina's kitchen | Her wait | In the computer | The real wait |
|---|---:|---|---:|
| Salt next to the pan | 1 second | the smallest and nearest memory, inside the processor, the chip that does the calculating | a billionth of a second |
| Butter in the fridge | 13 seconds | a larger memory in the same chip | 13 billionths |
| Onions in the cellar | 1.5 minutes | main memory, the "16 GB" in an advertisement | 100 billionths |
| Fish, tomorrow | 21 hours | the drive, where photos and programs are kept | 80 millionths |
| Spices from another town | 2.7 days | another computer in the same building | a quarter of a thousandth |
| Lia, with a kitchen in her town | 8 months | Lia's phone and a computer in her region, there and back | 23 thousandths |
| Lia across the ocean | 4 years | Lia's phone and a computer on another continent | 138 thousandths, about the blink of an eye |

All of these trips but the last are too short for a person to notice. The one across the ocean is just long enough to feel. An app that makes twenty of those in a row, as João does, keeps its user waiting for almost three seconds.

| Word | In the kitchen | In plain words |
|---|---|---|
| **Latency** | how long until it's in Nina's hand | the time between asking and getting |
| **Round trip** | letter there, jar back | the way to the other side and back again |
| **Cache** | the jar next to the pan | a small, near place for copies of what's needed often |
| **Main memory** | the cellar | where running programs keep what they work with. Empty when the power goes |
| **Drive** | the supplier | where things stay when the power goes |
| **Server** | Nina's kitchen | a computer that answers questions for many people |
| **Batching** | one list for twenty spices | asking for many things in one trip |

**Where the picture stops being true.** Nina does one thing at a time. A computer can send twenty orders at once and do other work while it waits. And a ship can be built faster, but a message in a cable already travels as fast as light in glass. Even without the glass, light would save only a third. What can really shrink is the distance.

**Where you've met it.** On a video call with somebody on another continent you both start to talk at the same time, because each of you hears the other late. A website from the other side of the world opens slowly, however good your connection is. And your phone shows the photos you took yesterday at once, because they're in its own house and need no letter.

**In one breath**: a computer mostly waits for things that are somewhere else, and "somewhere else" ranges from a billionth of a second to the blink of an eye. What makes an app slow is a long trip, or a short one made far too often. So keep near what you need often, ask for everything in one trip, and move closer to the people you serve.

How does an engineer find the trip that matters, with real numbers?

# Level 2: How it works
Nina's kitchen as a computer system: an app with 50 million users a day, and one of them is Lia.

## Reference request
Praça is an invented social app. When Lia opens it in São Paulo, she gets her *feed*, the newest 20 posts of the people she follows. The feed is the jar of paste, the 20 posts are the twenty spices, and Nina is the program that puts them together. João is an older version of that program.

These words are used from here on:

- **Units**: a millisecond (ms) is a thousandth of a second. A microsecond (µs) is a thousandth of that, and a nanosecond (ns) again a thousandth. So 1 ms = 1,000 µs = 1,000,000 ns.
- **Request**: one question from a phone to a server, with its answer. **Database**: a program that keeps data in order and finds it again. **Query**: a question to it.
- **Kernel**: the innermost part of the operating system (Linux, Windows, macOS). Only it may touch the drive and the network, so programs have to ask it.
- **Core**: the part of a processor that does one job at a time. A server has dozens. **Thread**: one line of work inside a program. A program can have many, and a thread that waits for something sleeps until the kernel wakes it.
- **Load**: how busy a machine is. At light load nobody stands in line.
- **Zone**: one or more data centers, buildings full of servers, with their own power. A **region** is a group of zones near one city.
- **Load balancer**: the machine at the entrance. It passes each request to a server that's free.
- **SSD**: a drive without moving parts. **NVMe** is the usual way to connect it. Sizes of memory are counted in powers of two: 1 KiB is 1,024 bytes, 1 MiB is 1,024 KiB.
- **Connection**: an agreement between two computers to exchange data. The data travels in **packets**, pieces of at most about 1,500 bytes.
- **Median**: half of all cases are faster, half are slower. **p99**: 99 of 100 are faster than this, one is slower.

- **Commit**: the moment in which a database promises that a change is kept.

The last column of a table says where a number comes from: **set** means chosen for this example, **calc** means computed on this page, and **typ** means typical, so it varies by product.

| Parameter | Value | Origin |
|---|---|---|
| Server kh1 | an EPYC 9354 processor at 3.7 GHz, so one clock *cycle* takes 0.27 ns. Linux 6.18, NVMe drive, 100 Gbit/s network card | set |
| Answer | 20 posts of 2 KB = 40 KB, through a phone connection of 50 Mbit/s | set |
| Zone call | 0.25 ms: one round trip to a cache or service in the same zone, with the software at both ends. 0.10 ms of it is the wire | set, near the 0.216 to 0.268 ms that Microsoft measured [[1]](#r1) |
| Next zone | round trip 0.6 ms, so a zone call that leaves the zone takes 0.25 - 0.10 + 0.6 = 0.75 ms | set, calc |
| Lia's phone | 23 ms round trip to a load balancer in São Paulo, 23 + 115 = 138 ms to one in Virginia | set |
| Work | 5 ms of one core for the whole request, plus 1.92 ms of waiting for a core and for threads | set |
| João's version | 61 cache reads in a row where Nina's makes 2, still 30 % of the traffic | set |
| Names of 200 people | one query costs its trip and 0.25 ms of work, one query for all 200 its trip and 5.75 ms | set |

<a id="nu-05"></a>
## `NU-05` Path of a Request
<!-- Numbers | From parts to sums | Which stations a request visits, and which ones it waits for -->
Before anybody can cook for Lia, her order passes a door, and the cook sends for ingredients. In Praça these are five stations and six trips.

![Lia's phone, then the load balancer, then Nina's program. From there arrows go to the cache, to the storage server and to the ranking service. The arrows are numbered 1 to 6](./figures/way.svg)
*Figure 5: Each arrow is a question and an answer, and Nina's program waits for all of them in this order.*

1. **Phone to load balancer.** The request arrives at the door of the data center.
2. **Load balancer to Nina's program**, which runs on many servers. This one stands in the next zone.
3. **Program to cache**: "which posts are in Lia's feed?" The answer is a list of 20 numbers. This cache is a server of its own, so it's as far away as the spices from the other town.
4. **Program to cache again**: "give me these 20 posts". That's Nina's one list. 19 come back.
5. **Program to storage server**: "give me the last one". It has all posts, on SSDs.
6. **Program to ranking service**: "in which order would Lia like them?" It calculates and answers.

Then the program builds the answer, and it goes back through the door to the phone. The data that all this needs *inside* a server, in its main memory and its caches, comes on top, in much smaller steps.

<a id="nu-06"></a>
## `NU-06` Latency Table
<!-- Numbers |  | What one step costs at every distance, and who owns the number -->
From the salt to the farthest ship lies a factor of 185 million. Nobody has a feeling for that, so learn it as a ladder. Its steps are about 1 ns, 100 ns, 5 µs, 100 µs, 1 ms and 100 ms.

![Eleven waits, drawn twice. On a log axis all of them can be seen, from 1.1 ns to 200 ms. True to scale only the last four can be seen, and the hard disk is a thin line](./figures/ladder.svg)
*Figure 6: On the left, each grid line to the right stands for ten times as long: 1, 10, 100, 1,000. That's called a log axis. On the right are the same numbers true to scale, and seven of eleven disappear. Values from the table below.*

| Step (kh1, unless another place is named) | Time | Cycles | If the salt took 1 s | What to do with it | Owner |
|---|---:|---:|---:|---|---|
| L1 cache hit, the nearest memory | 1.1 ns | 4 | 1 s | ignore it | [HP-01.16](../../../hardware-silicon/memory-hierarchy/cpu-caches/README.md) |
| Mispredicted branch: the processor guessed an `if` wrong | 3.5 ns | 13 | 3.3 s | counts only in inner loops | [HP-01.09](../../../hardware-silicon/cpu-execution/branch-prediction/README.md) |
| L2 cache hit | 3.8 ns | 14 | 3.5 s | keep hot data under 1 MiB | HP-01.16 |
| L3 cache hit | 13.5 ns | 50 | 13 s | share data inside one die, a piece of the chip | HP-01.16 |
| Random read from main memory (DRAM) | 100 ns | 370 | 1.5 min | count the misses of a data structure | HP-01.16 |
| System call: a program asks the operating system | 200 ns | 740 | 3 min | ask for many bytes at once | [HP-02.18](../../../operating-systems-virtualization/processes-scheduling/system-calls/README.md) |
| Minor page fault: a program touches new memory for the first time, and the kernel has to assign it | 0.5 µs | 1,850 | 8 min | touch big memory before you need it | [HP-02.24](../../../operating-systems-virtualization/memory-management/virtual-memory-paging/README.md) |
| Interrupt to another core | 1 µs | 3,700 | 15 min | unmap memory rarely, in big pieces | [HP-02.25](../../../operating-systems-virtualization/memory-management/page-tables-the-tlb/README.md) |
| Switch between threads | 1 to 2 µs | 3,700 to 7,400 | 15 to 31 min | don't use a thread per tiny task | [HP-02.20](../../../operating-systems-virtualization/processes-scheduling/context-switching/README.md) |
| Waking a sleeping thread | 5 µs | 18,500 | 1.3 h | each blocking call pays it | [HP-05.83](../../../low-level-design/synchronization-primitives/mutex/README.md) |
| `fsync` ("is it really stored?"), drive with power-loss protection | 20 to 50 µs | 74,000 to 185,000 | 5 to 13 h | one per commit is affordable | [HP-02.36](../../../operating-systems-virtualization/input-output/fsync-write-durability/README.md) |
| 4 KiB from an NVMe SSD | 80 µs | 296,000 | 21 h | faster than any cache behind a network | [HP-01.42](../../../hardware-silicon/storage-hardware/nvme-queue-depth/README.md) |
| Zone call | 0.25 ms | 925,000 | 2.7 days | count them, one by one | this page (**set**) |
| Round trip to the next zone | 0.6 ms | 2.2 M | 6.4 days | the price of surviving a building | [Quorums](../../../distributed-systems/replication-mechanics/quorums/README.md) (**set**) |
| Flush of a network disk, median | 0.9 ms | 3.3 M | 9.6 days | share it: [Group Commit](../../../data-storage/read-vs-write-trade-offs/group-commit/README.md) | [Quorums](../../../distributed-systems/replication-mechanics/quorums/README.md) (**set**) |
| `fsync`, drive without protection | 3 to 6 ms | 11 M to 22 M | 32 to 64 days | group commits, or buy the other drive | HP-02.36 |
| Hard disk, seek plus half a turn | about 8 ms | 30 M | 86 days | only read it in long runs | [HP-01.39](../../../hardware-silicon/storage-hardware/hard-disks/README.md) (**typ**) |
| Flush of a network disk, 1 in 100 | 12 ms | 44 M | 128 days | set timeouts from this row, not from the median | [Quorums](../../../distributed-systems/replication-mechanics/quorums/README.md) (**set**) |
| Lia's phone to São Paulo | 23 ms | 85 M | 8 months | the part that stays, also with a server nearby | this page (**set**) |
| Virginia to Frankfurt | 90 ms | 333 M | 2.6 years | once per user action, never in a loop | [Geo-Replication](../../../distributed-systems/replication-mechanics/geo-replication/README.md) (**set**) |
| Virginia to São Paulo | 115 ms | 426 M | 3.4 years | serve people from their own continent | [Geo-Replication](../../../distributed-systems/replication-mechanics/geo-replication/README.md) (**set**) |
| Frankfurt to São Paulo | 200 ms | 740 M | 5.9 years | copy data ahead of time | [Geo-Replication](../../../distributed-systems/replication-mechanics/geo-replication/README.md) (**set**) |
| *A person feels no delay* | 100 ms | 370 M | 2.9 years | the budget for all rows above | Nielsen [[2]](#r2) |

The hardware rows are **typ** for a server of 2022 to 2026, and their owner has the sources. All network rows are round trips. Cycles and the human scale are **calc**. One row by hand: 80 µs / 0.27 ns = 296,000 cycles, and 296,000 / 4 cycles per L1 hit = 74,000 s = 20.6 h.

- **A cache behind a network is slower than a drive in the same server**: 0.25 ms against 0.08 ms. A remote cache saves the work of a database and a trip to a busy machine. It doesn't beat an SSD that sits in the server.
- **The table shows a light load.** Every row is a step without a queue in front of it. At 90 % load the queue costs more than the step: [Queueing & Utilization](../../../reliability-performance/performance-laws/queueing-utilization/README.md).

<a id="nu-07"></a>
## `NU-07` Request Latency Budget
<!-- Numbers |  | Where the 153 ms of Lia's feed go, and what each repair would save -->
Lia waits for a sum. Every part of it is one of four things: a **trip** (somebody else has it), **work** (a core calculates), a **queue** (the core or the line is busy) or a **transfer** (many bytes need time to pass). Write down every part in order, add them, and compare the sum with the clock.

Praça began with servers in Virginia only. Then it opened a second kitchen in São Paulo:

| # | Step of Lia's feed | Kind | Servers in Virginia | Share | Servers in São Paulo | Share |
|---:|---|---|---:|---:|---:|---:|
| 1 | Phone to the load balancer and back | trip | 138.00 ms | 90.2 % | 23.00 ms | 60.5 % |
| 2 | Load balancer to a server in the next zone | trip | 0.60 ms | 0.4 % | 0.60 ms | 1.6 % |
| 3 | Cache: her list of post numbers | trip | 0.25 ms | 0.2 % | 0.25 ms | 0.7 % |
| 4 | Cache: 20 posts in one question | trip | 0.25 ms | 0.2 % | 0.25 ms | 0.7 % |
| 5 | Storage server, for the post that wasn't cached | trip | 0.25 ms | 0.2 % | 0.25 ms | 0.7 % |
| 6 | Its read from the SSD | drive | 0.08 ms | 0.1 % | 0.08 ms | 0.2 % |
| 7 | Ranking service | trip | 0.25 ms | 0.2 % | 0.25 ms | 0.7 % |
| 8 | Ranking 20 posts | work | 1.50 ms | 1.0 % | 1.50 ms | 3.9 % |
| 9 | Waiting for a free core and for threads to wake | queue | 1.92 ms | 1.3 % | 1.92 ms | 5.1 % |
| 10 | Building the answer | work | 3.50 ms | 2.3 % | 3.50 ms | 9.2 % |
| 11 | 40 KB through 50 Mbit/s | transfer | 6.40 ms | 4.2 % | 6.40 ms | 16.8 % |
| | **Sum** | | **153.00 ms** | | **38.00 ms** | |

By hand: 40,000 bytes × 8 / 50 Mbit/s = 6.4 ms. Rows 2 to 10 are the time in the server: 8.6 ms. All rows are **set** or **calc**, and [feed.py](feed.py) adds them.

![Four columns. Servers in Virginia: 153 ms, of which 115 are the ocean. Half the work: about 150 ms. Servers in São Paulo: 38 ms. With a compressed answer as well: 33.2 ms](./figures/shares.svg)
*Figure 7: Halving the work of the server can hardly be seen. Removing the ocean can. Computed by feed.py.*

After the move the way is still the largest part, but it's mostly the phone network, and Praça can't move that. What can Praça still change?

| Idea, with servers in São Paulo | Saves | New total (**calc**) |
|---|---:|---:|
| Rewrite the server, half the work (rows 8 and 10) | 2.5 ms | 35.5 ms |
| A cache with zero latency (rows 3 and 4) | 0.5 ms | 37.5 ms |
| Compress the answer to a quarter (row 11) | 4.8 ms | 33.2 ms |

- **Start at the largest row, not at the one you own.** The server team could work for a year on rows 3 to 7 and win at most 1.08 ms.
- **If the sum doesn't match the clock, a wait is missing**, and that's usually the interesting one. Row 9 was found that way: the other ten gave 36.08 ms, and the phone said 38.
- **Averages add up, percentiles don't.** The table is one request. The p99 of the total isn't the sum of eleven p99s, because the slow moments rarely meet.

<a id="rt-08"></a>
## `RT-08` Batching
<!-- Removing Trips | One list | What twenty single questions cost at every distance -->
João's program asks once per spice. On a laptop nobody notices, because the database runs on the same machine. In production every pass of the loop pays a trip.

Praça's page of followers needs the names of 200 people. One query costs a trip of 0.25 ms and 0.25 ms of work. One query for all 200 costs the same trip and 5.75 ms of work (**set**).

| How the 200 names are asked for | Trips in a row | Same zone | Next zone | Virginia to Frankfurt |
|---|---:|---:|---:|---:|
| One after the other | 200 | 100 ms | 200 ms | 18.05 s |
| 10 connections with 20 queries each | 20 | 10 ms | 20 ms | 1.81 s |
| *Pipelined*: all 200 sent on one connection without waiting | 1 | 50.25 ms | 50.75 ms | 140 ms |
| One query with 200 keys | 1 | 6 ms | 6.5 ms | 95.75 ms |

By hand, next zone: 200 × (0.75 + 0.25) = 200 ms. Between the regions the trip is 90 ms: 200 × 90.25 = 18,050 ms (**calc**).

```sql
SELECT name FROM accounts WHERE id = $1;            -- João: 200 times
SELECT id, name FROM accounts WHERE id = ANY($1);   -- Nina: once, with a list of 200 numbers
```

- **Two savings are mixed here.** One query saves 199 trips (49.75 ms), and it also saves work: 29 µs per row instead of 250, because the database reads and plans the query only once.
- **The code stays the same, the distance doesn't.** The same loop goes from 100 ms to 18 s when the database moves. [GitHub](#rc-21) lived through the public version of that.
- **How to find it**: count queries per request, not only their duration. Every one of the 200 is fast, so no list of slow queries shows them. The usual cause is a library that loads related rows one by one: [N+1 Queries](../../../data-storage/query-performance/n-plus-1-queries/README.md).

**An evening at Praça** (invented). To save money, a team moves the cache into one zone. Two of three servers now read from another zone, 0.75 ms instead of 0.25. The plan said "half a millisecond, nobody will notice".

| Version of the feed code | Cache reads in a row | Time in the server | After the move (**calc**) |
|---|---:|---:|---:|
| Nina's: the list, then 20 posts in one read | 2 | 8.6 ms | 9.6 ms |
| João's, still 30 % of the traffic: the list, then post, author and likes for each of 20 posts | 61 | 23.35 ms | 53.85 ms |

By hand: João's version replaces one read of 0.25 ms by 60, so 8.6 - 0.25 + 15 = 23.35 ms, and 61 × 0.5 ms are added. Half a millisecond was right per read and wrong per request. The question before a move is "how many trips in a row?".

<a id="rt-09"></a>
## `RT-09` Serial vs Parallel Calls
<!-- Removing Trips |  | When waits add up, and when only the slowest one counts -->
João could also send twenty helpers at once. Then he waits for the slowest helper, not for all of them one after the other. That works only if no helper needs what another one brings.

A later version of the feed (**set**) asks five services that don't need each other, after the list has arrived:

![Above, five calls in a row after the list: 6.75 ms. Below, the same five calls start together and end after 3.25 ms, when the slowest one, ads, is done](./figures/parallel.svg)
*Figure 8: Side by side the request takes as long as the list plus the slowest call. The other four are free.*

| | In a row | Side by side (**calc**) |
|---|---:|---:|
| Five calls: 0.6 + 0.8 + 3.0 + 1.6 + 0.5 ms | 6.5 ms | 3.0 ms |
| With the list of 0.25 ms before them | 6.75 ms | 3.25 ms |
| `ads` made twice as fast | 5.25 ms | 1.85 ms, now `stories` decides |
| `likes` made twice as fast | 6.35 ms | 3.25 ms, nothing gained |
| Connections in use at once | 1 | 5 |

- **The critical path** is the longest chain of calls that wait for each other. Only work on that path shortens the request. Here it's the list, then ads.
- **The chance of a slow answer is the same in both.** If each call is slow once in 100 times, a request meets at least one slow call in 1 - 0.99⁵ = 4.9 % of cases, in a row or side by side. The number of calls raises it: 18 % with 20, 46 % with João's 61, 63 % with 100.
- **What breaks**: 5 calls at once need 5 connections and reach 5 services in the same moment. A pool of connections that was sized for calls in a row becomes the new queue.
- **`Decision`**: give `ads` a deadline of 5 ms and an empty answer after it. On its worst day the block then costs 5 ms and not a second.

<a id="rt-10"></a>
## `RT-10` Caching & Moving Closer
<!-- Removing Trips |  | Which cure fits which wait, and what each one costs -->
Nina has four cures: a jar next to the pan, one list, helpers, and a kitchen in Lia's town. Each removes another kind of wait, and each has a price.

| What the budget shows | Cure | What it does to Lia's feed (**calc**) | The price |
|---|---|---|---|
| Many short trips in a row | batching, one question for all | João's 61 reads become 2: 14.75 ms less | the code has to know everything it needs before it asks |
| Trips that don't need each other | parallel calls | 6.75 becomes 3.25 ms | more connections, more load in the same moment |
| The same answer again and again | a [cache](../../caching-strategies/cache-aside/README.md) in the server's own memory | 0.25 ms becomes about 100 ns per main-memory read | copies get old, and each server has its own |
| One long trip | a region near the user | 153 becomes 38 ms | a second set of servers, and data that has to be copied between them |
| Large answers | compression, smaller pictures | 6.4 becomes 1.6 ms | work for both sides |
| Work | better code | 5 becomes 2.5 ms | time of engineers |

- **Moving closer is easy for reading and hard for writing.** A copy of the posts can lie in ten regions. But if two people change the same thing in two regions, somebody has to decide, and that costs the long trip again. [Regions & Availability Zones](../../../cloud/cloud-models/regions-availability-zones/README.md) starts there.
- **The order**: start with the largest row. For João that's the 61 trips, so remove them. For Lia, whose request already runs Nina's code, it's the distance: move closer (115 ms), then compress (4.8 ms), then speed up the work (2.5 ms). Removing her last two cache trips would win 0.5 ms.

<a id="rt-11"></a>
## `RT-11` TCP, TLS & DNS Handshakes
<!-- Removing Trips |  | How many trips happen before the first byte of the request -->
Before Lia and Nina exchange letters, they exchange greetings: "are you there?", "is it really you?". A new connection pays them in round trips: one for TCP, which sets up the connection, and one for TLS 1.3, which encrypts it [[3]](#r3). Then the request itself takes one. However fast the server is, the trips stay.

| Distance | Request on an open connection | On a new one: 3 trips (**calc**) |
|---|---:|---:|
| Zone call | 0.25 ms | 0.75 ms |
| Next zone | 0.6 ms | 1.8 ms |
| Lia's phone to São Paulo | 23 ms | 69 ms |
| Lia's phone to Virginia | 138 ms | 414 ms |

**Lia opens the app for the first time today.** Two more trips come for TCP and TLS. And a new connection doesn't know yet how much the road can carry, so it starts carefully: it may send only 10 packets at first [[4]](#r4), then 20 in the next round. Her 40 KB are 28 packets of 1,448 bytes, so that's one more trip. With servers in São Paulo: 38 + 3 × 23 = 107 ms. In Virginia: 153 + 3 × 138 = 567 ms. The first is just past what a person feels, the second is half a second of white screen. And if the phone doesn't know the server's address yet, it first asks a *name server*, a kind of phone book that turns a name like `example.com` into an address. That's one more trip.

**A doorman near Lia.** A small server 8 ms from her phone can do the greetings and keep an open line to São Paulo. On an open connection it saves nothing, because the way is still 23 ms long. On a cold one the three extra trips go only to the doorman: 38 + 3 × 8 = 62 ms instead of 107 (**set**, **calc**). Companies that rent out such servers are called [Content Delivery Networks (CDNs)](../../../networking/proxies-cdns/content-delivery-networks/README.md).

That's also why programs don't hang up after a request. They keep a few connections open in a *pool*, and each new request borrows one that has its greetings behind it. The trips are counted in [Three-Way Handshake](../../../networking/tcp/three-way-handshake/README.md) and [TLS & HTTPS](../../../security/cryptography-in-practice/tls-https/README.md), the growing number of packets in [Congestion Control](../../../networking/tcp/congestion-control/README.md), names in [DNS Resolution](../../../networking/dns/dns-resolution/README.md).

<a id="rt-12"></a>
## `RT-12` Measuring Latency (ping, perf, fio)
<!-- Removing Trips |  | Which tool shows which step, on the machine you have -->
Measure one step at a time, at light load, and write down the median and the p99. These are the usual tools on Linux:

| Step | Command | Read | Trap |
|---|---|---|---|
| Round trip | `ping -c 100 -i 0.2 HOST` | `rtt min/avg/max/mdev` | shows neither TCP nor the application |
| Handshake and first byte | `curl -so /dev/null -w '%{time_connect} %{time_appconnect} %{time_starttransfer}\n' URL` | seconds since the start, so subtract | the first call includes the name lookup |
| Waking a thread | `perf bench sched pipe` | `usecs/op`, two switches each | on one core or on two gives different numbers |
| 4 KiB from the drive | `fio --name=r --filename=F --size=4G --rw=randread --bs=4k --iodepth=1 --direct=1 --runtime=30 --time_based` | `clat percentiles` | without `--direct=1` you measure memory |
| Flush | the same with `--rw=write --fdatasync=1` | `sync percentiles` | a file in `tmpfs`, which lives in memory, answers in no time |

Compare with the [ladder](#nu-06) before you believe a result. For a read of 4 KiB, 80 µs (**typ**) is a drive, 0.5 µs is memory, and 1 ms is a network disk or a queue. One read at a time with 80 µs each gives 1 / 80 µs = 12,500 reads/s (**calc**). If `fio` reports 200,000 at `--iodepth=1`, it has measured memory. The commands didn't run for this page, so check their options against the manual of your version.

Now the waits have numbers. Why does each step cost what it costs, and why have some of them stood still for twenty years?

# Level 3: Under the hood
Lia's 153 ms in slow motion, then each kind of wait down to its cause: a wire in a memory chip, a sleeping thread, light in glass.

<a id="sm-13"></a>
## `SM-13` Feed Open in Slow Motion
<!-- Inside a Wait | In slow motion | What happens at which millisecond between Lia's touch and the last byte -->
This is the letter across the ocean again, now with milliseconds. The two sea voyages are 69 ms each, Nina's three months are the 8.6 ms between them, and the second kitchen will remove 115 of the 138 ms.

![Slow motion in eleven steps. Lia's request leaves the phone, arrives in Virginia at 69.0 ms, visits a cache, a storage server and a ranking service, leaves at 77.6 ms, and its last byte is on the phone at 153.0 ms](./figures/feed.svg)
*Figure 9: For 138 of 153 ms the request is on its way, and no server of Praça can do anything about it. Times from the budget of Level 2, computed by feed.py.*

| ms | What happens | This took | In Nina's story |
|---:|---|---:|---|
| 0 | Lia touches the screen | | she writes the letter |
| 69.00 | the request reaches the load balancer in Virginia | 69.00 | two years at sea |
| 69.30 | a server in the next zone has it | 0.30 | the letter reaches the kitchen |
| 69.80 | two questions to the cache: the list, then 20 posts. One is missing | 0.50 | one list for twenty spices |
| 70.13 | the storage server reads the last post from its SSD and answers | 0.33 | the missing fish, brought tomorrow |
| 71.88 | the ranking service has put the posts in order | 1.75 | the spices are sorted by the order of the recipe |
| 73.80 | the server has waited for a free core and for its threads | 1.92 | the stove is busy |
| 77.30 | the answer is built | 3.50 | she cooks |
| 77.60 | it leaves through the load balancer | 0.30 | the jar goes to the harbor |
| 146.60 | its first byte is on the phone | 69.00 | two years at sea |
| 153.00 | its last byte is there | 6.40 | the crates are unloaded |

The table assumes that both directions take the same time, 138 / 2 = 69 ms, and that the network is quiet (**set**, **calc**). In São Paulo the same steps happen from 11.5 to 20.1 ms, and the last byte arrives at 38.0 ms.

- **Two clocks tell two stories.** The server's own log says "8.0 ms" for this request, from 69.3 to 77.3. It's right, and it doesn't contain 95 % of Lia's wait. Measure at the phone as well.
- **The queue is the only row that moves by itself.** All the others are about the same at three in the morning and in the evening. Row 1.92 ms grows with the load, first slowly and then without a limit.

<a id="sm-14"></a>
## `SM-14` Cache Lines & DRAM
<!-- Inside a Wait |  | Why the salt takes 1 ns and the cellar 100 -->
The salt is near because there's little of it. A memory that answers in four cycles has to be small and close to the core, so a processor has several: each one is larger, farther away and slower. The program [stairs.c](stairs.c) shows them. It walks through data in random order, one step after the other, and makes the data larger each time.

![A staircase. Up to 128 KiB a step takes 1.6 ns, up to 8 MiB 7 to 10 ns, then it climbs to 131 ns at 256 MiB](./figures/stairs.svg)
*Figure 10: The program is the same at every point. Only the amount of data grows, until it no longer fits next to the pan. Measured on an Apple M1 Max with stairs.c.*

| Data | One step | What holds it on this machine |
|---:|---:|---|
| 16 to 128 KiB | 1.6 ns | L1, 128 KiB. At 2.44 GHz that's 4 cycles |
| 256 KiB to 8 MiB | 7 to 10 ns | L2, 12 MiB |
| 16 to 32 MiB | 41 to 57 ns | partly a last cache that the whole chip shares |
| 64 to 256 MiB | 115 to 131 ns | main memory |

kh1 has other sizes and a faster clock, and the same shape: 1.1, 3.8, 13.5 and 100 ns. Two causes make the last stair so high:

- **DRAM is slow at its start.** A bit is a tiny charge in a capacitor. To read it, the chip connects a whole row of cells to long wires, waits until an amplifier has decided between 0 and 1, and only then picks the 64 bytes. The steps are in [DRAM Banks & Refresh](../../../hardware-silicon/memory-hierarchy/dram-banks-refresh/README.md).
- **The address has to be translated.** This processor remembers 3,072 pages of 16 KiB, so 48 MiB. Beyond that a random step needs an extra look into the page tables.

**One list, also here.** If the addresses are known early, the core asks for many lines at once, and the waits overlap. The same 256 MiB, walked by several independent chains at the same time:

| Chains side by side | 1 | 2 | 4 | 8 | 16 |
|---|---:|---:|---:|---:|---:|
| Time per line | 131 ns | 65.6 ns | 33.4 ns | 17.0 ns | 9.1 ns |

Each single step still takes about 130 ns. But 16 helpers are on their way, so a line arrives every 9 ns: 131 / 16 = 8.2 by hand, 9.1 measured. That's why a program that follows pointers, where each address is written in the line before, is João, and an array is Nina.

| Work of Praça's server on kh1 | Misses in a row | Time (**calc**) |
|---|---:|---:|
| Read 20 posts that lie in 20 places | 20 | 2 µs |
| Look up 200 accounts in a hash map, 2 misses each | 400 | 40 µs |
| Walk a [linked list](../../../data-structures-algorithms/linear-structures/linked-lists/README.md) of 50,000 entries | 50,000 | 5 ms, as much as all the work of the request |

<a id="sm-15"></a>
## `SM-15` System Calls, Page Cache & fsync
<!-- Inside a Wait |  | What it costs to ask the kernel, and to be sure that the data stays -->
A program may not touch the drive itself. It asks the *kernel*, the core of the operating system, and that question is a *system call*. The kernel keeps copies of file pages in free memory, the *page cache*. So a read is cheap if the page is there, and 170 times dearer if the drive has to answer. A write is cheap until you ask for certainty.

| Step | Kernel's part | Memory or drive | Together (**calc**) |
|---|---:|---:|---:|
| Read 4 KiB, page is in the page cache | 0.2 µs call | about 0.3 µs copy (**typ**) | 0.5 µs |
| Read 4 KiB, page is on NVMe | 0.2 µs call + 5 µs wake | 80 µs | 85 µs |
| Write 4 KiB, no flush | 0.2 µs call | about 0.3 µs copy | 0.5 µs, lost in a power cut |
| Write 4 KiB and `fsync`, protected drive | 2 calls = 0.4 µs + 5 µs wake | 20 to 50 µs | 25 to 55 µs |
| The same, drive without protection | 0.4 µs + 5 µs wake | 3 to 6 ms, the file system's journal is written too | 3 to 6 ms |

- **What the protection is**: capacitors that keep the drive alive long enough to empty its own memory. With them it may answer before the flash is written. The kernel's side is in [Page Cache](../../../operating-systems-virtualization/input-output/page-cache/README.md) and [fsync & Write Durability](../../../operating-systems-virtualization/input-output/fsync-write-durability/README.md).
- **Without protection, the drive and the call decide.** A Samsung 990 Pro took 5.6 ms for 8 KiB and `fsync` on XFS, and 1.6 ms for `fdatasync` over blocks that already existed, because the journal isn't written then [[12]](#r12). On ext4 another test measured 3.0 and 2.8 ms [[13]](#r13). Test your own drive with `pg_test_fsync`.

[latency.c](latency.c) measures these steps on a Mac (Apple M1 Max, run alone):

```text
operation                             median ns       p99 ns   expected
DRAM, random line in 256 MiB                132          176   131 (HP-01.16)
system call, getppid()                      145          153   about 100 to 200
pipe round trip, 2 thread wakes            4334        13250   2 x 5,000
TCP round trip on loopback                22458        71917   20,000 to 50,000
write 4 KiB + fsync()                     45083        88917   less than a flush
write 4 KiB + F_FULLFSYNC               4386125      8381917   1,000,000 to 5,000,000
```

- **`fsync()` on macOS doesn't make the drive empty its cache.** Apple's manual says that the data reaches the drive, which may write it "for quite some time" later, and names `F_FULLFSYNC` for the real flush [[11]](#r11). The honest version takes 97 times longer: 4.39 ms against 45 µs. A database benchmark on a laptop that commits in 50 µs has measured the wrong call.
- **A wake took 2.2 µs, not 5.** The partner thread had slept for microseconds only, so its core was still awake. After a long sleep it's slower, which the 13 µs at the p99 hint at.
- **Loopback TCP, a call that never leaves the computer, takes 5 times as long as the pipe.** No cable is involved. It's the network software, twice in each direction, and it's a tenth of a zone call.

<a id="sm-16"></a>
## `SM-16` Data Center Round Trips
<!-- Inside a Wait |  | What rack, building and zone add to a call, and what the mean hides -->
Inside a building the road hardly matters: 100 m of glass take 0.5 µs one way. The time goes into packing and unpacking, so into the network software at both ends, two threads that have to wake, and the queues in between. Between zones the kilometers begin to count.

| Path | Round trip | Origin |
|---|---:|---|
| Same group of racks, median | 216 µs | measured at Microsoft with small TCP probes [[1]](#r1) |
| Across the data center, median | 268 µs | the same [[1]](#r1) |
| Across the data center, 1 probe in 100 | 1,340 µs | the same [[1]](#r1) |
| Zone call of this archive | 250 µs | **set** |
| Round trip to the next zone | 600 µs | **set** |

Leaving the group of racks added 52 µs at the median. The other 216 were there already. For the zones the length of the glass sets a limit: 600 µs / 2 / 5 µs per km = 60 km at most (**calc**), if equipment took no time.

**What one number hides.** If you ask João how long a parcel takes, he gives you one number. Here are 20,000 calls over loopback, one after the other, on a quiet machine. The mean is 19.5 µs, the median 18.5, and the slowest call took 112.

![A falling curve. Half of the calls are slower than 18.5 microseconds, 1 in 100 is slower than 32.9, and 1 in 1,000 slower than 55.6. A dashed line marks the mean at 19.5](./figures/tail.svg)
*Figure 11: The mean stands near the fast end and says nothing about the long tail to the right. Measured on an Apple M1 Max with stairs.c.*

- **The tail is where the users are.** João's version of the feed makes 61 calls. At 1 slow call in 100, 46 % of his requests meet at least one ([Serial vs Parallel Calls](#rt-09)). The p99 of a call has become nearly the median of a page.
- **Set timeouts from the tail.** Microsoft's p99 is 5 times its median, on ordinary days. A timeout at twice the median would cut off healthy calls. More in [Tail Latency](../../../reliability-performance/performance-laws/tail-latency/README.md).

<a id="sm-17"></a>
## `SM-17` Speed of Light in Glass
<!-- Inside a Wait |  | Why an ordinary cable from São Paulo to Virginia can't beat 77 ms -->
A message across the ocean is a flash of light in a thread of glass. Glass slows light down: the usual fiber has an index of 1.4682, so light travels at 299,792 / 1.4682 = 204,190 km/s [[17]](#r17). That's 4.9 µs per km, and this page calculates with 5. In ordinary fiber no product gets below that.

![Thirteen pairs of cities as dots above a rising red line, which is light in glass. Virginia to São Paulo lies at 7,664 km and 117 ms, where the line has 77](./figures/glass.svg)
*Figure 12: No dot lies below the line. How far above it lies shows how much of a detour the cables take. Medians of Microsoft's network in July 2026 [[16]](#r16), distances computed by feed.py.*

| Route | Great circle | Floor (**calc**) | Measured in Azure [[16]](#r16) | Measured / floor | This page (**set**) |
|---|---:|---:|---:|---:|---:|
| Virginia to California | 3,851 km | 39 ms | 69 ms | 1.8 | |
| Virginia to Frankfurt | 6,549 km | 65 ms | 94 ms | 1.4 | 90 ms |
| Virginia to São Paulo | 7,664 km | 77 ms | 117 ms | 1.5 | 115 ms |
| Frankfurt to São Paulo | 9,829 km | 98 ms | 197 ms | 2.0 | 200 ms |
| Sydney to California | 11,960 km | 120 ms | 140 ms | 1.2 | |
| Sydney to São Paulo | 13,357 km | 134 ms | 295 ms | 2.2 | |

By hand: 7,664 km × 2 × 5 µs = 76,640 µs = 77 ms. The *great circle* is the shortest way on the globe. The distances are between cities, because the exact places of the data centers aren't published, so the ratios are good to about a tenth.

- **What money can buy** is the part above the line: a straighter cable. For Virginia to São Paulo that's 38 ms at most. For the other 77 the data has to be closer.
- **Light without glass** is a third faster on the way: 2 × 7,664 km / 299,792 km/s = 51 ms instead of 77 (**calc**). *Hollow-core fiber* guides light through air, and Microsoft gives its light as 47 % faster than in glass [[22]](#r22). Radio links and lasers between satellites get below the red line too. They exist on few routes, so plan with glass.
- **Detours decide more than distance.** Sydney to California is 90 % as far as Sydney to São Paulo and takes less than half the time. The likely cause is that one route has direct cables and the other goes around by North America (**typ**, Microsoft doesn't publish the paths).

<a id="sm-18"></a>
## `SM-18` ICMP Echo Packet
<!-- Inside a Wait |  | How a ping measures a round trip without remembering anything -->
`ping` measures like somebody who writes the date on the letter itself: "sent on Monday". The other side sends the same letter back, and whoever opens it compares the date with the calendar. [echo.py](echo.py) does that by hand. This is its real output for a ping to the same computer:

```text
sent 00 0800 b2e7 1a2b 0003 0000 0000 6b2b 038d
     16 0000 0000 000b fd53 1011 1213 1415 1617
     32 1819 1a1b 1c1d 1e1f 2021 2223 2425 2627
     48 2829 2a2b 2c2d 2e2f 3031 3233 3435 3637
got  00 0000 bae7 1a2b 0003 0000 0000 6b2b 038d
     16 0000 0000 000b fd53 1011 1213 1415 1617
     32 1819 1a1b 1c1d 1e1f 2021 2223 2425 2627
     48 2829 2a2b 2c2d 2e2f 3031 3233 3435 3637
time in the packet 1797981069.785747, clock now 1797981069.785822
64 bytes from 127.0.0.1: icmp_seq=3 time=0.075 ms
```

Two characters are one byte, written in *hex*, the counting system with 16 digits from 0 to f. The number at the start of each line counts the bytes.

![The answer in rows of 8 bytes: type 0, code 0, checksum bae7, identifier 1a2b, sequence 3, then 8 bytes of seconds, 8 bytes of microseconds, and the filling](./figures/ping.svg)
*Figure 13: The time of departure travels inside the packet. Bytes from the run above.*

| Bytes | Value | Meaning [[20]](#r20) |
|---|---|---|
| 0 | `08`, then `00` | type: 8 is the question, 0 is the answer |
| 1 | `00` | code, always 0 here |
| 2 to 3 | `b2e7`, then `bae7` | checksum over the whole message. The type fell by 8, so the inverted sum rose by `0800` |
| 4 to 5 | `1a2b` | identifier: which `ping` on this computer asked |
| 6 to 7 | `0003` | sequence number: the third question. A gap in these numbers is a lost packet |
| 8 to 15 | `6b2b038d` = 1,797,981,069 | seconds since 1970 |
| 16 to 23 | `0bfd53` = 785,747 | microseconds |
| 24 to 63 | `10` to `37` | filling, so that the message has 64 bytes |

By hand: 785,822 - 785,747 = 75 µs. The other side has to return the data unchanged [[20]](#r20), so `ping` needs no list of open questions. The Linux version does the same in C, in `ping4_send_probe` of iputils [[19]](#r19):

```c
gettimeofday(&tmp_tv, NULL);
memcpy(icp + 1, &tmp_tv, sizeof(tmp_tv));   /* right behind the 8-byte header */
```

- **It measures the road and not the kitchen.** The kernel of the other machine answers, and no program there wakes up. A server whose program hangs still answers a `ping`.
- **The 75 µs are more than the 18.5 µs of the loopback test**, because this is a single question from a Python program after a pause, and the other is the median of 20,000 calls in C.

<a id="tw-19"></a>
## `TW-19` Classic Latency Table, Revised
<!-- Twenty Years | The table everyone quotes | Who wrote which number, what fell 100 times and what never moved -->
The list that circulates as "Latency Numbers Every Programmer Should Know" is a mix of at least three authors and eleven years. Peter Norvig published five timings for "a typical 1GHz PC in 2001" [[5]](#r5). Jeff Dean showed a longer list in talks at Google, with values that changed from talk to talk [[6]](#r6)[[7]](#r7). A public gist marked "~2012" has two SSD rows that the talk doesn't have [[8]](#r8). Norvig's own page now carries Dean's numbers [[9]](#r9).

| Row | Norvig 2001 [[5]](#r5) | Dean, Stanford class [[6]](#r6) | Dean 2009 [[7]](#r7) | Gist, "~2012" [[8]](#r8) | This page | Change since 2009 |
|---|---:|---:|---:|---:|---:|---|
| L1 hit | 2 ns | 0.5 ns | 0.5 ns | 0.5 ns | 1.1 ns | none, the list was too low |
| Branch mispredict | | 5 ns | 5 ns | 5 ns | 3.5 ns | same |
| L2 hit | | 7 ns | 7 ns | 7 ns | 3.8 ns | about 2 × faster |
| Lock and unlock a mutex | | 100 ns | 25 ns | 25 ns | in [HP-05.83](../../../low-level-design/synchronization-primitives/mutex/README.md) | |
| Main memory | 10 ns | 100 ns | 100 ns | 100 ns | 100 ns | **none** |
| 1 MB from memory, in order | | 250 µs | 250 µs | 250 µs | 27 µs, one core at 37 GB/s | 9 × faster |
| 4 KiB random from SSD | | | | 150 µs | 80 µs | new row |
| 1 MB from SSD, in order | | | | 1 ms | 176 µs at 5.69 GB/s | 114 × faster than the disk row |
| Disk seek | 8 ms | 10 ms | 10 ms | 10 ms | about 8 ms | **none** |
| 1 MB from disk, in order | | 30 ms | 20 ms | 20 ms | SSD: 176 µs | |
| Put 2 KB on the wire | | 20 µs | 20 µs | 1 KB: 10 µs | 0.16 µs at 100 Gbit/s | 125 × faster |
| Round trip in a data center | | 500 µs | 500 µs | 500 µs | 250 µs | 2 × faster |
| California, Netherlands and back | | 150 ms | 150 ms | 150 ms | floor 88 ms | **none** |

By hand: 1 MB / 37 GB/s = 27 µs, and 2,048 × 8 bits / 100 Gbit/s = 0.16 µs (**calc**). The 37 GB/s come from [CPU Caches](../../../hardware-silicon/memory-hierarchy/cpu-caches/README.md), the 5.69 GB/s from the reference drive of [SSD Internals](../../../hardware-silicon/storage-hardware/ssd-internals/README.md).

- **What fell by 10 to 100 times: moving many bytes.** More lanes, more channels, more flash dies next to each other. Width can be bought.
- **What didn't move: waiting for the first byte.** A DRAM cell still has to drive a long wire and be sensed ([DRAM Banks & Refresh](../../../hardware-silicon/memory-hierarchy/dram-banks-refresh/README.md)), an arm still has to move, light keeps its speed.
- **What was already wrong in 2009: L1.** 0.5 ns would be 2 cycles at 4 GHz. Intel's guide for its server processors of 2009 counts 10 cycles for L2 and a penalty of about 6 over L1, so L1 took 4 cycles, as on kh1 today. At about 3 GHz that's 1.3 ns. The same guide gives about 60 ns for a processor's own memory and 100 ns for the memory of its neighbor [[23]](#r23), so 100 ns was the careful value.
- **What changed the designs: one replaced device.** 10 ms became 80 µs because the SSD replaced the disk, 125 times faster for a random read. In 2009 a remote cache (0.5 ms) beat the local disk by 20. Today the local SSD beats the remote cache by 3.
- **How to quote it**: with author and year. "Jeff Dean's numbers of 2012" names a list that he didn't publish that year.

<a id="tw-20"></a>
## `TW-20` Bandwidth vs Latency Trends
<!-- Twenty Years |  | Why a faster line doesn't make a small call faster -->
A wider road doesn't bring one car home sooner. A call takes one round trip plus the time to put its bytes on the line. A faster line shortens only the second part, and for small answers there's nothing left to shorten.

![Three curves, for lines of 1, 10 and 100 Gbit/s. For small answers all three lie flat on 0.25 ms. Each one rises only when the answer is large enough](./figures/width.svg)
*Figure 14: At 40 KB, the size of Lia's feed, a line of 100 Gbit/s wins almost nothing over one of 10. Both axes are logarithmic. Computed by figures/draw.py: 0.25 ms + size × 8 / rate (calc).*

| Answer | 1 Gbit/s | 10 Gbit/s | 100 Gbit/s | From 1 to 100 Gbit/s |
|---|---:|---:|---:|---:|
| 2 KB, one post | 0.27 ms | 0.25 ms | 0.25 ms | 1.1 × |
| 40 KB, one feed | 0.57 ms | 0.28 ms | 0.25 ms | 2.3 × |
| 1 MB, one photo | 8.25 ms | 1.05 ms | 0.33 ms | 25 × |
| 1 GB, one piece of a backup | 8.0 s | 0.80 s | 0.08 s | 100 × |

All rows: 0.25 ms + size × 8 / rate (**calc**). By hand: 40,000 × 8 / 1 Gbit/s = 0.32 ms, plus 0.25 = 0.57 ms. The border lies where both parts are equal, at rate × round trip. For 100 Gbit/s and 0.25 ms that's 3.1 MB. For Lia's phone it's 50 Mbit/s × 23 ms = 144 KB. Above the border the bytes are the larger part, below it the trip. That doesn't make the smaller part worthless: Lia's 40 KB lie below the border, and a phone line twice as fast would still save 3.2 of her 38 ms.

- **Memory went the same way.** In the two decades before 2017 DRAM got 128 times larger and 20 times wider, and its latency fell by a factor of 1.3 [[18]](#r18). Width can be bought by putting more of the same side by side. A shorter wait needs a shorter wire.

<a id="rc-21"></a>
## `RC-21` GitHub, 21 October 2018
<!-- Real Cases | The kitchen that moved away | How programs failed because their healthy databases stood on the other coast -->
**What people saw.** GitHub showed old and inconsistent data for 24 hours and 11 minutes. Notifications to other programs (*[webhooks](../../../apis-backend/push-streaming-styles/webhooks/README.md)*) and the building of websites (GitHub Pages) stood still for most of that time. [[10]](#r10)

**What happened inside.** GitHub's programs ran on the US East Coast, next to the *primary* databases, the ones that accept writes. At 22:52 UTC failing optical equipment was replaced, and the East Coast data center lost its connection to the network hub for 43 seconds. A tool named Orchestrator noticed that the primaries were gone and appointed new ones on the West Coast. That's what it was built for.

![Four rows of bars over 24 hours. The primaries are in the West from 22:52 to 11:12, and for that time each write from the East crosses the country. Copies in the East are hours old until 16:24. Waiting jobs are worked off by 23:03](./figures/github.svg)
*Figure 15: The cable was back after 43 seconds. The databases stayed far away for 12 hours, until the ones in the East were rebuilt. Times from GitHub's report [[10]](#r10).*

| UTC | What happened |
|---|---|
| 21 Oct, 22:52 | connection lost for 43 s, primaries move to the West Coast |
| 22:54 | first alerts |
| 23:19 | webhooks and Pages builds are paused on purpose, to protect the data |
| 22 Oct, 00:41 | backups of several terabytes are on their way back from cloud storage to rebuild the databases in the East |
| 06:51 | the first databases in the East are restored and copy what's new from the West. Pages that write are still slow |
| 11:12 | primaries are in the East again, the site becomes "far more responsive", but dozens of read copies are hours behind |
| 16:24 | the copies have caught up |
| 16:45 | over 5 million webhooks and 80,000 Pages builds are waiting, and GitHub starts to work them off. About 200,000 webhooks had outlived their time limit and were dropped |
| 23:03 | the backlog is done, all green |

**Two causes, one after the other.** The distance made the site slow and partly unusable. GitHub's report calls it "a major contributing factor": the programs in the East were "unable to cope with the additional latency introduced by a cross-country round trip for the majority of their database calls". The way back made the outage long. GitHub couldn't simply switch, because each coast held writes that the other lacked. So the databases in the East were rebuilt from backups, which took hours, and then the read copies had to catch up. That's also where the old data came from.

GitHub didn't publish the length of that round trip. In Azure, Virginia to California takes 69 ms at the median [[16]](#r16). A request with 10 writes in a row, which costs 10 × 0.5 = 5 ms next to its database, then needs about 10 × 69 = 690 ms (**calc**, an example, not GitHub's number).

**What was changed.** GitHub planned to configure Orchestrator so that it no longer moves primaries across regions, and was already working on a design that serves from several data centers at once.

- **The rule that would have helped** is the question from [Batching](#rt-08): how many trips in a row? A second kitchen is only a reserve if the recipe still works from there. Test it before the day comes, by adding the latency on purpose (on Linux: `tc qdisc add dev eth0 root netem delay 69ms`, on a test machine).

In Nina's words: the kitchen was fine, but overnight the cellar had been moved to another country, and the cooks still went down for each onion.

<a id="rc-22"></a>
## `RC-22` Google's Delay Experiment, 2009
<!-- Real Cases |  | What 400 ms cost, measured by slowing down real people on purpose -->
**What people saw**: nothing that they'd have complained about. Google made its search results a little slower for some users, by 50 to 400 ms, and compared them with users who had no delay. [[14]](#r14)

| Where the pause was | Delay | Duration | Searches per person and day |
|---|---:|---|---:|
| Before the page header | 50 ms | 4 weeks | no measurable change |
| Before the page header | 100 ms | 4 weeks | -0.20 % |
| After the page header | 200 ms | 6 weeks | -0.29 % |
| After the page header | 400 ms | 6 weeks | -0.59 % |
| After the first ads | 200 ms | 4 weeks | -0.30 % |

**What happened inside.** The servers simply waited before they went on. Nothing else changed, so the difference between the groups is the effect of the delay alone. And the effect wasn't constant:

![Five bars. With 200 ms people search 0.22 percent less in the first three weeks and 0.36 in the next three. With 400 ms it's 0.44 and 0.74. After the 400 ms were taken away, still 0.21](./figures/google.svg)
*Figure 16: People didn't get used to the delay. They got used to searching less, and kept some of that habit for weeks. Values from Google's report [[14]](#r14).*

**What it means.** The numbers are small and they grow with time. The loss was still 0.21 % on average in the five weeks after the 400 ms had ended. For Google's blog the lesson was to think twice about a feature that makes a page slower if its benefit isn't proven [[15]](#r15). (The blog says 0.76 % where the report says 0.74 %.)

- **What it doesn't say**: how much *your* users would leave. These are people who search on Google, in 2009. A sentence like "100 ms cost 1 % of sales" needs its own experiment, and this is the way to make one: two groups, one delay, several weeks.
- **The rule that goes with it**: a budget with a line for each part ([Request Latency Budget](#nu-07)), so that somebody notices when 100 ms are added. The users won't tell you.

In Nina's words: nobody complained that the jar came a little later. They just ordered less often, and went on doing so when it was fast again.

# Build your own
A program of about 120 lines that measures your own computer, draws its ladder, and then sends João and Nina to a town 23 ms away.

<a id="by-23"></a>
## `BY-23` Ladder of Your Laptop
<!-- Build Your Own | Measure it | How long your own machine takes to ask, to write for certain, and to call a neighbor -->
You need Python 3.9 or later and nothing else. Put all steps into one file, [ladder.py](build/ladder.py), one below the other, and run it after each step with `python3 ladder.py`. The outputs come from an Apple M1 Max. Yours will differ, and that's the point.

**Step 1: a stopwatch.** One measurement is worth nothing, so each job runs thousands of times. The program prints the middle result and the one that only 1 in 100 exceeds.

```python
"""Measure your own computer's ladder of waits. Run: python3 ladder.py   (Python 3.9+, about 5 seconds)"""
# Step 1: time one thing, many times
import os, time

def once(job):
    start = time.perf_counter_ns()
    job()
    return time.perf_counter_ns() - start

def measure(job, times):
    waits = sorted(once(job) for _ in range(times))
    return waits[times // 2], waits[times * 99 // 100]      # the middle one, and 1 in 100

rows = [("do nothing (the stopwatch)", *measure(lambda: None, 20000)),
        ("ask the kernel", *measure(os.getppid, 20000))]
for name, half, slow in rows:
    print(f"{name:28} {half:>12,} ns {slow:>12,} ns")
```

```text
do nothing (the stopwatch)             83 ns          125 ns
ask the kernel                        250 ns          292 ns
```

The first line is the price of measuring: about 80 ns for calling an empty function and reading the clock. So Python can't show the salt. A cache hit of 1 ns disappears in it, which is why this page measures caches in C, with [stairs.c](stairs.c). Python's own part is also in the second line: C needs 145 ns for the same question.

**Step 2: a file, first from memory and then for certain.** `os.pread` reads 4,096 bytes from a file. The kernel still has a copy of them in main memory, the *page cache*, so the drive isn't asked. The last job asks for a real flush: write it, and answer when it's safe.

```python
# Step 2: a file, from memory and then for certain
import sys, tempfile

file = tempfile.TemporaryFile(buffering=0)
page = os.urandom(4096)
file.write(page)

def read_page():
    os.pread(file.fileno(), 4096, 0)

def write_page():
    os.pwrite(file.fileno(), page, 0)

def write_for_certain():
    write_page()
    if sys.platform == "darwin":                            # on a Mac fsync() doesn't empty the drive's memory
        import fcntl
        fcntl.fcntl(file.fileno(), fcntl.F_FULLFSYNC)
    else:
        os.fsync(file.fileno())

def show(name, job, times):
    rows.append((name, *measure(job, times)))
    print(f"{name:28} {rows[-1][1]:>12,} ns {rows[-1][2]:>12,} ns")

show("read 4 KiB, in memory", read_page, 5000)
show("write 4 KiB, no promise", write_page, 5000)
show("write 4 KiB for certain", write_for_certain, 200)
```

```text
read 4 KiB, in memory                 833 ns          916 ns
write 4 KiB, no promise             1,542 ns        1,833 ns
write 4 KiB for certain         4,127,166 ns    6,699,334 ns
```

Writing takes 1.5 µs. Writing with a promise takes 4.1 ms, 2,700 times as long, and that's no fault of Python: `latency.c` measured 4.4 ms.

**Step 3: another program on the same computer.** Two programs talk through a *socket*, a kind of telephone: one side listens for calls, the other side dials. Here the listener is an echo server, which sends back every line that it gets. The first job asks it and waits for the answer. `TCP_NODELAY` means "send at once, don't collect". You can type the setup without understanding each line. The second starts a new program that does nothing, and waits until it has ended.

```python
# Step 3: another program on the same computer
import socket, subprocess, threading

def serve(listener, answer):                                # one thread per connection
    while True:
        conn = listener.accept()[0]
        conn.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        threading.Thread(target=answer, args=(conn,), daemon=True).start()

def start(answer):
    listener = socket.create_server(("127.0.0.1", 0), backlog=64)
    threading.Thread(target=serve, args=(listener, answer), daemon=True).start()
    return listener.getsockname()

def connect(address):
    conn = socket.create_connection(address)
    conn.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    return conn, conn.makefile("rb")

def echo(conn):
    for line in conn.makefile("rb"):
        conn.sendall(line)

near, near_answers = connect(start(echo))

def ask_neighbor():
    near.sendall(b"salt?\n")
    near_answers.readline()

show("ask a program next door", ask_neighbor, 5000)
show("start a new program", lambda: subprocess.run(["/usr/bin/true"]), 100)
```

```text
ask a program next door            25,000 ns       97,792 ns
start a new program             2,522,917 ns    6,911,334 ns
```

**Step 4: draw it.** A bar of a million marks fits on no screen, so the bars count zeros: 10 ns gets 4 marks, 100 ns gets 8, 1,000 ns gets 12. Four more marks mean ten times longer. That's what `log10`, the *logarithm*, does: it turns 1,000 into 3, for its three zeros. The last column stretches each wait until the salt takes one second.

```python
# Step 4: draw the ladder, and stretch it until the salt takes a second
import math

SALT = 1.1                                                  # ns, a hit in the nearest cache: Python can't see it

def stretched(ns):
    seconds = ns / SALT
    for size, unit in ((31_557_600, "years"), (86_400, "days"), (3_600, "hours"), (60, "minutes")):
        if seconds >= size:
            return f"{seconds / size:.1f} {unit}"
    return f"{seconds:.1f} seconds"

print()
for name, half, slow in [("the salt (nearest cache)", SALT, SALT)] + sorted(rows[1:], key=lambda row: row[1]):
    bar = "#" * max(1, round(4 * math.log10(half)))         # 4 marks more = 10 times longer
    print(f"{name:26} {bar:28} {stretched(half):>14}")
```

```text
the salt (nearest cache)   #                               1.0 seconds
ask the kernel             ##########                      3.8 minutes
read 4 KiB, in memory      ############                   12.6 minutes
write 4 KiB, no promise    #############                  23.4 minutes
ask a program next door    ##################                6.3 hours
start a new program        ##########################        26.5 days
write 4 KiB for certain    ##########################        43.4 days
```

A new program is a delivery that takes almost four weeks. That's why servers keep their processes running instead of starting one per request.

**Step 5: twenty spices from a town 23 ms away.** The far town is a server that sends each answer 23 ms after its question came, which is the distance of Lia's phone. João asks twenty times, Nina once.

```python
# Step 5: twenty spices from a town 23 ms away
TRIP = 0.023                                                # seconds, there and back

def far_town(conn):
    for line in conn.makefile("rb"):                        # each answer leaves TRIP after its question came
        answer = b" ".join(b"spice-" + n for n in line.split()) + b"\n"
        threading.Timer(TRIP, conn.sendall, (answer,)).start()

far_address = start(far_town)
far, far_answers = connect(far_address)

def ask(numbers, conn=far, answers=far_answers):
    conn.sendall(" ".join(map(str, numbers)).encode() + b"\n")
    return answers.readline().split()

def joao():                                                 # one spice, one trip
    return [ask([n])[0] for n in range(20)]

def nina():                                                 # one list, one trip
    return ask(range(20))

assert joao() == nina()                                     # the same twenty spices
print()
for name, cook, trips in (("Joao, one by one", joao, 20), ("Nina, one list", nina, 1)):
    ms = once(cook) / 1e6
    assert ms >= trips * TRIP * 1000 - 1                    # nobody is faster than the road
    print(f"{name:18} {trips:2} trips x {TRIP * 1000:.0f} ms = {trips * TRIP * 1000:4.0f} ms, measured {ms:4.0f} ms")
```

```text
Joao, one by one   20 trips x 23 ms =  460 ms, measured  621 ms
Nina, one list      1 trips x 23 ms =   23 ms, measured   27 ms
```

Both got the same twenty spices, and the `assert` checks that: it stops the program with an error if the two lists differ. João needed more than the 460 ms of the road. On this Mac a sleeping timer wakes 6.4 ms late on average, in a separate test of 40 timers, and he pays that twenty times: 460 + 20 × 6.4 = 588 ms, close to what was measured. A real road has such extras too.

<a id="by-24"></a>
## `BY-24` Break It & Extend It
<!-- Build Your Own |  | What happens when the town moves away, and four cures to try yourself -->
**Break it: do what happened to GitHub.** Nobody changes João's code. The town only moves to another continent. Set `TRIP = 0.115`, the distance from Virginia to São Paulo, and run again:

```text
Joao, one by one   20 trips x 115 ms = 2300 ms, measured 2449 ms
Nina, one list      1 trips x 115 ms =  115 ms, measured  118 ms
```

João's page went from half a second to two and a half. Nina's reader hardly notices.

**Exercises.** Add each answer at the end of `ladder.py`, with `TRIP` back at 0.023.

1. **A jar next to the pan.** Nina cooks the same dish twice. Write `nina_with_a_jar(numbers)`, which asks the town only for spices she doesn't have yet. How long does the second visit take?

<details><summary>Answer</summary>

```python
jar = {}

def nina_with_a_jar(numbers):
    missing = [n for n in numbers if n not in jar]
    if missing:
        jar.update(zip(missing, ask(missing)))
    return [jar[n] for n in numbers]

for visit in ("first", "second"):
    print(visit, f"{once(lambda: nina_with_a_jar(range(20))) / 1e6:.3f} ms")
```

```text
first 28.193 ms
second 0.003 ms
```

The second visit makes no trip at all: 3 µs instead of 28 ms. The price is that Nina doesn't notice if the town has better pepper today. That problem is the subject of [Cache-Aside](../../caching-strategies/cache-aside/README.md).
</details>

2. **Twenty helpers.** Let João send twenty helpers at once, each on a road (a connection) of their own. How long do you expect, and what do you get?

<details><summary>Answer</summary>

```python
from concurrent.futures import ThreadPoolExecutor

roads = [connect(far_address) for _ in range(20)]
with ThreadPoolExecutor(20) as helpers:
    ms = once(lambda: list(helpers.map(lambda n: ask([n], *roads[n]), range(20)))) / 1e6
print(f"20 helpers, 20 roads: {ms:.0f} ms")
```

```text
20 helpers, 20 roads: 35 ms
```

One trip is 23 ms, and that's the least it can take. Starting twenty threads and waiting for the latest of twenty timers adds the rest. It costs twenty connections where Nina needs one.
</details>

3. **Twenty letters on one ship.** João can't write a list, because the town accepts only single orders. But he needn't wait for the first spice before he orders the second. Use one connection.

<details><summary>Answer</summary>

```python
def letters_without_waiting():
    far.sendall(b"".join(b"%d\n" % n for n in range(20)))
    return [far_answers.readline() for _ in range(20)]

print(f"20 letters on one ship: {once(letters_without_waiting) / 1e6:.0f} ms")
```

```text
20 letters on one ship: 34 ms
```

This is *pipelining*: one trip, one connection, and still twenty questions, so the town has the work of twenty. In the table of [Batching](#rt-08) that's the difference between 50.25 and 6 ms.
</details>

4. **On paper.** Praça wants the first open of the day to stay under 100 ms for Lia, with servers in São Paulo. The cold open takes 4 trips of 23 ms and 6.4 ms for the bytes. How much time is left for the server, and what follows?

<details><summary>Answer</summary>

4 × 23 = 92 ms, plus 6.4 = 98.4 ms. 1.6 ms are left, and the server needs 8.6. Even a server that takes no time would only just make it. So the goal is a question of trips or distance: keep the connection open, save the extra trip with a smaller answer (10 packets of 1,448 bytes = 14 KB), or put a doorman 8 ms from Lia, which gives 62 ms ([Handshakes](#rt-11)). With three trips it's 3 × 23 + 8.6 + 2.3 ms for the 14 KB = 80 ms.
</details>

**The other programs of this page**: [feed.py](feed.py) prints the budget, the batching table and the distances, [stairs.c](stairs.c) and [latency.c](latency.c) measure memory, kernel and loopback on a Mac, and [echo.py](echo.py) sends the ping.

# Reference
Wrong sentences with their corrections, the formulas of the page, and where each number comes from.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | To look up | What is often said about latency, and what is true -->
Numbers from the tables above (**calc**).

| Said | True |
|---|---|
| "Memory is faster than a drive, so the cache server is faster" | The remote cache takes 0.25 ms, a read from an NVMe drive in the server 0.08 ms. The way costs more than the memory saves |
| "We'll buy a faster line, then the calls get faster" | It shortens only bytes / rate. In a data center with 100 Gbit/s that's the larger part above about 3 MB, on Lia's phone above 144 KB ([Bandwidth vs Latency](#tw-20)) |
| "It's only half a millisecond" | Times 61 trips in a row it's 30.5 ms ([Batching](#rt-08)) |
| "Our server answers in 8 ms, so the app is fast" | Lia waits 153 ms for that server. Measure at the phone |
| "Parallel calls make a slow answer more likely" | The number of calls does that. Calls in a row have the same chance |
| "The latency table is from 2012" | Most of its values are from 2009 and earlier ([Classic Latency Table](#tw-19)) |
| "`fsync` returned, so it's on the flash" | Not on macOS, and on Linux only if the drive is honest |
| "The mean is 19.5 µs, so a timeout of 40 is generous" | About 1 call in 200 took longer than 38 µs, on a quiet machine without a network |

<a id="rf-26"></a>
## `RF-26` Formulas
<!-- Reference |  | The six sums that answer most latency questions -->
Each one with the example of this page (**calc**).

| Question | Formula | Example |
|---|---|---|
| How long does a request take? | trips in a row × distance + work + queue + bytes / rate | 138 + 1.6 + 0.08 + 5 + 1.92 + 6.4 = 153 ms |
| How fast can it be at best over a distance? | km × 2 × 5 µs | 7,664 km: 77 ms |
| From which size are the bytes the larger part? | rate × round trip | 50 Mbit/s × 23 ms = 144 KB |
| How many of my requests meet a slow call? | 1 - (1 - p)ⁿ | 61 calls, p = 1 %: 46 % |
| How many reads per second, one at a time? | 1 / latency | 1 / 80 µs = 12,500 |
| How long do calls take side by side? | the slowest one | 3.0 instead of 6.5 ms |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | C. Guo et al. (Microsoft), "Pingmesh: A Large-Scale System for Data Center Network Latency Measurement and Analysis", *SIGCOMM*, 2015, section 4 [link](https://conferences.sigcomm.org/sigcomm/2015/pdf/papers/p139.pdf) | `read` |
| <a id="r2"></a>2 | J. Nielsen, "Response Times: The 3 Important Limits", from *Usability Engineering*, 1993 [link](https://www.nngroup.com/articles/response-times-3-important-limits/) | `read` |
| <a id="r3"></a>3 | E. Rescorla, RFC 8446, "The Transport Layer Security (TLS) Protocol Version 1.3", 2018 [link](https://www.rfc-editor.org/rfc/rfc8446.txt) | `read` |
| <a id="r4"></a>4 | J. Chu et al., RFC 6928, "Increasing TCP's Initial Window", 2013 [link](https://www.rfc-editor.org/rfc/rfc6928.txt) | `read` |
| <a id="r5"></a>5 | P. Norvig, "Teach Yourself Programming in Ten Years", section Answers, archived copy of 2009 with the values for 2001 [link](https://web.archive.org/web/20090601000000id_/http://norvig.com/21-days.html) | `read` |
| <a id="r6"></a>6 | J. Dean, "Software Engineering Advice from Building Large-Scale Distributed Systems", slides of a Stanford class (CS295), undated in the file [link](https://research.google.com/people/jeff/stanford-295-talk.pdf) | `read` |
| <a id="r7"></a>7 | J. Dean, "Designs, Lessons and Advice from Building Large Distributed Systems", keynote at LADIS 2009 [link](https://www.cs.cornell.edu/projects/ladis2009/talks/dean-keynote-ladis2009.pdf) | `read` |
| <a id="r8"></a>8 | J. Bonér, gist "Latency Numbers Every Programmer Should Know", marked "~2012 except when noted", as of 22 December 2026, when it also had rows for language models [link](https://gist.githubusercontent.com/jboner/2841832/raw) | `read` |
| <a id="r9"></a>9 | P. Norvig, the same page as in 5, as of 22 December 2026 [link](https://norvig.com/21-days.html) | `read` |
| <a id="r10"></a>10 | J. Warner (GitHub), "October 21 post-incident analysis", 30 October 2018 [link](https://github.blog/news-insights/company-news/oct21-post-incident-analysis/) | `read` |
| <a id="r11"></a>11 | Apple, manual page fsync(2) [link](https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man2/fsync.2.html) | `read` |
| <a id="r12"></a>12 | T. Poder, "Using pg_test_fsync tool for testing low latency writes", blog, PostgreSQL 16 on a Samsung 990 Pro [link](https://tanelpoder.com/posts/using-pg-test-fsync-for-testing-low-latency-writes/) | `read` |
| <a id="r13"></a>13 | M. Callaghan, "SSDs, power loss protection and fsync latency", Small Datum, 7 January 2026 [link](https://smalldatum.blogspot.com/2026/01/ssds-power-loss-protection-and-fsync.html) | `read` |
| <a id="r14"></a>14 | J. Brutlag (Google), "Speed Matters for Google Web Search", 22 June 2009 [link](https://services.google.com/fh/files/blogs/google_delayexp.pdf) | `read` |
| <a id="r15"></a>15 | J. Brutlag, "Speed Matters", Google Research blog, 2009 [link](https://research.google/blog/speed-matters/) | `read` |
| <a id="r16"></a>16 | Microsoft, "Azure network round-trip latency statistics", medians of the 30 days up to 30 July 2026 [link](https://learn.microsoft.com/en-us/azure/networking/azure-network-latency) | `read` |
| <a id="r17"></a>17 | Corning, "SMF-28 Ultra Optical Fiber", product information PI-1424, group index at 1550 nm [link](https://www.corning.com/media/worldwide/coc/documents/Fiber/product-information-sheets/PI-1424-AEN.pdf) | `read` |
| <a id="r18"></a>18 | K. Chang, "Understanding and Improving the Latency of DRAM-Based Memory Systems", PhD thesis, Carnegie Mellon, 2017, abstract [link](https://arxiv.org/pdf/1712.08304) | `read` |
| <a id="r19"></a>19 | iputils, `ping/ping.c` at tag 20250605 [link](https://raw.githubusercontent.com/iputils/iputils/20250605/ping/ping.c) | `read` |
| <a id="r20"></a>20 | J. Postel, RFC 792, "Internet Control Message Protocol", 1981, Echo or Echo Reply Message [link](https://www.rfc-editor.org/rfc/rfc792.txt) | `read` |
| <a id="r21"></a>21 | Wikipedia, "Magellan expedition", 20 September 1519 to 6 September 1522 [link](https://en.wikipedia.org/wiki/Magellan_expedition) | `read` |
| <a id="r22"></a>22 | Microsoft, "How hollow core fiber is accelerating AI", Azure blog, as of 22 December 2026 [link](https://azure.microsoft.com/en-us/blog/how-hollow-core-fiber-is-accelerating-ai/) | `read` |
| <a id="r23"></a>23 | Intel, "Performance Analysis Guide for Intel Core i7 Processor and Intel Xeon 5500 processors", 2008-2009, latency of L2 and table 2 [link](https://www.intel.com/content/dam/develop/external/us/en/documents/performance-analysis-guide-181827.pdf) | `read` |
