<!-- NW-11.38 | deep | M -->
# Retransmission
`NW-11.38` [Networking](../../README.md) › Transport › TCP · about 64 minutes

Networks lose messages and tell nobody. Retransmission is how a sender finds out all the same, and sends the missing piece again. It decides whether a lost packet costs you a quarter of a second, a full second, or a quarter of an hour. After this page you can read the acknowledgments of a connection, compute its timer by hand, set the two options that keep a program from hanging on a dead server, and you've built a sender that repairs its own losses.

**Needs**: [Three-Way Handshake](../three-way-handshake/README.md). **Leads to**: [Congestion Control (CUBIC, BBR)](../congestion-control/README.md), [Head-of-Line Blocking](../head-of-line-blocking/README.md), [QUIC](../../udp-quic/quic/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Twenty Parcels</a></td><td>How a sender learns of a lost parcel that nobody reports</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Last Parcel</a></td><td>What to do if silence is the only sign</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Retransmission</a></td><td>The same post between a phone and a photo server, five times a second</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Numbers -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Numbers</h3>
    <h8>What the two sides tell each other</h8></td>
    <td nowrap><code>SQ-04</code></td><td><a href="#sq-04">Sequence Numbers & Cumulative ACKs</a></td><td>Why an ACK names the next byte, and why a lost ACK does no harm</td></tr>
    <!-- The Timer -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Timer</h3>
    <h8>Acting on silence</h8></td>
    <td nowrap><code>TO-05</code></td><td><a href="#to-05">Retransmission Timeout (RTO)</a></td><td>How long to wait, computed by hand from six round trips</td></tr>
    <tr><td nowrap><code>BO-06</code></td><td><a href="#bo-06">Exponential Backoff</a></td><td>Why each wait is twice as long as the one before</td></tr>
    <!-- Reading the ACKs -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reading the ACKs</h3>
    <h8>Acting on a pattern</h8></td>
    <td nowrap><code>FR-07</code></td><td><a href="#fr-07">Duplicate ACKs & Fast Retransmit</a></td><td>Why three repeated ACKs are enough proof</td></tr>
    <tr><td nowrap><code>SK-08</code></td><td><a href="#sk-08">Selective Acknowledgment (SACK)</a></td><td>Why two holes shouldn't cost two round trips</td></tr>
    <tr><td nowrap><code>TP-09</code></td><td><a href="#tp-09">Tail Loss Probe (TLP)</a></td><td>What to do if the last segment is the one that's lost</td></tr>
    <!-- Choosing -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Choosing</h3></td>
    <td nowrap><code>CP-10</code></td><td><a href="#cp-10">Loss Recovery Compared</a></td><td>What each way to notice a loss costs, for seven kinds of trouble</td></tr>
    <tr><td nowrap><code>TK-11</code></td><td><a href="#tk-11">TCP_USER_TIMEOUT & Keepalive</a></td><td>How to learn in 25 seconds that the other side is gone</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 22 minutes</td></tr>
    <!-- On the Wire -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>On the Wire</h3>
    <h8>From loss to repair</h8></td>
    <td nowrap><code>SM-12</code></td><td><a href="#sm-12">One Loss in Slow Motion</a></td><td>Every ACK between the loss of segment 7 and its repair</td></tr>
    <tr><td nowrap><code>PK-13</code></td><td><a href="#pk-13">SACK Option Format</a></td><td>The third repeated ACK byte by byte, and why four ranges are the limit</td></tr>
    <!-- Inside the Sender -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Inside the Sender</h3>
    <h8>What the kernel does with it</h8></td>
    <td nowrap><code>RK-14</code></td><td><a href="#rk-14">RACK & the Reordering Window</a></td><td>Why the time of sending says more than the count of ACKs</td></tr>
    <tr><td nowrap><code>LT-15</code></td><td><a href="#lt-15">Probe & Timer in Linux</a></td><td>Why the probe saves much on a short path and nothing on a long one</td></tr>
    <tr><td nowrap><code>MN-16</code></td><td><a href="#mn-16">Minimum RTO</a></td><td>What a timer without a lower limit does, and what the limit costs inside a data center</td></tr>
    <!-- Measuring -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Measuring</h3>
    <h8>Which answer belongs to which copy</h8></td>
    <td nowrap><code>KA-17</code></td><td><a href="#ka-17">Karn's Algorithm & Timestamps</a></td><td>What a round trip means if a segment was sent twice</td></tr>
    <tr><td nowrap><code>SP-18</code></td><td><a href="#sp-18">Spurious Retransmissions & DSACK</a></td><td>How the sender learns that it was wrong, and takes it back</td></tr>
    <tr><td nowrap><code>PW-19</code></td><td><a href="#pw-19">Sequence Number Wraparound (PAWS)</a></td><td>Why a number of 32 bits is used twice within a minute, and what tells old from new</td></tr>
    <!-- In Production -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>In Production</h3>
    <h8>Finding the sick link</h8></td>
    <td nowrap><code>MO-20</code></td><td><a href="#mo-20">Retransmission Rate Monitoring</a></td><td>Which counters to read, and why the average hides a broken cable</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What broke</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">Hung Database Connections (Close, 2022)</a></td><td>Why programs waited 15 minutes for a database that was back much sooner</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">SACK Panic (2019)</a></td><td>How a list of ranges from a stranger could stop a Linux server</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 13 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, no installation</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">A Sender in Six Steps</a></td><td>From a line that loses segments to RACK and the probe</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Real Packets & Exercises</a></td><td>The same sender over UDP on your own computer, and four questions with answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>Every formula and short word of the page in one place</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A clockmaker, a customer and the mail. No computer needed.

<a id="id-01"></a>
## `ID-01` Twenty Parcels
<!-- The Idea | A scene | How a sender learns of a lost parcel that nobody reports -->
Alfonso repairs tall clocks. He has sold one to Linnea, who lives far away, and he sends it in 20 numbered parcels. His bicycle carries one at a time, so one leaves each day: number 1 on day 1, number 20 on day 20. A parcel needs five days. Linnea has to build the clock in the order of the numbers.

![A tall dark clock with a white dial stands against a brick wall. Its long wooden case reaches from the floor to well above the seat of the chair beside it](./figures/tall-clock.jpg)
*Figure 1: Behind the narrow door of such a clock hang the weights and the pendulum. Taken apart, it fills many parcels. Photo: Malcolmxl5, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Lartington_Station_grandfather_clock_Oct25_01.jpg). Scaled down.*

Whenever a parcel arrives, Linnea sends a card the same evening. It doesn't say "number 6 came". It says how far she is: **"I have everything up to 6."** The card needs five days too, so Alfonso reads about a parcel ten days after he sent it.

Number 7 is the pendulum, and it falls off a truck. No one at the post office notices, and no one writes to Alfonso. What Linnea sees is this: on day 12 nothing comes. On day 13 number 8 comes. She can't use it yet, so it goes into the hallway.

