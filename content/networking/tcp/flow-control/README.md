<!-- NW-11.36 | deep | M -->
# Flow Control
`NW-11.36` [Networking](../../README.md) › Transport › TCP · about 68 minutes

A fast computer can send data much faster than a slow one can use it. Flow control is how the slow one says how much it can take, and how the fast one obeys. The same number that protects a slow receiver can also hold back a fast one, and then a copy across the ocean crawls while both computers are bored. After this page you can tell which of the two you're looking at, and what to change.

**Needs**: [Three-Way Handshake](../three-way-handshake/README.md), [Retransmission](../retransmission/README.md). **Leads to**: [Congestion Control (CUBIC, BBR)](../congestion-control/README.md), [Backpressure](../../../reliability-performance/resilience-patterns/backpressure/README.md), [HTTP/2](../../http-versions/http-2/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Room for Thirty</a></td><td>How somebody who can't keep up stops somebody who is faster</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Tower</a></td><td>Why the wall hardly grows although everybody is fast</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Flow Control</a></td><td>The same three in a laptop and a printer</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 23 minutes</td></tr>
    <!-- The Window -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Window</h3>
    <h8>A number in every ACK</h8></td>
    <td nowrap><code>RW-04</code></td><td><a href="#rw-04">Receive Window</a></td><td>What "room for 12" allows, and why the edge stands still</td></tr>
    <tr><td nowrap><code>ZW-05</code></td><td><a href="#zw-05">Zero Window</a></td><td>What a full buffer does to the sender's kernel, and to the program behind it</td></tr>
    <tr><td nowrap><code>PT-06</code></td><td><a href="#pt-06">Window Probes & Persist Timer</a></td><td>Why somebody has to ask, and how often</td></tr>
    <tr><td nowrap><code>SW-07</code></td><td><a href="#sw-07">Silly Window Syndrome</a></td><td>How two polite sides end up sending one byte at a time</td></tr>
    <!-- Long Paths -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Long Paths</h3>
    <h8>The board and the length of the way</h8></td>
    <td nowrap><code>BD-08</code></td><td><a href="#bd-08">Bandwidth-Delay Product</a></td><td>How large the window must be so that a line is never empty</td></tr>
    <tr><td nowrap><code>WS-09</code></td><td><a href="#ws-09">Window Scaling</a></td><td>How a field of 16 bits announces a gigabyte</td></tr>
    <!-- Which Limit -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Which Limit</h3>
    <h8>Two numbers, and the smaller one counts</h8></td>
    <td nowrap><code>LM-10</code></td><td><a href="#lm-10">Receive Window vs Congestion Window</a></td><td>How to find out which side slows a connection down</td></tr>
    <tr><td nowrap><code>SB-11</code></td><td><a href="#sb-11">Buffer Settings</a></td><td>What to set on Linux, and why the obvious setting makes it worse</td></tr>
    <tr><td nowrap><code>PX-12</code></td><td><a href="#px-12">Proxy Backpressure</a></td><td>What a program between a fast and a slow connection has to do</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 22 minutes</td></tr>
    <!-- On the Wire -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>On the Wire</h3>
    <h8>From full buffer to the fifth probe</h8></td>
    <td nowrap><code>SM-13</code></td><td><a href="#sm-13">Zero Window in Slow Motion</a></td><td>Five seconds without paper, event by event</td></tr>
    <tr><td nowrap><code>HX-14</code></td><td><a href="#hx-14">Window Field in Bytes</a></td><td>Bytes 14 and 15 of the header, and a capture that shows a wrong number</td></tr>
    <!-- Inside the Receiver -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Inside the Receiver</h3>
    <h8>When a kernel calls, and when it doesn't</h8></td>
    <td nowrap><code>UP-15</code></td><td><a href="#up-15">Window Updates in Linux</a></td><td>Which room is worth an announcement</td></tr>
    <tr><td nowrap><code>ED-16</code></td><td><a href="#ed-16">Window Shrinking</a></td><td>Why nobody takes a promise back, and what it cost Cloudflare to keep it</td></tr>
    <tr><td nowrap><code>AT-17</code></td><td><a href="#at-17">Receive Buffer Autotuning</a></td><td>How a buffer finds out by itself how long the way is</td></tr>
    <tr><td nowrap><code>OV-18</code></td><td><a href="#ov-18">Buffer Overhead & Memory</a></td><td>Why 32 MiB of buffer hold 20 MiB of data, and what 10,000 of them cost</td></tr>
    <tr><td nowrap><code>FP-19</code></td><td><a href="#fp-19">A Full Pipe, Measured</a></td><td>Where two megabytes lie while a program sleeps</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What broke</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Routers That Erased the Scale (2004)</a></td><td>A new kernel, and some websites that no longer answered</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">The Window Inside SSH (until today)</a></td><td>Copies between continents that no TCP setting could speed up</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">A Proxy That Held Everything (2007)</a></td><td>One answer of 5 GB, and a web server that died of it every few minutes</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 12 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, no installation</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">A Belt in Six Steps</a></td><td>From bricks that fall down to a board that grows</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">A Greedy Proxy & Exercises</a></td><td>Real connections, a phone that doesn't read, and four questions with answers</td></tr>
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
A building site, a belt and a truck. No computer needed.

<a id="id-01"></a>
## `ID-01` Room for Thirty
<!-- The Idea | A scene | How somebody who can't keep up stops somebody who is faster -->
Malik stands on the ground beside a pile of bricks. They belong to a low house. A belt carries them up to its first floor, one brick a second, and each is there in a moment. Upstairs they land on a board with **30 places**. Eskil takes them from there, five at a time, and hands them along the wall to ten masons. Next to the board stands Oda. She does nothing but watch it and call down.

![An old engraving of three men building a brick wall. One lays bricks on a high scaffold, one stands behind him, and a third climbs up a ladder with a load on his shoulder](./figures/masons.jpg)
*Figure 1: The wall grows at the pace of the man who lays the bricks. Whoever brings them has to know when there's no more room on the planks. Engraving: Asher Brown Durand, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Banknote_vignette_showing_three_men_on_a_scaffold_laying_a_brick_wall_MET_DP837986.jpg). Scaled down.*

Oda always calls two numbers: how many bricks have landed since the morning, and how many more will fit. "5 here. Room for 30!" Malik adds them up. He may send bricks until number 35, and no further. A little later she calls: "23 here. Room for 12!" That's still 35. Eighteen more have landed, and nobody has taken them off the board.

The reason is a phone. At 0:05, five seconds after the start, Eskil's rang. He has turned away from the board and talks. Malik doesn't know that, and he doesn't have to. He sends bricks up to number 35, and at 0:35 all 30 places are taken. Oda calls: **"35 here. Room for 0!"** The belt stops. Nothing falls down, and nobody had to shout "stop".

Eskil talks for five minutes. At 5:05 he hangs up, and because the masons are waiting, he hands out all 30 bricks at once. Oda calls: "35 here. Room for 30!" At that moment a truck drives by.

![Four pictures. At 0:35 Oda calls room for 0 down to Malik, because Eskil is on the phone. At 0:36 Malik waits. At 5:05 Oda calls room for 30, but a truck drowns the call. From then on Malik and Oda both wait](./figures/lost-call.svg)
*Figure 2: One call gets lost, and the whole site stands still although nobody makes a mistake.*

Malik waits for a call, because the last thing he heard was "room for 0". Oda waits for bricks, because she has said that there's room. Without a further rule they'd stand there until the evening.

The rule is simple. **Whoever has heard "room for 0" asks from time to time.** Malik asks for the first time after 12 seconds: "Still nothing?" Then he waits 24 seconds, then 48, 96 and 192, always twice as long, so that he doesn't shout all day while Eskil is on a long call.

![Three pictures. At 0:47 Malik asks after 12 seconds. At 3:35 he has asked four times. At 6:47 Oda answers: 35 here, room for 30](./figures/still-nothing.svg)
*Figure 3: The fifth question brings the answer. It costs one minute and 42 seconds, from 5:05 to 6:47, and not the whole day.*

<a id="id-02"></a>
## `ID-02` The Tower
<!-- The Idea |  | Why the wall hardly grows although everybody is fast -->
In autumn the same three build a tower. The belt is long now, and a brick needs a **whole minute** to the top. Nobody can shout that far, so Oda writes her two numbers on a slip and puts it on the side of the belt that runs back down. That takes a minute too.

Nobody phones today. Eskil takes every brick the moment it lands. And still the wall grows at a quarter of the usual pace.

![A long belt leads from Malik on the ground up to Oda on a tower. Thirty bricks travel in its middle, the belt behind them is empty, no slip is on its way down yet, and Malik says: thirty are on the way, now I wait](./figures/tower.svg)
*Figure 4: After 45 seconds the board on the tower is empty, thirty bricks are on their way, and Malik has been standing still for 15 seconds.*

Look at it from the ground. Oda has promised 30 places, so Malik sends 30 bricks. That takes 30 seconds. The first one arrives after a minute, and the slip that says so needs another minute. For the remaining 90 seconds Malik isn't allowed to send anything. The belt carries 30 bricks in two minutes, and it could carry 120.

The site manager sees a slow wall and rents a belt that takes two bricks a second. Now Malik is done after 15 seconds and waits for 105. It's still 30 bricks every two minutes. What helps is a **larger board**, with as many places as the belt can carry until the first answer is back: 120 for the old belt, 240 for the rented one.

![The same belt, covered with bricks from end to end, and below it the returning side covered with slips. Malik says: I never have to stop. Oda's board has 120 places](./figures/tower-120.svg)
*Figure 5: With 120 places the first slip is back at the moment when Malik has sent the last brick that he was allowed. From then on a slip comes for every brick.*

So the same call has two effects. With a slow Eskil it keeps bricks from falling down. With a long way it keeps the belt empty, and the board has to fit the length of the way, not the height of the pile.

<a id="id-03"></a>
## `ID-03` Flow Control
<!-- The Idea |  | The same three in a laptop and a printer -->
You send a long document from your laptop to a printer in the office. The laptop can send it much faster than the printer can print, so the printer has a piece of memory in which arriving data waits: the **buffer**. In the middle of the document the paper runs out. Nobody tells the laptop about the paper. The buffer fills up, the printer answers "room for 0", and the laptop waits. Somebody brings paper, and it goes on where it stopped.

![A laptop with a document of 60 pieces, a printer with a full buffer of six filled places, and a print program without paper. Pieces go to the buffer, the answer 35 here, room for 0 goes back](./figures/printer-buffer.svg)
*Figure 6: The laptop is Malik, the software that runs the printer is Oda, and the program that prints is Eskil on the phone.*

| Word | On the building site | What it means |
|---|---|---|
| Buffer | the board with 30 places | memory in which data waits until a program takes it |
| Window | "room for 12" | how much more the receiver can take right now |
| Acknowledgment | "23 here" | how much has arrived so far |
| Zero window | "room for 0" | stop, nothing more fits |
| Probe | "still nothing?" | a question from the sender, in case the good news got lost |
| Round trip | a minute up, a minute down | the time from sending something until its answer is back |
| Flow control | the calls and the rule to obey them | keeping a fast sender from flooding a slow receiver |

**Where the picture stops being true.** At the low house Malik hears a call at once. In a network it always travels as long as the data did, as at the tower. Computers count bytes and not bricks, and a byte is about one letter of text. Oda's bricks also lie naked on the board, while data arrives in packaging that takes room too. And a lost call seldom stops everything. Usually Eskil doesn't empty the board in one go, so Oda has reason to call again, and the next call repairs the lost one. It takes the last call, with nothing after it, to make both wait.

**Where you've met it.** A copy to a slow USB stick on another computer soon runs at the speed of the stick, not of the network. Copying a file from another continent can be slow although both sides have an excellent line. And a printer that has run out of paper goes on in the middle of the page: this very case stands as the example in the rules of the internet, written in 1989.

**In one breath.** The receiver keeps telling the sender how much room it has, and the sender never sends more than that. If the room is zero, the sender asks from time to time, because the good news could get lost. And if the way is long, the room must be large, or a fast line spends most of its time empty.

How does a computer say "35 here, room for 0", and how large must the board be?

# Level 2: How it works
The low house becomes a laptop that prints over the office network, and the tower becomes a copy from São Paulo to Frankfurt.

The rules by which two computers number, confirm and hold back their data are called **TCP**. Each computer has an operating system, and its core, the **kernel**, follows these rules. The program that prints or copies is the **application**. It hands bytes to its kernel with `send()` and gets them on the other side with `recv()`. Every byte of a connection has a number, its **sequence number**, just as the bricks are counted from the morning on. Data travels in **segments** of up to 1,448 bytes. A segment inside its envelope with addresses is a **packet**. On its way it passes several **routers**, machines that pass packets on toward their destination, and that throw some away when too many arrive. The receiver's confirmation is the **ACK** (acknowledgment), and it names the next byte that the receiver expects.

![The laptop on the left has an application and a send buffer, the printer on the right a receive buffer and a print program. Data goes from the send buffer to the receive buffer, ACK and window go back](./figures/parts.svg)
*Figure 7: Two programs and two kernels. The window describes only one of the four places: the free room in the receive buffer.*

The way of one byte:

1. The application calls `send()`. The kernel copies the byte into the **send buffer**.
2. The kernel compares: does the byte lie within the window that the other side has announced? If so, it leaves. If not, it stays.
3. On the other side the kernel puts it into the **receive buffer** and answers with an ACK and the room that's left.
4. The application there calls `recv()`. The byte leaves the buffer, and a place is free.
5. The kernel announces the new room with its next ACK. If nothing arrives that it could confirm, it sends an ACK for this purpose alone, a **window update**.
6. When the ACK is back, the laptop's kernel throws its copy away.

"The standard" on this page is a public document that says how TCP has to behave. The documents of this series are called RFC and have numbers. The one for TCP is RFC 9293.

So it's the kernel that calls, not the program. That's why Oda can say "room for 0" while Eskil is on the phone, and why a program that has hung for hours still has a kernel that answers politely.

## Reference values
| Parameter | Value | Origin |
|---|---|---|
| A brick | 144 segments of 1,448 bytes = 208,512 bytes | set |
| The board | 30 × 208,512 = 6,255,360 bytes, so 6.26 MB of data | calc |
| The low house | laptop 10.20.0.10, printer 10.20.0.20, round trip 0.5 ms, office network with 1 Gbit/s. The laptop has less to send than that: 60 bricks a second = 12.5 MB/s = 100 Mbit/s | set, calc |
| Its clock | a minute of the story is a second. A brick a second becomes one every 16.7 ms | set |
| The tower | São Paulo to Frankfurt, round trip 200 ms, 1 Gbit/s, the same path as in [Retransmission](../retransmission/README.md) | set |
| Its clock | a minute of the story is 100 ms | set |
| The buffers | the printer and Oda's board are set for the example. A Linux 6.18 with default settings would end at 21 MB ([AT-17](#at-17)) | set |
| Loss on this path | none in the sums of this page. The sister pages count 0.1 %, and then another limit is smaller ([LM-10](#lm-10)) | set |
| Full packet | 1,448 bytes of data take 1,538 bytes on the line. So at most 94.1 % of 1 Gbit/s = 941 Mbit/s is data | calc |
| Operating system | Linux 6.18 with its default settings, unless the text says otherwise | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. A millisecond (ms) is a thousandth of a second. A Gbit/s is a billion bits a second, and 8 bits are a byte. MB counts in millions, MiB in steps of 1,024, so 1 MiB is 1,048,576 bytes.

<a id="rw-04"></a>
## `RW-04` Receive Window
<!-- The Window | A number in every ACK | What "room for 12" allows, and why the edge stands still -->
Oda calls two numbers, and Malik adds them. TCP does the same. Every segment that goes back carries the number of the next expected byte (the ACK) and the room that's left, the **receive window**. Their sum is the **right edge**: the first byte that may not be sent yet. [[1]](#r1)

![Four bars for 0:05, 0:23, 0:35 and 5:05. In the first three the edge stands at brick 35, while more and more unread bricks lie in the buffer. In the last one it jumps to 65](./figures/edge.svg)
*Figure 8: Bricks that arrive don't move the edge. Only a program that reads moves it.*

What the sender may still send isn't the window itself, because part of it may already be on its way:

`usable = ACK + window − next byte to send`

Say Malik has sent up to number 30 when he hears "23 here, room for 12". The edge is 35, so he may send 5 more, not 12. Numbers 24 to 30 are on the belt.

- **The window gets smaller without anybody taking something back.** From "room for 30" to "room for 12" the edge didn't move. Eighteen of the promised places were simply used.
- **Each direction has its own window.** The printer also has a sender in it, for messages such as "paper is out", and the laptop announces its own room for those.
- **The number is always a little old.** It was true when the ACK left. That's harmless, because the receiver counts everything that it has allowed as taken.

<a id="zw-05"></a>
## `ZW-05` Zero Window
<!-- The Window |  | What a full buffer does to the sender's kernel, and to the program behind it -->
Eskil's phone call reaches Malik only as "room for 0". On the network it's the same, and then the full buffer travels backward, one station at a time:

| Order | Station | What happens |
|---:|---|---|
| 1 | The program on the receiving side | stops calling `recv()` |
| 2 | Its receive buffer | fills up, and the window sinks to 0 |
| 3 | The sender's kernel | sends nothing more, but still takes bytes from its own program |
| 4 | The sender's send buffer | fills up |
| 5 | The sender's program | stands still inside `send()`. If it has asked not to be held up, `send()` comes back with the error `EAGAIN`, "not now, try again" |
| 6 | Whoever feeds that program | waits for it, and so on |

On a real connection inside one computer this chain takes far less than a second. [FP-19](#fp-19) measures it: ten calls of `send()` succeed, and the eleventh stands still for exactly as long as the other side sleeps.

A zero window isn't an error. Nothing gets lost, nothing is closed, and the connection may stay like this for days. The standard says that the receiver may keep its window closed as long as it likes, and that the sender must keep the connection open as long as its questions are answered. [[2]](#r2) What it does tell you is **where to look: at the program that should be reading**, not at the network. The kernel that sends "0" is healthy.

This politeness can be abused. A stranger asks a server for a large file and then announces a window of 0 forever. Each such connection holds a full send buffer. RFC 6429 describes this attack and makes clear that a server may end such connections when it runs short. [[3]](#r3) So a server needs its own limit for a client that takes nothing: a time limit for writing in the program, or `TCP_USER_TIMEOUT`, which ends a connection after a set time without progress ([TK-11 in Retransmission](../retransmission/README.md#tk-11)), which on Linux counts here too. [[6]](#r6)

<a id="pt-06"></a>
## `PT-06` Window Probes & Persist Timer
<!-- The Window |  | Why somebody has to ask, and how often -->
The truck drowns one call, and both sides wait. In TCP this can really happen, because **an ACK that carries no data isn't confirmed by anyone**. If a window update gets lost, the receiver doesn't learn of it, and it has no reason to send another one.

So the sender runs a clock, the **persist timer**. If the window is 0 and it has data to send, it sends a **window probe** when the clock rings, and the receiver must answer with its current numbers. [[1]](#r1) The standard asks for the first probe after the **retransmission timeout**, and then for longer and longer pauses. That's the time after which a sender repeats a segment that nobody has confirmed: a usual round trip and some reserve ([TO-05](../retransmission/README.md#to-05)). Linux does it like this: [[5]](#r5)[[6]](#r6)

| Rule | Linux 6.18 | At the low house |
|---|---|---|
| First probe | after the retransmission timeout, but at least 200 ms | 200 ms, Malik's 12 seconds |
| Next ones | twice as long each time, counted from the last answer or, without one, from the last probe | 400, 800, 1,600, 3,200 ms |
| Longest pause | 120 s | |
| No answer at all | gives up after 15 probes in a row, here 924.6 s | |
| Answered with 0 | goes on, without an end of its own | |

The standard names no number for the pauses and no end: as long as answers come, the sender must keep the connection open. The 200 ms, the 120 s and the 15 are Linux's.

The probe itself carries nothing new. Linux sends an empty segment with a number that the other side has confirmed long ago, and a receiver answers such a segment with an ACK. [[7]](#r7) A Linux receiver answers at most one of them in 500 ms, so that two confused computers can't keep each other busy (`tcp_invalid_ratelimit`). [[4]](#r4)[[20]](#r20) That's why the second probe, 400 ms after the first, usually stays without an answer there. It does no harm: the third one gets it. Other systems send one real byte beyond the window, as the standard describes it.

**What the doubling costs.** After a long pause the clock runs slowly. If the last call gets lost, the sender may learn of the free room only after a further wait that's up to about as long as the pause was. Exercise 1 plays it: after a call of one hour Malik hears of the free board 43 minutes too late. Linux's cap keeps this below two minutes.

<a id="sw-07"></a>
## `SW-07` Silly Window Syndrome
<!-- The Window |  | How two polite sides end up sending one byte at a time -->
Suppose Oda means it too well. The board is full, Eskil takes one brick, and she calls at once: "Room for 1!" Malik has a barrow for ten, walks to the belt with a single brick, and the board is full again. Next brick, next call, next walk. Everybody is busy, and hardly anything moves.

On the network the walk is the envelope. Addresses, numbers and the gap between packets take 90 bytes, whether 1 byte travels in it or 1,448.

![Bars for the bytes on the line that carry 1,448 bytes of data: 131,768 with 1 byte per segment, 14,480 with 10, 2,751 with 100, and 1,538 with 1,448](./figures/crumbs.svg)
*Figure 9: The same data in crumbs takes 86 times as much of the line. Computed by limits.py.*

By hand: 1 byte in 91 is 1.1 %, and 1,448 × 91 = 131,768 bytes. The answers come on top, one ACK for each crumb.

David Clark described this in 1982 under the name **silly window syndrome**. The nasty part is that it doesn't go away: each small free place causes a small segment, which later frees a small place again. [[8]](#r8) Either side alone can stop it, and today both do: [[1]](#r1)

- **The receiver doesn't announce crumbs.** It leaves the edge where it is until the new room is worth it: a full segment, or half of the buffer if that's less.
- **The sender doesn't use crumbs.** It waits until a full segment fits, or half of the largest window it has ever seen, or until everything that it still has fits and nothing is unconfirmed. If none of this happens, a clock sends what fits, so nobody waits forever. The standard recommends 0.1 to 1 second for it, and it may be the same clock as in [PT-06](#pt-06).

A third rule has a similar aim and another cause: [Nagle's Algorithm](../nagles-algorithm-delayed-acks/README.md) collects small pieces that the sender's own program writes.

<a id="bd-08"></a>
## `BD-08` Bandwidth-Delay Product
<!-- Long Paths | The board and the length of the way | How large the window must be so that a line is never empty -->
At the tower the belt could take 120 bricks until the first slip was back, and Oda had 30 places. For a network the same product has a name, the **bandwidth-delay product**: speed of the line times round trip. It says how much can be on the way at once.

- São Paulo to Frankfurt: 1 Gbit/s × 0.2 s = 200 Mbit = **25 MB**, envelopes included. The data in it is 94.1 % of that, 23.5 MB or 113 bricks. The tower's 120 is the same sum without envelopes: a belt with one brick a second stands for 1,000 Mbit/s of data.
- The low house: 1 Gbit/s × 0.0005 s = 62.5 kB. A single brick is more than that.

If the window is smaller than this product, the sender stands still in every round trip, and the rate follows from the window alone:

`rate = window / round trip`

With Oda's board that's 6.26 MB / 0.2 s = 31.3 MB/s = 250 Mbit/s. The speed of the line doesn't appear in this formula. That's why a faster line changes nothing.

![Three lines over the size of the window. With 0.5 ms round trip 64 KB reach full speed, with 20 ms about 2.4 MB are needed, with 200 ms 23.5 MB. At 200 ms, 64 KB give 2.6 Mbit/s, 2 MiB 84 and 6.26 MB 250](./figures/rate.svg)
*Figure 10: The same window that fills a line in the office leaves a long one nearly empty. Both axes grow in steps of ten. Computed by limits.py.*

```text
$ python3 limits.py rates
window                          bytes   200 ms: Mbit/s   of 941   10 GB take   0.5 ms: Mbit/s
no window scale                   65,535          2.6        0.3%      8.5 h            941
SO_RCVBUF, kernel 6.6 to 6.17    266,240         10.6        1.1%      2.1 h            941
OpenSSH's own window           2,097,152         83.9        8.9%   15.9 min            941
6 MiB of buffer                3,932,160        157.3       16.7%    8.5 min            941
Oda's board                    6,255,360        250.2       26.6%    5.3 min            941
32 MiB of buffer              20,971,520        838.9       89.1%    1.6 min            941
enough for the path           23,537,061        941.5      100.0%    1.4 min            941
```

The first column is what the window holds, the third the rate to Frankfurt, the last the rate to a neighbor in the office. The office column is the same in every row, and that's the trap: **this limit can't be seen in a test on the local network.** Two of the rows come up again below, `SO_RCVBUF` in [SB-11](#sb-11) and OpenSSH in [RC-21](#rc-21).

**A larger window isn't faster than the path.** Above 23.5 MB the line is full. What the sender puts on top of that waits in a queue somewhere, and every byte arrives later.

<a id="ws-09"></a>
## `WS-09` Window Scaling
<!-- Long Paths |  | How a field of 16 bits announces a gigabyte -->
The field for the window has 16 bits, so it ends at 65,535. To Frankfurt that's 65,535 × 8 / 0.2 s = 2.62 Mbit/s, on any line. The field couldn't be made wider without breaking every computer that already spoke TCP. So the two sides agree on a **scale**: how often each announced number has to be doubled.

- **The scale is a small number, the shift.** With a shift of 7 the field counts in units of 2⁷ = 128 bytes. The board of 6,255,360 bytes becomes 6,255,360 / 128 = 48,870.
- **It's said once**, in the first packet of each side, and never again. Both have to send it, or neither may use it. [[9]](#r9)
- **It ends at 14.** Then a window can be nearly 1 GiB. More would make old and new numbers look alike, because sequence numbers start over after 4 GiB. [[9]](#r9)
- **Each side has its own.** The laptop's shift counts for the laptop's announcements, the printer's for the printer's.
- **The window in the first packets themselves is never scaled**, since the other side doesn't know the shift yet.

| Shift | One unit of the field | Largest window | On the path to Frankfurt |
|---:|---:|---:|---|
| none | 1 byte | 65,535 bytes | 2.6 Mbit/s |
| 7 | 128 bytes | 8.4 MB | 336 Mbit/s |
| 9 | 512 bytes | 33.6 MB | enough, the smallest shift that is |
| 10 | 1,024 bytes | 67.1 MB | enough |
| 14 | 16,384 bytes | 1,073,725,440 bytes, 1,073.7 MB | enough |

Linux picks the shift from the largest buffer that the settings would ever allow. With the default maximum of 32 MiB that's 10, so it counts in units of 1,024 bytes. Older ones such as 6.12, with a maximum of 6 MiB, pick 7. [[7]](#r7)[[32]](#r32) A connection that began with 7 can't announce more than 65,535 × 128 = 8.4 MB in its whole life, even if somebody raises the setting later.

<a id="lm-10"></a>
## `LM-10` Receive Window vs Congestion Window
<!-- Which Limit | Two numbers, and the smaller one counts | How to find out which side slows a connection down -->
**The receive window protects the receiver. The congestion window protects the network between the two.** The receiver announces the first one. The second one is the sender's own guess: how much can be on the way before routers begin to throw packets away. It grows while all goes well and shrinks after a loss, and [Congestion Control](../congestion-control/README.md) explains it. A sender obeys both, so the smaller one decides:

`on the way ≤ min(receive window, congestion window)`

On the path to Frankfurt with a loss of 0.1 %, the congestion window of one connection is 56.05 segments on average, by the formula for CUBIC, the usual method on Linux. [[35]](#r35) That's 56.05 × 1,448 × 8 / 0.2 s = 3.25 Mbit/s of data, and a larger buffer doesn't help there at all. Without loss the receive window can be the smaller one, and then only a buffer helps.

So find out first. Linux keeps the books for each connection: how long it was held back, and by what. The command `ss -ti`, typed in a terminal of the **sending** machine, prints them. Four of its fields matter here, and one number from the other side: [[10]](#r10)

| Field | What it tells |
|---|---|
| `rwnd_limited:4500ms(74.3%)` | of the time in which this connection had something to send, the other side's window ("rwnd") held it back for 74.3 % |
| `snd_wnd:6255360` | the last window that the other side announced, in bytes, with the scale already applied |
| `sndbuf_limited:...` | the same share for our own send buffer |
| `app_limited` | a word without a number: our program didn't supply enough data |
| `Recv-Q`, from `ss -tn` on the **receiving** machine | bytes that have arrived there and that its program hasn't read yet |

`ss` leaves out a field whose value is 0. So a high `rwnd_limited` without any `snd_wnd` is a closed window. With `ss -tio` the line then also shows `timer:(persist,...)`, the clock of [PT-06](#pt-06).

**Try it on the tower.** Oda's window of 6.26 MB is sent in 53 ms, and then the line is idle until 200 ms are over: 147 / 200 = 73 % of the time. So `rwnd_limited` would be near 73 %, `snd_wnd` large, and `Recv-Q` over there 0, because Eskil takes everything at once. In the picture that's yes, no, no: the buffer is too small for the distance.

```mermaid
flowchart TB
    B{"Does their window hold<br/>us back? rwnd_limited<br/>above 50 %"}
    B -- "yes" --> C{"Is it closed or tiny?<br/>snd_wnd missing<br/>or small"}
    C -- "yes" --> D["The program over there<br/>doesn't read"]
    C -- "no" --> K{"Does unread data<br/>pile up over there?<br/>Recv-Q stays large"}
    K -- "yes" --> L["The program over there<br/>reads too slowly"]
    K -- "no" --> E["Its buffer is too small<br/>for this distance"]
    B -- "no" --> F{"Is our send buffer full?<br/>sndbuf_limited<br/>above 50 %"}
    F -- "yes" --> G["Our own send buffer<br/>is too small"]
    F -- "no" --> H{"Is our program slow?<br/>app_limited shown"}
    H -- "yes" --> I["Our program<br/>has nothing to send"]
    H -- "no" --> J["The network:<br/>congestion window"]
```

*Figure 11: Five questions, and six places to repair something. Only the last one is about the network.*

The border of 50 % is a rule of thumb for "most of the time". If `Recv-Q` stays high, a larger buffer only holds more unread bytes. This command exists only on Linux and wasn't run for this page. The fields are read from the program's source.

<a id="sb-11"></a>
## `SB-11` Buffer Settings
<!-- Which Limit |  | What to set on Linux, and why the obvious setting makes it worse -->
Linux makes the receive buffer larger by itself while a connection runs ([AT-17](#at-17)). Most of the time the right setting is none. The names with dots are settings of the whole machine, which an administrator reads and changes with the command `sysctl`. `SO_RCVBUF` is a line in a program: `sock.setsockopt(SOL_SOCKET, SO_RCVBUF, 1_000_000)`. A Mac has other names for all of this.

| Setting | Default in Linux 6.18 | What it does |
|---|---|---|
| `net.ipv4.tcp_rmem` | 4,096 / 131,072 / up to 32 MiB | smallest, first and largest receive buffer. The largest depends on the memory of the machine [[4]](#r4) |
| `net.ipv4.tcp_wmem` | 4,096 / 16,384 / up to 4 MiB | the same for the send buffer [[11]](#r11) |
| `net.ipv4.tcp_moderate_rcvbuf` | 1, on | lets the receive buffer grow [[4]](#r4) |
| `net.core.rmem_max` | 4 MiB, 212,992 bytes up to 6.17 | the most that a program may ask for by itself [[12]](#r12)[[21]](#r21) |
| `SO_RCVBUF` | not set | the program fixes its buffer. **Linux stops growing it** [[4]](#r4) |

**The trap is `SO_RCVBUF`.** A programmer reads that long paths need large buffers and asks for 1 MB. Linux 6.12, still in use on many servers, cuts this to 212,992 bytes, without an error. Then it doubles the number, because each packet also needs memory for its headers and for the kernel's notes about it. [[13]](#r13) Of the doubled buffer it offers 62.5 % as a window ([OV-18](#ov-18) shows where this share comes from): 2 × 212,992 × 0.625 = 266,240 bytes. To Frankfurt that's 10.6 Mbit/s, **1.1 % of what the line can do**, and it stays there for good, because the program has switched the growing off. (Before 6.6 the share was one half, which makes 8.5 Mbit/s.) Without the line of code the same kernel would have let the buffer grow to 6 MiB, which is a window of 3.9 MB and 157 Mbit/s, fifteen times as much. [[32]](#r32) On 6.18 the request isn't cut, and it's still a bad trade: 2 × 1,000,000 × 0.625 = 1.25 MB give 50 Mbit/s, while the default grows to 21 MB. Both machines show no load, no packet is lost, and in the office everything is fast.

**The other half is the sender.** What's on the way must also lie in the send buffer, because it might have to be sent again. Its default maximum of 4 MiB allows at most 4,194,304 × 8 / 0.2 s = 168 Mbit/s to Frankfurt, however large the receiver's window is. To fill this path, both sides need more. On Linux these lines go into `/etc/sysctl.conf`, and `sysctl -p` applies them:

```
# receiving side
net.ipv4.tcp_rmem = 4096 131072 67108864
# sending side
net.ipv4.tcp_wmem = 4096 16384 67108864
```

These lines weren't run for this page. 64 MiB × 0.625 = 41.9 MB of window is enough for the 23.5 MB of this path. The price is memory: the number is a limit for **one** connection, and 10,000 clients that read slowly may all reach it ([OV-18](#ov-18)). On a server for the public that's an invitation. Set it on the machines that copy.

<a id="px-12"></a>
## `PX-12` Proxy Backpressure
<!-- Which Limit |  | What a program between a fast and a slow connection has to do -->
A **proxy** is a program that stands between two connections: it reads from a server and passes on to a phone. TCP protects each connection separately. Between the two there's only the program, and nobody protects that.

Say the server is fast and the phone doesn't read. The window toward the phone goes to 0. If the proxy keeps reading from the server, everything that arrives stays in its own memory.

![Two rows. The greedy proxy has taken all 64 MiB from the server and holds 63 of them. The careful proxy holds 0.1 MiB, and its server stands still after 2 MiB because of a window of 0](./figures/relay.svg)
*Figure 12: The careful proxy stops reading, and with that it passes the "room for 0" on. Measured by relay.py in [BY-24](#by-24).*

The cure is one condition: **read the next piece only when you've got rid of the last one.** Then the buffer toward the server fills up, its window goes to 0, and the server stops by itself. A slow phone holds back a fast server through two connections, and no message was needed for it. Passing on a "stop" like this is called [backpressure](../../../reliability-performance/resilience-patterns/backpressure/README.md).

NGINX, Envoy and lighttpd are programs that are often used as such proxies. They give you a choice of where the data waits:

| Where it waits | Example | Good | Bad |
|---|---|---|---|
| At the server, both windows closed | NGINX with `proxy_buffering off` [[14]](#r14) | the proxy needs hardly any memory | one slow phone can occupy a worker of the server for minutes |
| In the proxy, up to a limit | Envoy, by default 1 MiB per connection as a soft limit [[15]](#r15)[[16]](#r16) | small answers free the server at once | large answers hold it all the same |
| On the proxy's disk | NGINX as it comes, up to 1,024 MB per answer [[14]](#r14) | the server is free soon | a thousand slow phones fill the disk |
| In the proxy, without a limit | a program that ignores what its `write` returns | nothing | memory runs out ([RC-22](#rc-22)) |

In Node.js, a system for running JavaScript programs on servers, the last row is easy to write by accident: `write()` returns `false` when you should wait, and nothing happens if you don't. The guide of Node.js shows a program that reads a film, compresses it and writes it to disk. When it obeyed the `false`, it needed 87.81 MB of memory, and when it didn't, 1.52 GB. [[17]](#r17)

**Windows inside other protocols.** SSH, HTTP/2 and QUIC carry several streams of data in one connection. So that one slow stream can't fill the memory meant for all, each stream gets a window of its own:

| Protocol | Its own window at the start | Told in |
|---|---|---|
| SSH, for working on distant computers | 2 MiB per channel in OpenSSH, on top of TCP's | [RC-21](#rc-21) |
| HTTP/2, for web pages | 65,535 bytes per stream and 65,535 for the whole connection, on top of TCP's, until the receiver allows more [[33]](#r33) | [HTTP/2](../../http-versions/http-2/README.md) |
| QUIC, which replaces TCP | one limit per stream and one for the connection. Each side names its numbers in the handshake [[34]](#r34) | [QUIC](../../udp-quic/quic/README.md) |

What do these calls look like on the wire, and how does the kernel decide when to make one?

# Level 3: Under the hood
From here on it's packets, kernel functions and memory. Where a rule comes from the standard, the text says so. Everything else is Linux 6.18, read in its source, or measured on an Apple M1 Max with macOS.

| Value in the kernel | Size | Origin |
|---|---|---|
| Share of the buffer that's offered as a window, at the start | 128/256 = 50 % | [[5]](#r5) |
| The same after the first full segments | data / memory of a packet, here 1,448 / 2,304, kept as 160/256 = 62.5 % | set, calc |
| Memory for one full packet | 2,304 bytes, with a driver that takes 2 KiB per packet. The value of [UDP](../../udp-quic/udp/README.md) | set |
| First receive buffer and its window | 131,072 bytes, 65,535 | [[4]](#r4) |
| Room below which nothing is announced | 1/16 of the buffer's window, or one segment | [[7]](#r7) |
| Sequence numbers of the example | the laptop's first is `5eed1000`, the printer's `0b0a2d00` | set |

<a id="sm-13"></a>
## `SM-13` Zero Window in Slow Motion
<!-- On the Wire | From full buffer to the fifth probe | Five seconds without paper, event by event -->
The laptop sends a document of 60 pieces, 208 kB each. After five of them the printer has no more paper. What follows is the day of Malik, Oda and Eskil, with one second for each of their minutes.

![The laptop, the printer's buffer and its program in twelve steps. The buffer fills to 30 of 30, the laptop asks with growing pauses, the update after 5,083 ms is lost, and the fifth probe at 6,783 ms brings the same answer](./figures/slow-motion.svg)
*Figure 13: The program was away for 5.0 seconds, and the connection stood still for 6.2. It ran on for 0.5 s into the pause, and the lost update added 1.7 s.*

![A beige dot matrix printer with a purple control panel stands on the floor. The rest for the paper at its back is empty](./figures/printer.jpg)
*Figure 14: Eskil on the phone looks like this: the machine is on, and the rest for the paper is empty. A Facit E560. Photo: Corvair, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Facit_E560_dot_matrix_printer.jpg). Scaled down.*

| Time | On the site | What happens | Window |
|---:|---|---|---:|
| 83 ms | 0:05 | The print program has read 5 pieces, 1.04 MB. The paper is out | 30 pieces |
| 100 to 583 ms | 0:06 to 0:35 | Pieces 6 to 35 arrive. Each ACK confirms more and offers less | 29 to 0 |
| 583 ms | 0:35 | "35 here, room for 0". The laptop starts its persist timer with 200 ms | 0 |
| 783 ms | 0:47 | Probe 1, answered with 0 | 0 |
| 1,183 ms | 1:11 | Probe 2. No answer, because it comes within 500 ms of the first (Linux). Oda is more patient and answers every question | 0 |
| 1,983 / 3,583 ms | 1:59 / 3:35 | Probes 3 and 4, answered with 0 | 0 |
| 5,083 ms | 5:05 | New paper. One `recv()` with a large buffer takes all 30 pieces | 30 pieces |
| 5,083 ms | 5:05 | The kernel sends the window update, and it gets lost | 30, unheard |
| 6,783 ms | 6:47 | Probe 5, 3,200 ms after the fourth. The answer: "35 here, room for 30" | 30 pieces |
| 7,183 ms | 7:11 | Piece 60 is there | |

The times leave out the 0.5 ms of each round trip. With them the fifth probe comes 1 to 2 ms later.

**Two details decide how bad this gets.** The first is how the program reads. Linux sends an update when the window has at least doubled. A program that takes 5 pieces at a time makes it call at 5, at 10 and at 20, so three calls would have to get lost in a row. One huge `recv()` causes only one. The second is that the timer counts from the last answer, not from the moment when room came back. The program behind the table:

```text
$ python3 limits.py questions
question   sent after   waited   window in the answer
       1       0.20 s    0.2 s   0
       2       0.60 s    0.4 s   no answer
       3       1.40 s    0.8 s   0
       4       3.00 s    1.6 s   0
       5       6.20 s    3.2 s   open
the board was free after 4.50 s, so 1.70 s were lost
if no answer comes at all, it gives up after 15 questions and 924.6 s
```

<a id="hx-14"></a>
## `HX-14` Window Field in Bytes
<!-- On the Wire |  | Bytes 14 and 15 of the header, and a capture that shows a wrong number -->
"35 here. Room for 0!" is 32 bytes long, the 20 of the TCP header and 12 for the time stamps. The program builds it, and then the call that follows after new paper:

```text
$ python3 wire.py
35 here. Room for 0!
   0  238c c738 0b0a 2d01 5f5c 6b81 8010 0000
  16  6240 0000 0101 080a 000a b0a7 0001 61d7
  everything up to byte 7,297,920 is here, window field 0 x 128 = 0 bytes
35 here. Room for 30!
   0  238c c738 0b0a 2d01 5f5c 6b81 8010 bee6
  16  72e9 0000 0101 080a 000a c8df 0001 7a0f
  everything up to byte 7,297,920 is here, window field 48,870 x 128 = 6,255,360 bytes
a capture without the handshake shows 48,870 bytes, 0.78% of the truth
```

![The 20 bytes of the TCP header in rows of four: ports 9100 and 51000, sequence number, acknowledgment number 5f5c6b81, length 8, flags ACK, window 0, checksum 6240](./figures/bytes.svg)
*Figure 15: "35 here" is the acknowledgment number, "room for 0" the two bytes of the window beside the flags.*

| Offset | Bytes | Field | Read as |
|---:|---|---|---|
| 0, 2 | `238c`, `c738` | ports | 9100, 51000 |
| 4 | `0b0a 2d01` | sequence number | the printer's next byte. It has sent no data yet |
| 8 | `5f5c 6b81` | acknowledgment number | `5eed1000` + 1 + 35 × 208,512 = everything up to brick 35 |
| 12 | `80` | length | 8 rows of 4 bytes = 32 bytes |
| 13 | `10` | flags | only ACK |
| 14 | `0000` | **window** | 0. In the second one `bee6` = 48,870, times 128 = 6,255,360 |
| 16 | `6240` | checksum | over this header and both addresses |
| 20 | `0101 080a` + 8 bytes | options | padding, time stamps |

Nothing in the second packet says "times 128". The factor stood in the printer's first packet, as the option `03 03 07`: kind 3, three bytes long, shift 7. [[9]](#r9) (A Linux 6.18 with its defaults would say 10. This printer's largest buffer is smaller, so 7 is enough.) **A capture that starts later can't know it** and shows 48,870 bytes, 0.78 % of the truth. Whoever sees a tiny window in a trace first looks whether the handshake is in it, and otherwise asks the kernel with `ss`.

Wireshark marks these packets by itself: "TCP ZeroWindow" for an ACK like the first, "TCP Window Update" for one like the second, and "TCP Window Full" for the segment that uses up the last room. It says "TCP ZeroWindowProbe" only for a probe that carries one byte. [[18]](#r18) Linux's probes are empty and begin one byte before the expected number, and by the rules of that manual this is a "TCP Keep-Alive". So a keep-alive in a connection whose window is 0 is a probe.

<a id="up-15"></a>
## `UP-15` Window Updates in Linux
<!-- Inside the Receiver | When a kernel calls, and when it doesn't | Which room is worth an announcement -->
Oda doesn't call for every free place. The rule stands in `__tcp_select_window()`, here shortened: [[7]](#r7)

```c
int mss          = icsk->icsk_ack.rcv_mss;     /* size of the segments that come in */
int free_space   = tcp_space(sk);              /* free room, already as a window */
int allowed_space = tcp_full_space(sk);        /* the same if the buffer were empty */
int full_space   = min_t(int, tp->window_clamp, allowed_space);   /* the largest window there can be */

if (free_space < (full_space >> 1)) {
        if (free_space < (allowed_space >> 4) || free_space < mss)
                return 0;                      /* less than 1/16, or not one segment */
}
```

For the printer 1/16 of 30 places is 1.9. So after a zero window a single free brick is still announced as 0. While the board fills up it's different: the last place has been promised, and a promise is kept (see below). When a program reads, `__tcp_cleanup_rbuf()` decides whether that's worth an ACK of its own: only if the new window is at least twice the one that the sender knows, and only while that one is at most half of the full size. [[11]](#r11) From 0 that gives the calls at 5, 10 and 20. Later room travels along with ordinary ACKs.

Two rules pull at each other here. The kernel wants to say 0 early, **before** the memory is used up, because packaging can take more than planned. But it may not take back what it has promised. So `tcp_select_window()` compares the new edge with the old one, and if the new one lies further left, it announces the old one again. [[7]](#r7) In the scene this never matters: at 0:23 twelve places really are free. It matters when packets take more memory than planned. Then the kernel would like to say 0 at brick 23, but it has promised everything up to brick 35, and goes on announcing the 12.

**And on the other side?** ACKs can overtake each other, and an old one must not replace a newer window. So the sender takes a window only from a segment that confirms more, or has a later sequence number, or has the same one and offers more, or 0 (`tcp_may_update_window()`). [[20]](#r20)

<a id="ed-16"></a>
## `ED-16` Window Shrinking
<!-- Inside the Receiver |  | Why nobody takes a promise back, and what it cost Cloudflare to keep it -->
Malik has 12 bricks on the belt when Oda calls "23 here, room for 5". They were allowed when they left. Now 7 of them have no place. Moving the edge to the left is called **shrinking the window**. The standard says that a receiver should not do it, and that a sender must survive it. [[1]](#r1)

There's a case in which it can't be avoided. With a scale the window can only name multiples of a unit. Say the unit is 8,192 bytes, and 4 bytes arrive that nobody reads. The room is now 4 bytes smaller, but the next smaller number that the field can name is 8,192 less. So the kernel either takes back 8,188 promised bytes, or it repeats the old number and promises 4 bytes that it doesn't have. [[9]](#r9) Linux does the second.

| | Byte expected next | Field × 8,192 | Right edge | Room there really is up to |
|---|---:|---:|---:|---:|
| Before | 1,000 | 5 × 8,192 = 40,960 | 41,960 | 41,960 |
| 4 bytes later, rounded down | 1,004 | 4 × 8,192 = 32,768 | 33,772, a promise broken | 41,960 |
| 4 bytes later, rounded up | 1,004 | 5 × 8,192 = 40,960 | **41,964** | 41,960 |

In 2023 Cloudflare described what becomes of that. On one server 558 connections had receive buffers above 5 MB, twice what the round trip of 20 ms needed at 1 Gbit/s. One of them held **256 MiB**, the largest value that the setting allowed there. The company rebuilt the case: a sender with one packet of 1,500 bytes every millisecond, a program that read one byte per millisecond, and a scale of 13, which means units of 8,192 bytes. The kernel was 6.1.14, with a window of a quarter of the buffer. Each ACK moved the edge a little to the right, so a little more was allowed in each time. The kernel merged new data into packets that were already queued, and this way the memory in use went over the limit. Then it raised the limit to what was in use, and offered a window that fitted the new limit. A zero window was never sent. When the maximum was reached, packets were dropped. [[19]](#r19)

Their patch lets the kernel shrink the window in this situation. It's in Linux since 6.5 as `net.ipv4.tcp_shrink_window`, and it's **off by default**. [[4]](#r4)[[19]](#r19) In the language of the site: Oda always rounded up, and bricks were lying all over the scaffold.

<a id="at-17"></a>
## `AT-17` Receive Buffer Autotuning
<!-- Inside the Receiver |  | How a buffer finds out by itself how long the way is -->
Nobody tells Oda how high the tower is. But she can count what Eskil took since the last slip went down and an answer came up. If that's more than ever before, the way is longer than the board, and she makes the board larger.

Linux does this once per round trip, when the program reads. It measures the bytes that the program copied, subtracts what still lies in the buffer, and if this beats the record, `tcp_rcvbuf_grow()` works out a new limit: [[20]](#r20)

```c
rcvwin = newval << 1;                          /* twice what was read in this round trip */
grow = (u64)rcvwin * (newval - oldval);
do_div(grow, oldval);                          /* and more if it's speeding up */
rcvwin += grow << 1;
rcvbuf = min_t(u32, tcp_space_from_win(sk, rcvwin), cap);      /* cap = tcp_rmem[2] */
```

**By hand for round trip 2.** The program read 28,960 bytes, the record was 14,480. Twice the new value is 57,920. It has grown by 14,480 / 14,480 = 1, so 2 × 57,920 = 115,840 come on top. The new window is 173,760 bytes, six times what was read. The factor of two is needed because the measurement is one round trip old, and the addition because a young connection doubles its speed in every round trip.

`grow.py` plays this rule through for 14 round trips. It's a model, not a measurement:

```text
$ python3 grow.py
usable share of the buffer: 160/256 = 62.5%. The path holds 23,537,061 bytes
            fast reader            10 MB/s reader       buffer set to 425,984
trip     window       sent        window       sent        window       sent
   1     65,535     14,480       65,535     14,480       65,535     14,480
   2     81,920     28,960       81,920     28,960      266,240     28,960
   3    173,760     57,920      173,760     57,920      266,240     57,920
   4    347,520    115,840      347,520    115,840      266,240    115,840
   5    695,040    231,680      695,040    231,680      266,240    231,680
   6  1,390,080    463,360    1,390,080    463,360      266,240    266,240
   7  2,780,160    926,720    2,780,160    926,720      266,240    266,240
   8  5,560,320  1,853,440    5,560,320  1,853,440      266,240    266,240
   9 11,120,640  3,706,880   11,120,640  3,706,880      266,240    266,240
  10 20,971,520  7,413,760   11,120,640  7,413,760      266,240    266,240
  11 20,971,520 14,827,520   11,120,640  4,000,000      266,240    266,240
  12 20,971,520 20,971,520   11,120,640  2,000,000      266,240    266,240
  13 20,971,520 20,971,520   11,120,640  2,000,000      266,240    266,240
  14 20,971,520 20,971,520   11,120,640  2,000,000      266,240    266,240
at the end: 839, 80 and 10.6 Mbit/s
unread at the 10 MB/s reader: 9,120,640 bytes = 0.9 s of reading
```

![The window of Linux runs ahead of the data on the way from round trip 1 to 10 and then stops at 21 MB, just under the 23.5 MB of the path. The window set by hand stays at 0.27 MB](./figures/growth.svg)
*Figure 16: Left alone, the buffer is always ahead of the data. A buffer set by a program stops the connection from the sixth round trip on. Computed by grow.py, a model of the rule, not a measurement.*

Three things can be read from it:

- **The fast reader** ends at 20,971,520 bytes, 839 Mbit/s. That's the cap of 32 MiB times 62.5 %, and a little less than the path could take. It needs a sender whose send buffer allows it ([SB-11](#sb-11)).
- **The slow reader** takes 10 MB a second, 2 MB per round trip. Its window stops at 11.1 MB, because the kernel once saw 1.85 MB in a round trip and expected more. Only 2 MB of it are used up in a round trip, so the other 9.1 MB lie unread all the time, and new data waits 9.1 MB / 10 MB/s = 0.9 s until the program gets it. A buffer that's too large costs no speed, but time and memory.
- **The program that set 425,984 bytes** gets 10.6 Mbit/s, for the whole connection.

The model leaves out losses and a second brake: Linux opens the first windows carefully (`rcv_ssthresh`), because it doesn't know yet how much packaging the packets will bring.

<a id="ov-18"></a>
## `OV-18` Buffer Overhead & Memory
<!-- Inside the Receiver |  | Why 32 MiB of buffer hold 20 MiB of data, and what 10,000 of them cost -->
Bricks come on pallets, and pallets need room on the board. A packet lies in the kernel's memory with its headers, unused space behind it, and a record that describes it (`sk_buff`). With the driver of our table a full packet with 1,448 bytes of data takes 2,304. So only 62.8 % of the buffer is data, and since the kernel counts in parts of 256, it offers 160/256 = 62.5 % of it as a window.

Older kernels had a fixed share, `tcp_adv_win_scale`, by default one half. Since 6.6 this setting does nothing anymore, and Linux measures the real share at the first full segments. [[4]](#r4)[[20]](#r20)

In 2022 Marek Majkowski at Cloudflare measured what happens if the promise is larger than the memory. He let a kernel offer the whole buffer of 64 KiB as a window. After about 62 packets the buffer was over its limit although the window was still open, and 13 packets were dropped. [[21]](#r21) Before Linux drops, it tries to repack: it copies many half-empty packets into a few full ones, called **collapse**. That takes processor time in the middle of receiving. Cloudflare had limited its buffers to 4 MiB in 2015 because of such pauses. [[22]](#r22)

The kernel counts all of this. The names are those of its source: [[7]](#r7)[[20]](#r20)[[21]](#r21)

| Counter in `nstat -az` | Means |
|---|---|
| `TcpExtTCPToZeroWindowAdv` | how often this machine said "room for 0" |
| `TcpExtTCPWantZeroWindowAdv` | how often it wanted to, but had already promised more |
| `TcpExtTCPRcvCollapsed` | packets that were repacked. If it grows steadily, the buffers are too tight or the programs too slow |
| `TcpExtTCPRcvQDrop` | packets thrown away because of a full buffer. Should stand still |
| `TcpExtTCPWinProbe` | probes sent: the *others* don't read |

**The bill for many connections.** The largest buffer is a limit for one connection, not a plan. 10,000 connections with 32 MiB each would be 335.5 GB. For all TCP buffers together Linux has a second limit, `tcp_mem`, with three values. The second is 6.25 % of the memory and the third 9.37 %. [[11]](#r11) On a machine with 256 GiB, as in [Sockets & Ports](../sockets-ports/README.md), that's 16 GiB and 24 GiB, or 512 and 768 full buffers. From the second value on, all connections of the machine are kept short, not only the greedy ones. Quiet connections cost far less, and that page has the numbers.

<a id="fp-19"></a>
## `FP-19` A Full Pipe, Measured
<!-- Inside the Receiver |  | Where two megabytes lie while a program sleeps -->
A program sends 32 pieces of 64 KiB to another one that reads nothing for three seconds. Both buffers have a fixed size, so that nothing grows during the test. What's expected: `send()` succeeds until both buffers are full, then it stands still.

```text
$ python3 pipe.py
receive buffer: 262,144 bytes asked for, 277,644 given
  time  the reader    sends  sender holds       window       unread
 0.0 s  sleeps           0            0      277,648            0
 1.0 s  sleeps          10      146,780       14,752      524,288
 2.0 s  sleeps          10      146,780       14,752      524,288
 3.0 s  sleeps          10      146,780       14,752      524,288
receive buffer now: 538,956 bytes
a segment here is 16,332 bytes, the window 14,752: the sender doesn't send such a crumb
 3.2 s  has read all    32            0      272,792            0
the longest send() stood still for 3.0 s, the other end needed 1 ms to read 2 MiB
```

- **Ten calls came back, and the eleventh didn't.** 10 × 65,536 = 655,360 bytes, and the first part of number eleven. They lie in two places: about 524,000 bytes wait unread at the receiver, about 147,000 in the sender's kernel. The rest never left the program.
- **From one second to the next nothing changes.** Such a connection needs no processor time. It looks dead and is well.
- **The window isn't 0.** Some 15,000 bytes are still offered here, and in another run it was 88. The sender has far more than that waiting. But a segment has 16,332 bytes here, because the connection stays inside the computer, so it's a crumb, and [SW-07](#sw-07) forbids it. A monitor that only looks for "window = 0" misses this connection.
- **The long `send()` took as long as the sleep**, and then the other 1.4 MB went through within milliseconds.
- **We asked for a receive buffer of 262,144 bytes, and it ended at more than twice that.** macOS changed it during the test. Why isn't explained here. If a size matters, read it back.

A timeout for an answer doesn't see this state for what it is. The program is still *sending*. That's why HTTP clients have a time limit for writing as well.

<a id="rc-20"></a>
## `RC-20` Routers That Erased the Scale (2004)
<!-- Real Cases | What broke | A new kernel, and some websites that no longer answered -->
**What people saw.** In summer 2004 users of the newest Linux test versions couldn't reach a number of sites anymore. The best known was packages.gentoo.org. At best, a connection to such a site was very slow. The released kernel 2.6.7 still used a shift of 0 and didn't bring the fault to light. [[23]](#r23)

**What happened inside.** The new kernels had raised their default shift from 0 to 7. According to LWN, some routers on the way rewrote the option in the first packet: they set the shift to 0 and left the option in place. "It would appear", the article says, since the details were still being worked out. The server saw the option, agreed to scaling, and noted a shift of 0 for this client. From then on the two disagreed.

```mermaid
sequenceDiagram
    participant C as New Linux
    participant R as Router
    participant S as Website
    C->>R: SYN, shift 7
    R->>S: SYN, shift 0
    S->>C: SYN-ACK, own shift
    Note over C: my numbers count<br/>times 128
    C->>S: window field 512
    Note over C: means 65,536 bytes
    Note over S: reads 512 bytes
```

*Figure 17: The client offers 64 KiB, and the server reads a crumb. The numbers in it are computed for this page, not taken from the article.*

**The value that did it** is the shift in the first packet: 7 left the client, and 0 arrived. 65,536 / 128 = 512 is less than a segment, so the rules against crumbs come on top, and in many cases nothing moved at all.

**What was changed.** Stephen Hemminger proposed to choose the smallest shift that covers the largest possible window. On most systems that would have been 2, and a window that's four times too small still works. The maintainers rejected it: the fault should be repaired in the routers, not hidden in the kernel. Users could set the default shift back to 0 by hand. [[23]](#r23) Today's kernel does compute the shift from the largest possible buffer ([WS-09](#ws-09)).

On the site: Oda writes on her first slip that she counts in dozens, and somebody on the way crosses that out. From then on her "room for 4" means 48 bricks to her and 4 to Malik. What would have shown it is a capture on *both* sides, because each side for itself looks right.

<a id="rc-21"></a>
## `RC-21` The Window Inside SSH (until today)
<!-- Real Cases |  | Copies between continents that no TCP setting could speed up -->
**What people saw.** SSH is the usual tool for working on a distant computer, and its `scp` copies files. At the Pittsburgh Supercomputing Center Chris Rapier and colleagues saw copies over long, fast lines stay far below what the network could do. The measured rate matched what a buffer of 64 KB would allow. [[24]](#r24)

**What happened inside.** SSH carries several channels in one TCP connection: a terminal, a copy, a forwarded port. So that one can't block the others, SSH has a **window of its own** for each channel. It lies on top of TCP's window, and the smaller one counts. As Rapier explained in January 2008: with 2 MB on the way and only 64 KB allowed, you use 3 % of the network. He says that the window was 64 KB until OpenSSH 4.7 and about 1 MB from then on. The source has twice as much in both cases: 128 KiB in 4.6 and 2 MiB in 4.7. Why his numbers are half as large isn't settled here. The table shows both for the old versions, and both are far too small.

| When | Window inside SSH | On our path to Frankfurt |
|---|---|---|
| until 4.6, by Rapier's message | 64 KB [[25]](#r25) | 2.6 Mbit/s |
| 4.6, by its source | 128 KiB [[30]](#r30) | 5.2 Mbit/s |
| 4.7, by its source | 2 MiB [[31]](#r31) | 84 Mbit/s |
| 10.7, by its source | 2 MiB [[26]](#r26) | 84 Mbit/s |

**The value that did it** is a constant in the source. It's called `CHAN_SES_WINDOW_DEFAULT`, has been 64 × 32 KiB = 2 MiB since 4.7, and doesn't grow with the distance. To Frankfurt that's 2,097,152 × 8 / 0.2 s = 84 Mbit/s, on a line of 1 Gbit/s.

**What was changed.** The group publishes HPN-SSH, a version in which this window follows TCP's. Its own measurement shows up to 1,000 % more throughput, compared with the small window of the old versions and not with today's 2 MiB. [[24]](#r24) Its authors say themselves when it isn't needed: if speed × round trip is smaller than the window. [[27]](#r27) At 84 Mbit/s or below, OpenSSH's 2 MiB are enough for our path. If they aren't, several copies side by side help without other software, because each has its own window.

On the site: the board has 120 places, but the foreman has told Malik never to have more than ten bricks on the way. Whoever finds a buffer has to ask whether there's a second one behind it. HTTP/2 has the same construction.

<a id="rc-22"></a>
## `RC-22` A Proxy That Held Everything (2007)
<!-- Real Cases |  | One answer of 5 GB, and a web server that died of it every few minutes -->
**What people saw.** In a farm of web servers, a random machine became so slow every few minutes that it practically answered nothing, and the load balancer took it out. The traffic was as usual, and databases and storage worked. Maciej Dobrzanski of Percona had the case and wrote about it in November 2007. [[28]](#r28)

**What happened inside.** On each machine a lighttpd stood in front and passed the requests for PHP pages on to an Apache. lighttpd grew to several gigabytes, used up the memory, and the machine began to swap, which means that it moved memory to the disk and back. As a proxy this lighttpd read the whole answer from the server behind it before sending it on. In Apache's log he found the answers that did it:

```
127.0.0.1 - - [15/Nov/2007:08:10:56 -0500] "GET /php/call.php?page=somearg HTTP/1.0" 200 5105062572
```

The last number is the size: 5,105,062,572 bytes, 4.75 GiB. Apparently a loop in a PHP program ran far too often.

**The decision that did it** was a buffer without an end. Apache and PHP, he writes, got through the huge answer without much trouble. The proxy in between tried to hold it whole.

**What was changed** the article doesn't say. It closes with the warning that many downloads at once can do the same with much smaller files. In lighttpd the behavior is now a setting, `server.stream-response-body`. The manual still names 0 as the default, "buffer entire response body before sending to client". With 1 it passes on while it reads and puts the rest into files, and with 2 it holds little and lets the server behind it wait. [[29]](#r29)

On the site: a helper between belt and board who takes every brick from Malik and never says "room for 0". Malik is happy with him, until the scaffold breaks. The rule that prevents it is in [PX-12](#px-12).

# Build your own
The building site in six small programs, on a clock that needs no real time. Then a real proxy with real connections. You need Python 3.9 or later and nothing else. Open a terminal and type `python3 --version` to see which one you have. Put all files into one folder, go there with `cd`, and type the lines that begin with `$`, without the `$`.

<a id="by-23"></a>
## `BY-23` A Belt in Six Steps
<!-- Build Your Own | Python, no installation | From bricks that fall down to a board that grows -->
**Step 1: a belt and nobody who calls.** One brick a second goes up, and Eskil's call lasts from 0:05 to 5:05.

```python
# Step 1: a belt, a board with 30 places, and nobody who calls. One brick a second goes up, 60 in all.
# Run: python3 step1.py
import heapq

ROOM, TOTAL, ARMFUL = 30, 60, 5          # places on the board, bricks for the wall, what Eskil picks up at once
PHONE = (5, 305)                         # his call: from 0:05 to 5:05


class World:
    """A clock, and a list of things that will happen. No real waiting."""
    def __init__(self):
        self.now, self.todo, self.count = 0, [], 0

    def at(self, when, do, *args):
        self.count += 1
        heapq.heappush(self.todo, (when, self.count, do, args))

    def run(self):
        while self.todo:
            self.now, _, do, args = heapq.heappop(self.todo)
            do(*args)

    def say(self, text):
        print(f"{self.now // 60}:{self.now % 60:02}  {text}")


class Top:
    """The board, and Eskil who empties it."""
    def __init__(self, world, room=ROOM, armful=ARMFUL, phone=PHONE):
        self.world, self.room, self.armful, self.phone = world, room, armful, phone
        self.landed = self.used = self.fell = 0
        if phone:
            world.at(phone[1], self.eskil)              # he hangs up and looks at the board

    def free(self):
        return self.room - (self.landed - self.used)

    def brick(self):
        if self.free() == 0:
            self.fell += 1
            return
        self.landed += 1
        self.eskil()

    def eskil(self):
        busy = self.phone and self.phone[0] < self.world.now < self.phone[1]
        lying = self.landed - self.used
        if not busy and lying >= self.armful:
            self.used += lying                          # he takes everything that lies there
            self.taken(lying)

    def taken(self, bricks):
        pass                                            # step 2 calls down from here


if __name__ == "__main__":
    world = World()
    top = Top(world)
    for second in range(1, TOTAL + 1):
        world.at(second, top.brick)
    world.run()
    world.say(f"{TOTAL} bricks sent, {top.used} in the wall, {top.fell} fell down")
    assert (top.used, top.fell) == (35, 25)
```

```text
$ python3 step1.py
5:05  60 bricks sent, 35 in the wall, 25 fell down
```

30 places were free, 30 bricks lay on them, and the other 25 fell. A network without flow control works like this. [UDP](../../udp-quic/udp/README.md) does.

**Step 2: Oda calls.** After every change she says two numbers. Malik adds them and stops at the edge.

```python
# Step 2: somebody calls. Oda says how many bricks have landed and how many more fit, and Malik stops there.
# Run: python3 step2.py
from step1 import ARMFUL, TOTAL, World, Top


class CallingTop(Top):
    """Oda minds the board: after every change she calls down two numbers."""
    malik, lose = None, 0                               # lose: how many calls after a pause drown in noise

    def brick(self):
        super().brick()
        self.call()
        if self.free() == 0:
            self.world.say(f'Oda: "{self.landed} here. Room for 0!"')

    def taken(self, bricks):
        if bricks > ARMFUL:                             # print only the big one after the pause
            self.world.say(f"Eskil takes {bricks}")
        if bricks == self.room and self.lose:           # the board was full, and now it's empty
            self.lose -= 1
            self.world.say(f'Oda: "{self.landed} here. Room for {self.free()}!"  (a truck: nobody hears it)')
        else:
            self.call()

    def call(self):
        self.malik.hears(self.landed, self.free())


class Malik:
    """Sends one brick a second, up to the edge = bricks that have landed + room."""
    def __init__(self, world, top, total=TOTAL):
        self.world, self.top, self.total = world, top, total
        self.sent, self.edge, self.next = 0, top.room, 1   # next: when the belt takes another brick
        top.malik = self
        world.at(1, self.belt)

    def belt(self):
        if self.sent < min(self.edge, self.total) and self.world.now >= self.next:
            self.sent, self.next = self.sent + 1, self.world.now + 1
            self.world.at(self.next, self.belt)
            self.top.brick()
            if self.sent == self.total:
                self.world.say(f"the last of {self.total} bricks is up")

    def hears(self, landed, room):
        self.edge = landed + room
        self.world.at(max(self.world.now, self.next), self.belt)


if __name__ == "__main__":
    world = World()
    top = CallingTop(world)
    Malik(world, top)
    world.run()
    print(f"{top.used} in the wall, {top.fell} fell down")
    assert (top.used, top.fell, world.now) == (60, 0, 330)
```

```text
$ python3 step2.py
0:35  Oda: "35 here. Room for 0!"
5:05  Eskil takes 30
5:29  the last of 60 bricks is up
60 in the wall, 0 fell down
```

Nothing falls down anymore. The price is time: the last brick is up at 5:29 instead of 1:00. Flow control doesn't make a slow receiver faster.

**Step 3: a truck.** Now the call at 5:05 gets lost. `silent` is a Malik without a clock, `asks` one with it.

```python
# Step 3: a truck drowns the call. Without a question both wait forever, with one Malik finds out.
# Run: python3 step3.py silent
#      python3 step3.py asks
import sys
from step1 import World
from step2 import CallingTop, Malik


class AskingMalik(Malik):
    """If there's room for 0, he asks after 12 seconds, and waits twice as long each time."""
    wait, alarm = 12, None

    def hears(self, landed, room):
        super().hears(landed, room)
        if room:
            self.wait, self.alarm = AskingMalik.wait, None
        elif self.sent < self.total:
            self.alarm = self.world.now + self.wait
            self.world.at(self.alarm, self.ask)

    def ask(self):
        if self.alarm != self.world.now:                # an old alarm: the board has opened since then
            return
        self.world.say(f'Malik: "Still nothing?"  (after {self.wait} s)')
        self.wait *= 2
        landed, room = self.top.landed, self.top.free()
        self.world.say(f'Oda: "{landed} here. Room for {room}!"')
        self.hears(landed, room)


if __name__ == "__main__":
    kind = {"silent": Malik, "asks": AskingMalik}.get(sys.argv[1] if len(sys.argv) == 2 else "")
    if not kind:
        sys.exit("Say silent or asks.")
    world = World()
    top = CallingTop(world)
    top.lose = 1
    malik = kind(world, top)
    world.run()
    print(f"{top.used} of 60 in the wall" + ("" if top.used == 60 else f". Malik waits for a call, Oda for brick {malik.sent + 1}"))
    assert top.used == (60 if kind is AskingMalik else 35)
```

```text
$ python3 step3.py silent
0:35  Oda: "35 here. Room for 0!"
5:05  Eskil takes 30
5:05  Oda: "35 here. Room for 30!"  (a truck: nobody hears it)
35 of 60 in the wall. Malik waits for a call, Oda for brick 36
```

```text
$ python3 step3.py asks
0:35  Oda: "35 here. Room for 0!"
0:47  Malik: "Still nothing?"  (after 12 s)
0:47  Oda: "35 here. Room for 0!"
1:11  Malik: "Still nothing?"  (after 24 s)
1:11  Oda: "35 here. Room for 0!"
1:59  Malik: "Still nothing?"  (after 48 s)
1:59  Oda: "35 here. Room for 0!"
3:35  Malik: "Still nothing?"  (after 96 s)
3:35  Oda: "35 here. Room for 0!"
5:05  Eskil takes 30
5:05  Oda: "35 here. Room for 30!"  (a truck: nobody hears it)
6:47  Malik: "Still nothing?"  (after 192 s)
6:47  Oda: "35 here. Room for 30!"
7:11  the last of 60 bricks is up
60 of 60 in the wall
```

The first run ends because nothing is left that could happen. That's a [deadlock](../../../low-level-design/concurrency-challenges/deadlock/README.md): two sides, each waiting for the other. The second run has the same times as the slow motion of [SM-13](#sm-13), one second for each minute.

**Step 4: the tower.** Bricks need a minute up, slips a minute down.

```python
# Step 4: the tower. A brick needs a minute to the top, and a note needs a minute down. Nobody phones.
# Run: python3 step4.py
from step1 import World
from step2 import CallingTop, Malik

UP = DOWN = 60                                          # seconds


class TowerMalik(Malik):
    speed = 1                                           # bricks a second

    def belt(self):
        while self.sent < min(self.edge, self.total) and self.world.now >= self.next:
            for _ in range(min(self.speed, self.edge - self.sent)):
                self.sent += 1
                self.world.at(self.world.now + UP, self.top.brick)
            self.next = self.world.now + 1
            self.world.at(self.next, self.belt)

    def hears(self, landed, room):
        self.world.at(self.world.now + DOWN, self.reads, landed + room)

    def reads(self, edge):
        self.edge = max(self.edge, edge)
        self.world.at(max(self.world.now, self.next), self.belt)


class Tower(CallingTop):
    def brick(self):
        self.landed += 1
        assert self.landed - self.used <= self.room     # nothing ever falls down
        self.eskil()                                    # he takes it at once, and a note goes down


def pace(room, speed):
    """Bricks per second in ten round trips, after the first two."""
    world = World()
    top = Tower(world, room, armful=1, phone=None)
    malik = TowerMalik(world, top, total=10_000)
    malik.speed = speed
    seen = []
    for minute in (4, 24):
        world.at(minute * 60, lambda: seen.append(top.used))
    world.at(24 * 60, world.todo.clear)
    world.run()
    return (seen[1] - seen[0]) / (20 * 60)


if __name__ == "__main__":
    print("board   belt     arrives   of the belt")
    for room, speed in ((30, 1), (60, 1), (120, 1), (240, 1), (30, 2), (240, 2)):
        got = pace(room, speed)
        assert abs(got - min(speed, room / (UP + DOWN))) < 0.005
        print(f"{room:4}   {speed}/s   {got:6.2f}/s   {got / speed:9.0%}")
```

```text
$ python3 step4.py
board   belt     arrives   of the belt
  30   1/s     0.25/s         25%
  60   1/s     0.50/s         50%
 120   1/s     1.00/s        100%
 240   1/s     1.00/s        100%
  30   2/s     0.25/s         12%
 240   2/s     2.00/s        100%
```

Rows 1 and 5 are the site manager's mistake: a belt twice as fast, and the same 0.25 bricks a second. By hand: 30 bricks / 120 s = 0.25. In the last row the fast belt has a board of 240, and only there it's worth its rent.

**Step 5: crumbs.** The board is full, Eskil lays single bricks, and Malik's barrow holds ten.

```python
# Step 5: small calls. Eskil lays one brick at a time, the board is full, and Malik walks with a barrow for ten.
# Run: python3 step5.py
ROOM, BARROW, MORE = 30, 10, 60


def shift(oda_waits, malik_waits):
    lying, edge_room, calls, trips, ground = ROOM, 0, 0, [], MORE
    while ground:
        lying -= 1                                      # Eskil lays one
        free = ROOM - lying
        if free - edge_room >= (min(BARROW, ROOM // 2) if oda_waits else 1):
            edge_room, calls = free, calls + 1          # Oda calls "Room for ...!"
        load = min(edge_room, BARROW, ground)
        if load >= (min(BARROW, ROOM // 2, ground) if malik_waits else 1):
            trips.append(load)
            lying, edge_room, ground = lying + load, edge_room - load, ground - load
    return calls, trips


if __name__ == "__main__":
    print("who waits     calls   trips   bricks per trip")
    for name, oda, malik in (("nobody", False, False), ("Oda", True, False), ("Malik", False, True), ("both", True, True)):
        calls, trips = shift(oda, malik)
        print(f"{name:12} {calls:6} {len(trips):7} {sum(trips) / len(trips):12.0f}")
        assert sum(trips) == MORE and (len(trips) == MORE) == (name == "nobody")
```

```text
$ python3 step5.py
who waits     calls   trips   bricks per trip
nobody           60      60            1
Oda               6       6           10
Malik            60       6           10
both              6       6           10
```

Each of the two rules is enough against the walks. But if only Malik waits, Oda still calls 60 times, and every call is a packet too. That's why both sides follow a rule.

**Step 6: a board that grows.** Oda counts what Eskil takes in each round trip, and makes room for twice as much.

```python
# Step 6: a board that grows. In every round trip Oda counts what Eskil took, and makes room for twice as much.
# Run: python3 step6.py
def rounds(eskil, belt=120, room=10, most=300, n=7):
    """eskil and belt: bricks per round trip of two minutes. One row per round trip."""
    lying, record = 0, 0
    for number in range(1, n + 1):
        came = min(room - lying, belt)
        took = min(lying + came, eskil)
        lying += came - took
        yield number, room, came, took
        if took > record:                               # more than ever before
            record = took
            room = min(max(room, 2 * took), most)


if __name__ == "__main__":
    for name, eskil in (("Eskil is fast", 1000), ("Eskil lays 15 per round trip", 15)):
        print(name)
        print("  round   board   came up   he took")
        for row in rounds(eskil):
            print("  {:5} {:7} {:9} {:9}".format(*row))
        assert row[1:] == ((240, 120, 120) if eskil == 1000 else (30, 15, 15))
```

```text
$ python3 step6.py
Eskil is fast
  round   board   came up   he took
      1      10        10        10
      2      20        20        20
      3      40        40        40
      4      80        80        80
      5     160       120       120
      6     240       120       120
      7     240       120       120
Eskil lays 15 per round trip
  round   board   came up   he took
      1      10        10        10
      2      20        20        15
      3      30        25        15
      4      30        15        15
      5      30        15        15
      6      30        15        15
      7      30        15        15
```

For a fast Eskil the board grows until the belt is the limit, and then stays at 240, twice what's needed. For a slow one it stops at 30, although the tower is just as high: more places would only hold bricks that wait.

<a id="by-24"></a>
## `BY-24` A Greedy Proxy & Exercises
<!-- Build Your Own |  | Real connections, a phone that doesn't read, and four questions with answers -->
**Break it.** `relay.py` connects three programs over real TCP connections inside your computer: a server with 64 MiB, a proxy, and a phone that reads nothing until everything stands still. The two proxies differ in one line, `if len(held) < limit`.

```python
# A proxy between a fast server and a phone that doesn't read. Real connections inside this computer.
# Run: python3 relay.py greedy        (reads whatever it can get)
#      python3 relay.py careful       (reads the next piece only when it has got rid of the last one)
import selectors
import socket
import sys
import time

TOTAL, PIECE = 64 << 20, 65_536                        # the answer: 64 MiB
QUIET = 0.5                                            # nothing has moved for so long: everything stands still


def connection():
    with socket.create_server(("127.0.0.1", 0)) as listener:
        for option in (socket.SO_RCVBUF, socket.SO_SNDBUF):
            listener.setsockopt(socket.SOL_SOCKET, option, 262_144)
        near = socket.create_connection(listener.getsockname())
        far, _ = listener.accept()
    near.setblocking(False), far.setblocking(False)
    return near, far


def relay(limit):
    """The proxy reads from the server only while it holds fewer than `limit` bytes."""
    server, back = connection()                        # server -> proxy
    front, phone = connection()                        # proxy -> phone
    written = passed = most = got = 0
    held, awake, moved = bytearray(), False, time.monotonic()
    while got < TOTAL:
        step = 0
        try:
            if written < TOTAL:
                n = server.send(bytes(min(PIECE, TOTAL - written)))
                written, step = written + n, step + n
        except BlockingIOError:
            pass                                       # the kernel's buffers are full: the server has to wait
        try:
            if len(held) < limit:
                piece = back.recv(PIECE)
                held += piece
                step += len(piece)
        except BlockingIOError:
            pass
        most = max(most, len(held))
        try:
            if held:
                n = front.send(held[:PIECE])
                del held[:n]
                passed, step = passed + n, step + n
        except BlockingIOError:
            pass
        if awake:
            try:
                n = len(phone.recv(PIECE))
                got, step = got + n, step + n
            except BlockingIOError:
                pass
        if step:
            moved = time.monotonic()
        elif not awake and time.monotonic() - moved > QUIET:
            print(f"the phone has read nothing. The server got rid of {written / 2**20:.1f} MiB, "
                  f"and {len(held) / 2**20:.1f} MiB of it lie in the proxy's memory")
            awake = True
        else:
            time.sleep(0.001)
    for s in (server, back, front, phone):
        s.close()
    print(f"the phone has all {got >> 20} MiB. The proxy held at most {most / 2**20:.1f} MiB")
    return most


if __name__ == "__main__":
    kind = sys.argv[1] if len(sys.argv) == 2 else ""
    if kind not in ("greedy", "careful"):
        sys.exit("Say greedy or careful.")
    most = relay(TOTAL if kind == "greedy" else PIECE)
    assert most > 60 << 20 if kind == "greedy" else most < 2 * PIECE
```

```text
$ python3 relay.py greedy
the phone has read nothing. The server got rid of 64.0 MiB, and 63.0 MiB of it lie in the proxy's memory
the phone has all 64 MiB. The proxy held at most 63.0 MiB
```

```text
$ python3 relay.py careful
the phone has read nothing. The server got rid of 2.1 MiB, and 0.1 MiB of it lie in the proxy's memory
the phone has all 64 MiB. The proxy held at most 0.1 MiB
```

The greedy one is the lighttpd of [RC-22](#rc-22): it holds nearly the whole answer for a phone that has taken nothing. The careful one holds two pieces at most, 0.125 MiB. The 2 MiB or so that its server got rid of lie in the kernels' buffers, in four places on the way. The phone gets everything in both cases. (Your numbers will differ a little, because each system has other buffers.)

Now the questions. The answers are programs too. Put this one beside the steps, and look at it only after you've thought about the questions:

<details><summary>answers.py</summary>

```python
# The answers of the exercises. Run: python3 answers.py 1     (or 2, 3, 4)
import sys
from step1 import ARMFUL, TOTAL, World
from step2 import CallingTop
from step3 import AskingMalik


def one():
    """The phone call lasts an hour, and the call after it is lost."""
    world = World()
    top = CallingTop(world, phone=(5, 3605))
    top.lose = 1
    AskingMalik(world, top)
    world.say = lambda text: print(f"{world.now} s  {text}") if world.now >= 3000 else None
    world.run()
    assert top.used == TOTAL


def two():
    """10 Gbit/s, 20 ms: how large must the window be, and which shift does it need?"""
    window = 10e9 * 0.020 / 8 * 1448 / 1538
    shift = next(s for s in range(15) if 65_535 << s >= window)
    print(f"{window / 1e6:.1f} MB, shift {shift}: up to {(65_535 << shift) / 1e6:.1f} MB. Shift {shift - 1} ends at {(65_535 << shift - 1) / 1e6:.1f} MB")


class PatientTop(CallingTop):
    """After the pause Eskil takes one armful every five seconds, and Oda calls after each."""
    def eskil(self):
        busy = self.phone[0] < self.world.now < self.phone[1]
        if not busy and self.landed - self.used >= ARMFUL and self.world.now >= getattr(self, "again", 0):
            self.used += ARMFUL
            self.again = self.world.now + 5
            self.world.at(self.again, self.eskil)
            if self.world.now >= self.phone[1] and self.lose:
                self.lose -= 1
                self.world.say(f'Oda: "{self.landed} here. Room for {self.free()}!"  (lost)')
            else:
                if self.landed == 35:
                    self.world.say(f'Oda: "{self.landed} here. Room for {self.free()}!"')
                self.call()


def three():
    """He empties the board in armfuls. How many calls must get lost until only a question helps?"""
    for lost in (1, 5, 6):
        print(f"{lost} lost:")
        world = World()
        top = PatientTop(world)
        top.lose = lost
        AskingMalik(world, top)
        say = world.say
        world.say = lambda text: say(text) if world.now >= 305 else None
        world.run()


def four():
    """10,000 phones that read slowly. What may lie in the proxy?"""
    for name, each in (("128 KiB per connection", 128 << 10), ("32 MiB per connection", 32 << 20)):
        print(f"{name}: {10_000 * each / 1e9:.1f} GB")
    print(f"24 GiB for all TCP buffers are {(24 << 30) // (32 << 20)} full buffers of 32 MiB")


if __name__ == "__main__":
    answer = {"1": one, "2": two, "3": three, "4": four}.get(sys.argv[1] if len(sys.argv) == 2 else "")
    if not answer:
        sys.exit("Say 1, 2, 3 or 4.")
    answer()
```

</details>

**1. A long call.** Eskil talks for an hour, from 0:05 on, and the call after it is lost. When does Malik find out, and how long were both waiting for nothing?

<details><summary>Answer</summary>

```text
$ python3 answers.py 1
3095 s  Malik: "Still nothing?"  (after 1536 s)
3095 s  Oda: "35 here. Room for 0!"
3605 s  Eskil takes 30
3605 s  Oda: "35 here. Room for 30!"  (a truck: nobody hears it)
6167 s  Malik: "Still nothing?"  (after 3072 s)
6167 s  Oda: "35 here. Room for 30!"
6191 s  the last of 60 bricks is up
```

He asks at 35 s + 12 × (2⁹ − 1) s = 35 + 6,132 = 6,167 s. The board was free from 3,605 s on, so 2,562 s are lost, nearly 43 minutes. On the network of the low house a pause of 60 s would cost 42.7 s more. Linux's limit of 120 s between two probes would come into play only after pauses of several minutes.

</details>

**2. A short, very fast line.** 10 Gbit/s, 20 ms round trip. How large must the window be, and which shift does it need at least?

<details><summary>Answer</summary>

```text
$ python3 answers.py 2
23.5 MB, shift 9: up to 33.6 MB. Shift 8 ends at 16.8 MB
```

10 Gbit/s × 0.02 s is the same 25 MB as 1 Gbit/s × 0.2 s, and 94.1 % of it is data. Speed and distance can replace each other in this product. 65,535 × 2⁸ isn't enough, 65,535 × 2⁹ is.

</details>

**3. How many calls must get lost?** After the pause Eskil takes only five bricks every five seconds, and Oda calls after each armful. How many calls in a row must drown until only Malik's question helps?

<details><summary>Answer</summary>

```text
$ python3 answers.py 3
1 lost:
5:05  Oda: "35 here. Room for 5!"  (lost)
5:10  Oda: "35 here. Room for 10!"
5:34  the last of 60 bricks is up
5 lost:
5:05  Oda: "35 here. Room for 5!"  (lost)
5:10  Oda: "35 here. Room for 10!"  (lost)
5:15  Oda: "35 here. Room for 15!"  (lost)
5:20  Oda: "35 here. Room for 20!"  (lost)
5:25  Oda: "35 here. Room for 25!"  (lost)
5:30  Oda: "35 here. Room for 30!"
5:54  the last of 60 bricks is up
6 lost:
5:05  Oda: "35 here. Room for 5!"  (lost)
5:10  Oda: "35 here. Room for 10!"  (lost)
5:15  Oda: "35 here. Room for 15!"  (lost)
5:20  Oda: "35 here. Room for 20!"  (lost)
5:25  Oda: "35 here. Room for 25!"  (lost)
5:30  Oda: "35 here. Room for 30!"  (lost)
6:47  Malik: "Still nothing?"  (after 192 s)
6:47  Oda: "35 here. Room for 30!"
7:11  the last of 60 bricks is up
```

All six. One lost call costs five seconds, because the next one says everything again and more. Only the last call has nobody behind it. Linux calls less often than this Oda, three times here ([UP-15](#up-15)).

</details>

**4. Ten thousand slow phones.** A proxy may hold 128 KiB for each connection, or as much as the largest receive buffer of Linux. What's the worst case?

<details><summary>Answer</summary>

```text
$ python3 answers.py 4
128 KiB per connection: 1.3 GB
32 MiB per connection: 335.5 GB
24 GiB for all TCP buffers are 768 full buffers of 32 MiB
```

The first fits into any server, the second into none. A limit per connection only protects you if you multiply it by the number of connections.

</details>

The tables of the page come from four more programs: `python3 limits.py rates` (or `crumbs`, or `questions`), `python3 grow.py`, `python3 wire.py` and, on a Mac, `python3 pipe.py`.

# Reference
For looking things up, not for reading.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right -->
| What people say | What's true |
|---|---|
| "Zero window means that the network is broken." | The packet with the 0 came through. A program on the other side isn't reading |
| "Flow control prevents congestion." | It protects the receiver. The network has the congestion window, and the smaller of the two counts |
| "The window says how much I may send now." | It counts from the acknowledged byte. What's already on the way has to be subtracted |
| "For a long line, set a large `SO_RCVBUF`." | It switches the growing off, and it's cut to `rmem_max` without an error |
| "A faster line speeds up the copy." | Not if the window is the limit. Then rate = window / round trip, and the line isn't in it |
| "Bigger buffers are always better." | Above speed × round trip they add waiting and memory, no speed |
| "A lost window update hangs the connection." | Usually the next one repairs it. If it was the last, a probe does |
| "TCP has flow control, so my proxy is safe." | Each connection has it. Between two connections it's your program that has to stop reading |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | Every formula and short word of the page in one place -->
| Formula | Example |
|---|---|
| right edge = ACK + window | 23 + 12 = 35 |
| usable = ACK + window − next byte to send | 23 + 12 − 30 = 5 more bricks |
| bandwidth-delay product = speed × round trip | 1 Gbit/s × 0.2 s = 25 MB |
| rate ≤ window / round trip | 6,255,360 × 8 / 0.2 s = 250 Mbit/s |
| window = field × 2^shift | 48,870 × 128 = 6,255,360 |
| window = buffer × share for data | 32 MiB × 0.625 = 20,971,520 bytes |
| waiting time in a buffer = unread bytes / reading speed | 9.1 MB / 10 MB/s = 0.9 s |

| Word | Meaning |
|---|---|
| ACK | acknowledgment, names the next expected byte |
| Autotuning | the kernel fits the buffer to the connection by itself |
| Backpressure | passing "stop" on, against the direction of the data |
| Collapse | repacking half-empty packets in a full buffer |
| Persist timer | the clock that causes window probes |
| Receive window | the room that the receiver announces |
| Right edge | the first byte that may not be sent yet |
| Shift, scale | how often the window field has to be doubled |
| Shrinking | moving the right edge back to the left |
| Silly window syndrome | small room causes small segments, which cause small room |
| Window update | an ACK that only announces new room |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | W. Eddy (ed.), RFC 9293, "Transmission Control Protocol (TCP)", 2022, section 3.8.6 [link](https://www.rfc-editor.org/rfc/rfc9293.txt) | `read` |
| <a id="r2"></a>2 | R. Braden (ed.), RFC 1122, "Requirements for Internet Hosts", 1989, section 4.2.2.17, with the printer [link](https://www.rfc-editor.org/rfc/rfc1122.txt) | `read` |
| <a id="r3"></a>3 | M. Bashyam et al., RFC 6429, "TCP Sender Clarification for Persist Condition", 2011 [link](https://www.rfc-editor.org/rfc/rfc6429.txt) | `read` |
| <a id="r4"></a>4 | Linux 6.18, `ip-sysctl.rst`, the settings of TCP [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/Documentation/networking/ip-sysctl.rst) | `read` |
| <a id="r5"></a>5 | Linux 6.18, `include/net/tcp.h`, `tcp_probe0_base`, `tcp_probe0_when`, `TCP_DEFAULT_SCALING_RATIO` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/net/tcp.h) | `read` |
| <a id="r6"></a>6 | Linux 6.18, `net/ipv4/tcp_timer.c`, `tcp_probe_timer` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp_timer.c) | `read` |
| <a id="r7"></a>7 | Linux 6.18, `net/ipv4/tcp_output.c`, `__tcp_select_window`, `tcp_select_window`, `tcp_select_initial_window`, `tcp_write_wakeup` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp_output.c) | `read` |
| <a id="r8"></a>8 | D. Clark, RFC 813, "Window and Acknowledgement Strategy in TCP", 1982 [link](https://www.rfc-editor.org/rfc/rfc813.txt) | `read` |
| <a id="r9"></a>9 | D. Borman et al., RFC 7323, "TCP Extensions for High Performance", 2014, sections 2.2 to 2.4 and appendix F [link](https://www.rfc-editor.org/rfc/rfc7323.txt) | `read` |
| <a id="r10"></a>10 | iproute2 6.18, `misc/ss.c`, how `ss` prints a connection [link](https://raw.githubusercontent.com/iproute2/iproute2/v6.18.0/misc/ss.c) | `read` |
| <a id="r11"></a>11 | Linux 6.18, `net/ipv4/tcp.c`, `__tcp_cleanup_rbuf`, `tcp_init` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp.c) | `read` |
| <a id="r12"></a>12 | Linux 6.18, `net/core/sock.c`, `sysctl_rmem_max`, `SO_RCVBUF` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/core/sock.c) | `read` |
| <a id="r13"></a>13 | Linux manual, socket(7) [link](https://man7.org/linux/man-pages/man7/socket.7.html) | `read` |
| <a id="r14"></a>14 | NGINX, `ngx_http_proxy_module`, `proxy_buffering`, `proxy_max_temp_file_size` [link](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | `read` |
| <a id="r15"></a>15 | Envoy 1.17, "Flow control" [link](https://raw.githubusercontent.com/envoyproxy/envoy/v1.17.3/source/docs/flow_control.md) | `read` |
| <a id="r16"></a>16 | Envoy 1.38, `cluster.proto`, `per_connection_buffer_limit_bytes` [link](https://raw.githubusercontent.com/envoyproxy/envoy/v1.38.0/api/envoy/config/cluster/v3/cluster.proto) | `read` |
| <a id="r17"></a>17 | Node.js, "Backpressuring in Streams" [link](https://nodejs.org/en/learn/modules/backpressuring-in-streams) | `read` |
| <a id="r18"></a>18 | Wireshark User's Guide, "TCP Analysis" [link](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvTCPAnalysis.html) | `read` |
| <a id="r19"></a>19 | M. Freemon, "Unbounded memory usage by TCP for receive buffers, and how we fixed it", Cloudflare, 2023 [link](https://blog.cloudflare.com/unbounded-memory-usage-by-tcp-for-receive-buffers-and-how-we-fixed-it/) | `read` |
| <a id="r20"></a>20 | Linux 6.18, `net/ipv4/tcp_input.c`, `tcp_rcv_space_adjust`, `tcp_rcvbuf_grow`, `tcp_measure_rcv_mss`, `tcp_prune_queue` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp_input.c) | `read` |
| <a id="r21"></a>21 | M. Majkowski, "When the window is not fully open, your TCP stack is doing more than you think", Cloudflare, 2022 [link](https://blog.cloudflare.com/when-the-window-is-not-fully-open-your-tcp-stack-is-doing-more-than-you-think/) | `read` |
| <a id="r22"></a>22 | M. Freemon, "Optimizing TCP for high WAN throughput while preserving low latency", Cloudflare, 2022 [link](https://blog.cloudflare.com/optimizing-tcp-for-high-throughput-and-low-latency/) | `read` |
| <a id="r23"></a>23 | J. Corbet, "TCP window scaling and broken routers", LWN, 7 July 2004 [link](https://lwn.net/Articles/92727/) | `read` |
| <a id="r24"></a>24 | Pittsburgh Supercomputing Center, HPN-SSH, "Normal vs. HPN SCP Performance" [link](https://www.psc.edu/?p=10897) | `read` |
| <a id="r25"></a>25 | C. Rapier, message to openssh-unix-dev, 19 January 2008 [link](https://lists.mindrot.org/pipermail/openssh-unix-dev/2008-January/026079.html) | `read` |
| <a id="r26"></a>26 | OpenSSH 10.7p2, `channels.h` [link](https://raw.githubusercontent.com/openssh/openssh-portable/V_10_7_P2/channels.h) | `read` |
| <a id="r27"></a>27 | Pittsburgh Supercomputing Center, HPN-SSH FAQ [link](https://www.psc.edu/hpn-ssh-home/hpn-ssh-faq/) | `read` |
| <a id="r28"></a>28 | M. Dobrzanski, "Pitfall of proxying HTTP requests through Lighttpd", Percona, November 2007 [link](https://www.percona.com/blog/pitfall-of-proxying-requests-with-lighttpd/) | `read` |
| <a id="r29"></a>29 | lighttpd, "server.stream-response-body" [link](https://redmine.lighttpd.net/projects/lighttpd/wiki/Server_stream-response-bodyDetails) | `read` |
| <a id="r30"></a>30 | OpenSSH 4.6p1, `channels.h` [link](https://raw.githubusercontent.com/openssh/openssh-portable/V_4_6_P1/channels.h) | `read` |
| <a id="r31"></a>31 | OpenSSH 4.7p1, `channels.h` [link](https://raw.githubusercontent.com/openssh/openssh-portable/V_4_7_P1/channels.h) | `read` |
| <a id="r32"></a>32 | Linux 6.12, `net/ipv4/tcp.c`, `max_rshare` = 6 MiB [link](https://raw.githubusercontent.com/torvalds/linux/v6.12/net/ipv4/tcp.c) | `read` |
| <a id="r33"></a>33 | M. Thomson, C. Benfield (eds.), RFC 9113, "HTTP/2", 2022, sections 5.2 and 6.9.2 [link](https://www.rfc-editor.org/rfc/rfc9113.txt) | `read` |
| <a id="r34"></a>34 | J. Iyengar, M. Thomson (eds.), RFC 9000, "QUIC", 2021, sections 4.1 and 18.2 [link](https://www.rfc-editor.org/rfc/rfc9000.txt) | `read` |
| <a id="r35"></a>35 | L. Xu et al., RFC 9438, "CUBIC for Fast and Long-Distance Networks", 2023, section 5.1 [link](https://www.rfc-editor.org/rfc/rfc9438.txt) | `read` |
