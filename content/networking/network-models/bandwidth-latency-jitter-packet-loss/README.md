<!-- NW-11.04 | deep | M -->
# Bandwidth, Latency, Jitter & Packet Loss
`NW-11.04` [Networking](../../README.md) › Network Foundations › Network Models · about 63 minutes

Four numbers describe every network path: how much fits in a second, how long one bit travels, how much that time varies, and how many packets never arrive. They decide whether a call sounds good and whether a backup takes a second or four minutes. After this page you can measure all four, say which one holds a transfer back, and know which ones money can't improve.

**Needs**: [Packet Encapsulation](../packet-encapsulation/README.md). **Leads to**: [Flow Control](../../tcp/flow-control/README.md), [Retransmission](../../tcp/retransmission/README.md), [Latency vs Throughput](../../../system-design/core-trade-offs/latency-vs-throughput/README.md), [UDP](../../udp-quic/udp/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Long Road and an Empty Stall</a></td><td>Why a stall is sold out while its road has room</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Line at the Bridge</a></td><td>How a motorbike with one basket gets stuck behind eighty vans</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Four Numbers of a Line</a></td><td>Bandwidth, latency, jitter and loss, each in one plain sentence</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 20 minutes</td></tr>
    <!-- Delay -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Delay</h3>
    <h8>Where the time goes</h8></td>
    <td nowrap><code>DL-04</code></td><td><a href="#dl-04">Propagation vs. Serialization</a></td><td>Which part of the delay a faster line shortens, and which it can't</td></tr>
    <tr><td nowrap><code>DL-05</code></td><td><a href="#dl-05">Queueing Delay</a></td><td>Why a line at 80 % is fine, and why no buffer saves an overloaded one</td></tr>
    <tr><td nowrap><code>DL-06</code></td><td><a href="#dl-06">Bufferbloat</a></td><td>How one upload adds most of a second to every click</td></tr>
    <!-- Capacity -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Capacity</h3>
    <h8>How much gets through</h8></td>
    <td nowrap><code>CA-07</code></td><td><a href="#ca-07">Bandwidth, Throughput, Goodput</a></td><td>Three speeds of one line, and which one is on the invoice</td></tr>
    <tr><td nowrap><code>CA-08</code></td><td><a href="#ca-08">Bandwidth-Delay Product</a></td><td>How much must be on the way so that a line is never empty</td></tr>
    <!-- Jitter & Loss -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Jitter & Loss</h3>
    <h8>What comes late or never</h8></td>
    <td nowrap><code>JL-09</code></td><td><a href="#jl-09">Jitter & Playout Buffer</a></td><td>How two pieces in reserve turn an uneven arrival into an even voice</td></tr>
    <!-- Finding the Limit -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Finding the Limit</h3>
    <h8>One transfer, four limits</h8></td>
    <td nowrap><code>LM-10</code></td><td><a href="#lm-10">Limiting Factor</a></td><td>How to compute what holds a transfer back before you buy anything</td></tr>
    <tr><td nowrap><code>LM-11</code></td><td><a href="#lm-11">Measurement Tools</a></td><td>How each of the four numbers is measured, and the mistake that belongs to it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- First Flights -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>First Flights</h3>
    <h8>A line that's nearly empty</h8></td>
    <td nowrap><code>FF-12</code></td><td><a href="#ff-12">The First 100 KB in Slow Motion</a></td><td>Why 100 KB take a second on a line of 1 Gbit/s</td></tr>
    <!-- Reading the Numbers -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reading the Numbers</h3>
    <h8>The real messages</h8></td>
    <td nowrap><code>RD-13</code></td><td><a href="#rd-13">Ping Output</a></td><td>What each number in a ping means, before and during an upload</td></tr>
    <tr><td nowrap><code>RD-14</code></td><td><a href="#rd-14">RTCP Receiver Report</a></td><td>Where loss, jitter and round trip stand in the 32 bytes that a call sends back</td></tr>
    <!-- Loss -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Loss</h3>
    <h8>Where it comes from and what it costs</h8></td>
    <td nowrap><code>LO-15</code></td><td><a href="#lo-15">Packet Loss Locations</a></td><td>How the pattern of a loss tells its place</td></tr>
    <tr><td nowrap><code>LO-16</code></td><td><a href="#lo-16">Loss and a Download</a></td><td>Why one lost packet in a thousand leaves 3 of 941 Mbit/s</td></tr>
    <tr><td nowrap><code>LO-17</code></td><td><a href="#lo-17">Loss and a Call</a></td><td>What 1 % loss does to a voice, as a number from 0 to 93</td></tr>
    <!-- Buffers -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Buffers</h3>
    <h8>What a queue does to its neighbors</h8></td>
    <td nowrap><code>BB-18</code></td><td><a href="#bb-18">One Upload, Three Buffers</a></td><td>How long a queue gets with 1 MB, with 100 KB and with early drops</td></tr>
    <!-- Page Load -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Page Load</h3>
    <h8>Where more bandwidth stops helping</h8></td>
    <td nowrap><code>PL-19</code></td><td><a href="#pl-19">Page Load Time vs. Bandwidth</a></td><td>From which bandwidth on only distance counts</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two reports with their numbers</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Bufferbloat at Home (2010)</a></td><td>How a copy of 20 GB showed a buffer that nobody had seen</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Two Seas, Two Outcomes (2024, 2025)</a></td><td>Why one cut costs 5 ms, and another 100 ms and many packets</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one van to real packets</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">A Road in Five Steps</a></td><td>How width, length, lane and permits become the four numbers</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Four questions, from a sum by hand to a surprise about ping</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Formulas</a></td><td>Every formula of the page with one value</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>The words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Strawberries travel for six hours to a market stall. No computer needed.

<a id="id-01"></a>
## `ID-01` A Long Road and an Empty Stall
<!-- The Idea | A scene | Why a stall is sold out while its road has room -->
Teodor grows strawberries in the south. Wilhelmina sells them in the city, at a market that's open day and night and supplies all the shops. The road between them takes six hours. An hour behind the farm it crosses a narrow bridge, and the bridge lets one van over every six minutes.

![Paper trays full of ripe strawberries, side by side on a market stall](./figures/strawberries.jpg)
*Figure 1: Strawberries at the Viktualienmarkt in Munich. A stall like this is empty when the next van is late, however wide the road is. Photo: Thomas Wolf, www.foto-tw.de, [CC BY-SA 3.0 de](https://creativecommons.org/licenses/by-sa/3.0/de/deed.en), [source](https://commons.wikimedia.org/wiki/File:Erdbeerschalen_Viktualienmarkt_M%C3%BCnchen.jpg). Scaled down.*

The bridge could take ten vans an hour, 240 a day, and Wilhelmina could sell them all: one van-load every six minutes. But Teodor is careful. He wants a signed receipt for each load, and the driver brings it home, six hours back. Until a receipt is there, he allows only two vans to be out.

So on Monday this happens:

1. At 6:00 two vans leave. They arrive at 12:00 and 12:06.
2. At 12:12 both loads are sold. Wilhelmina's stall is empty.
3. At 18:00 the first receipt is home, and the third van leaves. It arrives at midnight.

![Three pictures. At six in the morning Teodor has two vans out and allows no more. At twelve past twelve Wilhelmina has sold both loads and asks when more comes. At six in the evening the first receipt is back and van 3 may leave](./figures/empty-stall.svg)
*Figure 2: Everybody is waiting, and nobody is slow. There and back, the road has room for 120 vans, and two are on it.*

Four vans a day arrive, on a road that could carry 240. Wilhelmina calls the road office and asks for a second bridge. It would change nothing: with two bridges, two vans still leave, and the next two still wait for a receipt.

**The cure is to have more on the way.** A receipt is back after twelve hours. In twelve hours 120 vans could cross the bridge. So Teodor needs 120 permits: 60 full vans on the way there, and 60 receipts on the way home.

He doesn't jump from 2 to 120, because he doesn't know what the road can take. For each receipt that comes home he lets two vans go: 2, then 4, 8, 16, 32, 64, and then 120. After six round trips, three days, the road is full, and a van arrives every six minutes.

![The same road drawn twice. With 2 permits two small vans are alone on it, 4 vans a day. With 120 permits there are 60 vans on the way there and 60 on the way back, 240 a day](./figures/full-road.svg)
*Figure 3: Same road, same speed, same bridge. What changed is how many vans are allowed to be out at once.*

<a id="id-02"></a>
## `ID-02` The Line at the Bridge
<!-- The Idea |  | How a motorbike with one basket gets stuck behind eighty vans -->
Lerato carries small things on the same road, by motorbike. Every full hour she or one of her colleagues takes one basket to Kenji, who cooks a pot of jam in front of an audience every hour. The trip takes six hours, sometimes a few minutes more, when vans stand at the bridge. Kenji knows that. The first basket arrives at noon, and he begins at two. So two baskets always stand behind his counter, and a basket that's half an hour late disturbs nobody.

Then Teodor has an idea. If 120 permits bring 240 vans a day, 200 permits should bring 400. They don't. The bridge still lets one over every six minutes. The other 80 vans stand in the waiting lane in front of it, and 80 times six minutes is eight hours.

- **Teodor notices little.** 240 vans a day arrive, as before. None is lost. Only the receipts take 20 hours now instead of 12.
- **Lerato stands behind 80 vans.** Her basket needs 14 hours instead of six.
- **Kenji has an empty counter.** Two baskets cover two hours, not eight.

![Lerato with her basket stands at the end of a lane with 80 vans in front of a narrow bridge and says that Kenji needs it at three. Kenji at the market says: no basket, no jam](./figures/lane.svg)
*Figure 4: The basket is small and in a hurry. The lane doesn't know that.*

The lane has 80 places. The van that finds it full is sent away and its strawberries spoil. Nobody calls Teodor. He only notices that a receipt doesn't come, and then he takes some of his permits back. As long as the lane still has room, every receipt comes home, only later, and he doesn't take that as a warning. **A longer lane doesn't bring more strawberries. It only makes everything later, and it hides the problem.**

Two things help. A shorter lane tells Teodor earlier. And a second lane for motorbikes lets Lerato go to the front, where she waits only for the van that's on the bridge at this moment.

![The same bridge with a second lane below the first. Lerato stands at its front and says: after this van it's my turn. The 80 vans still wait](./figures/own-lane.svg)
*Figure 5: The bridge is as narrow as before. The basket just doesn't have to stand behind the vans.*

One more thing happens on this road. About one van in a thousand breaks down behind the bridge. Teodor can't tell that from a full lane: in both cases a receipt is missing. So he takes permits back although the road is free, and the stall gets less than the road could bring.

<a id="id-03"></a>
## `ID-03` Four Numbers of a Line
<!-- The Idea |  | Bandwidth, latency, jitter and loss, each in one plain sentence -->
A connection between two computers is such a road. A photo, a film or a voice is cut into small pieces, called packets, and each one travels alone. The receiver sends receipts back. And somewhere on the way there's a narrowest place with a waiting lane in front of it. At home that's often the box that connects you to the internet.

![Two pictures of the box at home. With one lane the small packet of a video call stands behind eight large packets of photos, and the friend hears nothing for a while. With two lanes it goes next, and the friend hears you clearly](./figures/home.svg)
*Figure 6: The photos are Teodor's vans, the call is Lerato, and your friend is Kenji.*

| Word | On the road | What it means |
|---|---|---|
| Packet | Lerato's basket, or a van | a small piece of data that travels by itself |
| Bandwidth | the bridge: ten vans an hour | how much fits through the narrowest place in one second |
| Latency | six hours | how long one piece is on the way |
| Round trip | twelve hours | there and back, until the receipt is home |
| Jitter | half an hour more, or five minutes | how much the travel time changes from piece to piece |
| Packet loss | one van in a thousand | the share of pieces that never arrive |
| Window | Teodor's permits | how much may be on the way without a receipt |
| Buffer | the waiting lane | memory in front of a narrow place, in which packets wait |

**Where the picture stops being true.** A van that breaks down is gone, but a lost packet is only a copy, and the sender can send it again. A van drives faster if it's empty or the driver is in a hurry. Light in a cable has one speed. Receipts in a network don't come home by van: they're tiny packets, and one of them often confirms several others. And all of it takes a fifth of a second for a round trip between Brazil and Germany, not twelve hours.

**Where you've met it.** A speed test shows mostly the first number. A video call that stutters while somebody uploads holiday photos is Lerato behind the vans. "Sorry, you go first" on a call across an ocean is latency. And a large file from a far country that crawls, although your connection is fast, may be Teodor with too few permits.

**In one breath.** A wide road and a short road are two different things: bandwidth says how much gets through in a second, latency says how long one piece is on the way. If a sender waits for receipts after a few pieces, a long road stays nearly empty, however wide it is. And a long line in front of the narrowest place brings nothing sooner, it only makes everything late, above all the small things in a hurry.

Which of the four numbers holds back a real transfer, and how do you find out?

# Level 2: How it works
The farm is now a computer in São Paulo, the stall is one in Frankfurt. The road has the same proportions: twelve hours become 200 milliseconds, and six minutes at the bridge become 1.67 milliseconds. In this time a line of 1 Gbit/s takes 208,333 bytes. That's about 135 full packets. In Level 1 a van was one packet. Where this page counts how much is on the way, it now stands for such a load. Loss still strikes single packets. Teodor is the sending computer, Wilhelmina the receiving one, Lerato's baskets are the packets of a call, and Kenji is the program that plays them.

A few words that this level needs:

- **Bit and byte**: a bit is a 0 or a 1, a byte is 8 of them. Lines are sold in bits per second, files are measured in bytes. 1 Gbit/s is a billion bits a second, 1 Mbit/s a million. MB counts in millions of bytes, MiB in steps of 1,024: 1 MiB is 1,048,576 bytes.
- **ms, µs, ns**: a thousandth, a millionth and a billionth of a second.
- **Router**: a machine that takes packets in on one line and sends them out on another. The waiting lane is memory in the router.
- **TCP**: the part of the operating system that delivers data completely and in order. It hands out the permits. **ACK** is its name for a receipt. The **send buffer** is the memory in which it keeps what has no receipt yet, so it can never have more on the way than fits in there.
- **UDP**: sends single packets without receipts. Calls use it, with a small header called **RTP** that carries a number and a time.
- **Flow**: all packets of one transfer. A connection is a flow in each direction.
- **Bottleneck**: the slowest line of the path, the bridge.

![A sender in São Paulo, a router with a buffer that holds six packets, one of them orange, a long gray line, and a receiver in Frankfurt. The length of the line is marked as latency, its width as bandwidth, the buffer as the origin of jitter, and one packet on the line is missing](./figures/four-numbers.svg)
*Figure 7: Four numbers of one path. The orange packet belongs to a call. It waits because of the others.*

One packet goes this way:

1. The program hands data to TCP. If the window has room, TCP cuts off a packet and sends it.
2. The packet reaches the router in front of the slowest line and waits there until the ones before it are gone. This takes from nothing to a second.
3. The router pushes its bits onto the line, one after the other. That's the size divided by the bandwidth.
4. Each bit runs through the glass. That's the distance divided by the speed of light in glass.
5. The receiver takes the packet and sends an ACK. When it's back, there's room for the next one.

## Reference path
| Parameter | Value | Origin |
|---|---|---|
| Ends | laptop in São Paulo, server in Frankfurt | set |
| Round trip | 200 ms, taken as 100 ms each way | set |
| Slowest line | 1 Gbit/s | set |
| Full packet | 1,500 bytes, of which 1,448 are data. It takes 1,538 byte times on the line | [Packet Encapsulation](../packet-encapsulation/README.md) |
| Loss | 0.1 %, one packet in 1,000, each by chance | set |
| The backup | 100 MB, once a night, over one TCP connection | set |
| The call | a piece of 20 ms of voice in each packet, so 50 packets a second. 250 bytes each with all headers, 100 kbit/s | set, calc |
| Send buffer | 4 MiB = 4,194,304 bytes, the most that Linux 6.18 gives a connection by itself [[5]](#r5) | read |
| Home line, second example | 10 Mbit/s upward with a buffer of 1 MB in front of it, 200 ms to Frankfurt | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude, **read** comes from the source next to it.

<a id="dl-04"></a>
## `DL-04` Propagation vs. Serialization
<!-- Delay | Where the time goes | Which part of the delay a faster line shortens, and which it can't -->
Teodor's van loses six minutes on the bridge and the rest of six hours on the road. A wider bridge shortens the six minutes. Nothing at the bridge shortens the road. A packet has the same two parts.

- **Serialization** is the time to push all bits of the packet onto the line: size / bandwidth. 1,500 bytes × 8 = 12,000 bits. At 1 Gbit/s that's 12 µs, at 10 Mbit/s 1.2 ms.
- **Propagation** is the time that one bit then travels: distance / speed. Light in glass fiber is about 1.468 times slower than in empty space (**typ**), so a kilometer takes 1.468 / 299,792 km/s = 4.9 µs. São Paulo to Frankfurt is 9,800 km in a straight line: 48 ms.

![Three gray lines from São Paulo to Frankfurt, drawn to scale. At 1 Gbit/s a packet is a hair of 2.4 km on it, at 10 Mbit/s it's 245 km long, at 1 Mbit/s 2,449 km, a quarter of the way](./figures/packet-length.svg)
*Figure 8: A packet has a length on the glass. More bandwidth makes it shorter. It doesn't make it run faster.*

By hand for 10 Mbit/s: the first bit has traveled for 1.2 ms when the last one leaves, and 1,200 µs / 4.9 µs per km = 245 km.

| Line | 1,500 bytes take | Share of the 100 ms to Frankfurt |
|---:|---:|---:|
| 1 Mbit/s | 12 ms | 12 % |
| 10 Mbit/s | 1.2 ms | 1.2 % |
| 1 Gbit/s | 12 µs | 0.012 % |

- **Physics allows 96 ms for the round trip, and this path has 200.** The rest is detours of the cables, routers and queues. Many routes from Brazil to Europe run through North America: São Paulo to Virginia and on to Frankfurt are 7,664 + 6,549 = 14,213 km, 70 ms one way before any router.
- **What an engineer can do about distance**: put the data closer, or need fewer round trips. Both are cheaper than a faster kind of light. Through air a kilometer takes 3.3 µs, a third less than in glass.
- **Each router pays serialization again**, because it usually takes in the whole packet before it sends it on. With 15 lines of 1 Gbit/s that's 15 × 12 µs = 0.18 ms.

What other things take is in [Latency Numbers](../../../system-design/capacity-estimation/latency-numbers/README.md).

<a id="dl-05"></a>
## `DL-05` Queueing Delay
<!-- Delay |  | Why a line at 80 % is fine, and why no buffer saves an overloaded one -->
When two packets want the line at the same moment, one waits. This is the only part of the delay that changes from packet to packet, so it's where jitter mostly comes from.

If packets come at random times, the average wait depends on how busy the line is. If it's busy for a share u of the time, the average wait is u / (1 − u) times what one packet takes. The idle share 1 − u stands below the line, because only idle time makes a queue shorter. At 95 % on the home line: 0.95 / 0.05 = 19 packets of 1.2 ms = 22.8 ms.

```text
$ python3 queue_delay.py
load    buffer of 10 packets      buffer of 667 packets (1 MB)
 50%     1.2 ms   0.0% lost             1.2 ms   0.0% lost
 80%     3.4 ms   2.3% lost             4.8 ms   0.0% lost
 90%     4.4 ms   5.1% lost            10.8 ms   0.0% lost
 95%     4.9 ms   6.9% lost            22.8 ms   0.0% lost
 99%     5.3 ms   8.6% lost           117.8 ms   0.0% lost
110%     6.3 ms  14.0% lost           787.2 ms   9.1% lost
120%     7.1 ms  19.3% lost           793.2 ms  16.7% lost
rolled with dice, 80% and 667 places: 4.8 ms, 0.0% lost
rolled with dice, 120% and 10 places: 7.1 ms, 19.1% lost
```

The last two rows check the formula: a simulation draws random arrivals and finds the same.

Up to 80 % the waits are close, 3.4 and 4.8 ms. But ten places are too few for random arrivals: the small buffer already loses 2.3 % there, and the big one nothing. Near 100 % the small one loses more, and the big one stores more. Above 100 % there's no good choice left. **At 120 %, at least one packet in six has nowhere to go, whatever the buffer holds**: 1 − 1 / 1.2 = 16.7 %. The big buffer loses that many, and lets all others wait 0.8 s. The small one loses 19.3 %.

![Two curves of the mean wait over the load. With a buffer of 1 MB the wait is 23 ms at 95 percent, jumps at 100 percent and is 787 ms at 110. With a buffer of 10 packets it stays below 8 ms](./figures/load.svg)
*Figure 9: Near 100 % the big buffer turns overload into delay. Computed by queue_delay.py for packets that arrive at random and have random sizes.*

![Two curves of the lost share over the load. The buffer of 10 packets loses 2.3 percent at 80 and 19 percent at 120. The buffer of 1 MB loses nothing up to 100, then more and more, 17 percent at 120](./figures/load-loss.svg)
*Figure 10: The price of the small buffer. Above 100 % no buffer gets below the lower curve. Computed by queue_delay.py.*

- **The formula is for chance arrivals.** With equal sizes the wait is half as long. A sender with receipts isn't random at all: it speeds up until something tells it to stop. That's the next topic.
- **On a fast line the same queue is short.** At 95 % of 1 Gbit/s the 19 packets take 12 µs each, 0.23 ms in all. In a round trip of 200 ms nobody notices that. What hurts there is loss.
- **A graph of the load hides all this.** A line that's 100 % full for 3 s and empty for 7 shows 30 %. For a queue, look at the wait, not at the average load.

<a id="dl-06"></a>
## `DL-06` Bufferbloat
<!-- Delay |  | How one upload adds most of a second to every click -->
This is Teodor with 200 permits. Most TCP senders give themselves more and more window until a packet gets lost. If the buffer in front of the slowest line is large, it takes long until that happens. Until then the buffer fills.

The home line is another, narrower bridge. It sends 10 Mbit/s and has a buffer of 1 MB:

`1,000,000 bytes × 8 / 10,000,000 bit/s = 0.8 s`

Everything that leaves this home now waits up to 0.8 s: the voice of the call, the click, the tiny receipts for a download. A round trip of 200 ms becomes one of a second. The state has a name, **bufferbloat**: a buffer so large that it stores delay instead of absorbing short bursts.

- **What you see**: the internet is "slow" while something uploads, and fine again when it ends. The graph of the line shows 100 %, and no fault.
- **Why anyone builds it**: memory became cheap, and nobody likes to lose packets. A buffer that suits 1 Gbit/s is a hundred times too long at 10 Mbit/s. **The right unit of a buffer is milliseconds, not bytes.**

The best cure has the odd name **FQ-CoDel**. It's a rule for the queue in a router, and it does two things. FQ, fair queueing, gives each flow a lane of its own. CoDel, controlled delay, throws a packet away when the wait stays too long, so that the sender slows down before the buffer is full.

| Cure | What it does | What it costs, and when it doesn't help |
|---|---|---|
| FQ-CoDel: a lane per flow, and early drops | the call no longer stands behind the upload, and the upload hears early that the line is full [[3]](#r3) | must run at the slowest line. If the modem behind your router holds the queue, the router can't sort it |
| Limit the router to a little less than the line, then FQ-CoDel | moves the queue from the modem into your router | a few percent of speed, and a guess if the line's speed changes |
| Smaller buffer | the loss comes earlier, the wait is shorter | too small, and the line runs empty after each loss |
| Faster line | the same buffer is empty sooner | the same upload fills it again: 1 MB at 100 Mbit/s are still 80 ms |

On Linux the second cure is one line for the interface that leads to the modem, here `eth0`. CAKE is a queue that limits the speed and separates the flows by itself. [[24]](#r24)

```bash
sudo tc qdisc replace dev eth0 root cake bandwidth 9500kbit
```

Without the word `bandwidth` it limits nothing, and the queue stays in the modem. By default CAKE also counts a packet as Linux sees it, without the bytes that a DSL or cable modem adds. The manual strongly encourages reading its part about that overhead. The word `conservative` at the end of the line is its setting for the hurried: it assumes more overhead than is likely, and costs a bit more speed. [[24]](#r24) It works only on what leaves through this interface, so the download needs its own cure at the other end of the line. It hasn't been run for this page: check it with a ping during an upload, before and after. `sudo tc qdisc del dev eth0 root` takes it away again.

**Measure it at home, in three minutes:**

1. **Phone or laptop**: open fast.com and look at its details. It shows the latency twice, on an unloaded and on a loaded connection. [[26]](#r26)
2. **Mac**: type `networkQuality` into the Terminal (macOS Monterey or later). It loads the line and says how many round trips a minute are still possible. [[27]](#r27) 60,000 divided by this number is one round trip in ms.
3. **By hand, on any laptop**: let `ping 1.1.1.1` run (on Windows `ping -t 1.1.1.1`), upload a large video, and compare the times before and during the upload.

The first two use a lot of data, so not on a small mobile plan. A few milliseconds more under load are fine. Hundreds are this topic. Repeat a bad result with a cable in place of Wi-Fi, because radio adds delays of its own.

**CoDel doesn't have to drop.** If both ends support ECN, it sets a mark in the packet, the receiver reports the mark, and the sender slows down with nothing lost. FQ-CoDel does that by default. [[3]](#r3)

What a smaller buffer and CoDel alone, without separate lanes, do to one upload is computed in [BB-18](#bb-18).

<a id="ca-07"></a>
## `CA-07` Bandwidth, Throughput, Goodput
<!-- Capacity | How much gets through | Three speeds of one line, and which one is on the invoice -->
The bridge takes 240 vans a day, four cross it, and what counts for Wilhelmina is strawberries without the boxes. A line has the same three numbers.

| Number | On the reference path | What it counts |
|---|---:|---|
| Bandwidth | 1,000 Mbit/s | every bit that the line could carry. This is on the invoice |
| Best goodput | 941 Mbit/s = 1,448 / 1,538 | data of the program, if packets are full and nothing is lost |
| Goodput of the backup | 3.3 Mbit/s | what the program really gets each second ([LM-10](#lm-10)) |

**Throughput** is what crosses the line in a second, headers and repeated packets included. So a sender that repeats a lot can have a high throughput and a low goodput.

**Units cheat too.** 1 Gbit/s is 125 MB/s, because a byte has 8 bits. And a tool that counts in MiB (1,048,576 bytes) shows 119.2 for it. Why more throughput and less latency often pull in opposite directions, on any system, is in [Latency vs Throughput](../../../system-design/core-trade-offs/latency-vs-throughput/README.md).

<a id="ca-08"></a>
## `CA-08` Bandwidth-Delay Product
<!-- Capacity |  | How much must be on the way so that a line is never empty -->
Teodor needed 120 permits: ten vans an hour times twelve hours. The same product for a line is bandwidth times round trip.

```text
the road   10 vans an hour x 12 h       = 120 vans
the line   1 Gbit/s x 0.2 s             = 200,000,000 bits = 25 MB
two vans   2 x 208,333 bytes x 8 / 0.2 s = 16.7 Mbit/s of 1,000
```

If less than this is on the way, the sender stands still in part of every round trip. Then the speed is `window / round trip`, and the bandwidth doesn't appear in it. So two vans fill a sixtieth of the line, just as four vans a day are a sixtieth of 240.

- **Who stores it**: the two ends. The sender keeps each byte until its receipt is there, because it may have to send it again.
- **More than the product doesn't help.** It lies in the buffer in front of the line: [DL-06](#dl-06).
- **Who sets the window**: the receiver, by its free memory, and the sender, by what it believes the path can take. Buffers, settings and measurements are in [Flow Control](../../tcp/flow-control/README.md#bd-08). That speed × time = things on the way is [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md).

<a id="jl-09"></a>
## `JL-09` Jitter & Playout Buffer
<!-- Jitter & Loss | What comes late or never | How two pieces in reserve turn an uneven arrival into an even voice -->
Kenji kept two baskets behind the counter. A call does the same with pieces of a voice. They leave every 20 ms, but they don't arrive every 20 ms. A file doesn't mind. A voice has to be played evenly, so the receiver waits a little on purpose. This reserve is called **playout buffer** or jitter buffer.

![Five numbered pieces leave every 20 ms. They arrive unevenly, piece 4 even after piece 5. Then they're played every 20 ms, each 140 ms after it was sent](./figures/reserve.svg)
*Figure 11: Piece 4 is 30 ms late and nobody hears it, because everything is played 40 ms later than it could be. Computed by call.py.*

```text
$ python3 call.py jitter
piece  sent  travels  arrives  plays at  RTP jitter then
    1     0      100      100       140           0.0 ms
    2    20      108      128       160           0.5 ms
    3    40      101      141       180           0.9 ms
    5    80      102      182       220           0.9 ms
    4    60      130      190       200           2.6 ms
standard deviation 11.2 ms, largest minus smallest 30 ms
```

- **Jitter becomes delay.** With 40 ms in reserve, a piece may need up to 140 ms. A piece that needs 141 ms is as good as lost.
- **The reported jitter isn't the size of the reserve.** The last column is what programs for calls report. It's a smoothed average of the changes, in the order in which the pieces arrive: each new change counts for one sixteenth, so that a single late piece doesn't throw it around. [[6]](#r6) That's why it says 2.6 ms after a piece that came 30 ms late. By hand for piece 4, which needed 28 ms more than piece 5 before it: 0.912 + (28 − 0.912) / 16 = 2.6. Choose the reserve from the late pieces.
- **Two baskets don't cover eight hours.** If a queue adds 800 ms, no useful reserve hides it.

How many pieces come too late for each size of the reserve is computed in [Real-Time Data](../../udp-quic/udp/README.md#ar-08).

<a id="lm-10"></a>
## `LM-10` Limiting Factor
<!-- Finding the Limit | One transfer, four limits | How to compute what holds a transfer back before you buy anything -->
Every transfer has several limits at once, and only the smallest one counts. Wilhelmina asked for a second bridge while the permits were the limit. Companies buy a tenfold line and get the same backup time.

| Limit | Formula | The backup |
|---|---|---:|
| Line | bandwidth × 0.941 | 941 Mbit/s |
| Buffers | smallest window / round trip | 4 MiB × 8 / 0.2 s = 168 Mbit/s |
| Loss | falls with loss and with distance ([LO-16](#lo-16)) | 3.3 Mbit/s |
| Start | round trips until the window is large | 11 round trips to 25 MB, 2.2 s once |

![Three bars. The line allows 941 Mbit/s, the send buffer 168, and loss 3.3, a bar that's hardly visible](./figures/limits.svg)
*Figure 12: The backup gets the shortest bar, on a line with 1 Gbit/s. Computed by limits.py.*

```text
$ python3 limits.py
case                          line    buffer      loss   smallest   100 MB take
as it is                    941.5     167.8       3.3       loss       244.4 s
line of 10 Gbit/s          9414.8     167.8       3.3       loss       244.4 s
clean cable                 941.5     167.8      none     buffer         4.8 s
clean, buffer of 64 MB      941.5    2560.0      none       line         0.8 s
a server 10 ms away         941.5    3355.4      45.2       loss        17.7 s
```

- **A line with ten times the bandwidth leaves 244 s.** So does a larger buffer, as long as the loss is there.
- **A clean cable makes it 35 to 50 times faster.** Then the buffer is the limit, and only after that the line. The last column leaves out the start, which adds up to 2.2 s at 200 ms, so 4.8 s become about 7, and 0.8 s about 3.
- **A server 10 ms away turns 244 s into 18**, with the same loss. Distance and loss multiply each other.
- **The call has none of these limits.** It needs 100 kbit/s. For it, only delay, jitter and loss count.

<a id="lm-11"></a>
## `LM-11` Measurement Tools
<!-- Finding the Limit |  | How each of the four numbers is measured, and the mistake that belongs to it -->
Each tool answers one question. Most wrong decisions come from an answer to another one.

| Number | Tool | What it really measures | The usual mistake |
|---|---|---|---|
| Latency | `ping` | round trip of small packets, now | measured on an idle line. Measure once more during an upload: the difference is the queue |
| Bandwidth | a speed test, `iperf3 -P 8` | many flows to a near server | says nothing about one flow to a far one. Compare with `iperf3 -P 1` |
| Jitter | statistics of a call, `ping` | an average of changes, or a standard deviation, which is the typical distance from the mean | taken for the worst case |
| Loss | `ping`, `ss -ti`, counters of the network cards | small packets at an even pace, or repeated packets of one connection | 20 pings without loss. At 1 % that happens in 0.99²⁰ = 82 % of the tests |
| One-way delay | OWAMP, a ping with a clock at both ends | each direction alone | wrong by the difference between the two clocks |

Two answers of a router are often misread, in `ping` and in every tool that asks the routers on the way:

- **A slow answer isn't a slow path.** A router forwards packets with fast hardware. An answer to a ping is written by its general processor, which has other work. If one router on the way answers after 80 ms and everything behind it after 20, nothing is slow.
- **Loss at one router in the middle isn't loss.** Many limit how many such answers they write. ([ICMP](../../ip-addressing/icmp/README.md)) Real loss also shows at the last line of the list, the destination. [Ping & Traceroute](../../network-troubleshooting/ping-traceroute/README.md) is about reading these lists.

`iperf3` sends test data as fast as it can, and `-P` says over how many connections. `ss -ti` shows what Linux knows about each connection.

With the numbers in hand, the order of the questions is this:

```mermaid
flowchart TB
    A{"Does the sender<br/>have data to send?"} -- no --> B["The program is the limit:<br/>disk, CPU, one request<br/>at a time"]
    A -- yes --> C{"Does the round trip<br/>rise during the transfer?"}
    C -- yes --> D["The line is full:<br/>queue at the bottleneck"]
    C -- no --> E{"Are packets sent<br/>a second time?"}
    E -- yes --> F["Loss: find the place,<br/>then the sender"]
    E -- no --> G["Window or buffer<br/>is too small"]
```
*Figure 13: Four questions in this order. The first one needs no network tool.*

A program that asks for 64 KB, waits, and asks for the next 64 KB moves one piece per round trip: five a second, 2.6 Mbit/s. The line is empty and no packet is lost. That's Teodor's two vans once more, this time in the program.

**A contract measures something else again.** Verizon promises its business customers a round trip of at most 90 ms between London and New York and 99.5 % of packets delivered, both as an average over a month, measured with pings between its own routers. [[13]](#r13) With 0.5 % loss at 90 ms the loss formula of [LO-16](#lo-16) leaves a single flow about 2 Mbit/s, and the promise is kept.

So the backup is held back by one lost packet in a thousand. How can so little loss cost so much, and what does a line look like while it happens?

# Level 3: Under the hood
One download in slow motion, then the numbers in the real messages, then what loss and one large buffer do to a download and to a call.

| Setting | Value | Origin |
|---|---|---|
| First flight | 10 packets = 14,480 bytes | RFC 6928 [[4]](#r4) |
| Sender | CUBIC, the usual rule in Linux for the window: after a loss 0.7 of it is left | RFC 9438 [[1]](#r1) |
| CoDel | drops when packets have waited more than 5 ms for longer than 100 ms | RFC 8289 [[14]](#r14) |
| Certificate | 3 packets | set |
| Report of the call | 250 pieces expected, 3 missing, jitter from [JL-09](#jl-09), sent 0.5 s after it was asked for | set |
| Page | 2,862 KB, the median of a home page on a desktop in July 2025 | HTTP Archive [[12]](#r12) |

<a id="ff-12"></a>
## `FF-12` The First 100 KB in Slow Motion
<!-- First Flights | A line that's nearly empty | Why 100 KB take a second on a line of 1 Gbit/s -->
This time the data runs the other way. The server in Frankfurt is Teodor, the laptop in São Paulo is Wilhelmina, and her request is the order. Teodor began with two vans and doubled. TCP begins with ten packets and doubles, and before that the two sides have to get to know each other. The laptop in São Paulo fetches a photo of 100 KB from Frankfurt over a new, encrypted connection.

![Animation in eleven steps, with one group of packets at a time on a long line. SYN, SYN-ACK, hello, certificate and request cross the line one after the other, each for 100 ms. Then 10, 20 and 40 packets follow, each group only after the receipts for the one before](./figures/first.svg)
*Figure 14: Only one group is on its way at any moment. The rest of the time is waiting. Times from fetch.py.*

```text
$ python3 fetch.py
     ms  who     what happens                                      on the line   full
      0  client  SYN leaves                                                  1   0.01%
    100  server  SYN is here, the answer leaves                              1   0.01%
    200  client  answer is here, TLS hello leaves                            1   0.01%
    300  server  hello is here, certificate leaves                           3   0.04%
    400  client  certificate is here, the request leaves                     2   0.02%
    500  server  request is here, 10 packets leave                          10   0.12%
    600  client  10 packets are here, 14,480 bytes in all                    0   0.00%
    700  server  their receipts are here, 20 packets leave                  20   0.25%
    800  client  20 packets are here, 43,440 bytes in all                    0   0.00%
    900  server  their receipts are here, 40 packets leave                  40   0.49%
   1000  client  40 packets are here, 100,000 bytes, done                    0   0.00%
To push out all 70 packets takes 0.86 ms. One direction has room for 8,127.
```

- **Of 1,000 ms, the line works for less than one.** 70 packets × 1,538 bytes × 8 / 1 Gbit/s = 0.86 ms. The rest is five round trips. The table counts only the round trips, so with the sending the photo takes 1,000.9 ms. With ten times the bandwidth it's 1,000.1.
- **What each round trip is for**: the first for the [Three-Way Handshake](../../tcp/three-way-handshake/README.md), the second for the keys and the certificate of TLS 1.3, the last three for data, because 10 + 20 + 40 packets are needed.
- **What can go**: an open connection saves the first two. QUIC, the transport under HTTP/3, joins them into one. A server with a round trip of 10 ms makes 50 ms out of a second, without touching anything else: `python3 fetch.py 5`, because the program counts one way.
- **What the table simplifies**: the packets of a flight arrive within half a millisecond, not at one moment. The time that the computers need is left out.
- **Loss hardly matters here, for once.** With 0.1 % loss 0.999⁷⁰ = 93 % of these fetches lose none of their 70 packets. The other 7 % wait at least one more round trip.

<a id="rd-13"></a>
## `RD-13` Ping Output
<!-- Reading the Numbers | The real messages | What each number in a ping means, before and during an upload -->
The output below comes from the last program of [Build your own](#by-22). It sends real packets through a line inside this computer, with 10 Mbit/s and 20 ms in each direction. After 20 pings an upload starts that sends 10 % more than the line can take.

```text
$ python3 step5.py 667 pings
64 bytes from far: seq=0 time=47.6 ms
64 bytes from far: seq=1 time=47.5 ms
64 bytes from far: seq=2 time=45.7 ms
64 bytes from far: seq=24 time=123.4 ms
64 bytes from far: seq=29 time=231.0 ms
64 bytes from far: seq=34 time=330.3 ms
64 bytes from far: seq=39 time=433.1 ms
quiet: 20 sent, 20 received, 0% loss, min/avg/max/mdev = 43.8/47.1/48.1/1.1 ms
upload: 20 sent, 20 received, 0% loss, min/avg/max/mdev = 45.0/237.7/433.1/118.3 ms
```

- **`time`** is the round trip: 2 × 20 ms, plus 0.05 ms for 64 bytes on this line. The rest, about 7 ms, is the program's own: the computer wakes it up late, twice per ping. Measured alone, without any packet, it looks like this:

```text
$ python3 late.py
timer for the way back: set for 20 ms, late by 5.1 ms (median of 100)
relay for the way there: set for 20 ms, late by 1.0 ms (median of 100)
```

  These two make about 6 of the 7 ms. Where the last one goes wasn't tested. A real ping has such a part too, only smaller.
- **The real `ping` writes the same fields.** On macOS 27.3, sent to the own computer, a line is `64 bytes from 127.0.0.1: icmp_seq=0 ttl=64 time=0.190 ms`, and the last one is `round-trip min/avg/max/stddev = 0.100/0.138/0.190/0.038 ms`. Linux begins with `icmp_seq=1` and calls the last line `rtt min/avg/max/mdev`. [[15]](#r15) `ttl` says how many more routers the answer could have crossed.
- **`seq`** counts the packets. A gap is a loss, or an answer that isn't there yet.
- **From ping 20 on the time climbs.** Too much arrives by a tenth, so in each second of upload the queue grows by about 100 ms. After four seconds that's 400 ms. The line isn't longer. The lane is.
- **`mdev`** is what `ping` in Linux offers as jitter: the standard deviation of all round trips. [[15]](#r15) During the upload it says 118.3 ms, although each ping comes only about 20 ms later than the one before: 0.2 s apart, a tenth too much. It mixes a steady climb with real unrest.
- **"0 % loss" proves little.** This line really loses nothing. But a line that loses 1 % would look the same in four of five tests with 20 pings.

With a buffer of only 20 packets the same upload looks like this:

```text
$ python3 step5.py 20
quiet: 20 sent, 20 received, 0% loss, min/avg/max/mdev = 44.1/46.9/50.9/1.7 ms
upload: 20 sent, 8 received, 60% loss, min/avg/max/mdev = 41.8/64.1/68.9/8.5 ms
```

Now the time stops climbing at about 70 ms, and pings get lost instead. But look at how many: 60 % in this run, 50 to 75 % in eight others, although only 9 % of the upload has no room. **The loss of the pings isn't the loss of the upload.** Here the upload sends in an even rhythm and finds the places that get free. A ping comes at any moment. Exercise 3 counts it with 500 pings, and shows when both lose the same.

<a id="rd-14"></a>
## `RD-14` RTCP Receiver Report
<!-- Reading the Numbers |  | Where loss, jitter and round trip stand in the 32 bytes that a call sends back -->
Kenji could send Lerato a card now and then: "three baskets missing, usually four minutes late". Calls do that. The voice travels in RTP packets, and every few seconds the receiver sends a report with the protocol RTCP. Three of the four numbers stand in it.

```text
$ python3 call.py report
81c90007 5eed0002 5eed0001 03000003 000004e1 0000007d 9a3c8000 00008000
it arrives at 9a3d3439: 9a3d3439 - 9a3c8000 - 00008000 = 13369 / 65536 s = 204 ms
```

| Bytes | Hex | Meaning |
|---|---|---|
| 0 to 3 | `81 c9 0007` | version 2 with one report, type 201 = receiver report, length: 7 more words of 4 bytes |
| 4 to 11 | `5eed0002 5eed0001` | who reports, and about whom |
| 12 | `03` | loss since the last report: 3 / 256 = 1.2 % |
| 13 to 15 | `000003` | 3 pieces lost since the call began |
| 16 to 19 | `000004e1` | highest number that has arrived: 1,249 |
| 20 to 23 | `0000007d` | jitter in ticks of the voice clock: 125 / 48,000 s = 2.6 ms |
| 24 to 27 | `9a3c8000` | the time stamp of the last report that came from the sender |
| 28 to 31 | `00008000` | how long that was ago: 32,768 / 65,536 s = 0.5 s |

- **The round trip needs no common clock.** The sender subtracts its own old time stamp and the half second that the receiver waited. What remains is the way there and back. [[6]](#r6)
- **The loss field is coarse.** It has 256 steps of 0.39 %, and the program has to round down. 3 of 250 are 1.20 %, the field says 3 / 256 = 1.17 %. A single lost piece in 300 shows as 0.
- **Bandwidth isn't in it.** A call has to estimate it from loss and rising delay.

The layout is from RFC 3550. [[6]](#r6)

<a id="lo-15"></a>
## `LO-15` Packet Loss Locations
<!-- Loss | Where it comes from and what it costs | How the pattern of a loss tells its place -->
A van sent away from a full lane and a van with a broken axle look the same to Teodor. An engineer can tell them apart by the pattern: when it happens, to which sizes, and whether neighbors go together.

| Place | Pattern | How to recognize it |
|---|---|---|
| Full queue at the bottleneck | several in a row, only under load | the round trip rises first, then packets are missing |
| Policer, a rule that cuts off everything above a paid rate | steady loss at a steady speed | the round trip stays flat |
| Dirty or bent fiber, bad connector | by chance, at night as well, long packets more often | the counter of damaged frames on one network card |
| Radio | several in a row at bad reception | the delay jumps too, because the radio repeats by itself |
| Receiver too slow | several in a row at high packet rates | the drop counter of the network card or the socket, not of the path |

- **0.1 % at night, on an idle cable, is a fault.** A full frame has 1,538 × 8 = 12,304 bits. To lose one in 1,000, one bit in 12 million must be wrong. Links are built for about one in 10¹² (**typ**), which is one frame in 81 million.
- **Policers are common.** In a study of 270 billion packets that Google served to 28,400 networks, up to 7 % of the transfers with loss were policed, depending on the region. Their loss rate was six times as high on average. [[9]](#r9)
- **Loss from a full queue isn't a fault.** It's how most senders find out how much the path can take. How a sender notices a loss is in [Retransmission](../../tcp/retransmission/README.md), what one loss holds up is in [Head-of-Line Blocking](../../tcp/head-of-line-blocking/README.md).

<a id="lo-16"></a>
## `LO-16` Loss and a Download
<!-- Loss |  | Why one lost packet in a thousand leaves 3 of 941 Mbit/s -->
Teodor takes permits back whenever a receipt is missing, also when a van only had a flat tire. TCP does the same. After each loss CUBIC keeps 0.7 of its window and lets it grow again slowly. If losses come by chance, the next one usually arrives before the window is large.

**The simplest case by hand.** An older rule, Reno, halves the window at a loss and then adds one packet per round trip. From W/2 up to W it sends 3/8 × W² packets, and one of them is lost, so 3/8 × W² = 1 / p. For p = 0.001 the peak W is 51.6 packets and the average 3/4 of it, 38.7. That's 38.7 × 1,460 bytes × 8 / 0.2 s = 2.3 Mbit/s. In short: `1.22 / √p` packets per round trip. The formula became known by a paper of Mathis and others in 1997. RFC 3819 gives it with 0.93 in place of 1.22. [[10]](#r10)

```text
$ python3 loss_limit.py
CUBIC, Mbit/s by the formula (with dice)
   loss          200 ms           100 ms            10 ms
  0.01%   18.4 (  19.6)    21.9 (  23.1)   143.1 ( 148.8)
  0.10%    3.3 (   3.5)     4.5 (   4.9)    45.2 (  46.0)
  1.00%    0.7 (   0.7)     1.4 (   1.4)    14.3 (  14.0)

200 ms, 0.1 % loss    packets in flight     Mbit/s   100 MB take
Reno, one by one         38.7 ( 40.6)          2.3        354 s
Reno, ten at once       122.5 (129.9)          7.2        112 s
CUBIC, one by one        56.0 ( 59.1)          3.3        244 s
CUBIC, ten at once      315.2 (334.8)         18.4         43 s

200 ms, 1 % loss: CUBIC gets 0.72 Mbit/s, so 100 MB take 19 minutes
```

![Three falling lines on axes with steps of ten. At 0.1 percent loss, 10 ms of round trip leave 45 Mbit/s, 100 ms leave 4.5 and 200 ms leave 3.3](./figures/loss.svg)
*Figure 15: Lines by the formulas, circles with dice. Even 0.01 % takes 98 % of the line away at 200 ms. Computed by loss_limit.py for one flow with CUBIC.*

- **The row by hand**: CUBIC's average window is 1.054 × (round trip / p)^¾ = 1.054 × (0.2 / 0.001)^¾ = 56 packets. [[1]](#r1) 56 × 1,460 × 8 / 0.2 s = 3.3 Mbit/s. Both sums use the 1,460 bytes of a packet without time stamps, as the formulas of the literature do. With the 1,448 of the reference path everything in this topic is 0.8 % lower. That's why [Flow Control](../../tcp/flow-control/README.md) has 3.25 Mbit/s for the same path.
- **What a full line would need**: 25 MB on the way are 17,123 packets. Solved for the loss, CUBIC may lose one packet in about 2 million, and Reno one in about 200 million.
- **The pattern counts more than the percentage.** Ten neighbors lost together are one cut, not ten. The same 0.1 % then leaves 18.4 Mbit/s instead of 3.3.
- **1 % makes 100 MB take 19 minutes.** Above about 2 % it's worse than the formula says, because repeats get lost too and timers have to run out. The model leaves that out.
- **Many flows hide it.** 16 flows are 16 victims that share the losses, and together up to 16 times as fast. That's why a speed test looks fine on the same path.
- **What helps**: repair the cable, or shorten the distance on which the loss counts. If you can do neither, several connections for one backup, four of them at most about four times as fast. They also take four shares of any line that others use. A sender such as BBR in Linux doesn't react directly to a loss. [[2]](#r2)
- **Small answers suffer in another way.** Of 100 answers with ten packets each, one loses a packet: 1 − 0.999¹⁰ = 1 %. If it's the last one, nothing behind it shows the gap, and the sender waits for a timer. The average hides that. The slowest hundredth of all answers, which operators call p99, doesn't. The timers are in [Retransmission](../../tcp/retransmission/README.md).

<a id="lo-17"></a>
## `LO-17` Loss and a Call
<!-- Loss |  | What 1 % loss does to a voice, as a number from 0 to 93 -->
Kenji misses one basket, cooks a smaller pot, and hardly anybody notices. If ten baskets in a row are missing, the show is over. For a voice, 1 % loss means 30 missing pieces a minute, 20 ms each.

A program for calls fills a small gap with something that sounds like the piece before it. How much that's worth can be computed with the E-model of the ITU, which planners of telephone networks use. It gives a rating up to 93.2 with its default values, and loss takes away `95 × loss / (loss + B)`. B says how well the voice coding copes. For the classic coding of the telephone network, G.711 in packets of 10 ms, it's 4.3 if gaps stay silent and 25.1 if they're hidden. [[16]](#r16)[[17]](#r17) So the table below shows what hiding is worth. It isn't a rating of our call, which uses Opus and pieces of 20 ms, and it leaves the delay out. Only the column with the missing pieces counts our call.

By hand for 1 %, hidden: 95 × 1 / 26.1 = 3.6, and 93.2 − 3.6 = 89.6. With silent gaps: 95 × 1 / 5.3 = 17.9, which leaves 75.3.

```text
$ python3 call.py rating
loss   missing a minute   gaps hidden   gaps silent
  0%              0            93.2          93.2
0.1%              3            92.8          91.0
  1%             30            89.6          75.3
  3%             90            83.1          54.2
  5%            150            77.4          42.1
```

**The same 1 % costs a voice five times as much when nobody hides the gaps.**

- **It counts only loss by chance**, and only loss after the playout buffer: a piece that comes too late is lost as well.
- **In a row it's worse.** Ten lost neighbors are 200 ms of speech, a syllable or a short word. No filling can guess it. For the download it was the other way round.
- **Repeating is too slow here.** A repeat costs at least one round trip, 200 ms. So Opus can put a rougher copy of the previous piece into a packet: if piece 8 is lost, packet 9 brings the copy. The sender decides for which pieces that's worth the bytes, for example for the beginning of a sound. [[7]](#r7)[[25]](#r25) It helps only if the receiver's reserve is long enough to wait for the next packet.

**The larger problem of this call is delay.** From mouth to ear it takes 20 ms to record a piece, 6.5 ms for the coding with Opus [[7]](#r7), 100 ms of network and 40 ms of reserve: 166.5 ms. The ITU's G.114 of 2003 repeats the old rule of thumb that most uses aren't much affected below 150 ms. It adds that very interactive ones can suffer even below 100, and that no network should be planned with more than 400 one way. [[8]](#r8) No bandwidth saves these 16.5 ms. A shorter route could.

<a id="bb-18"></a>
## `BB-18` One Upload, Three Buffers
<!-- Buffers | What a queue does to its neighbors | How long a queue gets with 1 MB, with 100 KB and with early drops -->
Teodor's lane had 80 places, and he only took permits back when it was full. Here the home line does it: 10 Mbit/s, 200 ms, one upload that lasts two minutes.

```text
$ python3 buffer.py
                  seconds 20 to 120                            lost in
buffer            wait: mean  highest   line used   lost   seconds 0 to 20
1 MB                  716 ms   800 ms     100.0%     40              1460
100 KB                 59 ms    80 ms     100.0%     17                99
1 MB with CoDel         3 ms     6 ms      93.6%     20                17
```

![Three curves over 60 seconds. With 1 MB the wait swings between 520 and 800 ms. With 100 KB between 10 and 80. With CoDel it stays at a few ms](./figures/upload.svg)
*Figure 16: The big buffer never gets empty, so it never helps. After each loss the window falls by 0.3 × 834 packets, so the wait falls by 300 ms, and climbs back. Computed by buffer.py, a model of the window and not of a kernel.*

- **1 MB brings nothing for the upload either.** The line is used to 100 % with 100 KB as well. The path itself holds 10 Mbit/s × 0.2 s = 250 KB. With 100 KB of buffer the window grows to 350 KB, a loss leaves 0.7 × 350 = 245 KB, and that nearly fills the path.
- **CoDel looks at the time, not at the length.** It drops a packet when the wait has been above 5 ms for 100 ms. So the same 1 MB of memory adds 3 ms on average. The price stands in the same row: 93.6 % of the line, because a window cut at the first small queue falls below what this long path holds. With several flows, or on a shorter path, less is wasted.
- **The call beside it waits as long.** 716 ms are out of the question. With 100 KB the wait swings between 0 and 80 ms, twice the reserve of 40. (The curve shows means of half a second, so it doesn't quite touch the 0.) With a queue of its own the call would wait for little more than the packet that's on the line now, 1.2 ms. FQ-CoDel does both. [[3]](#r3)
- **The start is the worst moment.** While the window doubles, 1 MB of buffer fills and overflows several times in the first ten seconds, and that's where nearly all of its losses are. RFC 9438 recommends a rule named HyStart++ that ends the doubling earlier. [[1]](#r1) The model has neither this rule nor ECN.
- **A little buffer is needed.** With none, two packets that arrive together are already a loss.

<a id="pl-19"></a>
## `PL-19` Page Load Time vs. Bandwidth
<!-- Page Load | Where more bandwidth stops helping | From which bandwidth on only distance counts -->
From two permits to 120 every permit helped Teodor, and from 120 on none did. For a web page such a point exists for bandwidth.

```text
$ python3 pageload.py
  Mbit/s   200 ms   100 ms    20 ms
       5    5.9 s    5.3 s    4.9 s
      10    3.7 s    2.9 s    2.5 s
      25    2.5 s    1.6 s    1.1 s
      50    2.2 s    1.2 s    0.6 s
     100    2.1 s    1.1 s    0.4 s
    1000    2.0 s    1.0 s    0.2 s
```

![Three curves that fall steeply up to about 25 Mbit/s and then run flat, at 2.0 seconds for 200 ms, 1.0 for 100 ms and 0.2 for 20 ms](./figures/pageload.svg)
*Figure 17: Left of the bend the line is the limit, right of it the round trips. Computed by pageload.py for one connection without loss.*

- **From 5 to 25 Mbit/s the page to Frankfurt gets more than twice as fast. From 50 to 1,000 it gains 0.2 s.** Half the distance halves the time there.
- **By hand, 1,000 Mbit/s at 200 ms**: two round trips to connect, then flights of 10, 20, 40 packets and so on. After eight flights 255 × 14,480 = 3.7 MB would have arrived, after seven only 1.8. So 2 + 8 = 10 round trips = 2.0 s.
- **The bend was measured long ago.** In 2010 Mike Belshe of Google loaded popular sites with changing bandwidth and then with changing round trip. From 1 to 2 Mbit/s the time almost halved. From 5 to 10 it improved by only 5 %. Each cut of the round trip helped, in a nearly straight line. [[11]](#r11) Pages have grown since then, from 1,208 KB in October 2014 to 2,862 KB in July 2025 [[12]](#r12), so the bend has moved to the right.
- **What the model leaves out**: a real page needs about a hundred files, from several servers, and has to run its scripts. All of that adds waiting, not a need for bandwidth.

<a id="rc-20"></a>
## `RC-20` Bufferbloat at Home (2010)
<!-- Real Cases | Two reports with their numbers | How a copy of 20 GB showed a buffer that nobody had seen -->
**What he saw.** In mid-July 2010 [[28]](#r28) Jim Gettys, one of the authors of the X Window System, copied 20 GB from his house to MIT. A ping there took less than 10 ms when the line was idle. During the copy it took more than 1.2 seconds, many packets were lost, and browsing became painful. [[18]](#r18) A tool that sent pings all the time drew it for him: 855 ms on average over three hours, with 33 % of the pings lost. [[18]](#r18)

**Why nobody had found it.** He stopped the copy a few times to read his mail, and the network was fine at once. To look for the fault he had stopped the work that caused it. He writes that this is the "Daddy, the Internet is slow today" phenomenon. [[18]](#r18)

![At home a copy of 20 GB and the e-mail, web and ping share one path. Both end in the full buffer of the modem. Behind it a line of 2 Mbit/s leads to MIT, 9 ms away](./figures/gettys.svg)
*Figure 18: Everything that left the house stood behind the copy.*

**What happened inside.** He recorded the packets and found about 500 KB on the way, on a path of 10 ms with 2 Mbit/s upward. That path holds 2 Mbit/s × 0.01 s = 2.5 KB. The rest lay in a buffer. He plugged the computer directly into the cable modem and saw the same. In New Jersey, on a fiber line, he found 250 KB on a path of 20 ms, with a round trip of 200 ms. [[18]](#r18)

**The sum.** 500 KB at 2 Mbit/s take 2.0 s to leave. His recording of the round trips stays near 1.2 s most of the time, which is 300 KB, and jumps to 3 s where the buffer was full and many packets were dropped. [[18]](#r18) The amount changes, but the order of magnitude doesn't: over a hundred times what the path needs.

**What changed.** He gave the thing its name in December 2010. [[19]](#r19) The standard for cable modems was changed in the spring of 2011, so that operators can make the buffer smaller. In the article he expected it in homes in 2012 at the earliest. [[18]](#r18) CoDel and FQ-CoDel became RFCs in January 2018. [[14]](#r14)[[3]](#r3)

**The rule that would have shown it**: measure the round trip under load, not on an idle line. In the language of the road: the vans all arrived, so nobody looked at the lane. Only the motorbike was late.

<a id="rc-21"></a>
## `RC-21` Two Seas, Two Outcomes (2024, 2025)
<!-- Real Cases |  | Why one cut costs 5 ms, and another 100 ms and many packets -->
**What people saw.** On 17 and 18 November 2024 two cables in the Baltic Sea were cut, one between Sweden and Lithuania, one between Finland and Germany. On 5 September 2025 several cables in the Red Sea failed. RIPE NCC, which hands out internet addresses in Europe and the Middle East, has small measuring computers all over the world, and some of them ping each other every four minutes: 15 in Sweden with 5 in Lithuania, 100 in Germany with 12 in Finland. For France and India the slides give no number. So for all three days there are numbers. [[20]](#r20)[[21]](#r21)

![Three bars. Finland to Germany about 5 ms more, Sweden to Lithuania 10 to 20 ms more, both without more loss. France to India about 100 ms more, with loss up by as much as 50 percent](./figures/cuts.svg)
*Figure 19: What a cut added to the round trip on the paths that got slower. Numbers from RIPE's reports.*

| | Baltic Sea | Red Sea |
|---|---|---|
| Time | 17 November shortly before 08:00 UTC, 18 November shortly after 02:00 UTC | 5 September, about 22:45 on the slide, without a time zone. In Kentik's data one jump begins just after 22:30 UTC [[23]](#r23) |
| Slower paths | about 20 % of those between Sweden and Lithuania, 30 % between Finland and Germany | paths between France and India. The slides give no share |
| Added round trip | 10 to 20 ms for the tenth that was hit hardest. 5 ms or more for 20 % of the paths of the second cut | about 100 ms |
| Loss, as a share of tests | no more than before. Finland to Germany already had 0.5 to 1 % | up by as much as 50 % at the first outage, then some loss for 24 hours |

**What the loss counts.** A test is three pings, and for the Baltic RIPE counts it as lost if any of the three is missing. [[20]](#r20) So it isn't the share of packets, which is smaller. If every packet had the same chance, half of the tests would mean about one packet in five: 1 − 0.79³ = 51 %. For the Red Sea the slides don't define their curve.

**What happened inside.** In the Baltic there were other ways. RIPE compared 2,141 paths between Finland and Germany before and after. 29.8 % went through other networks, 48.8 % through other machines in the same networks, and the rest showed the same addresses. Some of these changes happen on any day. [[22]](#r22) The detour was short. 5 ms of round trip are 5,000 / 4.9 / 2 = 510 km more in each direction, if all of it is glass.

By the same sum 100 ms are 10,200 km more each way. How much of it was distance and how much was queues in front of the cables that were left, the slides don't say. But loss that comes together with delay is the pattern of a full queue ([LO-15](#lo-15)), and in the Baltic there was none.

**What an engineer saw from inside a cloud.** Kentik measures between the data centers of the large providers. The round trip between Mumbai and Frankfurt inside Amazon's network rose for days as well. A cloud uses the same cables as everybody. [[23]](#r23)

![A red and white ship at a pier. At the stern, on the right, a wide rounded ramp hangs over the water, and cranes stand on the deck](./figures/cable-ship.jpg)
*Figure 20: The cable ship Cable Innovator in Victoria, Canada, 2024. Ships like this one lay and repair such cables. Look at the rounded stern: the cable runs over it into the sea. The cable between Finland and Germany was repaired after ten days. [[22]](#r22) Photo: Gordon Leggett, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:2024-11-26_03_CABLE_INNOVATOR_-_IMO_9101132_%E2%80%93_Victoria,_BC_CAN.jpg). Scaled down.*

**What it means for a design.** A backup path needs two numbers, not one: how much longer it is, and how much of the traffic it can carry. The longer way slows a download, because its window needs more time for each round, and makes people in a call wait for each other. Missing capacity brings loss, and that hurts a download far more: 1 % at 200 ms leaves 0.7 Mbit/s. A call with hidden gaps survives 1 %, but hardly one piece in five. In the language of the road: in the north the detour was short, and no van more than before got lost. In the south it was long, and the lost vans suggest that its lane was full. The reports don't say how full.

# Build your own
A road with a bridge, in five steps. The first four count in minutes, like the scene, with a clock that's only pretended, so every run prints the same. The last one sends real packets.

<a id="by-22"></a>
## `BY-22` A Road in Five Steps
<!-- Build Your Own | From one van to real packets | How width, length, lane and permits become the four numbers -->
Save each file in the same folder. **Step 1** is the road: a width, a length, and the moment at which the bridge is free again.

```python
# Step 1: a road with a narrow bridge. Two vans leave the farm at the same moment.
# Run: python3 step1.py


class Road:
    def __init__(self, gap, travel):
        self.gap = gap              # minutes that one van needs for the bridge: the width
        self.travel = travel        # minutes for the rest of the way: the length
        self.free = 0               # when the bridge is free again

    def send(self, now):
        start = max(now, self.free)             # somebody may still be on the bridge
        self.free = start + self.gap
        return self.free + self.travel          # the arrival at the market


def clock(minutes):
    return f"{(6 + int(minutes) // 60) % 24:02}:{int(minutes) % 60:02}"     # minute 0 is six in the morning


if __name__ == "__main__":
    road = Road(gap=6, travel=354)
    for van in (1, 2):
        print(f"van {van} leaves at {clock(0)} and arrives at {clock(road.send(0))}")
    wide = Road(gap=0.6, travel=354)
    print(f"with a bridge ten times as wide, van 1 arrives at {clock(wide.send(0))}")
```

```text
$ python3 step1.py
van 1 leaves at 06:00 and arrives at 12:00
van 2 leaves at 06:00 and arrives at 12:06
with a bridge ten times as wide, van 1 arrives at 11:54
```

A bridge that's ten times as wide saves 5.4 minutes of six hours. The program puts the bridge directly behind the farm. For the times it makes no difference where it stands.

**Step 2** adds a lane with an end, and accidents.

```python
# Step 2: a lane in front of the bridge. It has an end, and a van that finds it full is gone.
# Run: python3 step2.py
import random
from step1 import Road


class Lane(Road):
    def __init__(self, gap, travel, room, loss=0.0, seed=4):
        super().__init__(gap, travel)
        self.room, self.loss, self.dice = room, loss, random.Random(seed)

    def send(self, now, size=1.0):              # size 1 is a van, 0.01 a motorbike
        wait = max(0.0, self.free - now)
        if wait > self.room * self.gap:         # the lane is full
            return None
        self.free = now + wait + self.gap * size
        if self.dice.random() < self.loss:      # an accident behind the bridge
            return None
        return self.free + self.travel


if __name__ == "__main__":
    for room in (80, 10):
        lane = Lane(6, 354, room)
        arrivals = [lane.send(minute) for minute in range(0, 1200, 5)]      # a van every 5 minutes, for 20 hours
        there = [a - minute for minute, a in zip(range(0, 1200, 5), arrivals) if a]
        print(f"lane for {room} vans: {len(arrivals)} left, {arrivals.count(None):2} lost, "
              f"on the way {min(there) / 60:.1f} to {max(there) / 60:.1f} hours")
```

```text
$ python3 step2.py
lane for 80 vans: 240 left,  0 lost, on the way 6.0 to 10.0 hours
lane for 10 vans: 240 left, 30 lost, on the way 6.0 to 7.0 hours
```

The vans leave every 5 minutes, and the bridge needs 6. In 20 hours that's 40 vans too many. The long lane keeps them all, and the last one needs ten hours. The short one sends 30 away and keeps the rest at seven hours at most.

**Step 3** is Teodor with his permits.

```python
# Step 3: Teodor and his receipts. He lets only so many vans be out without one.
# Run: python3 step3.py
import heapq
from step2 import Lane

BACK = 360                                      # minutes that a receipt needs to come home


def farm(permits, days=40, road=None):
    """Vans per day, hours until the receipt is back, share of vans lost. The first half is warm-up."""
    road = road or Lane(6, 354, room=80)
    home = [(0.0, None)] * permits              # when each permit is free again, and when its van had left
    end, sold, hours, sent, lost = days * 1440, 0, 0.0, 0, 0
    heapq.heapify(home)
    while home[0][0] < end:
        now, _ = heapq.heappop(home)
        arrival = road.send(now)
        back = arrival + BACK if arrival else now + 1440        # no receipt after a day: the van is lost
        heapq.heappush(home, (back, now))
        if now >= end / 2:
            sent, lost = sent + 1, lost + (arrival is None)
            if arrival:
                sold, hours = sold + 1, hours + (back - now) / 60
    return sold / (days / 2), hours / sold, lost / sent


if __name__ == "__main__":
    print("permits   vans a day   of 240   receipt after   lost")
    for permits in (2, 20, 120, 200, 300):
        a_day, hours, lost = farm(permits)
        print(f"{permits:7} {a_day:12.0f} {a_day / 240:8.1%} {hours:13.1f} h {lost:6.1%}")
```

```text
$ python3 step3.py
permits   vans a day   of 240   receipt after   lost
      2            4     1.7%          12.0 h   0.0%
     20           40    16.7%          12.0 h   0.0%
    120          240   100.0%          12.0 h   0.0%
    200          240   100.0%          20.0 h   0.0%
    300          240   100.0%          20.0 h  29.4%
```

Up to 120, each permit brings two more vans a day. From 120 to 200 a permit brings only waiting. With 300 the lane overflows. The last column is the first sign that Teodor gets, and until then he has lost eight hours.

**Step 4** puts Lerato on the road. Call it with the number of permits.

```python
# Step 4: Lerato's motorbike uses the same bridge, once an hour. Kenji begins two hours later than he could.
# Run: python3 step4.py 120     python3 step4.py 200     python3 step4.py 200 own
import heapq
import sys
from step2 import Lane
from step3 import BACK

RESERVE = 120                                   # minutes: two baskets behind the counter


def day(permits, own_lane=False):
    road = Lane(6, 354, room=80)
    events = [(6.0 * n, "van") for n in range(permits)]         # he sends them out one by one
    events += [(60.0 * n, "basket") for n in range(48)]
    heapq.heapify(events)
    trips = []
    while events and len(trips) < 48:
        now, what = heapq.heappop(events)
        if what == "van":
            arrival = road.send(now)
            if arrival:
                heapq.heappush(events, (arrival + BACK, "van"))
        elif own_lane:                          # waits only for the van that is on the bridge now
            trips.append(max(0.0, road.free - now) % 6 + 354)
        else:
            trips.append(road.send(now, size=0.01) - now)
    return trips


if __name__ == "__main__":
    if len(sys.argv) < 2 or not sys.argv[1].isdecimal() or not 1 <= int(sys.argv[1]) <= 200:
        sys.exit("Say how many permits, 1 to 200, and perhaps own: python3 step4.py 200 own")
    trips = day(int(sys.argv[1]), "own" in sys.argv[2:])
    late = [t for t in trips if t > trips[0] + RESERVE]
    print("hours on the way, every sixth basket:", " ".join(f"{t / 60:.1f}" for t in trips[::6]))
    print(f"{len(late)} of {len(trips)} baskets come too late for the show")
```

```text
$ python3 step4.py 120
hours on the way, every sixth basket: 5.9 5.9 5.9 5.9 5.9 5.9 5.9 5.9
0 of 48 baskets come too late for the show
```

**Break it**: 80 permits too many.

```text
$ python3 step4.py 200
hours on the way, every sixth basket: 5.9 5.9 5.9 11.9 13.8 13.8 13.8 13.8
34 of 48 baskets come too late for the show
```

The first baskets get through, because the lane fills only when the first receipts come home. Then the wait climbs to eight hours, and Kenji's two baskets are gone. Now the second lane:

```text
$ python3 step4.py 200 own
hours on the way, every sixth basket: 5.9 5.9 5.9 5.9 5.9 5.9 5.9 5.9
0 of 48 baskets come too late for the show
```

Teodor still has 200 permits and his vans still wait. Lerato doesn't.

**Step 5** uses the `Lane` of step 2 for real packets. A datagram is one packet of UDP, and a socket is the mailbox through which a program sends and receives them. There are three: the near end, the relay in the middle, and the far end. The relay asks the lane when a datagram arrives, keeps it in a heap, which always has the earliest one on top, and passes it on at that moment.

```python
# Step 5: real datagrams. The road is now a line of 10 Mbit/s inside this computer, 20 ms long in each direction.
# Run: python3 step5.py 20      (so many packets fit into the buffer)
#      python3 step5.py 667 pings      (667 full packets are 1 MB. Shows some of the pings, too)
import heapq
import socket
import statistics
import sys
import threading
import time
from step2 import Lane

HOST, GAP, WAY = "127.0.0.1", 0.0012, 0.020     # 1500 bytes at 10 Mbit/s take 1.2 ms


def relay(inside, target, line, stop):
    """Takes datagrams, keeps each one until the Lane says that it arrives, then hands it on."""
    held, number = [], 0
    while not stop.is_set():
        inside.settimeout(max(0.0001, min(0.05, held[0][0] - time.perf_counter())) if held else 0.05)
        try:
            data, sender = inside.recvfrom(2048)
            arrival = line.send(time.perf_counter(), size=len(data) / 1500)
            if arrival:
                number += 1
                heapq.heappush(held, (arrival, number, data))
        except socket.timeout:
            pass
        while held and held[0][0] <= time.perf_counter():
            inside.sendto(heapq.heappop(held)[2], target)
```

The rest are the two ends. A thread is a part of a program that runs beside the others. One answers pings, one uploads, one listens, and the loop at the end sends a ping every 0.2 s.

```python
def main(room, show):
    near, middle, far = (socket.socket(socket.AF_INET, socket.SOCK_DGRAM) for _ in range(3))
    for s in (near, middle, far):
        s.bind((HOST, 0))
    line, stop, uploading, rtts = Lane(GAP, WAY, room), threading.Event(), threading.Event(), {}

    def answer():                               # the far end sends each ping back, 20 ms later
        while not stop.is_set():
            data = far.recv(2048)
            if data[:4] == b"PING":
                threading.Timer(WAY, far.sendto, (data, near.getsockname())).start()

    def upload():                               # 11 Mbit/s into a line of 10
        begin, n = time.perf_counter(), 0
        while uploading.is_set():
            near.sendto(b"DATA" + bytes(1496), middle.getsockname())
            n += 1
            time.sleep(max(0.0, begin + n * GAP / 1.1 - time.perf_counter()))

    def listen():
        while not stop.is_set():
            data = near.recv(2048)
            rtts[int(data[4:8])] = (time.perf_counter() - float(data[8:])) * 1000

    threading.Thread(target=relay, args=(middle, far.getsockname(), line, stop), daemon=True).start()
    for job in (answer, listen):
        threading.Thread(target=job, daemon=True).start()
    for n in range(40):
        if n == 20:
            uploading.set()
            threading.Thread(target=upload, daemon=True).start()
        near.sendto((b"PING%04d%.6f" % (n, time.perf_counter())).ljust(64), middle.getsockname())
        time.sleep(0.2)
    uploading.clear()
    time.sleep(1.2)
    stop.set()
    for n in (0, 1, 2, 24, 29, 34, 39) if show else ():
        print(f"64 bytes from far: seq={n} time={rtts[n]:.1f} ms" if n in rtts else f"no answer for seq {n}")
    for name, part in (("quiet", range(20)), ("upload", range(20, 40))):
        got = [rtts[n] for n in part if n in rtts]
        print(f"{name}: 20 sent, {len(got)} received, {1 - len(got) / 20:.0%} loss, min/avg/max/mdev = "
              f"{min(got):.1f}/{statistics.mean(got):.1f}/{max(got):.1f}/{statistics.pstdev(got):.1f} ms")


if __name__ == "__main__":
    if len(sys.argv) < 2 or not sys.argv[1].isdecimal() or not 1 <= int(sys.argv[1]) <= 5000 or sys.argv[2:] not in ([], ["pings"]):
        sys.exit("Say how many packets fit into the buffer, 1 to 5000, and perhaps pings: python3 step5.py 667 pings")
    main(int(sys.argv[1]), "pings" in sys.argv)
```

Call it with `python3 step5.py 667 pings` and `python3 step5.py 20`. The two outputs stand in [RD-13](#rd-13). They're measured on an Apple M1 Max with macOS and look a little different each time.

The tables of Levels 2 and 3 come from `queue_delay.py`, `limits.py`, `fetch.py`, `call.py`, `loss_limit.py`, `buffer.py`, `pageload.py` and `late.py`, one folder higher.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Four questions, from a sum by hand to a surprise about ping -->
**1.** A line has 50 Mbit/s and a round trip of 30 ms. A copy program uses a window of 65,536 bytes. How fast is it, and which window would fill the line?

**2.** A modem has a buffer of 256 KB and sends 2 Mbit/s. How long can a packet wait in it? How large should the buffer be for at most 50 ms?

**3.** A line gets 10 % more than it can take, and its buffer has 20 places. The upload loses 9 % of its packets. Do pings that come at random moments lose the same share? Guess first, then count with `Lane`. Try an even upload, a random one, and a buffer that counts bytes in place of packets.

**4.** You have to bring 10 TB to another city, and then 100 TB. The line gives 941 Mbit/s of data, a courier with a suitcase of disks needs 24 hours. Which one is faster?

<details><summary>Answers</summary>

[`answers.py`](build/answers.py) computes all four.

```text
$ python3 answers.py 1
window / round trip = 17.5 Mbit/s, the line has 50
needed: 50 Mbit/s x 30 ms = 187,500 bytes
```

65,536 bytes × 8 / 0.030 s = 17.5 Mbit/s. The window is the limit. It should hold at least three times as much.

```text
$ python3 answers.py 2
256 KB at 2 Mbit/s: 1,024 ms
for 50 ms: 12,500 bytes, or 8 full packets
```

256,000 bytes × 8 / 2,000,000 bit/s is a second, far too long for a call. And a buffer for 50 ms has room for only eight packets on such a slow line.

```python
def three():
    for name, even, in_bytes in (("even upload,   places for packets", True, False), ("random upload, places for packets", False, False),
                                 ("even upload,   room for bytes", True, True)):
        dice, now, events = random.Random(1), 0.0, []
        for _ in range(100_000):                    # ms. 1.2 ms per packet fit, and 10 % more come
            now += 1.2 / 1.1 if even else dice.expovariate(1.1 / 1.2)
            events.append((now, "upload", 1))
        events += [(dice.uniform(1000, 100_000), "ping", 0.04) for _ in range(500)]
        line, count = Lane(1.2, 20, room=20), {"upload": [0, 0], "ping": [0, 0]}
        for now, who, size in sorted(events):
            line.room = 20 - size if in_bytes else 20       # in bytes, a packet has to fit in whole
            count[who][0] += 1
            count[who][1] += line.send(now, size) is None
        print(name + ": " + ", ".join(f"{lost / sent:.1%} of the {who}" for who, (sent, lost) in count.items()) + " lost")
```

```text
$ python3 answers.py 3
even upload,   places for packets: 9.1% of the upload, 54.4% of the ping lost
random upload, places for packets: 8.9% of the upload, 9.4% of the ping lost
even upload,   room for bytes: 9.1% of the upload, 0.2% of the ping lost
```

It depends on the rhythm and on the buffer. An even upload arrives just when a place has become free, and a ping meets a full lane more often than not. If the upload comes at random too, both lose the same. And if the buffer counts bytes, there's nearly always room for 64 of them, so ping reports almost no loss while the upload loses one packet in eleven. The loss that `ping` reports can be far above or far below the loss of a transfer.

```text
$ python3 answers.py 4
10 TB: 24 h over the line, a suitcase that needs 24 h carries 0.9 Gbit/s
100 TB: 236 h over the line, a suitcase that needs 24 h carries 9.3 Gbit/s
```

The line needs 10 TB × 8 / 941 Mbit/s = 23.6 h. At 10 TB they're equal, at 100 TB the suitcase wins by a factor of ten. It has a huge bandwidth and a latency of a day. Copying onto the disks and off again isn't counted, and it often takes longer than the trip.

</details>

# Reference
What to look up later: common mistakes, formulas, words and sources.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right -->
| People say | What's true |
|---|---|
| "The line is slow, we need more bandwidth" | Only if the line is the smallest limit. For the backup it was the largest: 941 against 3.3 Mbit/s |
| "1 Gbit/s is faster than 100 Mbit/s" | For a large file, yes. A single full packet arrives about 0.1 ms sooner: 12 µs instead of 120 µs to push out |
| "0.1 % loss is nothing" | For a call, nearly. For one flow over 200 ms it takes more than 99 % of 1 Gbit/s |
| "Lost packets are bad, so a bigger buffer is better" | Above 100 % load no buffer loses less than 1 − 1 / load. A bigger one gets down to that and adds delay for everybody |
| "The speed test is fine, so the network is fine" | It measures many flows to a near server on a line that was idle before |
| "Ping shows no loss" | 20 pings miss 1 % of loss in four of five tests |
| "Jitter is 3 ms, so a reserve of 3 ms is enough" | The reported value is a smoothed average. A piece in the same call came 30 ms late |
| "The line is at 30 %, so there can't be a queue" | An average over minutes hides seconds at 100 % |

<a id="rf-25"></a>
## `RF-25` Formulas
<!-- Reference |  | Every formula of the page with one value -->
| Quantity | Formula | Example |
|---|---|---|
| Propagation | km × 4.9 µs | 9,800 km: 48 ms |
| Serialization, or wait behind a full buffer | bytes × 8 / bandwidth | 1,500 bytes at 10 Mbit/s: 1.2 ms, 1 MB: 800 ms |
| Wait at random arrivals | u / (1 − u) × time per packet | 95 % at 10 Mbit/s: 22.8 ms |
| Loss above 100 % load | 1 − 1 / load | 120 %: 16.7 % |
| Bandwidth-delay product | bandwidth × round trip | 1 Gbit/s × 200 ms: 25 MB |
| Speed by window | window × 8 / round trip | 4 MiB at 200 ms: 168 Mbit/s |
| Speed by loss, Reno | 1.22 / √p packets per round trip | 0.1 % at 200 ms: 2.3 Mbit/s |
| Speed by loss, CUBIC | 1.054 × (round trip / p)^¾ packets per round trip, never less than Reno | 0.1 % at 200 ms: 3.3 Mbit/s |
| Nothing lost in n packets | (1 − p)ⁿ | 20 pings at 1 %: 82 % |
| Several lines in a row | delays add up, the smallest bandwidth counts, shares that survive multiply | three lines with 1 % loss: 1 − 0.99³ = 2.97 % |

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | The words of this page in one line each -->
| Word | Meaning |
|---|---|
| Bufferbloat | a buffer so large that it stores delay |
| CoDel, FQ-CoDel | rules for a queue: drop when the wait is long, and give each flow its own queue |
| CUBIC, Reno, BBR | rules by which a TCP sender chooses its window or speed |
| E-model | the ITU's formula for how good a voice connection is, from 0 to about 93 |
| Jitter | how much the travel time changes. RTP, `ping` and people compute it differently |
| RTP, RTCP | the packets of a live voice or picture, and the reports about them |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 9438, *CUBIC for Fast and Long-Distance Networks*, 2023: average window [link](https://www.rfc-editor.org/rfc/rfc9438.txt) | `read` |
| <a id="r2"></a>2 | Linux 6.18, `net/ipv4/tcp_bbr.c`, comment at the top [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp_bbr.c) | `read` |
| <a id="r3"></a>3 | RFC 8290, *The Flow Queue CoDel Packet Scheduler and Active Queue Management Algorithm*, 2018 [link](https://www.rfc-editor.org/rfc/rfc8290.txt) | `read` |
| <a id="r4"></a>4 | RFC 6928, *Increasing TCP's Initial Window*, 2013 [link](https://www.rfc-editor.org/rfc/rfc6928.txt) | `read` |
| <a id="r5"></a>5 | Linux 6.18, `Documentation/networking/ip-sysctl.rst`, `tcp_wmem` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/Documentation/networking/ip-sysctl.rst) | `read` |
| <a id="r6"></a>6 | RFC 3550, *RTP: A Transport Protocol for Real-Time Applications*, 2003, section 6.4 [link](https://www.rfc-editor.org/rfc/rfc3550.txt) | `read` |
| <a id="r7"></a>7 | RFC 6716, *Definition of the Opus Audio Codec*, 2012 [link](https://www.rfc-editor.org/rfc/rfc6716.txt) | `read` |
| <a id="r8"></a>8 | ITU-T Recommendation G.114, *One-way transmission time*, May 2003 [link](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-G.114-200305-I!!PDF-E&type=items) | `read` |
| <a id="r9"></a>9 | Flach and others, "An Internet-Wide Analysis of Traffic Policing", *SIGCOMM* 2016, abstract [link](https://research.google/pubs/an-internet-wide-analysis-of-traffic-policing/) | `read` |
| <a id="r10"></a>10 | RFC 3819, *Advice for Internet Subnetwork Designers*, 2004, section 8.5 with the formula of Mathis, Semke, Mahdavi and Ott [link](https://www.rfc-editor.org/rfc/rfc3819.txt) | `read` |
| <a id="r11"></a>11 | Grigorik, *High Performance Browser Networking*, chapter 10, with Belshe's measurements of 2010 [link](https://hpbn.co/primer-on-web-performance/) | `read` |
| <a id="r12"></a>12 | HTTP Archive, *Web Almanac 2025*, chapter Page Weight [link](https://almanac.httparchive.org/en/2025/page-weight) | `read` |
| <a id="r13"></a>13 | Verizon Business, *IP Latency Statistics* and targets, opened December 2026 [link](https://www.verizon.com/business/terms/latency/) | `read` |
| <a id="r14"></a>14 | RFC 8289, *Controlled Delay Active Queue Management*, 2018 [link](https://www.rfc-editor.org/rfc/rfc8289.txt) | `read` |
| <a id="r15"></a>15 | iputils 20250605, `ping/ping_common.c`, the last lines of the output [link](https://raw.githubusercontent.com/iputils/iputils/20250605/ping/ping_common.c) | `read` |
| <a id="r16"></a>16 | ITU-T Recommendation G.107, *The E-model*, June 2015, equations 7-1 and 7-29 [link](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-G.107-201506-I!!PDF-E&type=items) | `read` |
| <a id="r17"></a>17 | ITU-T Recommendation G.113, September 2024, Appendix I: values for G.711 [link](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-G.113-202409-I!!PDF-E&type=items) | `read` |
| <a id="r18"></a>18 | Gettys, Nichols, "Bufferbloat: Dark Buffers in the Internet", *ACM Queue*, November 2011, with figure 2 [link](https://web.mit.edu/6.033/2015/wwwdocs/papers/gettys.pdf) | `read` |
| <a id="r19"></a>19 | Gettys, "The criminal mastermind: bufferbloat!", 3 December 2010 [link](https://gettys.wordpress.com/2010/12/03/introducing-the-criminal-mastermind-bufferbloat/) | `read` |
| <a id="r20"></a>20 | Aben, "Does the Internet Route Around Damage? Baltic Sea Cable Cuts", *RIPE Labs*, November 2024 [link](https://labs.ripe.net/author/emileaben/does-the-internet-route-around-damage-baltic-sea-cable-cuts/) | `read` |
| <a id="r21"></a>21 | Strachan (RIPE NCC), slides at LINX 125, 20 November 2025, with the Red Sea [link](https://www.linx.net/wp-content/uploads/2025/11/Alastair-Strachan-Baltic-Cuts.pdf) | `read` |
| <a id="r22"></a>22 | Aben, "A Deep Dive Into the Baltic Sea Cable Cuts", *RIPE Labs*, with the repair of 28 November 2024 [link](https://labs.ripe.net/author/emileaben/a-deep-dive-into-the-baltic-sea-cable-cuts/) | `read` |
| <a id="r23"></a>23 | Kentik, "Subsea Cables Parted in Red Sea Again", September 2025 [link](https://www.kentik.com/blog/subsea-cables-parted-in-red-sea-again) | `read` |
| <a id="r24"></a>24 | `tc-cake(8)`, Linux manual page, opened December 2026 [link](https://man7.org/linux/man-pages/man8/tc-cake.8.html) | `read` |
| <a id="r25"></a>25 | RFC 7587, *RTP Payload Format for the Opus Speech and Audio Codec*, 2015, section 3.3: the copy belongs to the previous packet [link](https://www.rfc-editor.org/rfc/rfc7587.txt) | `read` |
| <a id="r26"></a>26 | Netflix, "FAST.com Now Measures Latency and Upload Speed", 17 July 2018 [link](https://about.netflix.com/en/news/fast-com-now-measures-latency-and-upload-speed) | `read` |
| <a id="r27"></a>27 | Apple, "Test Wi-Fi networks with Apple Network Responsiveness", opened December 2026 [link](https://support.apple.com/en-us/101942) | `read` |
| <a id="r28"></a>28 | Gettys, "Whose house is of glasse, must not throw stones at another", 6 December 2010 [link](https://gettys.wordpress.com/2010/12/06/whose-house-is-of-glasse-must-not-throw-stones-at-another/) | `read` |