![A clock case without its dial and pendulum on the left. Linnea stands in the middle and says: I can't go on without 7. On the right parcels 8 to 19 are piled up](./figures/hallway.svg)
*Figure 2: One missing parcel makes twelve others useless. Linnea has them, but she can't go on building.*

Her card on that evening says: "I have everything up to 6. I also have 8." The next one: "Everything up to 6. I also have 8 to 9." Nowhere does it say that something is lost. Alfonso has to read it from what stays the same.

![Alfonso reads three cards on days 18, 19 and 20. Each says everything up to 6, and also 8, then 8 to 9, then 8 to 10. After the third he says: Three. It's lost](./figures/three-cards.svg)
*Figure 3: One parcel can overtake another. If three have overtaken number 7, a loss is more likely than a delay.*

On day 20 Alfonso sends number 7 once more. He always keeps a second copy of each part until Linnea has confirmed it. On day 25 the pendulum arrives, together with number 20. Linnea takes everything from the hallway, and her next card says: "Everything up to 20." It jumps over thirteen numbers.

![Linnea's house on day 25. The clock has its dial and its pendulum, the hallway is empty, and Linnea writes a card: Everything up to 20](./figures/day-25.svg)
*Figure 4: One parcel closes the hole, and all the others can be used at once.*

**A lost card does no harm**, by the way. If "everything up to 4" disappears in the mail, "everything up to 5" comes a day later and says it all.

<a id="id-02"></a>
## `ID-02` The Last Parcel
<!-- The Idea |  | What to do if silence is the only sign -->
Now suppose that number 7 came through, and the truck loses number 20, the winding key. This is worse. No parcel follows it, so nothing arrives behind the hole, and Linnea has no reason to write. On day 29 Alfonso reads "everything up to 19". Then his mailbox stays empty.

He has only his calendar. How long does an answer usually take, and how much does that vary? If it's always ten days, silence means something soon after. If it's sometimes six and sometimes sixteen, he has to wait longer. To be safe, he counts twice the usual ten days, from the last card that told him something new.

![Alfonso on day 29 with the card everything up to 19, on days 30 to 48 with an empty mailbox, and on day 49 with a calendar. Twice the usual time has passed, and he sends number 20 again](./figures/last-parcel.svg)
*Figure 5: After twice the usual time he asks, and his question is a second copy of number 20. Any answer to it tells him what Linnea has.*

Whatever date he chooses can be wrong in two ways.

![Two pictures. Too early: Linnea holds two winding keys. Too late: the clock is built up to number 19 and stands still, and she says: it only needs the key](./figures/early-late.svg)
*Figure 6: Too early wastes a parcel. Too late wastes days. Without more information Alfonso can only choose which mistake he prefers.*

And if no card comes at all, for weeks? Then he sends the parcel again, but each time he waits twice as long as before. Perhaps the road is blocked, and a daily pile of parcels in front of it helps nobody. Some day he gives up. When, is his decision too. Nobody will tell him that Linnea has moved away.

<a id="id-03"></a>
## `ID-03` Retransmission
<!-- The Idea |  | The same post between a phone and a photo server, five times a second -->
Your phone loads a photo. The server cuts it into numbered pieces, and each one travels alone through a dozen machines. A machine that has too much to do throws pieces away. A radio signal is disturbed for a moment. In both cases the piece is simply gone. Your phone sends short notes back: "I have everything up to 6, and also 8 to 10." From these notes and from a clock the server concludes what to send again.

![A phone and a photo server. The pieces 8, 9 and 10 of a photo go to the phone, the note up to 6, also 8 to 10 goes back to the server](./figures/phone-server.svg)
*Figure 7: The server is Alfonso, your phone is Linnea. A day of the story is 20 thousandths of a second here.*

| Word | With the clock | What it means |
|---|---|---|
| Segment | a parcel | one numbered piece of the data, sent on its own |
| Acknowledgment | "everything up to 6" | a note from the receiver that says how far it has everything |
| Selective acknowledgment | "I also have 8 to 10" | the second half of the note: what has arrived behind a hole |
| Out-of-order queue | the hallway | where the receiver keeps pieces that came too soon |
| Round trip | ten days from parcel to card | the time from sending something until the answer is back |
| Timer | the calendar | how long the sender waits for news before it acts on silence |
| Retransmission | number 7 leaves again on day 20 | sending the same piece once more |

**Where the picture stops being true.** Parcels are numbered one by one. A computer numbers every single byte, and a byte is about one letter of text. The server also doesn't wait a day between two pieces. It sends many at once, within a fraction of a thousandth of a second. And Linnea reads her cards herself, while in your phone the notes are written by the software that runs the phone itself, not by the app that shows the photo. They say "it's in the hallway", not "the clock is built": the program that wanted the data may not have looked at the piece yet, or it may have crashed.

**Where you've met it.** A photo or a web page that stops halfway and then appears in one go often has this cause. So can a program that hangs for minutes after you've left the reach of the Wi-Fi: it still believes that an answer will come. Not every service repeats what's lost. In a video call a word that comes a second late is useless, so many calls skip it, and you hear a gap.

**In one breath.** Nobody tells a sender that something got lost. It sees it from the receiver's notes, when later pieces arrive and an earlier one doesn't, or from a clock, when no notes come at all. Then it sends the piece again, and the hard part is to do so neither too early nor too late.

How does a server turn "three have overtaken it" and "the usual time" into rules that a program can follow?

# Level 2: How it works
The mail becomes a connection between a server in Frankfurt and a phone in São Paulo. A **server** is a computer that answers requests, here for the photo. The rules by which the two number, confirm and repeat are called **TCP**, and the part of the operating system that follows them is the **kernel**. Where the page gives a system's own numbers, they're those of Linux, the kernel of a great many servers and of every Android phone. A segment travels inside a **packet**, which adds the addresses, like the label on a parcel. The program that wants the photo is the **application**: it asks the kernel for bytes and gets them only in order.

![The server keeps copies of segments 7 to 10 and one timer. Segments go to the phone, where 8, 9 and 10 lie in a queue. The phone expects 7 next, its acknowledgments go back to the server, and its application has 1 to 6](./figures/parts.svg)
*Figure 8: The sender remembers what isn't confirmed yet, and has one timer for the whole connection. The receiver remembers what comes next, and what came too soon.*

The way of a segment through these parts:

1. The server gives the segment a number, sends it, and keeps a copy.
2. If no timer is running, it starts one.
3. The phone gets the segment. If it's the expected one, its bytes go to the application. If it's a later one, it goes into the queue.
4. The phone answers with an acknowledgment, short **ACK**: the number that it expects next, and the ranges that it has beyond.
5. An ACK that confirms something new lets the server throw copies away and start the timer again.
6. If the ACKs show a hole, or the timer ends, the server sends the oldest missing segment once more.

## Reference path
| Parameter | Value | Origin |
|---|---|---|
| Round trip | 200 ms, 100 ms each way. The same path as in [Three-Way Handshake](../three-way-handshake/README.md) | set |
| Speed of the line | 1 Gbit/s, a billion bits a second, and 8 bits are a byte. So a full packet needs 1,538 bytes × 8 / 1 Gbit/s = 12.3 µs. That's 1,448 bytes of data and 90 for addresses, numbers and the gap between two packets | set, calc |
| Random loss | 0.1 %, one packet of 1,000 | set |
| The photo | 20 segments of 1,448 bytes = 28,960 bytes | set, calc |
| Pace in the examples | one segment every 20 ms, so that each step can be seen. Segment 1 leaves at 20 ms, segment 20 at 400 ms | set |
| A day of the story | 20 ms: day 7 is 140 ms | set |
| Pace in reality | all 20 at once, in 20 × 12.3 µs = 0.25 ms, if the connection has already carried enough data. A new one on Linux sends 10 and waits for their ACKs ([Congestion Control](../congestion-control/README.md)). [[5]](#r5) Both paces are computed in [CP-10](#cp-10) | calc |
| ACKs | one for each segment, at once | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. A millisecond (ms) is a thousandth of a second, a microsecond (µs) a millionth.

One packet of 1,000 sounds harmless. A web page of 1.2 MB is 829 segments, so it loses 0.8 of them on average, and only 0.999^829 = 44 % of such pages come through whole (**calc**).

<a id="sq-04"></a>
## `SQ-04` Sequence Numbers & Cumulative ACKs
<!-- Numbers | What the two sides tell each other | Why an ACK names the next byte, and why a lost ACK does no harm -->
Linnea writes how far she is, not which parcel came. TCP does the same, with bytes. Each byte of a connection has a **sequence number**, a segment carries the number of its first byte, and an ACK names the next byte that the receiver expects. Everything before it is there. That's why it's called **cumulative**. [[1]](#r1)

If the photo starts at byte 1,000, segment n starts at 1,000 + (n − 1) × 1,448:

| Arrives | Its bytes | The ACK says | In words |
|---|---|---:|---|
| segment 1 | 1,000 to 2,447 | 2,448 | send me 2,448 next |
| segment 6 | 8,240 to 9,687 | 9,688 | everything up to 6 |
| segment 7 is lost | 9,688 to 11,135 | | |
| segment 8 | 11,136 to 12,583 | 9,688 | still only up to 6 |

As long as segment 7 is missing, every ACK says 9,688, whatever else arrives.

- **A lost ACK is repaired by the next one.** It confirms the same bytes and more. Only the last ACK has no successor.
- **ACKs aren't confirmed themselves.** Otherwise the two sides would never stop. What a sender can and can't know in principle is the subject of [Two Generals Problem](../../../distributed-systems/fundamental-limits/two-generals-problem/README.md).
- **An ACK comes from the kernel.** It says that the bytes have reached the computer. Whether the application has read them, or saved them, only an answer of the application can say.
- **A real receiver often waits a moment** and confirms two segments with one ACK ([Nagle's Algorithm & Delayed ACKs](../nagles-algorithm-delayed-acks/README.md)). A segment that arrives out of order is answered at once. [[2]](#r2)

The copy at the sender has a price. At 1 Gbit/s and 200 ms, 1 Gbit/s × 0.2 s / 8 = 25 MB are on their way and must be kept. If one segment is missing, everything behind it piles up in the receiver's queue, up to the limit that the receiver has set. Then the sender has to stop until the hole is closed. That limit is the subject of [Flow Control](../flow-control/README.md). What the application waits for meanwhile is [Head-of-Line Blocking](../head-of-line-blocking/README.md).

<a id="to-05"></a>
## `TO-05` Retransmission Timeout (RTO)
<!-- The Timer | Acting on silence | How long to wait, computed by hand from six round trips -->
"How long does an answer usually take, and how much does that vary?" The kernel answers both questions for each connection, all the time. It measures how long ACKs take, and keeps two numbers: the usual round trip (**SRTT**, smoothed round-trip time) and how far a measurement usually strays from it (**RTTVAR**). The wait is the first plus four times the second. It's called **RTO**, retransmission timeout. [[3]](#r3)

```text
first measurement R      SRTT = R            RTTVAR = R / 2
each later one           RTTVAR = 3/4 × RTTVAR + 1/4 × |SRTT − R|
                         SRTT   = 7/8 × SRTT   + 1/8 × R
always                   RTO = SRTT + 4 × RTTVAR, and at least 1 second
```

Six round trips of the reference path, the fifth one a slow one:

```text
$ python3 step3.py
round trip   usual   strays   usual + 4 x strays   with a floor of 1000
    200 ms   200.0    100.0                600.0                 1000.0
    210 ms   201.2     77.5                511.2                 1000.0
    190 ms   199.8     60.9                443.6                 1000.0
    200 ms   199.9     45.7                382.8                 1000.0
    260 ms   207.4     49.3                404.7                 1000.0
    200 ms   206.5     38.9                361.9                 1000.0
```

**The second row by hand.** RTTVAR = 3/4 × 100 + 1/4 × |200 − 210| = 77.5. SRTT = 7/8 × 200 + 1/8 × 210 = 201.25. Wait = 201.25 + 4 × 77.5 = 511.25 ms.

- **A quiet path makes the timer short.** Four calm round trips bring the wait from 600 to 383 ms.
- **One slow answer makes it longer**: 260 ms instead of 200 lifts the wait by 22 ms, although the usual time moves by only 7.5.
- **The last column is the rule of the standard**: never less than a second. Why there's a minimum at all, and why Linux takes another one, is in [MN-16](#mn-16).
- **Before the first measurement** the wait is one second. [[3]](#r3)

![Thirty measured round trips, 200 ms and from the 16th on 300 ms. The usual time follows slowly. The wait by the formula falls to 220 ms, is overrun by the first slow answer, rises to 474 ms and falls again. The wait of Linux stays at 400 ms or more](./figures/learning.svg)
*Figure 9: On a calm path the formula alone gets too confident: 220 ms, and the first answer that takes 300 ms finds the timer already ringing. Afterwards it's careful for a while. Computed by [`step3.py`](build/step3.py)'s Estimate from set round trips.*

<a id="bo-06"></a>
## `BO-06` Exponential Backoff
<!-- The Timer |  | Why each wait is twice as long as the one before -->
If the second copy brings no news either, the sender waits twice as long, then four times, then eight times. The standard demands the doubling. [[3]](#r3) If the road is jammed, impatient senders keep it jammed. And if the other side is gone, frequent tries don't bring it back.

On Linux the first wait is never shorter than 0.2 seconds, and none is longer than 120. It sends the same segment again up to 15 times. [[4]](#r4) [[5]](#r5) Added up, that's 924.6 seconds, more than 15 minutes:

![A staircase over 925 seconds. Ten copies have left after 102 seconds. From then on one follows every 102 to 120 seconds until the connection ends with ETIMEDOUT](./figures/backoff.svg)
*Figure 10: Most of the tries happen in the first two minutes, and most of the waiting after them. Computed with the rule of Linux 6.18 from a first wait of 0.2 s, as in [`timers.py`](timers.py).*

**By hand**: 0.2 + 0.4 + 0.8 + ... + 102.4 is 0.2 × (2^10 − 1) = 204.6 seconds for the first ten waits. Six waits of 120 seconds follow: 204.6 + 720 = 924.6. That's 16 waits for 15 repeats, because after the last repeat it also waits. Then the kernel gives up, and the application gets the error `ETIMEDOUT`, "timed out".

The same idea between programs, with chance added so that a thousand clients don't return at the same moment, is [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md).

<a id="fr-07"></a>
## `FR-07` Duplicate ACKs & Fast Retransmit
<!-- Reading the ACKs | Acting on a pattern | Why three repeated ACKs are enough proof -->
Alfonso didn't wait for his calendar. Three cards with the same "up to 6" were enough. TCP calls them **duplicate ACKs**: the number doesn't move although segments arrive. After the third one the sender repeats the missing segment at once. That's **fast retransmit**. [[2]](#r2) This is what it reads, if nobody repairs anything:

```text
$ python3 step1.py 7
day  7.0   140 ms  number 7 is lost
day 18.0   360 ms  card: everything up to 6, also 8
day 19.0   380 ms  card: everything up to 6, also 8 to 9
day 20.0   400 ms  card: everything up to 6, also 8 to 10
...
```

On the reference path segment 7 leaves at 140 ms and is lost. Segments 8, 9 and 10 arrive at 260, 280 and 300 ms, and their ACKs are back at 360, 380 and 400. So 7 leaves again at 400 ms and closes the hole at 500. With the timer alone it would leave at 320 + 1,000 = 1,320 ms: the last ACK with news came at 320, and it started the clock again.

- **Why not after the first?** Packets overtake each other, for example when two take different ways. Two overtakers are accepted, three aren't. The number is a compromise that has been in use for decades, not a law of nature. [RK-14](#rk-14) replaces it.
- **It needs traffic behind the hole.** If fewer than three segments follow, there can't be three repeats. That's the subject of [TP-09](#tp-09).
- **The sender also slows down**, because a loss often means that the path is full. By how much is up to [Congestion Control](../congestion-control/README.md).

<a id="sk-08"></a>
## `SK-08` Selective Acknowledgment (SACK)
<!-- Reading the ACKs |  | Why two holes shouldn't cost two round trips -->
"Everything up to 6" shows only the first hole. If 7 and 9 are both lost, a sender that reads nothing else repairs 7, waits a round trip for the next ACK, reads "up to 8", and only then learns about 9. The second half of Linnea's card solves this. In TCP it's called **SACK**: up to four ranges that have arrived behind the hole, and three if the ACK also carries timestamps (the clock times of [KA-17](#ka-17)), as it usually does on Linux. [[6]](#r6)

```text
$ python3 step4.py 7,9
day  7.0   140 ms  number 7 is lost
day  9.0   180 ms  number 9 is lost
day 21.0   420 ms  number 7 again: three more cards say 'up to 6'
day 31.0   620 ms  number 9 again: the card stops at the next hole
Linnea: complete after 720 ms. 22 sent, 0 arrived twice
```

```text
$ python3 step5.py 7,9
day  7.0   140 ms  number 7 is lost
day  9.0   180 ms  number 9 is lost
day 21.0   420 ms  number 7 again: 3 later ones are there
day 22.0   440 ms  number 9 again: 3 later ones are there
Linnea: complete after 540 ms. 22 sent, 0 arrived twice
```

Without SACK the photo is complete after 720 ms, with it after 540. Every further hole costs another round trip of 200 ms without it.

- **Both sides must know it.** They agree on SACK in the first two packets of the handshake. [[6]](#r6)
- **It's a hint, not a promise.** The receiver may throw away what it has only reported in a range, for example if it runs out of memory. So the sender keeps its copy until the cumulative number has passed it. [[6]](#r6)

<a id="tp-09"></a>
## `TP-09` Tail Loss Probe (TLP)
<!-- Reading the ACKs |  | What to do if the last segment is the one that's lost -->
If segment 20 is lost, nothing follows it, and no ACK repeats itself. Only the timer is left. That isn't rare. Google measured its own services in 2013: nearly 10 % of the connections lost at least one packet, 77 % of these losses were repaired by a timeout, and about 35 % were single packets at the end. [[7]](#r7)

The cure is Alfonso's question. After **two** usual round trips without news the sender sends one more segment to provoke an answer. If it has new data and may send it, it takes that, otherwise it repeats the last segment. In our photo nothing new is left, so it's number 20. (If only one segment is unconfirmed, as here, the standard lets a sender wait a little longer, because the receiver may be holding its ACK back. On the reference path it never does.) This is called **tail loss probe**. If the original was lost, the hole is closed. If others are missing before it, the ACK of the probe shows them. [[8]](#r8)

![Segment 20 leaves the server at 400 ms and is lost. The ACK next 20 arrives at 580. The probe leaves at 980 and is confirmed at 1,180. Without it, the timer would send the segment at 1,580](./figures/tail.svg)
*Figure 11: The last ACK with news arrives at 580 ms. The probe leaves two round trips later, the timer of the standard after a second.*

A lost end therefore stays the most expensive loss. The probe makes it cheaper, from 1,180 ms of delay to 580, but a hole in the middle costs only 260. For Linux the times are different again: see [LT-15](#lt-15).

<a id="cp-10"></a>
## `CP-10` Loss Recovery Compared
<!-- Choosing |  | What each way to notice a loss costs, for seven kinds of trouble -->
The four ways don't compete. A sender uses all of them, and the first one that can know acts:

```mermaid
flowchart TB
    A["A segment isn't confirmed"] --> B{"Did later segments<br/>arrive?"}
    B -- "yes" --> C["The ACKs show the hole:<br/>send it again after about<br/>one round trip"]
    B -- "no news at all" --> D["After two round trips:<br/>send the last one<br/>as a probe"]
    D -- "an ACK comes" --> C
    D -- "still silence" --> E["Timer: send the oldest one,<br/>then wait twice as long"]
    E -- "after many tries" --> F["Give up: ETIMEDOUT"]
```
*Figure 12: The more a sender hears, the sooner it can act. The timer is for the case in which it hears nothing.*

```text
$ python3 compare.py
lost                               timer             3 cards                SACK          RACK+probe
nothing                    0 ms, 0 again       0 ms, 0 again       0 ms, 0 again       0 ms, 0 again
7                       1180 ms, 1 again     260 ms, 1 again     260 ms, 1 again     250 ms, 1 again
7 and 9                 1340 ms, 2 again     440 ms, 2 again     280 ms, 2 again     250 ms, 2 again
20, the last            1180 ms, 1 again    1180 ms, 1 again    1180 ms, 1 again     580 ms, 1 again
18, 19, 20              1540 ms, 3 again    1540 ms, 3 again    1540 ms, 3 again     780 ms, 3 again
7, and its copy         3180 ms, 2 again    1180 ms, 2 again    1180 ms, 2 again     460 ms, 2 again
7 comes 70 ms late        70 ms, 0 again     70 ms, 11 again      70 ms, 1 again      70 ms, 1 again
```

A cell says how much later than without a loss the worst segment arrives, and how many copies were sent again. The columns are the programs of [Build your own](#build-your-own): the timer of the standard, three repeated ACKs, SACK, and **RACK** with the probe. RACK doesn't count the later segments that arrived. It looks at when they were sent, and calls a segment lost if one that left clearly later is already there ([RK-14](#rk-14)).

![Bars. Segment 7 lost: 1,180 ms with the timer, 260 with three ACKs, 250 with RACK. Segment 20 lost: 1,180 with the timer, 1,180 with three ACKs, 580 with the probe](./figures/compare.svg)
*Figure 13: Three repeated ACKs help in the middle and do nothing at the end. Computed by [`compare.py`](compare.py).*

- **A repair that's lost too** is noticed quickly by RACK alone (460 ms). The others fall back to the timer.
- **A segment that's only late** by 70 ms makes the last three send too early. SACK and RACK waste one copy. The sender without SACK wastes eleven: each new ACK looks to it like the next hole.

If all 20 leave at once, as a server sends them on a connection that has already carried enough data:

```text
$ python3 compare.py burst
lost                               timer             3 cards                SACK          RACK+probe
nothing                    0 ms, 0 again       0 ms, 0 again       0 ms, 0 again       0 ms, 0 again
7                       1200 ms, 1 again     200 ms, 1 again     200 ms, 1 again     200 ms, 1 again
7 and 9                 1400 ms, 2 again     400 ms, 2 again     200 ms, 2 again     200 ms, 2 again
20, the last            1200 ms, 1 again    1200 ms, 1 again    1200 ms, 1 again     600 ms, 1 again
18, 19, 20              1600 ms, 3 again    1600 ms, 3 again    1600 ms, 3 again     800 ms, 3 again
7, and its copy         3200 ms, 2 again    1200 ms, 2 again    1200 ms, 2 again    1200 ms, 2 again
7 comes 1 ms late          1 ms, 0 again       1 ms, 1 again       1 ms, 1 again       1 ms, 1 again
```

SACK and RACK are equally fast now. Two things are new. A single millisecond of delay is enough to fool all three, because 81 packets fit in a millisecond (1 ms / 12.3 µs) and all of the later segments overtake number 7. And the lost repair costs RACK a full timeout as well: nothing was sent after it that could overtake it.

<a id="tk-11"></a>
## `TK-11` TCP_USER_TIMEOUT & Keepalive
<!-- Choosing |  | How to learn in 25 seconds that the other side is gone -->
Alfonso never hears that Linnea has moved away. A server that loses its power doesn't say goodbye either. What your program notices depends on what it was doing. Many programs keep a **pool**: a set of open connections that wait to be used again, so that nobody has to open a new one for each question.

| At the moment the server dies, the connection | What happens on Linux, without any setting | Set |
|---|---|---|
| has data on the way that isn't confirmed | repeated for at least 924.6 s, then `ETIMEDOUT` [[4]](#r4) | `TCP_USER_TIMEOUT` |
| waits for an answer, and the question was confirmed | nothing, for ever | keepalive |
| lies unused in a pool | nothing, until somebody uses it. Then the first row | keepalive |
| is being opened | the first packet (SYN) is repeated for about two minutes, see [Three-Way Handshake](../three-way-handshake/README.md#ct-06) | a time limit for opening, here `connect_timeout` |

The kernel goes on for so long only because nobody answers. If something answers at that address again, for example the same server after a restart, it knows nothing of the connection and refuses the segment with a reset (RST). [[1]](#r1) Your program then gets "connection reset" at the next repeat. But that repeat can still be two minutes away.

**Keepalive** sends an empty segment after a time without traffic, and expects an ACK. A program has to switch it on, and then the defaults of Linux are patient: the first probe after 2 hours, then nine at intervals of 75 seconds, so 7,200 + 9 × 75 = 7,875 s = 2 h 11 min. [[4]](#r4) **`TCP_USER_TIMEOUT`** says how many milliseconds sent data may stay unconfirmed before the kernel ends the connection. [[9]](#r9) While data is on its way, keepalive isn't used at all, so you need both. [[10]](#r10)

Here is how a program sets all of it when it talks to PostgreSQL, a widely used database. The program names the database in one line, the connection string, and the options stand at its end: [[11]](#r11)

```text
postgresql://app@db.internal/shop?connect_timeout=5
    &keepalives_idle=10&keepalives_interval=5&keepalives_count=3&tcp_user_timeout=25000
```
(One line, without the break.) The two rules agree: after 10 quiet seconds the kernel asks three times, 5 seconds apart, and 10 + 3 × 5 = 25 seconds = 25,000 ms. Cloudflare, a company that runs a worldwide network, recommends this sum after its measurements. With `TCP_USER_TIMEOUT` set, the count of probes no longer matters. [[10]](#r10)

- **`connect_timeout` isn't always used.** A program that does other work while the connection is being opened (`PQconnectPoll`) has to watch the time itself. [[11]](#r11)
- **It doesn't limit a slow query.** The database's kernel confirms the question at once and answers keepalives while the query runs. The same is true if the database program hangs and its kernel lives. For that you need a limit on the answer: [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md).
- **The most common accident is a value that's too small.** Five seconds sound good until a switch restarts for ten, and every connection of the company is opened anew at the same moment. Take the longest break that you want to survive without a reconnect.
- **It also ends a slow reader.** The time runs too while the other side accepts nothing because its buffer is full. [[9]](#r9) A client that pauses a download for longer than the value is cut off, although its kernel answers. A server that sends large files needs a longer value than a program that asks a database.
- **After `ETIMEDOUT` you don't know whether the last command was carried out.** Perhaps only the answer was lost. Repeat it only if a second time does no harm.
- **These options are for Linux.** Where a system has no `TCP_USER_TIMEOUT`, the setting has no effect. [[11]](#r11)

A pool of old connections to a server that no longer exists is an outage that takes long to find, because the new server is healthy, new connections work, and only the old ones wait. [RC-21](#rc-21) tells one.

What do these notes look like on the wire, and what does Linux really do between 140 and 400 ms?

# Level 3: Under the hood
The rules of Level 2 are from the standards. Linux follows them in spirit, with other numbers. This level names both, and says each time which one is meant.

| Constant of Linux 6.18 | Value | Where |
|---|---|---|
| First wait, before any measurement | 1 s | `TCP_TIMEOUT_INIT` [[5]](#r5) |
| Least part for the deviation | 200 ms, so the wait is at least SRTT + 200 ms | `TCP_RTO_MIN`, setting `tcp_rto_min_us`, since Linux 6.11 [[4]](#r4) [[5]](#r5) |
| Longest wait | 120 s | `TCP_RTO_MAX`, setting `tcp_rto_max_ms`, since Linux 6.15 [[4]](#r4) [[5]](#r5) |
| Repeats before it gives up | 15 | `tcp_retries2` [[4]](#r4) |
| Later segments that prove a loss at once | 3, only while the path has never mixed the order. After that no count is enough, only time | `tcp_reordering` [[4]](#r4) [[15]](#r15) |
| Time for stragglers in all other cases | a quarter of the shortest round trip | `tcp_rack_reo_wnd()` [[15]](#r15) |
| Tail loss probe | on | `tcp_early_retrans` = 3 [[4]](#r4) |

<a id="sm-12"></a>
## `SM-12` One Loss in Slow Motion
<!-- On the Wire | From loss to repair | Every ACK between the loss of segment 7 and its repair -->
This is Alfonso's story again, day by day, with the ACKs of the reference path. It's shown with the rules of the standards: three repeated ACKs, and a timer of at least a second. Linux 6.18 would send segment 7 again after about 390 ms, 10 ms sooner ([RK-14](#rk-14)), and its timer would ring at 320 + 400 = 720 ms ([LT-15](#lt-15)). Watch the queue of the phone and the counter of the server.

![Slow motion in nine steps. Segment 7 is lost at 140 ms, 8 to 10 reach the queue of the phone, three ACKs with the same number come back until 400 ms, segment 7 is sent again and arrives at 500 ms, and one ACK confirms all twenty at 600 ms](./figures/repair.svg)
*Figure 14: The server learns of the loss 260 ms after it happened: one round trip, and three times the gap between two segments. Times from [`step5.py`](build/step5.py).*

| Time | Day | At the server | At the phone |
|---:|---:|---|---|
| 140 ms | 7 | sends 7, which is lost | |
| 220 ms | 11 | | gets 6, the last one in order. Its ACK says: next is 7 |
| 260 ms | 13 | | gets 8, queues it, answers "next 7, also 8" |
| 320 ms | 16 | the ACK of 6 is back, the timer starts again: the one of the standard would ring at 1,320 | |
| 360 ms | 18 | first repeated ACK | gets 13, the queue holds 8 to 13 |
| 380 ms | 19 | second one, also 8 to 9 | gets 14 |
| 400 ms | 20 | third one, also 8 to 10. **Sends 7 again**, and 20 for the first time | gets 15 |
| 500 ms | 25 | | gets 7 and 20. **7 to 20 go to the application at once** |
| 600 ms | 30 | "next 21": all copies can go | |

**What the application saw**: segment 6 at 220 ms, nothing until 500, then fourteen segments at once, 20,272 bytes. The picture stopped and then jumped. In this example the photo is complete at 500 ms with or without the loss, because segment 20 arrives only then. The loss cost nothing at the end and 260 ms in the middle.

<a id="pk-13"></a>
## `PK-13` SACK Option Format
<!-- On the Wire |  | The third repeated ACK byte by byte, and why four ranges are the limit -->
"Everything up to 6. I also have 8 to 10" takes 64 bytes: 20 for the address part (IP), 20 for the fixed part of TCP, 24 for options. The numbers are written in base 16, two digits per byte.

```text
$ python3 sack.py
   0  4500 0040 5b31 4000 4006 f2f8 c000 020a
  16  c633 6450 c738 01bb 3a7f 10c5 c1e6 2d43
  32  b010 01f6 72fe 0000 0101 080a 0a3c 6324
  48  7b20 f8a4 0101 050a c1e6 32eb c1e6 43e3

64 bytes, 24 of them options. Confirms up to byte c1e62d43, the first of segment 7
also has c1e632eb to c1e643e2: segments 8 to 10, 4,344 bytes
```

![The TCP part in rows of four bytes: ports, sequence number, acknowledgment number c1e62d43, length and flags, window, checksum, timestamps, then kind 5, length 10 and the two edges c1e632eb and c1e643e3](./figures/sack-bytes.svg)
*Figure 15: The two edges of a range are the first byte that's there and the first one that isn't. Values from [`sack.py`](sack.py), which also checks both checksums.*

| Byte of TCP | Value | Meaning |
|---:|---|---|
| 8 | `c1e62d43` | next expected byte. The server began to count at `c1e60b53`, and 6 × 1,448 = 8,688 = `21f0` bytes are there |
| 12 | `b0` | length: 11 words of 4 bytes = 44 bytes |
| 22 | `08 0a` | timestamps, 10 bytes: the phone's clock, and the last clock value of the server that it has taken over, from segment 6 [[16]](#r16) |
| 34 | `05 0a` | SACK, kind 5, 10 bytes: 2 + 8 for one range [[6]](#r6) |
| 36 | `c1e632eb` | left edge: first byte of segment 8 |
| 40 | `c1e643e3` | right edge: first byte **after** segment 10 |

- **Why four at most.** The options have 40 bytes. A SACK of n ranges takes 2 + 8n, and 2 + 8 × 4 = 34. Timestamps take 12 with their padding, and 28 are left: 2 + 8 × 3 = 26. [[6]](#r6)
- **The newest range comes first.** The others are repeated from earlier ACKs. So most ranges are reported several times, and a lost ACK does little harm here too. [[6]](#r6)
- `python3 sack.py 3` prints the longest ACK of this kind, with three ranges and exactly 40 bytes of options.

<a id="rk-14"></a>
## `RK-14` RACK & the Reordering Window
<!-- Inside the Sender | What the kernel does with it | Why the time of sending says more than the count of ACKs -->
"Three have overtaken it" is a poor question if a thousand parcels are on the road. The better one is: **has something that I sent clearly later already arrived?** That's **RACK**, recent acknowledgment. The sender notes for each copy when it left. If a later one has been confirmed and a waiting time for stragglers is over, the earlier one is lost. How long that is depends on what the connection has seen: [[8]](#r8)

| So far | Waiting time for stragglers |
|---|---|
| no segment has come out of order, and three later ones are there or a repair is running | none |
| no segment has come out of order, fewer than three later ones are there | a quarter of the shortest round trip |
| segments have come out of order, but were not lost | a quarter of the shortest round trip, more if repeats turn out to be needless |

**On the reference path**: segment 7 left at 140 ms. At 360 ms the ACK for 8 is there, which left later and took 200 ms. So 7 should have been confirmed by 340, and gets another 200 / 4 = 50 ms. At 390 ms it counts as lost, 10 ms before the third repeated ACK.

- **It finds a lost repair.** The second copy of 7 has its own time. When segments that were sent after it are confirmed, it's lost as well. Counting can't see that: the ACKs repeat themselves anyway.
- **It works with two segments behind the hole**, or with one.
- **It learns to bear reordering.** On a fresh connection a straggler that three others overtake is sent again, exactly as with counting. Once a segment has come late without a repeat, RACK waits a quarter of a round trip, here 50 ms, however many overtake. Exercise 4 shows both.
- **With this caution it's slower** than counting, by up to that quarter. That's its price on a path that mixes the order.

In Linux 6.18 RACK is the only method left, with these same rules. [[15]](#r15) The setting that used to switch it off has no effect any more. [[4]](#r4)

**What the kernel keeps for this.** Every unconfirmed segment lies in a tree sorted by sequence number, so that an ACK finds its place quickly. It also hangs in a list sorted by the time of sending. Marks on it say whether it was reported by SACK, is considered lost, or was repeated. RACK walks along the list and stops at the first segment that left after the newest one that has arrived. A segment that's sent again moves to the end of the list. If the timer rings instead, Linux marks the oldest segment as lost, and with it every other one that left more than a round trip ago and wasn't reported by SACK. [[13]](#r13) The core of the loop, from `tcp_recovery.c`: [[15]](#r15)

```c
/* A packet is lost if it has not been s/acked beyond
 * the recent RTT plus the reordering window. */
remaining = tcp_rack_skb_timeout(tp, skb, reo_wnd);
if (remaining <= 0) {
        tcp_mark_skb_lost(sk, skb);
```

<a id="lt-15"></a>
## `LT-15` Probe & Timer in Linux
<!-- Inside the Sender |  | Why the probe saves much on a short path and nothing on a long one -->
A tail loss probe after two round trips sounds as if it always came before the timer. In Linux it doesn't. If only one segment is unconfirmed, the kernel adds 200 ms to the two round trips, because the other side may be holding its ACK back. With several it adds 2 ms. And the probe never leaves later than the timer would ring. [[12]](#r12)

```text
$ python3 timers.py probe
path         RFC 6298    Linux timer    Linux probe,        Linux probe,
round trip     timer                    one segment out     several out
   0.05 ms     1000 ms    200.05 ms       200.05 ms              2.1 ms
     20 ms     1000 ms       220 ms          220 ms               42 ms
    200 ms     1000 ms       400 ms          400 ms              400 ms
```

The columns hold for a calm path, on which four deviations are less than 200 ms. The timer is then SRTT + 200 ms. [[5]](#r5) [[13]](#r13)

- **Segment 20 on the reference path**: the ACK for 19 arrives at 580 ms and starts the clock again, so the timer is due at 580 + 200 + 200 = 980 ms. The probe would be due at 580 + 2 × 200 + 200 = 1,180. The earlier time wins, and the probe leaves at 980 ms, **instead of** the timer. [[12]](#r12) [[13]](#r13) It saves no time here. It saves the sender from what follows a timeout: starting again at its slowest ([Congestion Control](../congestion-control/README.md)).
- **Inside a country**, at 20 ms, it saves time as soon as two segments are out: 42 ms instead of 220.
- **The standard's own timer** would ring after a second in all three rows. Linux is less patient than RFC 6298 asks, and the RFC itself expects that a smaller minimum may turn out to be good enough. [[3]](#r3)

<a id="mn-16"></a>
## `MN-16` Minimum RTO
<!-- Inside the Sender |  | What a timer without a lower limit does, and what the limit costs inside a data center -->
Usual time plus four deviations sounds safe. How often does an answer take longer than that although nothing is lost? Take a path whose round trip is 180 ms plus a random part of 20 ms on average, and a million segments:

```text
$ python3 early.py
fixed wait      early, of a million      lost, of a million
    200 ms                367,879                  1,000
    220 ms                135,335                  1,000
    250 ms                 30,197                  1,000
    300 ms                  2,479                  1,000
    320 ms                    912                  1,000
    400 ms                     17                  1,000
as many early as lost at 318 ms

a timer that learns: usual + 4 x strays is 261 ms on average
no floor                         33,701 early of a million
strays part at least 200 ms          16 early of a million
at least 1000 ms                      0 early of a million
```

**By hand**: the random part (exponential, set) exceeds x with probability e^(−x/20). For a wait of 250 ms, x = 70, and e^(−3.5) = 0.0302, so 30,197 of a million segments are sent twice for nothing, while only 1,000 are lost.

![The number of needless repeats falls from 368,000 of a million at a wait of 200 ms to 17 at 400 ms. The line of real losses lies at 1,000. They cross at 318 ms](./figures/early.svg)
*Figure 16: Left of 318 ms most repeats are needless. The dot is the learning timer without a limit: it waits 261 ms on average. Linux waits about 400. The vertical axis grows by a factor of ten per line. Closed form of [`early.py`](early.py).*

The timer without a limit rings too early 34 times as often as something is really lost. That's also twice as often as a fixed wait of 261 ms, its own average, would: its wait goes up and down, and the short waits do more harm than the long ones save. The limit prevents both. The round trips here are independent of each other. On a real path slow ones come in groups, and the timer adapts to a group after its first few.

**Inside a data center the limit is the problem.** A round trip there takes 50 µs, and a wait of 200 ms is 4,000 of them. At 10 Gbit/s, 250 MB could have passed (**calc**). If a computer asks many others at once, their answers fill the memory of the switch together, the ends of some are thrown away, and everybody waits for the slowest. A group at Carnegie Mellon showed in 2009 that timers with microseconds and without the limit prevent this collapse, in a real cluster with up to 47 senders. [[18]](#r18) The collapse is called **incast**.

Linux has a setting for the limit, `tcp_rto_min_us`, which can also be set per route or per connection. [[4]](#r4) It isn't the paper's cure. The kernel still counts this timer in jiffies, the ticks of its clock, which last 1 to 10 ms depending on how it was built. [[5]](#r5) The paper says that a lower limit without finer timers doesn't prevent the collapse. [[18]](#r18) Two warnings for whoever lowers it: a Linux receiver may hold an ACK back for 40 ms or more [[5]](#r5), so a limit below that repeats segments that arrived. And set for a whole machine, it also holds for its connections to phones.

<a id="ka-17"></a>
## `KA-17` Karn's Algorithm & Timestamps
<!-- Measuring | Which answer belongs to which copy | What a round trip means if a segment was sent twice -->
Number 7 left on day 7 and again on day 20. On day 30 a card confirms it. Did the mail need 23 days or 10? The card doesn't say which copy it means. If the sender assumes the wrong one, its timer learns nonsense.

Phil Karn and Craig Partridge named this **retransmission ambiguity** in 1987. [[17]](#r17) Their rule: learn nothing from a segment that was sent twice, and keep the doubled wait until one gets through that was sent only once. Without the second half, a path that has become slower than the timer would be a trap: each segment is sent twice, none teaches anything, and the timer stays too short. Exercise 3 builds a similar trap.

![An empty pink form of the German post with the words Rückschein, Avis de réception, Advice of delivery, a field for the item number at the top and one for date and signature](./figures/advice-of-delivery.jpg)
*Figure 17: An acknowledgment of the post: the recipient signs it, and it travels back to the sender. The field at the top left is for the item number. A second letter has another number, so its card can't be mistaken for the first one's. Photo: Deutsche Post, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Avis_de_r%C3%A9ception_-_Deutsche_Post_-_rear_side.jpg). Scaled down.*

**Timestamps** do in TCP what the item number does here. Each segment carries the sender's clock, and the ACK brings it back. Then every ACK says which copy it answers, and also repeated segments can be measured. [[3]](#r3) [[16]](#r16) That costs 12 bytes per segment, 12 / 1,460 = 0.8 % of the data.

<a id="sp-18"></a>
## `SP-18` Spurious Retransmissions & DSACK
<!-- Measuring |  | How the sender learns that it was wrong, and takes it back -->
Suppose number 7 was only slow, and Linnea now has two pendulums. If she writes that on her card, Alfonso learns that he was too impatient. TCP can do it too: if a segment arrives a second time, the receiver names it in the **first** SACK range, although the cumulative number has long passed it. This is called **DSACK**, duplicate SACK. [[19]](#r19) If the second copy of segment 7 comes when everything is there, the end of the ACK looks like this:

```text
acknowledgment number  c1e67c73                  next is 21: all 20 segments are there
05 0a                  c1e62d43 c1e632eb         and segment 7 has just come again
```
A range below the acknowledgment number can only mean a duplicate.

What the sender does with it:

- **It waits longer for stragglers.** Each round trip with a DSACK adds a quarter of the shortest round trip to RACK's window, up to one full SRTT. After 16 repairs it returns to the start. [[8]](#r8)
- **It takes its slowing down back.** Linux keeps the old speed in memory, and restores it when every repeat has turned out to be needless. [[13]](#r13)
- **After a timer** it can notice the mistake sooner, without the receiver's help. If the ACKs after a timeout confirm segments that were sent only once, their originals were on the way all the time. This is **F-RTO**, on by default in Linux. [[4]](#r4) [[20]](#r20)

The typical cause is a radio link that holds everything back for half a second, during a change of the cell for example, and then delivers it all.

<a id="pw-19"></a>
## `PW-19` Sequence Number Wraparound (PAWS)
<!-- Measuring |  | Why a number of 32 bits is used twice within a minute, and what tells old from new -->
A sequence number has 32 bits. After 2^32 bytes = 4.3 GB the count starts again at the same value. At full speed that's soon (**calc**, `timers.py other`):

| Speed | Bytes per second | The numbers start again after |
|---|---:|---:|
| 1 Gbit/s | 125 million | 34.36 s |
| 10 Gbit/s | 1.25 billion | 3.44 s |
| 100 Gbit/s | 12.5 billion | 0.34 s |

 A copy that was held up somewhere for that long carries a number that's valid again, and its bytes would land in the middle of new data.

The timestamps prevent that as well: a segment whose clock value is older than the last one that was taken over is thrown away. The rule is called **PAWS**, protection against wrapped sequences. With a clock of 1 ms the 32 bits of the timestamp last 24.8 days before old and new can be confused. [[16]](#r16)

<a id="mo-20"></a>
## `MO-20` Retransmission Rate Monitoring
<!-- In Production | Finding the sick link | Which counters to read, and why the average hides a broken cable -->
Nobody reports a lost packet, but every sender counts what it sends again. Linux adds these counts up. The commands are quoted from their manuals and weren't run for this page, which was made on a Mac.

```bash
nstat -az TcpOutSegs TcpRetransSegs TcpExtTCPTimeouts TcpExtTCPLossProbes TcpExtTCPDSACKRecv TcpExtTCPSpuriousRTOs
ss -ti dst 198.51.100.80
```

| What you read | What it says |
|---|---|
| `TcpRetransSegs` / `TcpOutSegs` | share of segments that are repeats |
| `TcpExtTCPTimeouts` | how often the timer rang. The expensive kind of repair |
| `TcpExtTCPLossProbes` | how often a probe was sent |
| `TcpExtTCPSpuriousRTOs`, `TcpExtTCPDSACKRecv` | repeats that weren't needed, because the data had arrived. A segment was late or out of order, an ACK was late or lost, or a probe came too soon. It doesn't prove that the path loses nothing [[21]](#r21) |
| `ss`: `rto:`, `backoff:` | current wait in ms, and how often it was doubled. A `backoff` of 5 or more means that nobody has answered for a while [[22]](#r22) |
| `ss`: `rtt:200/10` | usual round trip and deviation, in ms [[22]](#r22) |

**The average hides the broken cable.** Say a server's traffic is spread over 64 links, all lose 0.1 %, and one with a dirty connector loses 2 % on top. The average rises from 0.1 to 0.1 + 2 / 64 = 0.13 %. Nobody is woken by that. But one connection in 64 is slow every time, because a connection usually keeps its link. So group the rate by destination and by path, and compare the groups with each other instead of with a fixed limit. A capture on both ends then shows where the segment vanishes: [Packet Captures (tcpdump, Wireshark)](../../network-troubleshooting/packet-captures/README.md).

<a id="rc-21"></a>
## `RC-21` Hung Database Connections (Close, 2022)
<!-- Real Cases | What broke | Why programs waited 15 minutes for a database that was back much sooner -->
**What people saw.** Close makes software for sales teams. Sometimes, after their PostgreSQL cluster had switched to another server, some of their processes hung, up to 15 minutes, although the database itself was back much sooner. They had set a limit of 10 seconds for connecting, `connect_timeout`. [[23]](#r23)

**What happened inside.** There were two causes. The first concerned new connections. Part of their processes used a library that connects without blocking, through `PQconnectPoll`, and that way ignores `connect_timeout`. Those waited until the kernel stopped repeating the SYN, after 127 seconds. [[23]](#r23) The second one made the 15 minutes: old connections. A server that dies suddenly sends no goodbye, so the kernel of each client went on repeating its last segment to an address where nobody answered:

```mermaid
sequenceDiagram
    participant A as Application
    participant K as Its kernel
    participant D as Old database server
    Note over D: dies without<br/>a word
    A->>K: query
    K-xD: segment
    K-xD: again after 0.2 s,<br/>0.4 s, 0.8 s ...
    Note over A: waits
    K-xD: every 120 s,<br/>the 15th repeat
    K->>A: ETIMEDOUT,<br/>after 15 minutes
```
*Figure 18: The new database is running all the while. The old connection doesn't know about it. The waits are those of [BO-06](#bo-06).*

**The cause** of the 15 minutes was the default `tcp_retries2` = 15, which makes 924.6 seconds. [[23]](#r23) Cloudflare had measured the same thing in a laboratory: after a firewall began to drop everything, the segment was repeated 15 times, and the connection ended after 939.5 seconds. [[10]](#r10) The 924.6 are a lower bound, for two reasons. The kernel looks at the clock only when the timer rings, and it counts from the first repeat. [[4]](#r4) [[12]](#r12) [[14]](#r14) And the timer rings late: the kernel keeps its timers in a wheel whose steps get coarser with the length of the wait. If its clock ticks 250 times a second, a wait of 120 seconds is rounded up to the next step of 2.048 seconds. [[27]](#r27) In Cloudflare's record the last repeats are 120.83 seconds apart, which is 59 such steps. [[10]](#r10) With both rules (**calc**, without the probe):

```text
$ python3 timers.py waits
wait    1      2      3      4      5      6      7      8      9     10     11 ... 16
s      0.2    0.4    0.8    1.6    3.2    6.4   12.8   25.6   51.2  102.4  120.0  120.0

ticks a second   tcp_retries2   lower bound   ends, repeats: first wait 204 ms     first wait 400 ms
           250              5        12.6 s                    13.1 to 13.3 s, 5         25.8 to 26.1 s, 5
           250              8       102.2 s                  106.0 to 108.0 s, 8       104.9 to 107.0 s, 7
           250             15       924.6 s                 937.5 to 939.5 s, 15      934.4 to 936.4 s, 14
          1000              5        12.6 s                    13.0 to 13.5 s, 5    13.0 to 26.3 s, 4 or 5
          1000              8       102.2 s                  105.7 to 109.8 s, 8       103.7 to 107.8 s, 7
          1000             15       924.6 s                 949.5 to 953.6 s, 15      947.5 to 951.6 s, 14
```

The columns give the earliest and the latest end, and the number of repeats. Cloudflare's 939.5 seconds lie at the upper edge of the row for 250 ticks. On a path of 200 ms, where the first wait is 400, the same default ends after 14 repeats, at about the same time. **By hand**: the first repeat leaves at 0.4 seconds. The waits after it are 0.8 + 1.6 + ... + 102.4 = 204 and 6 × 120 = 720, together 924.0. That's 0.6 seconds less than the limit, and with an exact clock the connection would wait another 120. The rounding has added more than 0.6 long before, so it ends there.

**What was changed.** `tcp_user_timeout` is 10,000 ms, for the opening as well as for unconfirmed data. Keepalive starts after 5 seconds without traffic and asks five times, a second apart. One gap stays: a server that accepts the connection and then never finishes PostgreSQL's own opening isn't covered, and they found no setting for it. The report adds that all this only finds the dead connection sooner. What the program does then is a decision of its own. It also names a second harm of the long waits: if the other side comes back late in the game, up to two minutes can pass before the next try. [[23]](#r23) Microsoft recommends a different setting for clients of its Redis service on Linux: `tcp_retries2` = 5, which gives 12.6 seconds as the lower bound. [[26]](#r26) That one holds for every connection of the machine, also for those over bad mobile networks, and RFC 1122 asks for at least 100 seconds, which would be 8. [[4]](#r4)

**With the clock**: Linnea has moved. Alfonso sends number 7 fifteen times more to the old house. At 20 ms a day, 120 seconds are 6,000 days, so between the last tries he waits more than sixteen years. He gives up after 127.

<a id="rc-22"></a>
## `RC-22` SACK Panic (2019)
<!-- Real Cases |  | How a list of ranges from a stranger could stop a Linux server -->
**What people saw.** On 17 June 2019 Netflix published a bulletin about its finds in the kernels of Linux and FreeBSD. The worst was called SACK Panic, CVE-2019-11477: anybody who could open a connection to a Linux server could crash it from far away, on every version since 2.6.29. The bulletin says what's possible. It reports no attack. [[24]](#r24)

**What happened inside.** The sender keeps its unconfirmed copies in buffers. When SACK confirms neighbors, Linux joins their buffers to save room. One buffer has up to 17 pieces of memory, on x86 of 32 KB each. And it has a counter for the segments in it, 16 bits wide. [[25]](#r25)

![Seventeen pieces of 32 KB hold 557,056 bytes. In segments of 8 bytes that's 69,632, but a counter of 16 bits shows 4,096. A check notices the contradiction and stops the machine](./figures/sack-panic.svg)
*Figure 19: The counter ends at 65,535. The attacker makes the segments so small that a full buffer holds more. Computed by [`timers.py`](timers.py).*

**The cause.** With normal segments the counter never comes close: 557,056 / 1,448 = 385. But the other side of a connection may ask for small segments. Linux accepted 48 bytes, options included. Take the 40 bytes that options can use, and 8 bytes of data are left: 17 × 32,768 / 8 = 69,632 segments, 4,097 more than 16 bits can count. The next check found an impossible number, and at this place the kernel had `BUG_ON`, which stops everything. [[25]](#r25)

**What was changed.** A buffer now takes no more than 65,535 segments and stays below 65,535 × 8 bytes, and `BUG_ON` became a warning. [[25]](#r25) Kernels up to 4.14 needed a second patch as well. [[24]](#r24) Who couldn't install the patch could switch SACK off or block connections with tiny segments. [[24]](#r24) Switching it off costs what [SK-08](#sk-08) shows: a round trip for each further hole.

**With the clock**: a stranger ordered his clock in parcels of one screw each. Alfonso joined the confirmed ones into one box and wrote their number on it, and the label had too few digits.

# Build your own
You build Alfonso: a sender that learns to repair its losses, in six steps. Time is simulated, so each program ends at once and prints the same numbers every time. A line starts with the day of the story and the milliseconds of the network. Save the files under the names shown, `step1.py` to `step6.py`, in one folder, open a terminal in it, and type the commands behind the `$`. The files belong together: each one imports what the earlier ones built.

<a id="by-23"></a>
## `BY-23` A Sender in Six Steps
<!-- Build Your Own | Python, no installation | From a line that loses segments to RACK and the probe -->
**Step 1: numbers and cards.** A clock (`World`), Linnea (`Receiver`) and an Alfonso who sends and reads, but never repeats. The argument says which segment gets lost.

```python
# Step 1: numbers and cards. Twenty numbered segments, a line that loses one, and nobody who repairs it.
# Run: python3 step1.py 7        (loses number 7. "0" loses nothing, "7,9" loses two, "7+45" is 45 ms late)
import heapq
import sys

TOTAL, GAP, ONE_WAY = 20, 20, 100        # segments, ms from one to the next, ms to the other side


class World:
    """A clock, and a list of things that will happen. No real waiting."""
    def __init__(self):
        self.now, self.todo, self.count = 0, [], 0

    def at(self, when, do, *args, last=False):       # last=True: after everything else of that moment
        self.count += 1
        heapq.heappush(self.todo, (when, last, self.count, do, args))

    def carry(self, extra, do, *args):               # the post: every message needs 100 ms
        self.at(self.now + ONE_WAY + extra, do, *args)

    def run(self):
        while self.todo:
            self.now, _, _, do, args = heapq.heappop(self.todo)
            do(*args)

    def say(self, text):
        print(f"day {self.now / 20:4.1f} {self.now:5.0f} ms  {text}")


def ranges(numbers, newest):
    """{8, 9, 11} becomes [[11, 11], [8, 9]]: the range with the newest number first, at most three."""
    out = []
    for n in sorted(numbers):
        if out and out[-1][1] == n - 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return sorted(out, key=lambda r: not r[0] <= newest <= r[1])[:3]


class Receiver:                                      # Linnea
    def __init__(self, world):
        self.world, self.sender = world, None
        self.upto, self.waiting, self.twice, self.built = 0, set(), 0, {}

    def arrive(self, n):
        if n <= self.upto or n in self.waiting:
            self.twice += 1
        else:
            self.waiting.add(n)                      # the hallway
        while self.upto + 1 in self.waiting:         # the hole is closed: carry on building
            self.upto += 1
            self.waiting.remove(self.upto)
            self.built[self.upto] = self.world.now
        self.world.carry(0, self.sender.card, self.upto, ranges(self.waiting, n))


class Sender:                                        # Alfonso
    def __init__(self, world, receiver, trouble):
        self.world, self.receiver, self.trouble = world, receiver, list(trouble)
        self.upto, self.sent = 0, {}                 # sent[7] = [140, 400]: when each copy left
        receiver.sender = self
        self.begin()

    def begin(self):
        for n in range(1, TOTAL + 1):
            self.world.at(n * GAP, self.send, n)

    def send(self, n, why=""):
        self.sent.setdefault(n, []).append(self.world.now)
        hit = next((t for t in self.trouble if t[0] == n), None)
        if hit:
            self.trouble.remove(hit)                 # each trouble hits one copy
        if why:
            self.world.say(f"number {n} again: {why}")
        if hit and hit[1] is None:
            self.world.say(f"number {n} is lost" + (" again" if why else ""))
        else:
            self.world.carry(hit[1] if hit else 0, self.receiver.arrive, n)

    def card(self, upto, also):
        self.upto = max(self.upto, upto)
        if also:
            text = " and ".join(str(a) if a == b else f"{a} to {b}" for a, b in also)
            self.world.say(f"card: everything up to {upto}, also {text}")


def read(text):
    """'7,9+45' becomes [(7, None), (9, 45)]: 7 is lost, 9 comes 45 ms late."""
    out = []
    for part in text.split(","):
        n, plus, late = part.partition("+")
        if not (n.isascii() and n.isdigit() and int(n) <= TOTAL) or plus and not (late.isascii() and late.isdigit()):
            sys.exit(f"I don't understand {part!r}. Try 7, or 7,9, or 7+45. Numbers go from 1 to {TOTAL}, 0 is none.")
        if int(n):
            out.append((int(n), int(late) if plus else None))
    return out


def play(kind, trouble, world=None, **options):
    world = world or World()
    receiver = Receiver(world)
    sender = kind(world, receiver, trouble, **options)
    world.run()
    copies = sum(len(times) for times in sender.sent.values())
    end = f"complete after {receiver.built[TOTAL]:.0f} ms" if receiver.upto == TOTAL else f"stuck at {receiver.upto}"
    print(f"Linnea: {end}. {copies} sent, {receiver.twice} arrived twice")
    return sender, receiver, copies


if __name__ == "__main__":
    play(Sender, read(sys.argv[1] if len(sys.argv) > 1 else "7"))
```

```text
$ python3 step1.py 7
day  7.0   140 ms  number 7 is lost
day 18.0   360 ms  card: everything up to 6, also 8
day 19.0   380 ms  card: everything up to 6, also 8 to 9
day 20.0   400 ms  card: everything up to 6, also 8 to 10
day 21.0   420 ms  card: everything up to 6, also 8 to 11
day 22.0   440 ms  card: everything up to 6, also 8 to 12
day 23.0   460 ms  card: everything up to 6, also 8 to 13
day 24.0   480 ms  card: everything up to 6, also 8 to 14
day 25.0   500 ms  card: everything up to 6, also 8 to 15
day 26.0   520 ms  card: everything up to 6, also 8 to 16
day 27.0   540 ms  card: everything up to 6, also 8 to 17
day 28.0   560 ms  card: everything up to 6, also 8 to 18
day 29.0   580 ms  card: everything up to 6, also 8 to 19
day 30.0   600 ms  card: everything up to 6, also 8 to 20
Linnea: stuck at 6. 20 sent, 0 arrived twice
```

The hole stays for ever, and the cards say so thirteen times.

**Step 2: a timer.** One alarm for the whole connection. News starts it again, silence makes it ring. After an alarm everything that's on its way is in doubt, so the next hole follows as soon as a card comes.

```python
# Step 2: a timer. If no news comes for a fixed time, the oldest missing segment goes out again.
# Run: python3 step2.py 7 1000          (which one is lost, how long to wait in ms)
#      python3 step2.py 0 100 one       (one segment at a time: the next leaves when the card is back)
import sys
from step1 import Sender, TOTAL, play, read


class TimerSender(Sender):
    def __init__(self, world, receiver, trouble, wait=1000, one=False):
        self.wait, self.one, self.tries, self.alarm, self.goal = wait, one, 0, None, 0
        super().__init__(world, receiver, trouble)

    def begin(self):
        self.world.at(20, self.send, 1) if self.one else super().begin()

    def arm(self):                                   # one alarm clock for the whole connection
        self.alarm = None
        if self.upto < len(self.sent):               # something is still on its way
            self.alarm = self.world.now + self.patience()
            self.world.at(self.alarm, self.ring, self.alarm, last=True)

    def patience(self):
        return self.wait * 2 ** self.tries           # twice as long after each failure

    def ring(self, mine):
        if mine == self.alarm:                       # an older alarm that was moved doesn't count
            self.timeout()

    def timeout(self):
        waited = self.patience()
        self.tries += 1
        self.goal = len(self.sent)                   # after an alarm, everything that's out is in doubt
        self.send(self.upto + 1, f"no news for {waited:.0f} ms")
        self.arm()

    def send(self, n, why=""):
        super().send(n, why)
        if self.alarm is None:
            self.arm()

    def card(self, upto, also):
        if upto > self.upto:                         # news: start the clock again
            self.news(upto)
            self.upto = upto
            if upto < self.goal:                     # the next hole doesn't wait for another alarm
                self.send(upto + 1, "the card stops at the next hole")
            if self.one and upto < TOTAL:
                self.send(upto + 1)
            self.arm()

    def news(self, upto):                            # step 3 learns something here, too
        self.tries = 0


if __name__ == "__main__":
    a = sys.argv[1:] + ["7", "1000"][len(sys.argv) - 1:]
    if not (a[1].isascii() and a[1].isdigit() and int(a[1])):
        sys.exit("The second number is the wait in ms, above 0.")
    play(TimerSender, read(a[0]), wait=int(a[1]), one="one" in a[2:])
```

```text
$ python3 step2.py 7 1000
day  7.0   140 ms  number 7 is lost
day 66.0  1320 ms  number 7 again: no news for 1000 ms
Linnea: complete after 1420 ms. 21 sent, 0 arrived twice
```

**Break it.** Set the timer to 100 ms on a path of 200, and send one segment at a time, as a chat does:

```text
$ python3 step2.py 0 100 one
...
day 176.0  3520 ms  number 18 again: no news for 100 ms
day 186.0  3720 ms  number 19 again: no news for 100 ms
day 196.0  3920 ms  number 20 again: no news for 100 ms
Linnea: complete after 3920 ms. 40 sent, 20 arrived twice
```

Nothing was lost, and everything was sent twice. In a stream (`0 100`, without `one`) only the first six go out twice. The first answers come back while the needless repeats are still leaving, and from then on each card starts the clock again.

**Step 3: a timer that learns.** The two formulas of [TO-05](#to-05), and Karn's rule in `news`: it learns nothing from a segment that was sent twice ([KA-17](#ka-17)).

```python
# Step 3: a timer that learns. It measures round trips, and waits for the usual time plus four deviations.
# Run: python3 step3.py                 (six round trips, one row each)
#      python3 step3.py 7               (the twenty segments, number 7 is lost)
import sys
from step1 import play, read
from step2 import TimerSender


class Estimate:
    """RFC 6298: srtt is the usual round trip, var how far it usually strays."""
    def __init__(self, floor=1000):
        self.srtt, self.var, self.floor, self.rto = None, None, floor, 1000

    def sample(self, r):
        if self.srtt is None:
            self.srtt, self.var = r, r / 2
        else:                                        # var first: it needs the old srtt
            self.var = 3 / 4 * self.var + 1 / 4 * abs(self.srtt - r)
            self.srtt = 7 / 8 * self.srtt + 1 / 8 * r
        self.rto = max(self.floor, self.srtt + 4 * self.var)


class LearningSender(TimerSender):
    def __init__(self, *args, **options):
        self.estimate = Estimate()
        super().__init__(*args, **options)

    def patience(self):
        return self.estimate.rto * 2 ** self.tries

    def news(self, upto):                            # Karn: no lesson from anything that was sent twice
        fresh = range(self.upto + 1, upto + 1)
        if all(len(self.sent[n]) == 1 for n in fresh):
            self.estimate.sample(self.world.now - self.sent[upto][0])
            self.tries = 0                           # until then, the longer wait stays


def table(samples):
    e = Estimate(floor=0)
    print("round trip   usual   strays   usual + 4 x strays   with a floor of 1000")
    for r in samples:
        e.sample(r)
        print(f"{r:7} ms {e.srtt:7.1f} {e.var:8.1f} {e.rto:20.1f} {max(1000, e.rto):22.1f}")
    return e


if __name__ == "__main__":
    if len(sys.argv) > 1:
        play(LearningSender, read(sys.argv[1]))
    else:
        e = table([200, 210, 190, 200, 260, 200])
        assert (round(e.srtt, 1), round(e.var, 1)) == (206.5, 38.9)
```

```text
$ python3 step3.py 7
day  7.0   140 ms  number 7 is lost
day 66.0  1320 ms  number 7 again: no news for 1000 ms
Linnea: complete after 1420 ms. 21 sent, 0 arrived twice
```

It isn't faster than step 2, because the minimum of a second decides. But now nobody has to know the path beforehand.

**Step 4: three repeated cards.**

```python
# Step 4: three cards that repeat themselves. The hole gives itself away long before the timer rings.
# Run: python3 step4.py 7      python3 step4.py 7,9
import sys
from step1 import play, read
from step3 import LearningSender


class CountingSender(LearningSender):
    def __init__(self, *args, **options):
        self.repeats = 0
        super().__init__(*args, **options)

    def card(self, upto, also):
        before = self.upto
        super().card(upto, also)
        if upto > before:
            self.repeats = 0
        elif upto == before and upto < len(self.sent):
            self.repeats += 1
            if self.repeats == 3 and upto >= self.goal:
                self.goal = len(self.sent)           # one repair at a time: up to here
                self.send(upto + 1, f"three more cards say 'up to {upto}'")


if __name__ == "__main__":
    play(CountingSender, read(sys.argv[1] if len(sys.argv) > 1 else "7"))
```

```text
$ python3 step4.py 7
day  7.0   140 ms  number 7 is lost
day 20.0   400 ms  number 7 again: three more cards say 'up to 6'
Linnea: complete after 500 ms. 21 sent, 0 arrived twice
```

920 ms earlier. For the last segment it changes nothing:

```text
$ python3 step4.py 20
day 20.0   400 ms  number 20 is lost
day 79.0  1580 ms  number 20 again: no news for 1000 ms
Linnea: complete after 1680 ms. 21 sent, 0 arrived twice
```

**Step 5: read the ranges.** The sender now keeps a list of what's there, and looks for holes with three arrivals behind them.

```python
# Step 5: the sender reads the second half of the card, "I also have ...", and sees every hole at once.
# Run: python3 step5.py 7,9
import sys
from step1 import play, read
from step3 import LearningSender


class SackSender(LearningSender):
    def __init__(self, *args, **options):
        self.there, self.repaired = set(), set()     # confirmed out of order, sent again
        super().__init__(*args, **options)

    def card(self, upto, also):
        super().card(upto, also)
        for a, b in also:
            self.there.update(range(a, b + 1))
        self.look()

    def look(self):
        for n in range(self.upto + 1, max(self.there, default=0)):
            above = sum(1 for m in self.there if m > n)
            if n not in self.there and n not in self.repaired and above >= 3:
                self.repaired.add(n)
                self.send(n, f"{above} later ones are there")


if __name__ == "__main__":
    play(SackSender, read(sys.argv[1] if len(sys.argv) > 1 else "7,9"))
```

```text
$ python3 step5.py 7,9
day  7.0   140 ms  number 7 is lost
day  9.0   180 ms  number 9 is lost
day 21.0   420 ms  number 7 again: 3 later ones are there
day 22.0   440 ms  number 9 again: 3 later ones are there
Linnea: complete after 540 ms. 22 sent, 0 arrived twice
```

**Step 6: time and a probe.** This replaces the counting of step 5 by RACK, and lets a probe ask before the timer rings. Three things are new: `look` compares times of sending, `window` says how long a straggler may take ([RK-14](#rk-14)), and `patience` first waits two round trips for the probe ([TP-09](#tp-09)).

```python
# Step 6: time instead of counting (RACK), and a probe for the last one (TLP), after RFC 8985.
# Run: python3 step6.py 20     python3 step6.py 18,19,20     python3 step6.py 7,7
import sys
from step1 import play, read
from step3 import LearningSender


class RackSender(LearningSender):
    def __init__(self, *args, **options):
        self.there, self.newest, self.trip = set(), 0, 200
        self.probing = self.asking = self.mixed = False
        self.mending = 0                             # what was out when the repair began
        super().__init__(*args, **options)

    def patience(self):                              # before the timer may ring, a probe asks
        self.asking = bool(self.estimate.srtt) and not (self.probing or self.tries or self.hole())
        return 2 * self.estimate.srtt if self.asking else super().patience()

    def hole(self):                                  # the cards already show what's missing
        return max(self.there, default=0) > self.upto

    def timeout(self):
        if self.asking:
            self.probing = True
            self.send(len(self.sent), "a probe, no news for two round trips")
            self.arm()
        else:
            super().timeout()

    def card(self, upto, also):
        fresh = set(range(self.upto + 1, upto + 1)).union(*(range(a, b + 1) for a, b in also)) - self.there
        for n in fresh:
            if len(self.sent[n]) == 1 and n < max(self.there, default=0):
                self.mixed = True                    # it came late, but it came: this path mixes the order
            left = self.sent[n][-1]
            if self.world.now - left >= 200 and left > self.newest:      # faster than the path: an older copy
                self.newest, self.trip = left, self.world.now - left     # the latest one that has arrived
        self.there |= fresh
        if upto > self.upto:
            self.probing = False
        super().card(upto, also)
        if self.asking and self.hole():              # no need to ask any more
            self.arm()
        self.look()

    def window(self):                                # how long a straggler may take
        sure = sum(1 for m in self.there if m > self.upto) >= 3 or self.mending > self.upto
        return 0 if sure and not self.mixed else 200 / 4

    def look(self):
        for n in range(self.upto + 1, len(self.sent) + 1):
            left = self.sent[n][-1]
            if n not in self.there and left < self.newest:
                due = left + self.trip + self.window()
                if due <= self.world.now:
                    self.mending = self.mending if self.mending > self.upto else len(self.sent)
                    self.send(n, f"sent {self.world.now - left:.0f} ms ago, and later ones are there")
                else:
                    self.world.at(due, self.look)


if __name__ == "__main__":
    play(RackSender, read(sys.argv[1] if len(sys.argv) > 1 else "20"))
```

```text
$ python3 step6.py 20
day 20.0   400 ms  number 20 is lost
day 49.0   980 ms  number 20 again: a probe, no news for two round trips
Linnea: complete after 1080 ms. 21 sent, 0 arrived twice
```

If the last three are lost, the probe with number 20 fills only one hole. But its card shows the other two:

```text
$ python3 step6.py 18,19,20
day 18.0   360 ms  number 18 is lost
day 19.0   380 ms  number 19 is lost
day 20.0   400 ms  number 20 is lost
day 47.0   940 ms  number 20 again: a probe, no news for two round trips
day 57.0  1140 ms  number 18 again: sent 780 ms ago, and later ones are there
day 57.0  1140 ms  number 19 again: sent 760 ms ago, and later ones are there
Linnea: complete after 1240 ms. 23 sent, 0 arrived twice
```

What's missing compared with a real TCP: it counts segments instead of bytes, only one side sends data, cards are never lost, nobody limits how much is on the way, and it never gives up.

<a id="by-24"></a>
## `BY-24` Real Packets & Exercises
<!-- Build Your Own |  | The same sender over UDP on your own computer, and four questions with answers -->
[`wire.py`](wire.py) takes the same classes, replaces the simulated clock by the real one, and sends every segment and every card as a real packet over 127.0.0.1, the address with which a computer reaches itself. It uses UDP, which repeats nothing by its own ([UDP](../../udp-quic/udp/README.md)), so every repair is ours. Each packet is held back for 100 ms first. Expected: a few milliseconds more than the simulation, because no computer wakes up exactly on time.

```text
$ python3 wire.py
lost    noticed by   number 20 there, three runs (ms)   simulated
7       timer                 1438 to 1444                 1420
7       SACK                   510 to 517                  500
20      timer                 1708 to 1719                 1680
20      probe                 1118 to 1134                 1080
```

Measured on an Apple M1 Max with macOS, three runs per row. No run is earlier than the simulation, because a wait can end late and never early, and each segment goes through several waits. The order stays the same: for segment 7 reading the ACKs saves about 0.9 seconds, for segment 20 the probe saves about 0.6.

**1. By hand.** A path has a round trip of 20 ms, and two measurements were both 20. How long does the sender wait, by the formula, by RFC 6298, and on Linux?

<details><summary>Answer</summary>

First SRTT = 20 and RTTVAR = 10. Then RTTVAR = 3/4 × 10 + 1/4 × 0 = 7.5, and the formula gives 20 + 30 = 50 ms. RFC 6298 raises that to a second. Linux takes at least 200 ms for the deviation part, so 220.

```text
$ python3 answers.py 1
round trip   usual   strays   usual + 4 x strays   with a floor of 1000
     20 ms    20.0     10.0                 60.0                 1000.0
     20 ms    20.0      7.5                 50.0                 1000.0
RFC 6298: 1000 ms. Linux: 220 ms
```
</details>

**2. Lost cards.** Segment 7 is lost, and also every second card. When does the sender of step 4 notice the hole, when the one of step 5, and why aren't they equal?

<details><summary>Answer</summary>

```text
$ python3 answers.py 2
CountingSender
day  7.0   140 ms  number 7 is lost
day 24.0   480 ms  number 7 again: three more cards say 'up to 6'
day 68.0  1360 ms  number 7 again: no news for 1000 ms
Linnea: complete after 580 ms. 22 sent, 1 arrived twice
SackSender
day  7.0   140 ms  number 7 is lost
day 20.0   400 ms  number 7 again: 3 later ones are there
day 68.0  1360 ms  number 7 again: no news for 1000 ms
Linnea: complete after 500 ms. 22 sent, 1 arrived twice
```

Step 4 counts cards. The card that first said "up to 6" is among the lost ones, so the next one with this number is news and not a repeat. Three repeats after it take until 480 ms. Step 5 counts what the cards report. The card for number 10 is there at 400 ms and lists 8 to 10, so the lost card for 9 doesn't matter.

Both send number 7 a second time at the end: the very last card is lost too, the sender still believes that 7 is missing, and only the answer to its repeat calms it.

All four answers are in one file, [`answers.py`](build/answers.py). It begins with the imports, and this case follows:

```python
import sys
import step1
from step1 import Receiver, play, read
from step3 import Estimate, LearningSender, table
from step4 import CountingSender
from step5 import SackSender
from step6 import RackSender
```

```python
def two():
    """Every second card is lost on its way back."""
    whole, count = Receiver.arrive, [0]

    def arrive(self, n):
        carry = self.world.carry
        count[0] += 1
        if count[0] % 2 == 0:
            self.world.carry = lambda *a: None
        whole(self, n)
        self.world.carry = carry
    Receiver.arrive = arrive
    for kind in (CountingSender, SackSender):
        count[0] = 0
        print(kind.__name__)
        play(kind, read("7"))
    Receiver.arrive = whole
```
</details>

**3. Karn's rule.** A path has a round trip of 1,400 ms, longer than the first wait of a second. What happens if the sender learns from repeated segments as well, and counts from the last copy?

<details><summary>Answer</summary>

```text
$ python3 answers.py 3
NaiveSender, Linnea: complete after 27320 ms. 40 sent, 20 arrived twice
   believes in 394 ms, and waits 1000
LearningSender, Linnea: complete after 27320 ms. 21 sent, 1 arrived twice
   believes in 1400 ms, and waits 1416
```

The card for the first copy arrives 400 ms after the second one left. The naive sender believes in a round trip of 400, keeps its timer at a second, and sends every segment twice for ever. With Karn's rule the first card teaches nothing, the wait stays doubled at two seconds, and the second segment gives a true measurement.

The naive sender is step 3 with another `news` ([`answers.py`](build/answers.py)). The path is set with `step1.ONE_WAY = 700`:

```python
class NaiveSender(LearningSender):                   # learns from repeated segments as well
    def news(self, upto):
        self.estimate.sample(self.world.now - self.sent[upto][-1])
        self.tries = 0
```

```python
def three():
    step1.ONE_WAY = 700                              # a round trip of 1,400 ms, the first alarm after 1,000
    for kind in (NaiveSender, LearningSender):
        print(kind.__name__, end=", ")
        step1_say, step1.World.say = step1.World.say, lambda self, text: None
        sender = play(kind, [], one=True)[0]
        step1.World.say = step1_say
        print(f"   believes in {sender.estimate.srtt:.0f} ms, and waits {sender.estimate.rto:.0f}")
```
</details>

**4. Two stragglers.** The 20 segments leave one millisecond apart. Number 7 is 2 ms late, number 16 is 5 ms late, and nothing is lost. What do steps 5 and 6 do?

<details><summary>Answer</summary>

```text
$ python3 answers.py 4
SackSender
day 10.9   219 ms  number 16 again: 3 later ones are there
Linnea: complete after 121 ms. 21 sent, 1 arrived twice
RackSender
Linnea: complete after 121 ms. 20 sent, 0 arrived twice
```

Only one segment overtakes number 7, so neither of them acts. But step 6 has seen that this path mixes the order. When number 16 is overtaken by more than three, step 5 takes that as proof and wastes a copy. Step 6 now gives it a quarter of a round trip, 50 ms, and its card comes long before. If number 16 were the first straggler, both would waste a copy: try `python3 step6.py 7+70`.

The case in [`answers.py`](build/answers.py):

```python
def four():
    step1.GAP = 1                                    # twenty segments in twenty milliseconds
    for kind in (SackSender, RackSender):
        print(kind.__name__)
        play(kind, [(7, 2), (16, 5)])                # both arrive, 2 and 5 ms late
```
</details>

`compare.py`, `early.py`, `timers.py` and `sack.py` next to this page print its other tables.

# Reference
What you look up again: the usual mistakes, the formulas, the short words and the sources.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right -->
| People say | In truth |
|---|---|
| TCP notices when a packet is lost | It notices what isn't confirmed. Loss is a conclusion, and sometimes a wrong one |
| An ACK means that the other program has the data | It means that the other kernel has it |
| What SACK has reported can be deleted | Only the cumulative number allows that. The receiver may drop queued data again |
| Every retransmission is a loss | Late and reordered segments cause them too. DSACK shows how many |
| If the server dies, my program gets an error | With data on the way after 15 minutes or more on Linux, without any only if keepalive is on |
| Keepalive protects a running query | While sent data is unconfirmed it isn't used. That's the job of `TCP_USER_TIMEOUT` |
| Linux waits at least 200 ms | At least SRTT + 200 ms. The 200 are the minimum for the deviation, not for the sum |
| A shorter timer makes TCP faster | On the internet it mostly sends things twice. What makes repairs fast is reading the ACKs. Inside a data center a finer timer does help ([MN-16](#mn-16)) |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | Every formula and short word of the page in one place -->
| Quantity | Formula |
|---|---|
| Wait, RFC 6298 | max(1 s, SRTT + 4 × RTTVAR) |
| Wait, Linux | SRTT + max(200 ms, about 4 × RTTVAR) |
| nth wait in a row | min(120 s, wait × 2^(n−1)) |
| Lower bound before Linux gives up, `tcp_retries2` = N | 0.2 × (2^(N+1) − 1) s for N up to 9, then 120 s more for each |
| Loss by RACK | time sent + round trip + waiting time for stragglers (0 or 1/4 of the shortest round trip, see [RK-14](#rk-14)) |
| Probe, RFC 8985 | 2 × SRTT, plus a margin for a delayed ACK if one segment is out |
| Bytes of a SACK option | 2 + 8 × ranges |
| Data kept by the sender | speed × round trip |

| Word | Meaning |
|---|---|
| ACK | acknowledgment, the note that names the next expected byte |
| DSACK | a SACK range that reports a segment which came twice |
| Fast retransmit | repeating a segment after three duplicate ACKs |
| F-RTO | a way to notice after a timeout that nothing was lost |
| PAWS | throwing away segments with an old timestamp |
| RACK | finding losses by the time of sending |
| RTO | retransmission timeout, the wait before the timer rings |
| RTTVAR, SRTT | usual deviation, and usual length of a round trip |
| SACK | selective acknowledgment, the ranges behind a hole |
| TLP | tail loss probe, a repeat of the last segment that asks for news |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | W. Eddy (ed.), RFC 9293, "Transmission Control Protocol (TCP)", 2022 [link](https://www.rfc-editor.org/rfc/rfc9293.txt) | `read` |
| <a id="r2"></a>2 | M. Allman, V. Paxson, E. Blanton, RFC 5681, "TCP Congestion Control", 2009, section 3.2 [link](https://www.rfc-editor.org/rfc/rfc5681.txt) | `read` |
| <a id="r3"></a>3 | V. Paxson et al., RFC 6298, "Computing TCP's Retransmission Timer", 2011 [link](https://www.rfc-editor.org/rfc/rfc6298.txt) | `read` |
| <a id="r4"></a>4 | Linux 6.18, `ip-sysctl.rst`, the settings of TCP. The same file has no `tcp_rto_min_us` in version 6.10 and no `tcp_rto_max_ms` in 6.14 [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/Documentation/networking/ip-sysctl.rst) | `read` |
| <a id="r5"></a>5 | Linux 6.18, `include/net/tcp.h` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/net/tcp.h) | `read` |
| <a id="r6"></a>6 | M. Mathis et al., RFC 2018, "TCP Selective Acknowledgment Options", 1996 [link](https://www.rfc-editor.org/rfc/rfc2018.txt) | `read` |
| <a id="r7"></a>7 | T. Flach et al., "Reducing Web Latency: the Virtue of Gentle Aggression", SIGCOMM 2013 [link](http://conferences.sigcomm.org/sigcomm/2013/papers/sigcomm/p159.pdf) | `read` |
| <a id="r8"></a>8 | Y. Cheng et al., RFC 8985, "The RACK-TLP Loss Detection Algorithm for TCP", 2021 [link](https://www.rfc-editor.org/rfc/rfc8985.txt) | `read` |
| <a id="r9"></a>9 | Linux manual, tcp(7) [link](https://man7.org/linux/man-pages/man7/tcp.7.html) | `read` |
| <a id="r10"></a>10 | M. Majkowski, "When TCP sockets refuse to die", Cloudflare, 2019 [link](https://blog.cloudflare.com/when-tcp-sockets-refuse-to-die/) | `read` |
| <a id="r11"></a>11 | PostgreSQL 18, "Database Connection Control Functions" [link](https://www.postgresql.org/docs/18/libpq-connect.html) | `read` |
| <a id="r12"></a>12 | Linux 6.18, `net/ipv4/tcp_output.c`, `tcp_schedule_loss_probe`, `tcp_retransmit_skb` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp_output.c) | `read` |
| <a id="r13"></a>13 | Linux 6.18, `net/ipv4/tcp_input.c`, `tcp_rtt_estimator`, `tcp_may_undo` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp_input.c) | `read` |
| <a id="r14"></a>14 | Linux 6.18, `net/ipv4/tcp_timer.c`, `retransmits_timed_out` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp_timer.c) | `read` |
| <a id="r15"></a>15 | Linux 6.18, `net/ipv4/tcp_recovery.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp_recovery.c) | `read` |
| <a id="r16"></a>16 | D. Borman et al., RFC 7323, "TCP Extensions for High Performance", 2014 [link](https://www.rfc-editor.org/rfc/rfc7323.txt) | `read` |
| <a id="r17"></a>17 | P. Karn, C. Partridge, "Improving Round-Trip Time Estimates in Reliable Transport Protocols", SIGCOMM 1987 [link](http://ccr.sigcomm.org/archive/1995/jan95/ccr-9501-partridge87.pdf) | `read` |
| <a id="r18"></a>18 | V. Vasudevan et al., "Safe and Effective Fine-grained TCP Retransmissions for Datacenter Communication", SIGCOMM 2009 [link](https://www.cs.cmu.edu/~dga/papers/incast-sigcomm2009.pdf) | `read` |
| <a id="r19"></a>19 | S. Floyd et al., RFC 2883, "An Extension to the Selective Acknowledgement (SACK) Option for TCP", 2000 [link](https://www.rfc-editor.org/rfc/rfc2883.txt) | `read` |
| <a id="r20"></a>20 | P. Sarolahti et al., RFC 5682, "Forward RTO-Recovery (F-RTO)", 2009 [link](https://www.rfc-editor.org/rfc/rfc5682.txt) | `read` |
| <a id="r21"></a>21 | Linux documentation, "SNMP counter" [link](https://docs.kernel.org/networking/snmp_counter.html) | `read` |
| <a id="r22"></a>22 | Linux manual, ss(8) [link](https://man7.org/linux/man-pages/man8/ss.8.html) | `read` |
| <a id="r23"></a>23 | J. Sampaio, "Connecting To Data Stores The Robust Way", Close, 4 October 2022 [link](https://making.close.com/posts/data-stores-robust-connections) | `read` |
| <a id="r24"></a>24 | Netflix, advisory NFLX-2019-001, 17 June 2019 [link](https://raw.githubusercontent.com/Netflix/security-bulletins/8c6405957e5ae9c3b0d7d132b96d9341add9a7c3/advisories/third-party/2019-001.md) | `read` |
| <a id="r25"></a>25 | E. Dumazet, commit 3b4929f65b0d, "tcp: limit payload size of sacked skbs", May 2019 [link](https://github.com/torvalds/linux/commit/3b4929f65b0d8249f19a50245cd88ed1a2f78cff.patch) | `read` |
| <a id="r26"></a>26 | Microsoft, "Best practices for connection resilience for Azure Managed Redis" [link](https://learn.microsoft.com/en-us/azure/redis/best-practices-connection) | `read` |
| <a id="r27"></a>27 | Linux 6.18, `kernel/time/timer.c`, the timer wheel and `calc_index` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/kernel/time/timer.c) | `read` |
