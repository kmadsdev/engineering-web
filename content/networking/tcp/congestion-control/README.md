<!-- NW-11.37 | deep | L -->
# Congestion Control (CUBIC, BBR)
`NW-11.37` [Networking](../../README.md) › Transport › TCP · about 84 minutes

How millions of senders share lines that they can't see, although no line ever tells them how fast they may send. Whether a download fills your connection, whether a video call survives beside it, and why a fast line can feel slow is decided here. After this page you can read a sender's window on a live server, compute what a lost packet costs, choose between CUBIC and BBR with reasons, and have written both.

**Needs**: [Flow Control](../flow-control/README.md), [Retransmission](../retransmission/README.md). **Leads to**: [QUIC](../../udp-quic/quic/README.md), [Quality of Service (QoS)](../../routing/quality-of-service/README.md), [Adaptive Streaming (HLS, DASH)](../../other-protocols/adaptive-streaming/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">The Bell Behind the Wall</a></td><td>How somebody finds the right speed for a machine that they can't see</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two at One Chute</a></td><td>What happens when the one who fills the chute meets the one who keeps it empty</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Congestion Control</a></td><td>The same mill in the box at the end of your street</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- The Window -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>The Window</h3>
    <h8>Carmen's one number</h8></td>
    <td nowrap><code>WN-04</code></td><td><a href="#wn-04">Congestion Window & Bytes in Flight</a></td><td>Which numbers a sender keeps, and what happens when the window is too large</td></tr>
    <!-- Starting -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Starting</h3>
    <h8>Two for each bell</h8></td>
    <td nowrap><code>SS-05</code></td><td><a href="#ss-05">Slow Start & Initial Window</a></td><td>How a connection gets from 10 packets to thousands in two seconds</td></tr>
    <!-- Waiting for Loss -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Waiting for Loss</h3>
    <h8>The classic rule and today's default</h8></td>
    <td nowrap><code>LB-06</code></td><td><a href="#lb-06">Reno: Add One, Halve</a></td><td>What a sender does after the first loss, and why that takes so long on fast lines</td></tr>
    <tr><td nowrap><code>LB-07</code></td><td><a href="#lb-07">CUBIC</a></td><td>How today's default remembers where it broke last time</td></tr>
    <!-- Measuring Instead -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Measuring Instead</h3>
    <h8>Esteban's two numbers</h8></td>
    <td nowrap><code>MD-08</code></td><td><a href="#md-08">BBR</a></td><td>How a sender finds the bend without breaking anything</td></tr>
    <!-- Choosing -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Choosing</h3>
    <h8>What each one costs</h8></td>
    <td nowrap><code>CH-09</code></td><td><a href="#ch-09">Choosing an Algorithm</a></td><td>When CUBIC is enough, when BBR helps, and when it hurts</td></tr>
    <tr><td nowrap><code>SE-10</code></td><td><a href="#se-10">Settings & Commands</a></td><td>How to see which algorithm runs, and how to change it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 44 minutes</td></tr>
    <!-- The Start -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Start</h3>
    <h8>One download, event by event</h8></td>
    <td nowrap><code>SM-11</code></td><td><a href="#sm-11">First Second in Slow Motion</a></td><td>What happens between the first packet and the first two cuts</td></tr>
    <tr><td nowrap><code>SM-12</code></td><td><a href="#sm-12">HyStart</a></td><td>How CUBIC leaves slow start before the queue overflows</td></tr>
    <tr><td nowrap><code>PA-13</code></td><td><a href="#pa-13">Pacing</a></td><td>Why the same packets do less harm when they're spread out</td></tr>
    <!-- CUBIC in Detail -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>CUBIC in Detail</h3>
    <h8>A formula with two constants</h8></td>
    <td nowrap><code>CU-14</code></td><td><a href="#cu-14">CUBIC's Curve by Hand</a></td><td>How the window 10 seconds after a loss is computed</td></tr>
    <tr><td nowrap><code>CU-15</code></td><td><a href="#cu-15">CUBIC in the Kernel</a></td><td>How the formula runs for each ACK without a single decimal number</td></tr>
    <tr><td nowrap><code>LR-16</code></td><td><a href="#lr-16">Loss Rate & Speed</a></td><td>Why one lost packet in 1,000 turns 1 Gbit/s into 3 Mbit/s</td></tr>
    <!-- BBR in Detail -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>BBR in Detail</h3>
    <h8>Rush, drain, cruise, look</h8></td>
    <td nowrap><code>BB-17</code></td><td><a href="#bb-17">BBR State Machine</a></td><td>In which order BBR measures speed and delay</td></tr>
    <tr><td nowrap><code>BB-18</code></td><td><a href="#bb-18">BBR Versions 1 to 3</a></td><td>What was changed after the first version, and which one you get</td></tr>
    <!-- Signals from the Network -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Signals from the Network</h3>
    <h8>The red ribbon</h8></td>
    <td nowrap><code>NS-19</code></td><td><a href="#ns-19">Explicit Congestion Notification (ECN)</a></td><td>How a router says "slow down" without throwing anything away</td></tr>
    <tr><td nowrap><code>NS-20</code></td><td><a href="#ns-20">DCTCP & L4S</a></td><td>What a sender can do with "how many are marked" instead of "one is marked"</td></tr>
    <tr><td nowrap><code>NS-21</code></td><td><a href="#ns-21">Active Queue Management</a></td><td>What saves the video call, whichever algorithm the senders use</td></tr>
    <!-- Sharing a Line -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Sharing a Line</h3>
    <h8>Strangers without a referee</h8></td>
    <td nowrap><code>FA-22</code></td><td><a href="#fa-22">Fairness & Jain's Index</a></td><td>Why "add one, halve" makes two senders equal</td></tr>
    <tr><td nowrap><code>FA-23</code></td><td><a href="#fa-23">Round Trips & Parallel Connections</a></td><td>Who gets more although everybody follows the rules</td></tr>
    <tr><td nowrap><code>FA-24</code></td><td><a href="#fa-24">CUBIC vs BBR on One Line</a></td><td>At which length of the queue the winner changes</td></tr>
    <!-- In Production -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>In Production</h3>
    <h8>Reading a live connection</h8></td>
    <td nowrap><code>OP-25</code></td><td><a href="#op-25">ss -ti, Field by Field</a></td><td>What each number of a connection says about its sender</td></tr>
    <tr><td nowrap><code>OP-26</code></td><td><a href="#op-26">Slow Start after Idle</a></td><td>Why the second request on an open connection can be as slow as the first</td></tr>
    <tr><td nowrap><code>OP-27</code></td><td><a href="#op-27">A Fast Line That's Slow</a></td><td>How to find the reason for 3 Mbit/s between two machines with 10 Gbit/s</td></tr>
    <tr><td nowrap><code>OP-28</code></td><td><a href="#op-28">Testing on a Fleet</a></td><td>Why a comparison of two algorithms can promise more than you'll get</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>When the rule was missing, wrong or not enough</h8></td>
    <td nowrap><code>RC-29</code></td><td><a href="#rc-29">Congestion Collapse (1986)</a></td><td>How a line of 32,000 bit/s ended at 40</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">CUBIC After a Pause (2015)</a></td><td>How a minute of silence became a minute of growing</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">One Packet in 22,000 (ESnet, 2012)</a></td><td>How a faulty card made a fast path seventeen times slower</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">BBR at Google (2015 to 2023)</a></td><td>What BBR gained on Google's own lines and on YouTube</td></tr>
    <tr><td nowrap><code>RC-33</code></td><td><a href="#rc-33">BBR at Dropbox (2017 to 2019)</a></td><td>What a company found that switched, and measured what it cost</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A narrow line, a queue and five kinds of senders</h8></td>
    <td nowrap><code>BY-34</code></td><td><a href="#by-34">A Line in Six Steps</a></td><td>How Reno, CUBIC and BBR come out of one page of code each</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Exercises</a></td><td>Four questions with answers that run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td nowrap><code>RF-36</code></td><td><a href="#rf-36">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Formulas</a></td><td>All sums of the page in one place</td></tr>
    <tr><td nowrap><code>RF-38</code></td><td><a href="#rf-38">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
An olive mill, a wall and a bell. No computer needed.

<a id="id-01"></a>
## `ID-01` The Bell Behind the Wall
<!-- The Idea | A scene | How somebody finds the right speed for a machine that they can't see -->
Carmen stands in the yard of an olive mill and has a cart full of baskets. She tips each one into a slide that leads through the wall. Behind it, out of sight, the baskets land in a chute, and at its end turns the millstone. It takes **one basket every two seconds**, never more. If more arrive, they wait in the chute. It has room for **twenty**. If one more comes, it falls over the edge into the grass, and nobody says a word about it.

![A round stone basin in a cave. A stone wheel stands upright in it on a wooden beam, and an old trunk rises from the center](./figures/mill.jpg)
*Figure 1: A stone like this has one speed. Whatever arrives faster has to wait beside it. An ancient olive press at Maresha. Photo: Davidbena, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Olive_press_at_Maresha.jpg). Scaled down.*

Every basket has a number. When one has been ground, the miller's boy rings a bell and calls its number. If nothing waits in the chute, that's ten seconds after Carmen tipped it. This is all she ever hears. Nobody tells her how fast the stone is, how long the chute is, or how full.

![Carmen in the yard, a wall, a slide with four baskets, an empty chute and the millstone with one basket under it](./figures/chute.svg)
*Figure 2: Five baskets are enough to keep the stone busy: four slide, one is being ground. A sixth would only wait.*

So she tries. She starts with two baskets. For each bell she tips **two** new ones: one for the basket that's done, and one more because it went well. That grows fast. After one minute 24 baskets are under way (8 slide, 15 wait, one is being ground), and the stone hasn't paused for half a minute. But it can't go any faster, so from now on each extra basket only makes the chute fuller.

![Four pictures. After one minute 15 of 20 places are taken. At 1:12 basket 50 falls and Carmen doesn't notice. At 1:56 the boy calls 48, 49, 51. She cuts the number under way from 51 to 26](./figures/late-news.svg)
*Figure 3: The missing number is the only sign, and it comes 44 seconds late, because it had to wait in the very line that it warns of.*

At 1:12 basket number 50 finds the chute full and falls. Carmen goes on tipping two for each bell. At 1:56 the boy calls "forty-eight, forty-nine, **fifty-one**". Fifty is missing. By then 22 baskets lie in the grass. She does the only sensible thing and halves what she has under way, from 51 to 26. Meanwhile the baskets on the slide still fall, four more. About a hundred seconds later another number is missing, and she halves again, from 27 to 14.

From now on she's careful: one more basket **per round** instead of one per bell. A round is the time until the bell has rung for every basket that's under way now. So where she used to add 26, she now adds one. It takes nine minutes until she's back at 27 and loses one. Then she halves again, and so on until the evening. Without ever seeing the mill she keeps the stone busy, and after the first four minutes she loses one basket every nine minutes.

<a id="id-02"></a>
## `ID-02` Two at One Chute
<!-- The Idea |  | What happens when the one who fills the chute meets the one who keeps it empty -->
There's a flaw in it. Even right after halving, Carmen has 13 baskets under way, and the way needs only five. At least eight always wait. So the bell never comes after ten seconds, but after 26 to 50. The stone doesn't mind. Whoever brings a single small basket and wants to have it ground at once minds very much.

Esteban works at another mill of the same kind. He listens for something else: **how fast the bells come, and how late**. One bell every two seconds is the most he has ever heard. Ten seconds is the shortest time he has ever waited. Ten divided by two is five, so he keeps five baskets under way and tips one every two seconds. If the bells are late, he still lets up to ten be under way, and never more. Now and then he tips a little faster for one round, and in the next one always a little slower, so that whatever piled up is ground away. If the bells came faster too, the stone has more to give. And if for a while no bell was as quick as his best one, he almost stops, lets the chute run empty and measures again.

![Two mills. With Carmen twenty baskets wait in the chute and the bell comes after 50 seconds. With Esteban the chute is empty, and it comes after 10. Both stones are busy](./figures/two-ways.svg)
*Figure 4: Both stones grind the same amount. Only the time from tipping to the bell is different: 50 seconds against 10.*

One day both have to use the same chute.

![Two chutes. The long one is full, half of the baskets are Carmen's and half are Esteban's. The short one has one place, taken by Esteban, and three of Carmen's baskets lie in the grass](./figures/sharing.svg)
*Figure 5: Who gets more depends on the length of the chute, not on who's cleverer.*

In the long chute Carmen takes every place that's free. Now Esteban's bells come late too, because his baskets stand behind hers. Being considerate has brought him nothing: he waits as long as she does, and gets at most half of the stone. In a chute with room for only one, baskets fall all the time. Carmen halves with each loss. Esteban has never counted falling baskets, so he keeps his pace, and nineteen of twenty are his. These two shares were counted with a computer's small packets. With whole baskets it's nearly the same: over half a day Carmen gets 50 % in the long chute and 13 % in the short one (`graphs.py mill`).

What would help is a miller who speaks up earlier. As soon as a few baskets wait, the boy ties a **red ribbon** to the next one, and when it has been ground he calls "seven, red!" Whoever hears "red" slows down, and nothing has to fall.

![A chute with four waiting baskets, one of them with a red ribbon. The boy calls: seven, red. Carmen says: then I'll slow down. The grass is empty](./figures/ribbon.svg)
*Figure 6: The same news as a missing number, but nothing was lost for it, and it had to wait behind four baskets and not behind twenty.*

It only works among people who listen. Two Carmens keep the chute short this way. An Esteban like this one pays no attention to ribbons, and beside him a Carmen who obeys them gets next to nothing.

<a id="id-03"></a>
## `ID-03` Congestion Control
<!-- The Idea |  | The same mill in the box at the end of your street -->
You watch a film, and in the next room somebody is on a video call. The film service has a wide line, and so has almost every network between it and you. The narrowest piece is usually the last one, from the box in the street to your home. That's the millstone. What arrives faster than this line can carry waits in the memory of that box.

![A film service sends over a wide line to a box in the street. There packets wait in a pile in front of a narrow line that leads into a house, where one person watches a film and another one is on a call](./figures/home.svg)
*Figure 7: The film piles up in front of the narrow line, and the call has to stand in the same pile. That's when it begins to stutter.*

The film service doesn't know your line. It sends small pieces, your device confirms each one, and from these confirmations alone the service works out how fast it may go. It does what Carmen does, or what Esteban does. Some boxes in the street also have the red ribbon: they put a mark on a packet instead of throwing it away, and your device reports the mark back.

| Word | At the mill | What it means |
|---|---|---|
| Packet | a basket | a small piece of data, about 1,500 letters long |
| Acknowledgment | bell and number | "this piece has arrived" |
| Round trip | from tipping to the bell | the time from sending a piece until its acknowledgment is back |
| Bottleneck | the stone | the narrowest line on the way |
| Queue | the chute | memory in front of the narrow line, where packets wait |
| Loss | a basket in the grass | the queue was full, and the packet was thrown away |
| Window | "26 may be under way" | how much a sender allows itself to have on the way at once |
| Congestion | baskets wait or fall | more arrives than the narrowest line can carry |
| Congestion control | Carmen's rule, Esteban's rule | how a sender finds and keeps a window that suits the line |

**Where the picture stops being true.** Carmen adds one basket per round. A computer adds one packet, and a basket stands for some thirty of them, so its climb takes more rounds. The boy's call is heard at once, while an acknowledgment travels back over the network. In the scene that's part of the ten seconds. Esteban's chute is empty only in the picture. He measures in whole baskets, and with five of them his best pace comes out a tenth too high. By the rules of step 4 below, about five baskets would always wait, and his bell would come after 20 seconds. On a home line, where 163 packets fit, the error is half a percent, and nearly nothing waits. A fallen basket is lost, but a computer keeps a copy of each packet and sends it again. That's good, and also dangerous, because impatient senders can fill a line with copies. And a real queue holds the baskets of thousands of Carmens and Estebans who know nothing of each other.

**Where you've met it.** A download that starts slowly and gets fast within a second. A call that breaks up as soon as somebody uploads their holiday photos. A server far away that feels slow although its owner pays for a very fast line.

**In one breath.** The network never says how fast you may send. So a sender finds out by itself: it sends more and more until a packet gets lost, or it measures how fast packets get through and how short the trip can be, and sends at that pace. And it holds back for the others on the same line, although nobody can force it to.

Which number inside a computer is Carmen's "26 under way", and who changes it?

# Level 2: How it works
The cart becomes a server that sends a film to a laptop, and the chute becomes the queue in front of a home connection.

A **server** is a computer that answers requests from others. The rules by which it and the laptop number, confirm and repeat their data are called **TCP**. They're followed by the **kernel**, the core of the operating system, not by the program that sends the film. Data travels in packets through **routers**, machines that pass them on, one after the other. Each router has a queue in front of each of its lines.

![A server that counts what's under way, the internet, a router with a queue of 650 places, a line of 50 Mbit/s and a laptop. Back goes one acknowledgment for each packet](./figures/network.svg)
*Figure 8: Only the server decides about the speed. The router throws away or doesn't, and the laptop only answers.*

1. The program gives the film to the kernel.
2. The kernel compares: is less under way than the window allows? If so, a packet leaves. If not, it stays.
3. The router puts the packet at the end of its queue, or throws it away if the queue is full.
4. The laptop answers with an acknowledgment, or **ACK**, that says which packets have arrived.
5. When the ACK is back, the kernel adjusts the window, and step 2 begins again.

The rule in step 5 is called a **congestion control algorithm**. Reno, CUBIC and BBR are three of them. Both Carmen and Esteban sit in the server: one runs a server with Reno or CUBIC, the other one with BBR.

## Reference values
| Parameter | Value | Origin |
|---|---|---|
| Home line | 50 Mbit/s, empty round trip 40 ms, nothing is lost except by a full queue | set |
| Its queue | 650 packets = 1 MB. If it's full, a packet waits 160 ms | set, calc |
| Packet | 1,448 bytes of data, which take 1,538 bytes on the line. At 50 Mbit/s that's 246 µs | calc |
| Best speed for data | 1,448 / 1,538 of 50 Mbit/s = 47.1 Mbit/s | calc |
| On the way | 50 Mbit/s × 0.040 s = 250,000 bytes = 162.5 packets | calc |
| From mill to line | what takes a second in the story takes 4 ms here. A basket is what the line carries in 2 of those seconds, so in 8 ms: 50,000 bytes = 32.5 packets. So 5 baskets are 162.5 packets, and 20 are 650 | set, calc |
| Long path | São Paulo to Frankfurt: 1 Gbit/s, round trip 200 ms, one packet in 1,000 is lost by chance | set |
| On its way | 1 Gbit/s × 0.2 s = 25 MB = 16,255 packets of 1,538 bytes | calc |
| First window | 10 packets | [[3]](#r3) |
| Kernel | Linux 7.4, the newest release on December 30, 2026 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. A Mbit/s is a million bits a second, and 8 bits are a byte. A millisecond (ms) is a thousandth of a second, and a microsecond (µs) a thousandth of that. MB counts in millions of bytes. The long path is the one of [Flow Control](../flow-control/README.md) and [Retransmission](../retransmission/README.md). This page counts 1,448 bytes of data per packet, as Flow Control does. [Three-Way Handshake](../three-way-handshake/README.md) counts 1,460, without the time stamps that most connections carry, so its speeds come out 1 % higher.

<a id="wn-04"></a>
## `WN-04` Congestion Window & Bytes in Flight
<!-- The Window | Carmen's one number | Which numbers a sender keeps, and what happens when the window is too large -->
"26 may be under way" is a number in the kernel's notes about each connection: the **congestion window**, `cwnd`. The kernel changes it with every ACK. What's really on the way at this moment, sent and not yet confirmed, is called **in flight**. There's a second limit, the **receive window**: the laptop says in each ACK how much room it still has ([Flow Control](../flow-control/README.md)). The smaller of the two counts:

`in flight ≤ the smaller one of congestion window and receive window`

On this page the laptop always has room, so the congestion window decides. When the line is full and nothing changes, the ACKs are the clock. A packet leaves the narrow line every 246 µs, so an ACK comes back every 246 µs, and each one lets a new packet go. Nobody had to tell the sender about the 246 µs. Van Jacobson, who wrote the first of these algorithms, called it the **conservation of packets**: a new one enters only when an old one has left. [[1]](#r1)

What does a larger window bring? First speed, then only waiting.

![Two curves over the number of packets under way. The speed rises to 47 Mbit/s at 163 packets and stays there. The round trip stays at 40 ms until 163 and then rises to 200 ms at 813](./figures/knee.svg)
*Figure 9: Left of 163 packets the line has gaps. Between 163 and 813 it's just as fast and only the wait grows. Above 813 packets are lost. Computed from the reference values, and step1.py gives the same.*

By hand: 325 packets are under way. The way itself holds 162.5, as the reference table says, so the other 162.5 can only be in the queue. The line needs 246 µs for each packet. Whoever comes last waits for 162.5 × 246 µs = 40 ms, on top of the 40 ms of the empty way. The round trip is 80 ms. The program of [BY-34](#by-34) gives the same:

```text
$ python3 step1.py
under way       Mbit/s     round trip      lost
       10          2.9          40 ms         0
       81         23.5          40 ms         0
      163         47.1          40 ms         0
      325         47.1          80 ms         0
      812         47.1         200 ms         0
      900         47.1         200 ms     4,400
```

The best place is the bend at 163. It's the speed of the line times the empty round trip, and has the name **bandwidth-delay product**: just enough packets to keep the line busy, and none that waits. Carmen's rule pushes to the right end and falls back. Esteban's rule looks for the bend. All the rest of this page is about how to find it, and what happens when others look too.

Sources: [[1]](#r1)

<a id="ss-05"></a>
## `SS-05` Slow Start & Initial Window
<!-- Starting | Two for each bell | How a connection gets from 10 packets to thousands in two seconds -->
A new connection knows nothing about the way. It begins with **10 packets**, and each ACK allows one more. [[3]](#r3) So the window doubles per round trip: 10, 20, 40, 80. This phase is called **slow start**. The name is a comparison with the time before 1988, when a sender began by throwing out a whole receive window at once.

On the long path to Frankfurt, without any loss:

```text
$ python3 formulas.py rounds
round   begins   window   sent so far   data so far
    0    0.0 s       10            10        0.0 MB
    1    0.2 s       20            30        0.0 MB
    2    0.4 s       40            70        0.1 MB
    3    0.6 s       80           150        0.2 MB
    4    0.8 s      160           310        0.4 MB
    5    1.0 s      320           630        0.9 MB
    6    1.2 s      640         1,270        1.8 MB
    7    1.4 s    1,280         2,550        3.7 MB
    8    1.6 s    2,560         5,110        7.4 MB
    9    1.8 s    5,120        10,230       14.8 MB
   10    2.0 s   10,240        20,470       29.6 MB
   11    2.2 s   20,480        40,950       59.3 MB   the line is full
```

- **Eleven round trips = 2.2 s until the line is full.** How often must 10 be doubled to reach 16,255? Ten times gives 10,240, eleven times 20,480. (As a formula: log₂(16,255 / 10) = 10.7, rounded up.) The 1 Gbit/s doesn't matter for a small file, only the round trips do.
- **The first 10 packets carry 14,480 bytes.** A page that fits into them needs one round trip after the request. One byte more, and it needs two. That's where the advice comes from to keep the first part of a web page under 14 KB, compressed.
- **The first loss comes early here.** One packet in 1,000 is lost, and 1,270 are sent by the end of round 6. So a real download on this path rarely sees the end of the table ([LR-16](#lr-16)).

Slow start ends in one of two ways. Either a packet is lost, or the window reaches a second number, `ssthresh`, the **slow start threshold**. Below it the window doubles, above it it only grows by one packet per round trip. At first the threshold is practically infinite. After a loss it's set to the reduced window: "up to here it went well last time, beyond that be careful".

An administrator can raise the first window. On Linux it belongs to a route, the entry that says over which router packets leave: `ip route change default via 10.0.0.1 initcwnd 30` makes it 30 packets for everything that goes over the router 10.0.0.1. [[33]](#r33) (Not run here. `change` replaces the whole entry, so first look at it with `ip route show default` and repeat what else stands there.) That's one round trip less for a medium page. On a slow line with a short queue, the same 30 packets come as one block and lose their tail. RFC 6928 (an RFC is a public document with rules for the internet) raised the value to 10 in 2013, as an experiment, and allows no more. [[3]](#r3)

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[33]](#r33)

<a id="lb-06"></a>
## `LB-06` Reno: Add One, Halve
<!-- Waiting for Loss | The classic rule and today's default | What a sender does after the first loss, and why that takes so long on fast lines -->
Carmen's second rule has the name **AIMD**, additive increase, multiplicative decrease: per round trip one packet more, after a loss half of the window. The algorithm built from slow start and AIMD is **Reno**. [[2]](#r2)

| Event | New window |
|---|---|
| ACK, below `ssthresh` | + 1 packet per confirmed packet (doubles per round trip) |
| ACK, above `ssthresh` | + 1 / window (one packet more per round trip) |
| Loss that's noticed by later ACKs | half of what was in flight. At most once per round trip, however many are missing |
| Nothing comes back at all, and the timer runs out | 1 packet, and slow start up to half of the old value |

How a loss is noticed, and when the timer runs out, is told in [Retransmission](../retransmission/README.md).

**The trouble is the "+ 1".** On the home line a cut from 814 to 407 packets takes 61 s to repair. That's fine. On the long path the window is 16,255. After one loss it's 8,128, and 8,128 round trips of 0.2 s are **27 minutes** until the line is full again, if nothing else gets lost meanwhile. To keep the line full on average, Reno may lose no more than about one packet in 176 million (**calc**, 16,255² / 1.5, the formula is in [LR-16](#lr-16)). Real glass and real routers aren't that good.

Sources: [[2]](#r2)

<a id="lb-07"></a>
## `LB-07` CUBIC
<!-- Waiting for Loss |  | How today's default remembers where it broke last time -->
**CUBIC** is Carmen with a memory. After a loss she notes: "it broke at 813". Then she goes back up fast, slows down shortly before 813, stays near it for a while, and only then dares more, slowly at first and then faster. It has been the default in Linux for many years, and it's the one that RFC 9438 describes. [[4]](#r4)[[18]](#r18) The same RFC, of 2023, names Windows and Apple's systems as others that have it as their default. [[4]](#r4) On the Mac that computed this page, the kernel counted 98 open connections with CUBIC and the switch for the old Reno stood at 0.

![Two curves over 120 seconds. Reno climbs in one straight line for a minute. CUBIC rises steeply, flattens, rises again and is cut 14 times](./figures/saw.svg)
*Figure 10: Both hit the full queue again and again. Reno needs a minute for each climb, CUBIC 6 to 14 seconds. The peak at the left is slow start. Computed by step3.py.*

Two things are different from Reno:

- **It keeps 70 % after a loss, not 50 %.**
- **Its growth follows the clock, not the round trips.** Two connections with different round trips see the same curve. With Reno, whoever has the shorter way climbs faster.

On slow or short lines the window is small, and there the curve would grow more slowly than Reno's one packet per round trip. So CUBIC also computes what Reno would have by now, and takes the larger number. As long as that's Reno's, it's in the **Reno-friendly region**, as RFC 9438 calls it. [[4]](#r4) The formula itself is worked out by hand in [CU-14](#cu-14).

Neither changes the basic idea. Both have to break something in order to learn where the limit is, and between two losses both keep the queue well filled. In Figure 10 the line would be full with 163 packets. After its first two seconds CUBIC never goes below 570.

Sources: [[4]](#r4)[[18]](#r18)

<a id="md-08"></a>
## `MD-08` BBR
<!-- Measuring Instead | Esteban's two numbers | How a sender finds the bend without breaking anything -->
**BBR** stands for "bottleneck bandwidth and round-trip propagation time". Google published it in 2016. [[6]](#r6) It doesn't ask "was something lost?" but measures two things from the ACKs:

- **The highest delivery rate** of the last ten round trips. The delivery rate is what ACKs have confirmed within a round trip, divided by its length: 163 packets in 40 ms are 47 Mbit/s of data. It can't be higher than the narrow line allows, so the highest one shows the line's speed, or this sender's part of it.
- **The shortest round trip** of the last ten seconds. That's the way without a queue. [[7]](#r7)

Their product is the bend: 47.1 Mbit/s of data × 40 ms are 163 packets. BBR sends at the measured rate, one packet every 246 µs and not ten at once. This even rhythm is its **pace**. And it lets at most twice the product be in flight.

The difficulty is that **the two can't be measured at the same time**. To see the highest rate, the line has to be full, and then a queue may form. To see the shortest round trip, the queue has to be empty. So BBR alternates: for one round trip in eight it sends 25 % faster and looks whether the rate rises. In the next one it sends 25 % slower, so that a queue it has made drains away. And if the shortest round trip hasn't been seen again for ten seconds, it sends almost nothing for 200 ms and looks afresh. [[7]](#r7)

![Round trips over 120 seconds. Reno and CUBIC swing between 100 and 200 ms. BBR stays near 40 ms](./figures/delay.svg)
*Figure 11: The same line, the same speed, and a wait that differs by a factor of four. Computed by step3.py and step4.py, one sender alone on the line.*

Sources: [[6]](#r6)[[7]](#r7)

<a id="ch-09"></a>
## `CH-09` Choosing an Algorithm
<!-- Choosing | What each one costs | When CUBIC is enough, when BBR helps, and when it hurts -->
One sender alone on the home line for 120 s, from the programs of [BY-34](#by-34):

| | Reno | CUBIC | BBR (version 1) |
|---|---:|---:|---:|
| Data per second | 47.0 Mbit/s | 47.0 Mbit/s | 46.7 Mbit/s |
| Round trip on average | 155 ms | 173 ms | 41 ms |
| Packets lost | 816 | 1,279 | 0 |

Alone on a clean line all three are equally fast. The choice only shows in four situations:

| Situation | What to expect | Take |
|---|---|---|
| Servers in one data center, short round trips, hardly any loss | all three fill the line | the default, CUBIC |
| Long way with chance losses (radio, a bad cable, busy exchange points) | CUBIC falls to a few Mbit/s, BBR hardly notices | BBR |
| Deep queues at the users' homes, and their calls matter | CUBIC fills them, BBR doesn't. But if another CUBIC fills the queue already, BBR can't empty it, and gets a little less than half | BBR, after a test |
| Short queues, less than one bandwidth-delay product, shared with others | BBR version 1 loses many packets and pushes CUBIC aside ([FA-24](#fa-24)) | CUBIC, or a later BBR after a test |

It's always the **sending** side that chooses. For downloads that's the server, and a setting on the laptop changes nothing.

<a id="se-10"></a>
## `SE-10` Settings & Commands
<!-- Choosing |  | How to see which algorithm runs, and how to change it -->
On Linux the algorithm is a setting of the machine, and each program may choose another one for its own connection. An administrator reads and changes such settings in a terminal with the command `sysctl`. `sudo` in front of a command means "with administrator rights". These commands exist only there and weren't run for this page. They follow the kernel's documentation. [[11]](#r11) BBR is often a separate part of the kernel, a module, and `modprobe` loads it.

```bash
sysctl net.ipv4.tcp_congestion_control
sysctl net.ipv4.tcp_available_congestion_control
sudo modprobe tcp_bbr
sudo sysctl -w net.ipv4.tcp_congestion_control=bbr
ss -tin
sudo sysctl -w net.ipv4.tcp_congestion_control=cubic
```

| Line | What it does |
|---:|---|
| 1 | shows the current one, `cubic` unless somebody changed it |
| 2 | shows those that are loaded. `bbr` is often missing at first |
| 3 | loads BBR, if the distribution has built it as a module |
| 4 | sets it for all **new** connections until the next restart |
| 5 | shows for each connection which one it uses ([OP-25](#op-25)) |
| 6 | the way back |

- **Existing connections keep what they have.** A pool of database connections that has been open for a week goes on with CUBIC. Whoever compares "before" and "after" on such a machine compares nothing.
- **A single program** can choose in Python with `sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_CONGESTION, b"bbr")`. Without administrator rights only the names in `tcp_allowed_congestion_control` are permitted, by default Reno and the machine's own setting. [[11]](#r11)
- **`fq` is recommended, not required.** Before packets leave the server, they pass a part of the kernel that decides about their order and time, the queue discipline. `fq` is one that can hold each packet until its moment. It doesn't change the packets. BBR needs that even rhythm. The help text in the kernel's configuration still says that it "requires" `fq` for that. The comment in the program itself says that TCP otherwise falls back to a timer of its own, which may cost more processor time. [[7]](#r7)[[18]](#r18)
- **The name `bbr` doesn't tell the version.** In Linux 7.4 it's version 1 ([BB-18](#bb-18)).

A sender knows its window, and both rules are clear. What does the first second of a download look like, packet by packet, and why is even the best rule unfair now and then?

# Level 3: Under the hood
From here on it's packets, kernel code and measurements. "The kernel" is Linux 7.4. What isn't in its source or in a report comes from the programs of this page. They simulate one narrow line with one queue. They leave out what real connections also have: sending lost packets again, a phase of recovery, lost and delayed ACKs, other traffic, the processor's own pauses. The page's BBR is simpler than the kernel's too: each of its steps ends by the clock alone, every cycle begins at the same step, and its look at the empty line lasts 240 ms even if the queue hasn't drained by then. `starts.py` tries a version that's nearer to the kernel in these points. They show a mechanism. Don't size a network with them.

| Value | In the kernel | Origin |
|---|---|---|
| CUBIC keeps after a loss | 717 / 1024 = 0.700 | [[5]](#r5) |
| CUBIC's constant C | 41 × 10 / 1024 = 0.400 | [[5]](#r5) |
| BBR's pace: at the start, draining, probing | 2.885, 1 / 2.885, then 1.25, 0.75 and six times 1 | [[7]](#r7) |
| BBR's smallest window | 4 packets | [[7]](#r7) |
| Pace of Reno and CUBIC | 200 % of window / round trip while the window is below half of `ssthresh`, so in the whole first slow start. Then 120 % | [[11]](#r11)[[13]](#r13) |

<a id="sm-11"></a>
## `SM-11` First Second in Slow Motion
<!-- The Start | One download, event by event | What happens between the first packet and the first two cuts -->
A film begins on the home line. The sender is Carmen with Reno, and there's no test that would stop slow start early. This is her story from the yard, with 4 ms for each of its seconds. Her basket 50 is packet 1,616, the call "fifty-one" is the ACK at 561 ms, and her "51 to 26" is 1,625 to 812. It all comes later than 4 ms per second would say, because she began with 2 baskets, which are 65 packets, and a computer begins with 10.

![Eleven steps with the window at the server, a queue of ten boxes that fills, and a counter of lost packets. Packet 1,616 is lost at 401 ms. Number 1,617 moves through the full queue until 561 ms, and its ACK makes the server halve the window](./figures/slow.svg)
*Figure 12: The loss happens at 401 ms, and the sender hears of it at 561 ms. In between it sends as if nothing had happened. Computed by slow.py.*

| Time | Window | Waiting | What happens |
|---:|---:|---:|---|
| 0 ms | 10 | 0 | Ten packets leave |
| 40 ms | 13 | 6 | The first ACKs are back. Each lets two packets go |
| 200 ms | 163 | 4 | The line is full. From here on more packets bring no more speed |
| 280 ms | 485 | 162 | What's too much waits |
| 400 ms | 973 | 648 | The queue is nearly full |
| 401 ms | | 650 | Number 1,616 finds no place. **The loss** |
| 480 ms | 1,298 | 650 | Number 1,617, the next one that got in, is halfway through the queue. 324 are lost |
| 561 ms | 1,625, then 812 | 650 | The ACK for number 1,617 arrives. **The news.** 652 packets are lost by now |
| 601 ms | 813 | 646 | The cut can't call back what's already on the way: 813 are lost |
| 700 ms | 813 | 244 | She sent nothing until only 813 were under way, so the queue has shrunk. Now it fills again |
| 801 ms | 814 | 650 | One more is under way than fits. The queue is full again, and one falls |
| 961 ms | 814, then 407 | 650 | 160 ms later she hears of it and halves again. 815 are lost |
| 1,100 ms | 409 | 245 | The queue has shrunk. The climb of one minute begins |

**Why is the news so late?** Number 1,617 stood in the queue behind 650 others: 650 × 0.246 ms = 160 ms. A full queue delays the very signal that it's full. In these 160 ms the line serves 650 packets. Each ACK lets two new ones go, and only one of the two finds a place. That's the 652.

**What Linux does in that moment** is gentler. It learns all the gaps from one kind of ACK ([Retransmission](../retransmission/README.md)), sends the lost packets again, and lowers the number in flight step by step during that round trip. The rule is called Proportional Rate Reduction. [[32]](#r32)

**So a longer queue doesn't cure the loss.** With twice the queue, 1,300 places, the first loss comes at 561 ms instead of 401, the news needs 320 ms, and 1,302 packets are gone (**calc**, the same program).

<a id="sm-12"></a>
## `SM-12` HyStart
<!-- The Start |  | How CUBIC leaves slow start before the queue overflows -->
Carmen could have known better. At 1:12, when the first basket fell, the bells already came late. **HyStart**, "hybrid start", listens for that during slow start only. It's part of CUBIC in Linux and switched on. [[5]](#r5)

- **The delay test.** The kernel keeps the shortest round trip that it has seen. It adds an eighth of it, but at least 4 and at most 16 ms. If eight ACKs of one round trip all come later than that, slow start is over. On the home line that's 40 + 5 = 45 ms.
- **The train test.** ACKs that follow each other within 2 ms form a train. When it lasts longer than half of the shortest round trip, the line is about full. With pacing the limit is a whole round trip.
- **Below 16 packets** neither test runs.

The first test, built into the page's CUBIC:

```text
$ python3 graphs.py start
                   slow start ends     lost in 3 s   arrived in 3 s
without a test     561 ms at  1625          1,196          16.7 MB
with HyStart       320 ms at   647              0          16.7 MB
```

Slow start ends 241 ms earlier, nothing is lost, and just as much has arrived.

**It can be wrong.** On radio links the round trip jumps for other reasons, and the test ends slow start far too early. The connection then crawls up CUBIC's curve from a tiny window. **HyStart++**, RFC 9406, repairs that: after the first suspicion it goes on growing for some rounds at a slower pace, and if the round trip falls again, it returns to slow start. [[12]](#r12) CUBIC's own standard recommends this version. [[4]](#r4) The file `tcp_cubic.c` of Linux 7.4 still has the older one. [[5]](#r5)

Sources: [[4]](#r4)[[5]](#r5)[[12]](#r12)

<a id="pa-13"></a>
## `PA-13` Pacing
<!-- The Start |  | Why the same packets do less harm when they're spread out -->
Carmen could tip a whole round at once or one basket every two seconds. The stone gets the same amount, the chute doesn't. A server with a line of 10 Gbit/s sends the 56 packets that it may have in flight to Frankfurt in 56 × 1.23 µs = 69 µs. On a line of 1 Gbit/s they arrive ten times faster than they can leave, so 50 of the 56 stand in the queue for a moment.

![Two time lines. Above, 56 packets leave in one block, below they're spread over 167 of 200 ms](./figures/pacing.svg)
*Figure 13: The window says how many, the pace says when. Packets of 1,538 bytes, window 56, round trip 200 ms.*

**Pacing** spreads them. The kernel computes a rate for each connection: window / round trip, times 200 % while the window is below half of `ssthresh` and 120 % above it. [[11]](#r11)[[13]](#r13) So 56 packets leave every 200 / 1.2 / 56 = 2.98 ms. The surplus of 20 % leaves room for the window to be used up. A queue discipline such as `fq` or a timer in TCP holds each packet until its time.

For BBR the pace is the main thing, and the window only a safety limit. For CUBIC it's the reverse. By default CUBIC isn't paced: without `fq` its packets leave as soon as an ACK allows them.

Sources: [[7]](#r7)[[11]](#r11)[[13]](#r13)

<a id="cu-14"></a>
## `CU-14` CUBIC's Curve by Hand
<!-- CUBIC in Detail | A formula with two constants | How the window 10 seconds after a loss is computed -->
The curve of [LB-07](#lb-07) is one line of mathematics. [[4]](#r4) W is the window in packets, t the seconds since the last cut:

`W(t) = C × (t − K)³ + Wmax`, with C = 0.4

`K = ∛((Wmax − window after the cut) / C)`

Wmax is the window at which it broke. K is the time until the curve is back there. On the long path, with one loss at the moment when the line is just full:

1. The window was 16,255. It's cut to 0.7 × 16,255 = 11,378.
2. K = ∛(4,877 / 0.4) = ∛12,191 = 23.02, so **23.0 s**.
3. After 10 s: 0.4 × (10 − 23.02)³ + 16,255 = 0.4 × (−2,207) + 16,255 = 15,372. (With all digits of K it's 15,373.)
4. After 30 s: 0.4 × 6.98³ + 16,255 = 16,391. It's past the old top and looks for more.

![CUBIC rises from 11,378 to 15,373 in ten seconds, stays flat around the old top at 16,255 and rises again after 30 seconds. Reno's line hardly rises](./figures/cubic.svg)
*Figure 14: The flat part is the point. CUBIC spends most of its time near the speed that worked last time. Reno needs 27 minutes for the same way. Computed by formulas.py, and `python3 formulas.py cubic` prints more of its points.*

**Why a cube?** The curve has to be steep far away from the old top and flat near it, on both sides. A cube is the simplest function that does this. And the third root makes K grow slowly: for a window a thousand times as large, K is only ten times as long. Reno's time grows a thousandfold.

**Where it behaves like Reno.** Take a small window: a loss at 60 packets, with a round trip of 40 ms. The cut leaves 42. The curve needs K = ∛(18 / 0.4) = ∛45, so 3.6 s to get back. Beside it CUBIC counts what Reno would have. Because it gave up only 30 %, it may add only 3 × 0.3 / 1.7 = 0.53 packets per round trip to be as fast as Reno on average. [[4]](#r4) For 18 packets that's 34 round trips = 1.4 s. The count is ahead of the curve, so the window follows the count. With a round trip of 200 ms the same 34 rounds take 6.8 s, and the curve wins.

**Make room.** If the window breaks below the last Wmax, somebody new has probably come. Then CUBIC sets Wmax to 85 % of the present window, stays flat there and leaves room for the newcomer. This is called fast convergence. [[4]](#r4) It's the reason for the two different teeth in Figure 10: the short ones have their flat part at the top, the long ones at 85 %.

Sources: [[4]](#r4)

<a id="cu-15"></a>
## `CU-15` CUBIC in the Kernel
<!-- CUBIC in Detail |  | How the formula runs for each ACK without a single decimal number -->
The kernel does without decimal numbers here, and it has no time for a cube root per ACK. So `tcp_cubic.c` turns the question around. It doesn't ask "how large is the window at time t?" but "after how many ACKs do I add one packet?" [[5]](#r5)

```c
if (bic_target > cwnd) {
        ca->cnt = cwnd / (bic_target - cwnd);
} else {
        ca->cnt = 100 * cwnd;              /* very small increment*/
}
...
ca->cnt = max(ca->cnt, 2U);
```

- **`bic_target`** is the curve one round trip ahead. An example from the table above: after 10 s the window is 15,373, and the curve is steep by 3 × 0.4 × 13.0² = 203 packets a second, so 40 in the next 0.2 s. `cnt` = 15,373 / 40 = 384. One packet more for every 384 confirmed ones.
- **`cnt` is never below 2.** The window grows by at most one half per round trip, however far away the curve is. This line decides how bad the bug in [RC-30](#rc-30) was.
- **K is computed once per loss**, when the first ACK after it arrives, with a table and one step of Newton's method. The comment promises an error of about 0.195 %.
- **C is stored as 41.** Whoever reads `bic_scale = 41` and the comment "scaled by 1024" gets 0.04, a tenth of what the standard says. The factor 10 comes one step later, in `cube_rtt_scale = (bic_scale * 10)`: 410 / 1024 = 0.400.
- **Reno runs beside it.** `tcp_cwnd` counts what Reno would have, and if that's more, `cnt` becomes smaller.

All notes about a connection fit into the 60 bytes of `struct bictcp` (**calc**, its 14 numbers of 4 bytes, one of 2 and two of 1): `last_max_cwnd`, `bic_K`, `epoch_start`, `delay_min` and a few counters. That's the whole memory of CUBIC.

Sources: [[5]](#r5)

<a id="lr-16"></a>
## `LR-16` Loss Rate & Speed
<!-- CUBIC in Detail |  | Why one lost packet in 1,000 turns 1 Gbit/s into 3 Mbit/s -->
For Reno and CUBIC every loss means "too fast", also if a bad cable or a radio link caused it. So the loss rate alone sets an upper limit for the speed, and the line doesn't appear in it.

- **Reno**: average window = √(1.5 / p), where p is the share of lost packets.
- **CUBIC**: average window = ⁴√(C × 3.7 / 1.2 × (round trip / p)³), with the round trip in seconds. [[4]](#r4)

For p = 0.001 and a round trip of 0.2 s, 0.2 / 0.001 is 200: ⁴√(1.233 × 200³) = ⁴√9,867,000 = 56.05 packets. That's 56.05 × 1,448 × 8 / 0.2 s = **3.25 Mbit/s** on a line of 1,000. Reno gets √1,500 = 38.7 packets = 2.24 Mbit/s.

```text
$ python3 formulas.py loss
one loss in      Reno     CUBIC   of the line
        100     0.7       0.7 Mbit/s   0.1%
      1,000     2.2       3.2 Mbit/s   0.3%
     10,000     7.1      18.3 Mbit/s   1.9%
    100,000    22.4     102.7 Mbit/s  10.9%
  1,000,000    70.9     577.3 Mbit/s  61.3%
 10,000,000   224.3     941.5 Mbit/s 100.0%
100,000,000   709.4     941.5 Mbit/s 100.0%
100 MB at 0.1 % loss: CUBIC 246 s, Reno 357 s
to keep the line full Reno may lose one packet in 176 million
```

![Two rising lines. With one loss in 1,000 CUBIC reaches 3.2 Mbit/s, with one in two million it fills the line. For Reno one in a hundred million isn't enough](./figures/loss.svg)
*Figure 15: The two meet at the left, where CUBIC behaves like Reno. The gap opens on clean, long, fast lines, and that's what CUBIC was made for. Computed by formulas.py, both axes in steps of ten.*

The formulas assume that losses are spread evenly. Do they hold? The senders of this page on the home line, with packets thrown away by a dice:

```text
$ python3 graphs.py loss
lost by chance   Reno: formula, run   CUBIC: formula, run   BBR v1: run   (Mbit/s)
        0.01%           35.5   39.5            35.5   43.4          46.6
        0.10%           11.2   11.8            11.2   12.6          46.6
        1.00%            3.5    3.8             3.5    3.3          46.1
        5.00%            1.6    1.6             1.6    1.3          44.3
       15.00%            0.9    0.4             0.9    0.4          39.6
```

- **The first two agree with their formula** within 25 % up to a loss of 5 %. At 15 % the timer strikes again and again, and the formula knows nothing of timers.
- **CUBIC is no better than Reno here.** On a short way with a small window it runs in its Reno-friendly region.
- **BBR loses hardly more than the lost packets themselves**, because it doesn't count them. Google's own test shows the same: at a loss of 0.1 % CUBIC had a tenth of its speed, and BBR stayed near the limit up to 15 %. [[6]](#r6)

Ignoring losses is only half a virtue. If the queue is full, they *are* the signal.

Sources: [[4]](#r4)[[6]](#r6)

<a id="bb-17"></a>
## `BB-17` BBR State Machine
<!-- BBR in Detail | Rush, drain, cruise, look | In which order BBR measures speed and delay -->
Esteban's habits have four names in the kernel. [[7]](#r7)

```mermaid
stateDiagram-v2
    STARTUP: STARTUP<br/>pace 2.885 times
    DRAIN: DRAIN<br/>pace 1/2.885
    PROBE_BW: PROBE_BW<br/>1.25, 0.75, six times 1
    PROBE_RTT: PROBE_RTT<br/>4 packets for 200 ms
    [*] --> STARTUP
    STARTUP --> DRAIN: three rounds without<br/>25 % more speed
    DRAIN --> PROBE_BW: the queue is gone
    PROBE_BW --> PROBE_RTT: no new shortest<br/>round trip in 10 s
    PROBE_RTT --> PROBE_BW
```

*Figure 16: The states of version 1. A long download spends nearly all of its time in PROBE_BW.*

- **2.885 is 2 / ln 2.** It's the smallest pace with which the amount sent per round trip doubles. So BBR starts as fast as slow start.
- **It stops because the speed doesn't rise any more**, not because something is lost. That takes three rounds, and in them a queue forms. DRAIN sends with the reciprocal and empties it.
- **The eight steps of PROBE_BW** last one shortest round trip each. The starting step is chosen by chance, so that several BBRs don't push at the same moment.

![The pace over 1.6 seconds: 2.885 until 0.62 s, then one third until 0.71 s, then 1 with a push to 1.25 and a dip to 0.75 every 0.32 s](./figures/cycle.svg)
*Figure 17: Alone on the home line. 25 % more for 40 ms are about 41 packets too many, and the next 40 ms take them away again. Computed by step4.py.*

**One percent that matters.** The kernel paces 1 % below the measured speed. If it sent at exactly the measured maximum, it would nearly always be a little too high, because a maximum picks the luckiest measurement. The queue would grow and never quite drain. The page's BBR shows it, because its count may include one packet too many per round trip: it measures 47.3 Mbit/s on a line that gives 47.1. It has an average round trip of 41 ms with this percent and 63 ms without it (`graphs.py margin`).

Sources: [[7]](#r7)

<a id="bb-18"></a>
## `BB-18` BBR Versions 1 to 3
<!-- BBR in Detail |  | What was changed after the first version, and which one you get -->
"We use BBR" says little without a version. The same word stands for three different neighbors.

| | Version 1 | Version 2 | Version 3 |
|---|---|---|---|
| Published | 2016 [[6]](#r6) | test release, 2019 [[23]](#r23) | July 2023 [[10]](#r10) |
| Where | **Linux 7.4, `tcp_bbr.c`** [[7]](#r7) | a set of patches, not in Linux 7.4 | Google's own copy of Linux, tag of March 18, 2025 [[9]](#r9), and the draft of a standard [[8]](#r8) |
| Reaction to loss | hardly any. During a repair it holds back for a moment. One exception stands below | a limit for the packets in flight, if a round trip loses too much | the same idea: above 2 % loss in a round trip the limit falls to 0.7 times [[8]](#r8) |
| Room for others | none | yes | leaves 15 % of the limit free while cruising [[8]](#r8) |
| ECN ([NS-19](#ns-19)) | ignored | experimental [[23]](#r23) | possible |
| Looking for the shortest round trip | 4 packets for 200 ms | | half of the bandwidth-delay product, 200 ms [[8]](#r8) |

**What's in Linux today.** On December 30, 2026 the newest release, 7.4, has version 1. The file still has the ten-round maximum, the cycle of eight steps and no limit for loss except in the case below. [[7]](#r7) In July 2023 Google said that it planned to send version 3 to Linux in August of that year. [[10]](#r10) It isn't in 7.4. Whoever wants it builds Google's kernel. The draft at the IETF, the body behind the public standards, is number 07 of November 2026, and it's a draft, not a standard. [[8]](#r8)

**The exception.** Some providers use a **policer**, a device that throws away everything above a set speed. If version 1 sees more than about 20 % lost in two stretches of at least four round trips each, at nearly the same speed, it takes that for a policer. For 48 round trips it sends at that speed and no longer pushes. [[7]](#r7) The page's own BBR leaves this out.

**`sysctl` says `bbr` in both cases.** A report about "BBR" without version, kernel and queue length can't be compared with another one.

Sources: [[6]](#r6)[[7]](#r7)[[8]](#r8)[[9]](#r9)[[10]](#r10)[[23]](#r23)

<a id="ns-19"></a>
## `NS-19` Explicit Congestion Notification (ECN)
<!-- Signals from the Network | The red ribbon | How a router says "slow down" without throwing anything away -->
The red ribbon exists. It's two bits in the header of each IP packet, defined in 2001. [[14]](#r14) The sender sets them to `10`, which says: my connection can read marks. A router whose queue grows sets them to `11` instead of dropping the packet. The laptop reports the mark in its ACKs, and the sender reduces its window as if a packet had been lost. Nothing has to be sent again.

![Two rows with the first four bytes of an IP header. Only the field ECN differs, 10 above and 11 below](./figures/ecn.svg)
*Figure 18: One bit of 12,000 is the whole message.*

The same packet as bytes, computed by `wire.py`, before and after the router:

```text
$ python3 wire.py
into the router   4502 05dc 37a1 4000 3906 17eb c633 6450 c000 020a
out of the router 4503 05dc 37a1 4000 3806 18ea c633 6450 c000 020a
second byte: 02 = 10 in bits, ECT(0), I can read marks. 03 = 11 in bits, CE, there is a queue
flags of the answer  50 = ACK + ECE, every ACK until ...
flags of the sender  90 = ACK + CWR, I have reduced my window
flags of the first two packets  c2 = SYN + ECE + CWR, 52 = SYN + ACK + ECE
```

- **Byte 2 changes from `02` to `03`.** Its upper six bits are for priorities, the lower two are ECN: `00` can't read marks, `10` and `01` can, `11` is marked.
- **Byte 9 falls from `39` to `38`**, because each router takes 1 off the number of hops that are left. The checksum in bytes 11 and 12 is adjusted to both changes.
- **The way back uses two flags of TCP.** The laptop sets ECE, "echo", in every ACK until the sender answers with CWR, "window reduced". So one lost ACK can't swallow the news.
- **Both sides have to agree** in the first two packets. The first asks with ECE and CWR both set.

Linux has the value `tcp_ecn = 2` as its default: agree if the other side asks, but never ask. [[11]](#r11) If both sides wait to be asked, ECN isn't used, and neither side reports a problem. And the router in front of the narrow line has to do its part. A simple queue that fills up and drops marks nothing.

What it brings on the home line is the third exercise of [BY-35](#by-35): the round trip falls from 154 to 42 ms and no packet is lost, for 11 % less speed. **It loses against somebody who doesn't listen.** On the same line, with marks from 40 waiting packets on, a Reno that obeys them gets 0.8 Mbit/s beside a BBR version 1, which ignores them, and BBR gets 45.3. Without marks it's 23.3 against 23.6 (**calc**, `graphs.py ribbon`).

Sources: [[11]](#r11)[[14]](#r14)

<a id="ns-20"></a>
## `NS-20` DCTCP & L4S
<!-- Signals from the Network |  | What a sender can do with "how many are marked" instead of "one is marked" -->
Halving for one mark is crude. In a data center a round trip takes some 50 µs, a switch has little memory, and a halved window leaves the line empty for a moment. **DCTCP**, "data center TCP", counts the **share** of marked packets and cuts by half of that share. [[15]](#r15)

`window = window × (1 − α / 2)`, where α is a running average of the marked share

- One packet in ten is marked: α = 0.1, and a window of 100 becomes 95.
- All are marked: α = 1, and it's halved like Reno.

So the switch may mark early and often, and the queue stays short. The price: beside a Reno or CUBIC, which reduce much more for the same marks, DCTCP gets the larger share. RFC 8257 says that the two don't coexist well, recommends keeping their traffic apart, and forbids DCTCP on the public internet without further measures. [[15]](#r15)

**L4S** is an attempt at such measures: "low latency, low loss, and scalable throughput". A sender of this kind marks its packets with `01` instead of `10`. The router then has two queues, a short one for `01` and a normal one for all others. It couples their marking and dropping, so that each connection gets about the same speed, whichever queue it's in. The mark is defined in RFC 9331, the pair of queues in RFC 9332, both from January 2023 and both experiments by their own status. [[16]](#r16)[[31]](#r31) `exp` Linux 7.4 has the router's half, a queue called `dualpi2`. [[17]](#r17) Its TCP folder has no file for "Prague", the sender that was built for L4S.

Sources: [[15]](#r15)[[16]](#r16)[[17]](#r17)[[31]](#r31)

<a id="ns-21"></a>
## `NS-21` Active Queue Management
<!-- Signals from the Network |  | What saves the video call, whichever algorithm the senders use -->
A queue that's always full helps nobody. That state is called **bufferbloat**. No sender can prevent it alone, because the next CUBIC fills the queue again. The box in front of the narrow line can: it marks or drops **before** the queue is full.

- **CoDel**, "controlled delay", doesn't count packets but looks at how long each one has waited. If the shortest wait of the last 100 ms is above 5 ms, it drops or marks one, and then more and more often until the wait is short again. A short burst passes untouched. [[29]](#r29)
- **FQ-CoDel** gives each connection a queue of its own and serves them in turn. The call no longer stands behind the film. It's in Linux as `fq_codel` and switched on by default in several distributions. [[30]](#r30)

**The condition: it has to run where the queue forms.** At home that's often a box of the provider. People therefore let their own router send a little more slowly than the line, so that the queue moves to the router, where `fq_codel` runs. That costs a few percent of speed. It works for uploads, and for downloads only roughly, because those packets have already passed the narrow line. A program with a hundred connections still gets a hundred queues.

Sources: [[29]](#r29)[[30]](#r30)

<a id="fa-22"></a>
## `FA-22` Fairness & Jain's Index
<!-- Sharing a Line | Strangers without a referee | Why "add one, halve" makes two senders equal -->
Two Carmens share the chute. One has 100 packets under way, the other one 500. Nobody tells them to be equal. They become so anyway:

![A plane with the window of one sender on each axis. A zigzag line starts far from the diagonal and comes closer with each cut](./figures/plane.svg)
*Figure 19: Adding keeps the gap, halving halves it. After four cuts 400 packets have become 25.*

When both add one per round trip, the gap between them stays 400. When the queue overflows, both lose something and both halve: 206 and 606 become 103 and 303, and the gap is 200. After the next cut it's 100. If the rule were "add one, take one away", the gap would stay forever. If it were "double, halve", too. The mixture is what makes it fair.

**Jain's index** measures how equal n shares are: (sum)² / (n × sum of squares). Two equal shares give 1. If one has everything, it's 1/2. For 45 and 2 Mbit/s it's 47² / (2 × (2,025 + 4)) = 0.54.

This argument needs that both see the loss at the same time and have the same round trip. The next topic takes that away.

<a id="fa-23"></a>
## `FA-23` Round Trips & Parallel Connections
<!-- Sharing a Line |  | Who gets more although everybody follows the rules -->
**The near one wins.** One laptop loads from a server 40 ms away and from one 200 ms away, over the same line. In Mbit/s, on average over the seconds given, after a first stretch of 50 s that isn't counted. The shares swing from minute to minute:

```text
$ python3 graphs.py far
queue of 162 packets     seconds   near, 40 ms   far, 200 ms    ratio
Reno                         100          45.5           1.6     29.3
CUBIC                        500          41.2           5.9      7.0
```

Reno adds one packet per round trip, so the near one adds five times as often, and each of its packets is also back five times as soon. CUBIC's curve follows the clock and cures the first half. RFC 9438 promises speeds in proportion to 1 / round trip, so 5 to 1 here. [[4]](#r4) The simulation is mostly above it: in stretches of 125 s and with other start times the ratio lay between 5 and 12. Why it's more than 5 isn't explained here.

BBR tends to the opposite: a long way means more packets in the queue, and there the longer one gets more. The measurements of 2024 found this for all three versions. [[24]](#r24)

**The one with more connections wins.** Fairness holds per connection, not per person. Six connections against one get about six sevenths of the line (exercise 4 in [BY-35](#by-35)). Browsers with HTTP/1.1 open six per server ([HTTP/1.1](../../http-versions/http-1-1/README.md)). Download tools open more. A loss also hits only one of the six, so the group gives up a twelfth of its window instead of half.

**What it can't do.** Nothing here protects against somebody who doesn't take part. A program that sends UDP without any control simply takes what it wants, and everybody else backs off ([UDP](../../udp-quic/udp/README.md)). Real protection needs a router that gives each connection its own queue ([NS-21](#ns-21)).

Sources: [[4]](#r4)[[24]](#r24)

<a id="fa-24"></a>
## `FA-24` CUBIC vs BBR on One Line
<!-- Sharing a Line |  | At which length of the queue the winner changes -->
Carmen and Esteban at the same chute, now with numbers. One CUBIC and one BBR version 1 on the home line, with queues of different length. The first minute isn't counted, the next three are:

```text
$ python3 graphs.py queue
queue in BDP   packets   CUBIC   BBR v1 (Mbit/s)   BBR's share     lost
        0.25        41     2.3     44.6                   95%   14,095
           1       162     3.8     42.3                   92%    2,465
           2       325    16.5     30.3                   65%    2,440
           4       650    26.8     20.3                   43%    2,125
           8      1300    25.9     21.2                   45%    3,494
```

![Two crossing curves. With a queue shorter than two bandwidth-delay products BBR gets more, with a longer one CUBIC does](./figures/shares.svg)
*Figure 20: The two change places between 2 and 4 bandwidth-delay products. A simulation with BBR version 1, computed by graphs.py. Between the dots nothing was computed.*

- **Short queue: BBR wins.** It allows itself two bandwidth-delay products in flight. More than fit are lost, over and over, and version 1 doesn't count losses. CUBIC takes each of them as "too fast".
- **Deep queue: CUBIC gets a little more.** It fills the queue, and BBR stops at twice its product. But BBR isn't pushed out, and a queue twice as long changes nothing. The queue is never empty, so it hides the true round trip from BBR, which takes the product for larger than it is.
- **Before the first minute is over it looks different.** From second 10 to 70 BBR got 35 % with 4 products and 29 % with 8. A test that's too short measures the start.
- **How firm is the 57 % for CUBIC at 4 products?** If BBR begins 7.3 s later, it's 56 %, and with a BBR nearer to Linux 58 % (`starts.py`). But two equal CUBICs swing more than that: in four stretches of four minutes the first one got 39, 54, 53 and 42 % (`starts.py pair`). So it's "a little more", not a constant of nature.

**What real measurements say**, each with its conditions:

| Who, when | Conditions | Result |
|---|---|---|
| Ware and others, 2019 [[27]](#r27) | version 1 in Linux 4.13, 10 Mbit/s, 40 ms, one BBR against up to 16 CUBIC, deep queues, the longest 64 products | one BBR settles at 35 to 40 % of the line, however many others there are: 16 CUBICs shared little more than half. Their model derives it from BBR's limit for packets in flight |
| Hock and others, 2017 [[26]](#r26) | version 1 in Linux 4.9, six BBR connections, round trip 20 ms, queue 0.8 bandwidth-delay products | several orders of magnitude more repeated packets than CUBIC, in one test more than 16 million |
| Zeynali and others, 2024 [[24]](#r24) | version 3 on Linux 6.4, 100 Mbit/s, 100 ms, queue of 1 product, one against one | "offers no room for Cubic flows to co-exist", even a little worse than version 1. Version 2 was fair |
| Authors of a study with the FABRIC network, 2025 [[25]](#r25) | versions 1 to 3, 10 and 50 Mbit/s, 40 and 30 ms, queues from 1 to 64 products | version 3 is close to its fair share in short queues, better than version 1. In deep ones it gets less than its share |

**The last two contradict each other** for a queue of one product. The second study says so itself and names different conditions and methods as the likely reason. [[25]](#r25) So the honest answer to "is BBR version 3 fair to CUBIC?" is: it depends on the queue, and for short ones there's no agreement yet. Measure on your own path.

Sources: [[24]](#r24)[[25]](#r25)[[26]](#r26)[[27]](#r27)

<a id="op-25"></a>
## `OP-25` ss -ti, Field by Field
<!-- In Production | Reading a live connection | What each number of a connection says about its sender -->
On Linux `ss -ti` prints the kernel's notes about each TCP connection. This is what a server would show for the download to São Paulo. **It wasn't captured.** It's put together from the format in the program's source [[19]](#r19) and the values of this page, by `formulas.py ss`. The real program prints it as one long line, shortens speeds, such as `3.24Mbps`, and has more fields between these, such as `segs_out`, `delivered` and `rcv_space`.

```text
$ python3 formulas.py ss
cubic wscale:10,10 rto:401 rtt:200.4/0.6 mss:1448 pmtu:1500 rcvmss:536 advmss:1448
cwnd:56 ssthresh:49 bytes_sent:34786752 bytes_retrans:34752 bytes_acked:34670912
send 3237046bps pacing_rate 3884455bps delivery_rate 3121437bps
busy:85886ms unacked:56 retrans:0/24 minrtt:200
```

| Field | What it says here |
|---|---|
| `cubic` | the algorithm of this connection. With BBR there's also `bbr:(bw:...,mrtt:...,pacing_gain:...,cwnd_gain:...)`, its two measurements and its two multiples |
| `rto:401` | the timer in ms: it would strike if no ACK came for so long |
| `rtt:200.4/0.6` | average round trip and its scatter, in ms |
| `mss:1448` | bytes of data per packet |
| **`cwnd:56`** | the congestion window, in packets |
| **`ssthresh:49`** | the threshold. It's there only after a loss (or a stop by HyStart). Because `cwnd` is larger, slow start is over |
| `bytes_retrans` | 34,752 of 34,786,752 bytes were sent again: 0.1 %. That's the loss rate that the sender sees |
| `send` | window / round trip = 56 × 1,448 × 8 / 0.2004 = 3.24 Mbit/s. **What it may, not what it does** |
| `pacing_rate` | 120 % of it |
| `delivery_rate` | what really arrived, measured lately |
| `busy` | how long there was something to send. If `rwnd_limited` or `sndbuf_limited` stand behind it, the limit isn't the network ([Flow Control](../flow-control/README.md)) |
| `unacked:56` | in flight now. It equals `cwnd`, so **the congestion window is what holds this connection back** |
| `retrans:0/24` | being repeated now / repeated in all |
| `minrtt:200` | shortest round trip. `rtt` is close to it, so there's no queue on the way |

**Read three numbers together.** `cwnd` small, `rtt` near `minrtt`, `bytes_retrans` above zero: chance losses hold it down, as here. `cwnd` large and `rtt` far above `minrtt`: it fills a queue. `unacked` far below `cwnd`: the program doesn't send enough, and `app_limited` is likely to be there too.

Sources: [[19]](#r19)

<a id="op-26"></a>
## `OP-26` Slow Start after Idle
<!-- In Production |  | Why the second request on an open connection can be as slow as the first -->
You keep connections open so that nobody waits for slow start again. By default Linux takes that away. If a connection was silent for longer than its timer, the window is halved for each timer period that has passed, down to the first 10 packets. [[11]](#r11)[[28]](#r28) The idea is right: what was true about the way a minute ago may be wrong now.

A window of 1,280 packets and a timer of 400 ms: after 3 s of silence it has been halved seven times and is 10 again. A service in Frankfurt then sends 1 MB to São Paulo, 691 packets. From 10 that takes 7 round trips = 1.4 s, with the old window one, 0.2 s (`formulas.py idle`).

- `net.ipv4.tcp_slow_start_after_idle = 0` switches it off for the whole machine. [[11]](#r11) Then the old window is sent at once after any pause. Without pacing that's a block of 691 packets, and a short queue on the way loses its tail.
- **Where it doesn't help**: if the connection was closed meanwhile, or if the program never filled the window. The window only grows while it's used.
- BBR isn't touched by this setting. It starts again at the pace that it had measured. [[7]](#r7)

Sources: [[7]](#r7)[[11]](#r11)[[28]](#r28)

<a id="op-27"></a>
## `OP-27` A Fast Line That's Slow
<!-- In Production |  | How to find the reason for 3 Mbit/s between two machines with 10 Gbit/s -->
Both servers have 10 Gbit/s. A copy between them runs at 3 Mbit/s. Processor, disk and network graphs are green everywhere, and a copy to the machine next door is fast. This fault takes hours, because the cause is a number that no graph shows: one packet in 1,000. With 5 round trips a second each loss costs seconds. On the local network the same loss would hardly be noticed.

```mermaid
flowchart TB
    A{"rwnd_limited or<br/>sndbuf_limited large?"} -- yes --> B["A buffer is too small.<br/>Flow Control"]
    A -- no --> C{"app_limited, or<br/>unacked far below cwnd?"}
    C -- yes --> D["The program doesn't<br/>send enough"]
    C -- no --> E{"rtt far above<br/>minrtt?"}
    E -- yes --> F["A full queue. Who else<br/>uses this line?"]
    E -- no --> G{"bytes_retrans<br/>above 0?"}
    G -- yes --> H["Chance losses. Compare<br/>with the formula"]
    G -- no --> I["Still starting, or after<br/>a pause: look at ssthresh"]
```

*Figure 21: Four questions to `ss -ti` on the sending machine, in this order. Each answer stands in one or two fields.*

At the fourth question, compute. The loss rate from `bytes_retrans / bytes_sent` goes into the formula of [LR-16](#lr-16). If the result is near the speed you see, the search is over: it's the loss, not the server. Then look for the place, segment by segment, with test packets between two points of the way. Counters of dropped and broken packets on each port are quick to read, but a card that's half broken may not count what it loses. Causes are a dirty connector, a dying card, or two ends with different settings. [Retransmission](../retransmission/README.md) shows how to watch the rate for a whole fleet.

**What helps at once and what repairs.** Several connections side by side multiply the speed: ten get about ten times 3 Mbit/s. BBR ignores the loss. Both hide the broken part, which goes on hurting everybody else. A real case with exactly this pattern is [RC-31](#rc-31).

<a id="op-28"></a>
## `OP-28` Testing on a Fleet
<!-- In Production |  | Why a comparison of two algorithms can promise more than you'll get -->
Before a company changes the algorithm for everybody, half of its servers get the new one, and the numbers are compared. Google gave BBR to a small, random share of its users. [[6]](#r6) Dropbox compared groups of machines in one place. [[23]](#r23) There's a trap in it that ordinary tests of software don't have: **the two groups share lines with each other.**

The page's own senders, with a short queue of 41 packets (`step5.py cubic bbr 41` and so on):

| Who shares the line | First, Mbit/s | Second, Mbit/s | Lost packets |
|---|---:|---:|---:|
| CUBIC, CUBIC | 24.2 | 22.4 | 334 |
| **the test**: CUBIC, BBR | 2.3 | 44.6 | 14,095 |
| BBR, BBR | 23.2 | 22.7 | 95,407 |

The test says: BBR is about twenty times as fast. Switch everybody over, and each gets about half of the line, as before with CUBIC. The gain was taken from the other group. What stays is the loss.

- **Compare places, not only connections.** Switch a whole site, or one site for a week and then back.
- **Look at the group that you didn't change.** If it got worse since the test began, the gain isn't one.
- **In deep queues the error has the other sign.** There CUBIC gets a little more than BBR during the test, and the change looks worse than it is.

Sources: [[6]](#r6)[[23]](#r23)

<a id="rc-29"></a>
## `RC-29` Congestion Collapse (1986)
<!-- Real Cases | When the rule was missing, wrong or not enough | How a line of 32,000 bit/s ended at 40 -->
**What people saw.** In October 1986 the speed between the Lawrence Berkeley Laboratory and the university in Berkeley fell from 32,000 to 40 bits a second. The two are 400 yards apart, with two network computers in between. It was the first of a series of such collapses. [[1]](#r1)

![The front of a gray machine with two rows of white lamps, switches, a black knob and a sign: Interface Message Processor](./figures/imp.jpg)
*Figure 22: One of the machines that passed packets on in the early net, an Interface Message Processor, IMP for short. The way in Berkeley went over two IMPs. This one stood at UCLA. Photo: FastLizard4, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Interface_Message_Processor_Front_Panel.jpg). Scaled down.*

**What happened inside.** Van Jacobson and Michael Karels looked at the TCP of 4.3BSD, a widespread Unix. It obeyed the receiver's window, and nothing else. A new connection sent its whole window at once into a slow line. When answers came late, its timer took the packets for lost and sent them again, although they still stood in the queue. So copies filled the line. In one of their recordings a connection used 35 % of its line, the rest was repeats, and some data was sent five times. In another one with four connections 4,000 of 11,000 packets were repeats. [[1]](#r1)

**The cause** wasn't a broken part. It was a missing rule: nothing told a sender to become slower when the network was full.

**What was changed.** They built seven algorithms into the system, among them slow start, the reaction to loss, and a timer that also learns how much the round trip scatters. In the same test with slow start no speed was wasted on repeats, and the connection was twice as fast. [[1]](#r1) All of it is in the senders. No router had to be changed.

You can cause it yourself. In step 6 of [BY-34](#by-34) every sender repeats after 60 ms, and nobody slows down:

![Two curves over the number of senders. Without a rule the useful work rises to 86 % at seven senders and then falls to 30 % at fourteen. With Carmen's rule it stays near 100 %](./figures/collapse.svg)
*Figure 23: Up to seven impatient senders everything looks fine. Then the queue passes 60 ms, each packet is sent several times, and more senders get less done. Computed by step6.py.*

The model falls to a third, not to a thousandth. It has one queue and one kind of impatience, and the real net had many.

In the language of the mill: everybody tipped at full speed, and whoever didn't hear the bell at once tipped a second basket with the same olives.

Sources: [[1]](#r1)

<a id="rc-30"></a>
## `RC-30` CUBIC After a Pause (2015)
<!-- Real Cases |  | How a minute of silence became a minute of growing -->
**What was seen.** Jana Iyengar at Google found that a CUBIC connection in Linux could blow up its window right after a pause. It showed above all when slow start after idle was switched off, the setting of [OP-26](#op-26). [[20]](#r20)

**What happened inside.** CUBIC's curve asks for the time since the last loss. The kernel noted the start of this time only at a loss. While the program had nothing to send, the clock ran on. After the pause t was huge, and so was the curve: for a loss at 1,000 packets, 10 s of sending and 60 s of silence, the formula says 0.4 × (70 − 9.1)³ + 1,000 = about 91,000 packets.

**The line that saved the worst** is `cnt = max(cnt, 2)` from [CU-15](#cu-15). The window couldn't jump there, it could only grow by half per round trip. The report names just this factor, "1.5 x RTT", and calls it dangerous. [[20]](#r20)

![Two curves over the first second after the pause. Before the repair the window grows from 1,000 to 7,596 packets, after it it stays at 1,000](./figures/idle-bug.svg)
*Figure 24: The line hadn't become any faster during the silence. Computed with CUBIC's formula by draw.py, for a round trip of 200 ms and the kernel's limit of one half per round.*

**What was changed.** The first idea was to begin a new curve after each pause. Neal Cardwell objected that CUBIC would then start steeply, as after a loss. So the repair by Eric Dumazet of September 9, 2015 moves the start of the clock by the length of the pause. [[20]](#r20) It's still there in Linux 7.4: `ca->epoch_start += delta;`. [[5]](#r5) RFC 9438 has it as a rule: time without growth because the program was silent must not count. [[4]](#r4)

In the language of the mill: Carmen went to lunch for an hour, came back and said "an hour without a missing basket, so I may tip a great many".

Sources: [[4]](#r4)[[5]](#r5)[[20]](#r20)

<a id="rc-31"></a>
## `RC-31` One Packet in 22,000 (ESnet, 2012)
<!-- Real Cases |  | How a faulty card made a fast path seventeen times slower -->
**What people saw.** ESnet connects the laboratories of the US Department of Energy. In 2012 data ran at 8.2 Gbit/s in one direction of a path with a round trip of 90 ms and at 490 Mbit/s in the other one. All machines had 10 Gbit/s, and no line was overloaded. [[21]](#r21)[[22]](#r22)

**What happened inside.** A card in a router was failing. It threw away one packet in 22,000, or 0.0046 %. At full load that's 37 of 812,744 packets a second. For the router itself that's a loss of 450 kbit/s, which nobody misses. [[22]](#r22) For each long connection it was a signal to slow down.

![Four bars: 8,200 Mbit/s without loss, 490 with it, 249 by CUBIC's formula and 144 by Reno's](./figures/card.svg)
*Figure 25: The formulas say how little loss is enough. The first two bars are ESnet's measurement, the last two are computed by formulas.py for 9,000-byte packets.*

**Does it fit the formulas?** √(1.5 × 22,000) = 182 packets of 8,948 bytes per 90 ms are 144 Mbit/s for Reno, and CUBIC's formula gives 249. ESnet measured two and more than three times as much. Its report compares Reno with another algorithm, H-TCP, which was about twice as fast, and says that CUBIC's results were very similar to H-TCP's. [[21]](#r21) That fits the ratio of the two formulas, 1.7. It doesn't say which one reached the 490.

**Not explained: why 490 is above both formulas.** 490 Mbit/s are 616 packets per round trip, so one loss in 22,000 comes about every 36 round trips, or 3.2 s. The report gives no reason for the difference, and this page has none. What the formulas get right is the order of magnitude: a twentieth of the line, because of 0.0046 %.

**The cause** was a part that was half broken. ESnet calls this a **soft failure**: nothing is down, so no alarm rings. Such failures often stay unnoticed for months, because monitoring looks for things that are completely dead. [[22]](#r22)

**How it was found.** The router's own error counters showed nothing. Only a tool that sends numbered test packets along the whole way and counts them, `owamp`, noticed the loss. [[22]](#r22) What was done with the card isn't in the two reports.

**The lesson.** Measure the way from end to end, all the time. A test to the next machine shows nothing: with a round trip of 0.1 ms the same loss leaves the line full.

In the language of the mill: a loose board let one basket in 22,000 slip through. Carmen took each one for a full chute.

Sources: [[21]](#r21)[[22]](#r22)

<a id="rc-32"></a>
## `RC-32` BBR at Google (2015 to 2023)
<!-- Real Cases |  | What BBR gained on Google's own lines and on YouTube -->
| When | What |
|---|---|
| 2015 | first B4 traffic moves from CUBIC to BBR |
| 2016 | all TCP traffic on B4. The paper appears, with the first numbers from YouTube |
| 2019 | version 2 as a test release |
| July 2023 | version 3 on Google.com and between the data centers |

**What was wrong.** Google's B4 is a network between its data centers, made of simple switches with short queues. Small bursts that met by chance caused losses there, and CUBIC took them for a full line. [[6]](#r6)

**What was changed.** From 2015 on Google moved this traffic to BBR, and since 2016 all TCP traffic on B4 used it. In a test that sent 8 MB every minute, BBR was **2 to 25 times** as fast. Even that wasn't the end. Three quarters of the BBR connections were held back by the receive buffer, which had been set to 8 MB on purpose, to keep CUBIC from flooding the network. With a larger buffer on one path between the US and Europe BBR reached 2 Gbit/s, and CUBIC stayed at 15 Mbit/s: 133 times. [[6]](#r6)

**On YouTube the gain was another one.** There BBR hardly raised the speed, because YouTube already sends films more slowly than the line allows. But the middle round trip fell by 53 % worldwide, and by more than 80 % in developing countries, measured on more than 200 million playbacks in a week. [[6]](#r6)

**What came later.** Version 1 proved too rough for others ([FA-24](#fa-24)). In July 2023 Google reported version 3 for all public traffic of Google.com and all internal traffic between data centers, and tests with it on YouTube. Compared with version 1, 12 % fewer packets were repeated, and searches and video starts were 0.2 % faster. [[10]](#r10)

**The lesson.** The same algorithm brought a factor of 25 on one network and only shorter waits on another one. What it brings depends on what held you back before.

In the language of the mill: on Google's own slope a basket fell now and then although the chute was nearly empty. Esteban didn't let that disturb him.

Sources: [[6]](#r6)[[10]](#r10)

<a id="rc-33"></a>
## `RC-33` BBR at Dropbox (2017 to 2019)
<!-- Real Cases |  | What a company found that switched, and measured what it cost -->
**What people saw.** Dropbox tested BBR version 1 in 2017 on the servers near its users. Downloads by its desktop program became faster, and the company put it into use. In this first deployment some machines showed **more than 6 % lost packets**. [[23]](#r23)

**What happened inside.** The report quotes the list of BBR's own developers: Reno and CUBIC get little beside large BBR transfers, and the loss is high if the bottleneck's buffer is smaller than 1.5 bandwidth-delay products. Version 1 goes on sending at its measured speed when packets are lost. The table in [FA-24](#fa-24) shows the same: at a quarter of one product the simulated line loses thousands of packets.

**What they tried.** In December 2019 Dropbox compared four groups of machines in Tokyo: CUBIC, version 1 on two kernels, and a test release of version 2. [[23]](#r23)

Version 2 ran on Linux 5.3 with Google's patches of November 2019. Slow users got about the speed of CUBIC, fast ones that of version 1. One thing stayed odd: 0.0001 % of the connections lost more than 60 % of their packets, and nobody found a pattern in them.

The post opens with its result: version 2 is slower than version 1, "but that's a good thing". [[23]](#r23) Whether Dropbox put it into use everywhere isn't in this report.

![Two groups of bars. Packet loss: CUBIC 1, version 2 twice as much, version 1 eight times. Data in flight: version 2 one, version 1 three](./figures/dropbox.svg)
*Figure 26: What version 2 took back. Source: the summary of Dropbox's report of December 2019 [[23]](#r23), without its outliers. The factor 8 is 4 × 2.*

**The lesson.** Speed per download had been the first number, and it looked good. The loss was there from the beginning, on another graph.

In the language of the mill: Esteban delivered more than anybody, and it took a while until somebody looked at the grass.

Sources: [[23]](#r23)

# Build your own
The mill as a program, then the home line with the same rules. Python 3.9 or later is enough, nothing has to be installed.

<a id="by-34"></a>
## `BY-34` A Line in Six Steps
<!-- Build Your Own | A narrow line, a queue and five kinds of senders | How Reno, CUBIC and BBR come out of one page of code each -->
Make a folder, save each program in it under the name that its second line and the command show, open a terminal in that folder and type the line after the `$`. `python3 --version` shows whether yours is 3.9 or later. The clock in them isn't real: the program jumps from event to event, so two minutes on the line take a few seconds, and every run gives the same numbers.

**Step 1: a line and a fixed window.** `Line` is the slide, the chute and the stone. An arrival either finds a place or doesn't, and the sender only hears the numbers of those that made it. A number that's skipped is lost.

```python
# Step 1: a narrow line, a queue in front of it, and a sender with a fixed number of packets on the way.
# Run: python3 step1.py            (the home line)
#      python3 step1.py mill       (the olive mill, in seconds and baskets)
import heapq, sys
from collections import deque

class Line:
    """Everything goes through here in turn. What finds the queue full is thrown away, and nobody says so."""
    def __init__(self, serve, trip, room):
        self.serve, self.trip, self.room = serve, trip, room    # seconds per packet, empty round trip, places
        self.now, self.free, self.served, self.dropped = 0.0, 0.0, 0, 0
        self.events, self.n = [], 0
    def at(self, time, call, *args):
        self.n += 1
        heapq.heappush(self.events, (time, self.n, call, args))
    def run(self, until):
        while self.events and self.events[0][0] <= until:
            self.now, _, call, args = heapq.heappop(self.events)
            call(*args)
        self.now = until
    def waiting(self):                                          # packets in front of a newcomer
        return max(0.0, self.free - self.now) / self.serve
    def arrive(self, sender, number):
        if self.waiting() > self.room:                          # one is being served, `room` are waiting
            self.dropped += 1
        else:
            self.served += 1
            self.free = max(self.free, self.now) + self.serve
            self.at(self.free, sender.bell, number)             # the acknowledgment, with the packet's number

class Sender:
    way = None                                                  # a round trip of its own, for step 5
    def __init__(self, line, window):
        self.line, self.window = line, window
        self.sent, self.under_way, self.done, self.trip = 0, deque(), 0, 0.0
    def fill(self):
        while len(self.under_way) < int(self.window):
            self.send()
    def send(self):
        self.sent += 1
        self.under_way.append((self.sent, self.line.now))
        self.line.at(self.line.now + (self.way or self.line.trip) - self.line.serve, self.line.arrive, self, self.sent)
    def bell(self, number):
        lost = 0
        while self.under_way[0][0] < number:                    # number 9 came and 8 didn't: 8 is lost
            self.under_way.popleft()
            lost += 1
        self.done += 1
        self.trip = self.line.now - self.under_way.popleft()[1]
        self.news(number, lost)
        self.fill()
    def news(self, number, lost):                               # step 2 learns something here
        pass

HOME = dict(serve=1538 * 8 / 50e6, trip=0.040, room=650)        # 50 Mbit/s, 40 ms, 1 MB of queue
MILL = dict(serve=2, trip=10, room=20)

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["mill"]):
        sys.exit("python3 step1.py   or   python3 step1.py mill")
    mill = sys.argv[1:] == ["mill"]
    print("under way   per minute   the bell comes after   lost" if mill else
          "under way       Mbit/s     round trip      lost")
    for window in (2, 5, 10, 25, 30) if mill else (10, 81, 163, 325, 812, 900):
        line = Line(**(MILL if mill else HOME))
        sender = Sender(line, window)
        sender.fill()
        line.run(600 if mill else 2)                            # let the first heap pass, then count
        done, dropped = sender.done, line.dropped
        line.run(4200 if mill else 12)
        done, dropped = sender.done - done, line.dropped - dropped
        if mill:
            print(f"{window:9} {done / 60:12.1f} {sender.trip:20.0f} s {dropped:6}")
        else:
            print(f"{window:9} {done * 1448 * 8 / 10 / 1e6:12.1f} {sender.trip * 1000:11.0f} ms {dropped:9,}")
```

```text
$ python3 step1.py mill
under way   per minute   the bell comes after   lost
        2         12.0                   10 s      0
        5         30.0                   10 s      0
       10         30.0                   20 s      0
       25         30.0                   50 s      0
       30         30.0                   50 s    345
```

Five baskets are enough for 30 a minute. With 25 the bell comes after 50 s, and with 30 baskets fall all the time. (Those that fall in the first ten minutes, because all are tipped at once, aren't counted.)

**Step 2: Carmen.** Three rules: one more per bell, half after a loss, then one more per round.

```python
# Step 2: Carmen. Two for each bell at first, half after a missing one, then one more per round (Reno).
# Run: python3 step2.py            (the home line, 120 s)
#      python3 step2.py mill       (the olive mill, 30 minutes)
import sys
from step1 import Line, Sender, HOME, MILL

class Reno(Sender):
    keep = 0.5                                                  # what's left of the window after a loss
    def __init__(self, line, window=10):
        super().__init__(line, window)
        self.limit, self.cut_at, self.log = float("inf"), 0, []
        self.heard = -1
        self.watch()
    def news(self, number, lost):
        self.heard = self.line.now
        if lost and number - 1 > self.cut_at:                   # the last lost one was sent after the cut
            self.cut()
        elif self.window < self.limit:
            self.window += 1                                    # slow start: every bell allows one more
        else:
            self.grow()
        self.log.append((self.line.now, self.window, self.trip))
    def cut(self):
        self.window = self.limit = max(2, self.window * self.keep)
        self.cut_at = self.sent                                 # losses of older packets are the same news
        self.log.append((self.line.now, self.window, self.trip))
        self.cuts = getattr(self, "cuts", []) + [self.line.now]
    def grow(self):
        self.window += 1 / self.window                          # one more per round
    def watch(self):                                            # the last resort: nothing heard for 25 round trips
        pause = 25 * self.line.trip
        if self.under_way and self.line.now - self.heard >= pause:
            self.under_way.clear()
            self.limit, self.window, self.cut_at = max(2, self.window / 2), 1, self.sent
        self.fill()
        self.line.at(self.line.now + pause, self.watch)

def show(sender, times, unit=1.0):
    log, i = sender.log, 0
    for t in times:
        while i + 1 < len(log) and log[i + 1][0] <= t:
            i += 1
        yield t, log[i][1], log[i][2] * unit

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["mill"]):
        sys.exit("python3 step2.py   or   python3 step2.py mill")
    mill = sys.argv[1:] == ["mill"]
    line = Line(**(MILL if mill else HOME))
    carmen = Reno(line, 2 if mill else 10)
    line.run(1800 if mill else 120)
    print("   time   under way   bell after" if mill else "   time      window   round trip")
    for t, window, trip in show(carmen, (12, 26, 54, 80, 112, 130, 300, 600, 900) if mill else
                                (0.05, 0.1, 0.2, 0.3, 0.5, 1, 20, 60, 100), 1 if mill else 1000):
        print(f"{t:5} s {window:11.0f} {trip:10.0f} {'s' if mill else 'ms'}")
    print("cuts at", ", ".join(f"{t:.4g}" for t in carmen.cuts[:8]), "s")
    print(f"{carmen.done:,} arrived, {line.dropped:,} lost, the line was busy {carmen.done * line.serve / line.now:.1%} of the time")
```

```text
$ python3 step2.py mill
   time   under way   bell after
   12 s           4         12 s
   26 s           8         14 s
   54 s          21         20 s
   80 s          34         34 s
  112 s          50         50 s
  130 s          26         50 s
  300 s          16         30 s
  600 s          24         44 s
  900 s          18         34 s
cuts at 116, 218, 758, 1304 s
892 arrived, 30 lost, the line was busy 99.1% of the time
```

That's her day from Level 1. On the home line:

```text
$ python3 step2.py
...
cuts at 0.5611, 0.961, 62.08 s
486,982 arrived, 816 lost, the line was busy 99.9% of the time
```

One climb of Reno takes from 1.0 to 62.1 s.

**Step 3: CUBIC.** Only two functions change: what's kept after a loss, and how the window grows.

```python
# Step 3: CUBIC. After a loss keep 70 %, then follow a curve that is flat where it broke last time.
# Run: python3 step3.py        (Reno and CUBIC, 120 s each on the home line)
from step1 import Line, HOME
from step2 import Reno, show

class Cubic(Reno):
    keep, C = 0.7, 0.4
    top = last_top = start = 0.0
    def cut(self):
        before = self.window
        self.top = before * 0.85 if before < self.last_top else before    # below the last top: make room for others
        self.last_top, self.start = before, self.line.now
        super().cut()
        self.K = (max(0.0, self.top - self.window) / self.C) ** (1 / 3)   # seconds until the old top
        self.reno = self.window                                           # what Reno would have by now
    def grow(self):
        t = self.line.now - self.start + self.trip
        curve = self.C * (t - self.K) ** 3 + self.top
        self.reno += 3 * (1 - self.keep) / (1 + self.keep) / self.window
        goal = min(max(curve, self.reno), 1.5 * self.window)
        self.window += max(0.0, goal - self.window) / self.window

if __name__ == "__main__":
    runs = {}
    for kind in (Reno, Cubic):
        line = Line(**HOME)
        runs[kind] = (kind(line), line)
        line.run(120)
    print("   time   Reno's window   CUBIC's window")
    times = (1, 5, 10, 15, 20, 30, 60, 100)
    for a, b in zip(show(runs[Reno][0], times), show(runs[Cubic][0], times)):
        print(f"{a[0]:5} s {a[1]:15.0f} {b[1]:16.0f}")
    for kind, (sender, line) in runs.items():
        trips = [trip for _, _, trip in sender.log]
        print(f"{kind.__name__:6} {len(sender.cuts):2} cuts, {line.dropped:5,} lost, "
              f"{sender.done * 1448 * 8 / 120 / 1e6:.1f} Mbit/s, round trip {1000 * sum(trips) / len(trips):.0f} ms on average")
```

```text
$ python3 step3.py
   time   Reno's window   CUBIC's window
    1 s             408              827
    5 s             446              701
   10 s             489              715
   15 s             529              602
   20 s             566              699
   30 s             634              712
   60 s             804              693
  100 s             688              694
Reno    3 cuts,   816 lost, 47.0 Mbit/s, round trip 155 ms on average
Cubic  14 cuts, 1,279 lost, 47.0 Mbit/s, round trip 173 ms on average
```

CUBIC cuts more often and gets the same speed. On this line Reno's queue never runs empty either, so CUBIC has nothing to win.

**Step 4: Esteban.** He has no heap to tip from. A clock sends one packet after the other, at the pace that he has measured. The numbers in `notes` are what BBR's paper calls a delivery rate sample: how many had arrived when this packet left, and how many when its ACK came.

```python
# Step 4: Esteban, a small BBR (version 1). He measures how fast bells come and how late, and sends at that pace.
# Run: python3 step4.py        (120 s on the home line)
import sys
from collections import deque
from step1 import Line, HOME
from step2 import Reno, show

class Bbr(Reno):
    GAINS, MARGIN = (1.25, 0.75, 1, 1, 1, 1, 1, 1), 0.99
    def __init__(self, line, window=10):
        self.rates, self.best, self.least, self.least_at = deque(), 0.0, float("inf"), 0.0
        self.state, self.gain, self.flat, self.goal, self.round_end = "startup", 2.885, 0, 0.0, 0
        self.rounds, self.phase, self.phase_at, self.pause_end, self.running = 0, 0, 0.0, 0.0, False
        self.notes = deque()                                     # what was known when each packet left
        super().__init__(line, window)
    def fill(self):                                              # no heap: one packet after the other
        if not self.running:
            self.running = True
            self.tick()
    def tick(self):
        if len(self.under_way) < int(self.window):
            self.notes.append((self.sent + 1, self.done, self.line.now))
            self.send()
        pace = self.MARGIN * self.gain * (self.best or 10 / self.line.trip)
        self.line.at(self.line.now + 1 / pace, self.tick)
    def news(self, number, lost):                                # a lost packet changes nothing (version 1)
        now, self.heard = self.line.now, self.line.now
        while self.notes[0][0] < number:
            self.notes.popleft()
        _, done_then, then = self.notes.popleft()
        new_round = number > self.round_end
        if new_round:
            self.round_end, self.rounds = self.sent, self.rounds + 1
        rate = (self.done - done_then) / (now - then)            # bells in this round trip / its length
        while self.rates and (self.rates[-1][1] <= rate):
            self.rates.pop()
        self.rates.append((self.rounds, rate))
        while self.rates[0][0] < self.rounds - 10:               # the best of ten rounds
            self.rates.popleft()
        self.best = self.rates[0][1]
        expired = now - self.least_at > 250 * self.line.trip     # 10 s on the home line, 42 minutes at the mill
        if self.trip <= self.least or expired:                   # the shortest round trip of that time
            self.least, self.least_at = self.trip, now
        self.steer(now, new_round, expired)
        fit = self.best * self.least                             # what the line holds without a queue
        self.window = 4 if self.state == "look" else max(4, 2.885 * fit if self.state == "startup" else 2 * fit)
        self.log.append((now, len(self.under_way), self.trip))
    def steer(self, now, new_round, expired):
        fit = self.best * self.least
        if self.state == "startup" and new_round:                # three rounds without 25 % more: the line is full
            self.flat = 0 if self.best > self.goal * 1.25 else self.flat + 1
            self.goal = max(self.goal, self.best) if self.flat == 0 else self.goal
            if self.flat >= 3:
                self.state, self.gain = "drain", 1 / 2.885
        elif self.state == "drain" and len(self.under_way) <= fit:
            self.state, self.phase, self.phase_at = "cruise", 2, now
        elif self.state == "look" and now >= self.pause_end:
            self.state, self.phase, self.phase_at, self.least_at = "cruise", 2, now, now
        elif self.state == "cruise":
            if expired:                                          # stand almost still for 0.2 s (5 trips) and look
                self.state, self.gain, self.pause_end = "look", 1, now + 5 * self.line.trip + self.least
                return
            if now - self.phase_at > self.least:
                self.phase, self.phase_at = (self.phase + 1) % 8, now
            self.gain = self.GAINS[self.phase]

if __name__ == "__main__":
    line = Line(**HOME)
    esteban = Bbr(line)
    line.run(120)
    print("    time   under way   round trip")
    for t, under_way, trip in show(esteban, (0.1, 0.2, 0.4, 0.6, 1, 5, 10.3, 60, 74.2, 75), 1000):
        print(f"{t:6} s {under_way:11.0f} {trip:9.0f} ms")
    trips = [trip for _, _, trip in esteban.log]
    print(f"measured: {esteban.best * 1448 * 8 / 1e6:.1f} Mbit/s and {esteban.least * 1000:.0f} ms, "
          f"so {esteban.best * esteban.least:.0f} packets fit")
    print(f"{line.dropped:,} lost, {esteban.done * 1448 * 8 / 120 / 1e6:.1f} Mbit/s, "
          f"round trip {1000 * sum(trips) / len(trips):.0f} ms on average")
```

```text
$ python3 step4.py
    time   under way   round trip
   0.1 s          27        40 ms
   0.2 s         150        40 ms
   0.4 s         469       116 ms
   0.6 s         469       116 ms
     1 s         190        42 ms
     5 s         161        40 ms
  10.3 s         187        43 ms
    60 s         177        45 ms
  74.2 s           3        40 ms
    75 s         160        40 ms
measured: 47.3 Mbit/s and 40 ms, so 163 packets fit
0 lost, 46.7 Mbit/s, round trip 41 ms on average
```

At 10.3 s he's in the middle of a push. At 74.2 s there are 3 packets under way: for ten seconds no round trip had been as short as his best, so he stands almost still and looks. That happens only once in these two minutes, because an empty simulated line gives the same 40 ms again and again. On a real one the times vary, and he looks more often.

**Step 5: two at one line.** Any two of them, with a queue of your choice.

```python
# Step 5: two senders share one line. Who gets how much?
# Run: python3 step5.py cubic bbr 650        (first sender, second sender, places in the queue)
import sys
from step1 import Line, HOME
from step2 import Reno
from step3 import Cubic
from step4 import Bbr

class Faraway(Cubic):
    way = 0.200                                                  # the same rules, but 200 ms instead of 40

KINDS = {"reno": Reno, "cubic": Cubic, "bbr": Bbr, "faraway": Faraway}

def share(kinds, room, seconds=180, warm=60):           # the first minute isn't counted: shares need time
    line = Line(**{**HOME, "room": room})
    senders = [kind(line) for kind in kinds]
    line.run(warm)
    before = [s.done for s in senders]
    line.run(warm + seconds)
    speeds = [(s.done - b) * 1448 * 8 / seconds / 1e6 for s, b in zip(senders, before)]
    return speeds, line, senders

def jain(speeds):                                                # 1 = all equal, 1/n = one has everything
    return sum(speeds) ** 2 / (len(speeds) * sum(x * x for x in speeds))

if __name__ == "__main__":
    if len(sys.argv) != 4 or not set(sys.argv[1:3]) <= set(KINDS) or not sys.argv[3].isdecimal():
        sys.exit("python3 step5.py cubic bbr 650     senders: " + ", ".join(KINDS))
    a, b, room = sys.argv[1], sys.argv[2], int(sys.argv[3])
    speeds, line, senders = share([KINDS[a], KINDS[b]], room)
    print(f"{a} {speeds[0]:.1f}, {b} {speeds[1]:.1f} Mbit/s, Jain's index {jain(speeds):.2f}, {line.dropped:,} lost")
```

```text
$ python3 step5.py reno bbr 650
reno 23.3, bbr 23.6 Mbit/s, Jain's index 1.00, 980 lost
```

```text
$ python3 step5.py reno bbr 41
reno 2.1, bbr 44.8 Mbit/s, Jain's index 0.55, 19,690 lost
```

These are the two pictures of Figure 5: half for each in the long queue, and one of twenty for Carmen in the short one. Each run takes up to half a minute, because the first minute of the line isn't counted and the next three are.

**Step 6, break it: October 1986.** Take the rule away. Each sender always has 20 packets waiting for an answer, and sends one again if it hasn't come after 60 ms.

The program is [step6.py](./build/step6.py). It's the sender of step 1 with one new habit:

```python
def copy(self, number):
    if number not in self.useful:                            # no bell for it yet
        line = self.line
        line.at(line.now + line.trip - line.serve, line.arrive, self, number)
        line.at(line.now + self.PATIENCE, self.copy, number) # and once more in 60 ms
```

```text
$ python3 step6.py impatient
senders   line is busy   useful work   packets waiting   lost
      1             12%        12%              1          0
      5             61%        61%              1          0
     10            100%        50%            238          0
     20            100%        37%            650     35,197
     40            100%        51%            650    105,752
     80            100%        51%            650    239,352
```

From 10 senders on the line is busy all the time, and half of what it carries or more is copies. Above 20 most packets are thrown away before the line, so more of those that pass are new ones. That's why the useful share rises again to one half. It never gets back to where five senders were. With `python3 step6.py carmen` the same line has the same number of senders and one rule more. The useful work is 98 % with one sender and never less than that, and with 80 it's 100 %.

The page's other programs are `formulas.py`, `graphs.py`, `starts.py` and `wire.py`, and `build/slow.py` prints the slow motion.

<a id="by-35"></a>
## `BY-35` Exercises
<!-- Build Your Own |  | Four questions with answers that run -->
**1. A café.** Its line has 20 Mbit/s, the empty round trip is 30 ms, and the queue holds 500 packets. How many packets fill the way? How late is an answer when somebody's CUBIC has filled the queue?

<details><summary>Answer</summary>

20 Mbit/s × 0.030 s = 75,000 bytes, and 75,000 / 1,538 = 48.8 packets. The queue is ten times as long as the way. A packet takes 1,538 × 8 / 20,000,000 = 0.615 ms, so 500 of them take 308 ms. Together with the 30 ms an answer needs up to 338 ms. A call becomes hard work at that.

</details>

**2. Two teeth.** In Figure 10 CUBIC has short and long teeth. Compute K for a loss at 813 packets, once with Wmax = 813 and once with 85 % of it. How long is the long tooth?

<details><summary>Answer</summary>

The window after the cut is 0.7 × 813 = 569.

With Wmax = 813: K is the third root of 244 / 0.4 = 610, so 8.5 s. The queue overflows a little before that, because the curve is almost at the top already after 6 s.

With 0.85 × 813 = 691: K is the third root of 122 / 0.4 = 305, so 6.7 s. That's only the way to the flat part. The curve is symmetric, so it needs another 6.7 s from 691 up to 813. The long tooth takes 13.4 s. The program has 13.6.

</details>

**3. The red ribbon.** Let the line mark packets as soon as more than 40 are waiting, and let Carmen treat a mark like a loss. What happens to speed, round trip and losses?

<details><summary>Answer</summary>

[answer3.py](./build/answer3.py) needs two small changes: a `Line` that notes the number of each packet that finds more than 40 waiting, and a Reno that treats such a number like a missing one.

```text
$ python3 answer3.py
Line      46.9 Mbit/s, round trip  154 ms,  815 lost,   2 cuts
Marking   41.6 Mbit/s, round trip   42 ms,    0 lost,  14 cuts
```

No packet is lost, and the round trip falls to a quarter. But the speed falls too, by 11 %. A queue that's kept at 40 packets is empty for a while after each halving: 163 + 40 = 203 become 101, and the way needs 163. That's why DCTCP cuts less deeply ([NS-20](#ns-20)).

</details>

**4. Six against one.** Your neighbor's download opens six connections, yours opens one. All use CUBIC. What does each of you get, and what does Jain's index say?

<details><summary>Answer</summary>

[answer4.py](./build/answer4.py) puts seven CUBICs on the line with `share` from step 5 and adds up the first six.

```text
$ python3 answer4.py
six connections 39.4 Mbit/s, one connection 7.6, so 84% go to the first download
Jain's index between the seven connections 0.99, between the two people 0.69
```

Between the connections it's almost perfectly fair. Between the two people it isn't. The index depends on whom you count.

</details>

# Reference
For looking up.

<a id="rf-36"></a>
## `RF-36` What People Get Wrong
<!-- Reference |  | Eight sentences that sound right -->
| Often said | What's true |
|---|---|
| "The network tells the sender how fast it may go." | It says nothing. Losses, delays and, where both sides agreed, one mark are all that a sender ever learns |
| "Slow start is slow." | It doubles per round trip. What's slow is only its beginning |
| "More bandwidth makes the download faster." | Not if losses hold it down. In the formulas of [LR-16](#lr-16) the bandwidth doesn't appear |
| "Lost packets mean a bad network." | Reno and CUBIC cause losses on purpose, to find the limit. Bad are losses while the queue is empty |
| "A larger queue prevents losses." | It delays them, and the news of them. Meanwhile everybody waits longer |
| "BBR is faster than CUBIC." | On a clean line both fill it. BBR wins with chance losses and in short queues, and gets a little less in deep ones next to CUBIC |
| "BBR ignores loss." | Version 1 nearly does. Versions 2 and 3 have a limit of about 2 % per round trip |
| "The window protects the receiver." | That's the other one. The receive window protects the receiver, the congestion window the network |

<a id="rf-37"></a>
## `RF-37` Formulas
<!-- Reference |  | All sums of the page in one place -->
| Quantity | Formula | Here |
|---|---|---|
| Packets that fill the way | speed × empty round trip / 1,538 bytes | 162.5 and 16,255 |
| Round trip with a queue | window × time per packet, once the way is full | 325 × 246 µs = 80 ms |
| Rounds of slow start | log₂(packets that fill the way / 10) | 11 |
| Reno's way back | half the window, in round trips | 8,128 × 0.2 s = 27 min |
| CUBIC's curve | 0.4 × (t − K)³ + Wmax | 15,373 after 10 s |
| CUBIC's K | ∛(0.3 × Wmax / 0.4) | 23.0 s |
| Reno's window under loss | √(1.5 / p) | 38.7 at 0.1 % |
| CUBIC's window under loss | ⁴√(1.233 × (round trip / p)³) | 56.05 |
| BBR's limit | 2 × highest rate × shortest round trip | 325 packets |
| Jain's index | (sum)² / (n × sum of squares) | 0.93 for 30 and 17 |

<a id="rf-38"></a>
## `RF-38` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | V. Jacobson, M. Karels, "Congestion Avoidance and Control", 1988, slightly revised version [link](https://ee.lbl.gov/papers/congavoid.pdf) | `read` |
| <a id="r2"></a>2 | M. Allman, V. Paxson, E. Blanton, RFC 5681, "TCP Congestion Control", 2009, sections 3.1 and 3.2 [link](https://www.rfc-editor.org/rfc/rfc5681.txt) | `read` |
| <a id="r3"></a>3 | J. Chu and others, RFC 6928, "Increasing TCP's Initial Window", 2013 [link](https://www.rfc-editor.org/rfc/rfc6928.txt) | `read` |
| <a id="r4"></a>4 | L. Xu and others, RFC 9438, "CUBIC for Fast and Long-Distance Networks", 2023 [link](https://www.rfc-editor.org/rfc/rfc9438.txt) | `read` |
| <a id="r5"></a>5 | Linux 7.4, `net/ipv4/tcp_cubic.c` [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/net/ipv4/tcp_cubic.c) | `read` |
| <a id="r6"></a>6 | N. Cardwell and others, "BBR: Congestion-Based Congestion Control", ACM Queue, 2016 [link](https://queue.acm.org/detail.cfm?id=3022184) | `read` |
| <a id="r7"></a>7 | Linux 7.4, `net/ipv4/tcp_bbr.c` [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/net/ipv4/tcp_bbr.c) | `read` |
| <a id="r8"></a>8 | N. Cardwell and others, "BBR Congestion Control", draft-ietf-ccwg-bbr-07, November 2026 [link](https://www.ietf.org/archive/id/draft-ietf-ccwg-bbr-07.txt) | `read` |
| <a id="r9"></a>9 | Google, "TCP BBR v3 Release", README of the branch v3 [link](https://raw.githubusercontent.com/google/bbr/v3/README.md) | `read` |
| <a id="r10"></a>10 | N. Cardwell and others, "BBRv3: Algorithm Bug Fixes and Public Internet Deployment", slides, IETF 117, July 2023 [link](https://datatracker.ietf.org/meeting/117/materials/slides-117-ccwg-bbrv3-algorithm-bug-fixes-and-public-internet-deployment-00) | `read` |
| <a id="r11"></a>11 | Linux 7.4, `Documentation/networking/ip-sysctl.rst` [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/Documentation/networking/ip-sysctl.rst) | `read` |
| <a id="r12"></a>12 | P. Balasubramanian, Y. Huang, M. Olson, RFC 9406, "HyStart++: Modified Slow Start for TCP", 2023 [link](https://www.rfc-editor.org/rfc/rfc9406.txt) | `read` |
| <a id="r13"></a>13 | Linux 7.4, `net/ipv4/tcp_input.c`, `tcp_update_pacing_rate` [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/net/ipv4/tcp_input.c) | `read` |
| <a id="r14"></a>14 | K. Ramakrishnan, S. Floyd, D. Black, RFC 3168, "The Addition of Explicit Congestion Notification (ECN) to IP", 2001 [link](https://www.rfc-editor.org/rfc/rfc3168.txt) | `read` |
| <a id="r15"></a>15 | S. Bensley and others, RFC 8257, "Data Center TCP (DCTCP)", 2017 [link](https://www.rfc-editor.org/rfc/rfc8257.txt) | `read` |
| <a id="r16"></a>16 | K. De Schepper, B. Briscoe, RFC 9331, the ECN protocol for L4S, January 2023 [link](https://www.rfc-editor.org/rfc/rfc9331.txt) | `read` `exp` |
| <a id="r17"></a>17 | Linux 7.4, `net/sched/sch_dualpi2.c` [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/net/sched/sch_dualpi2.c) | `read` |
| <a id="r18"></a>18 | Linux 7.4, `net/ipv4/Kconfig` [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/net/ipv4/Kconfig) | `read` |
| <a id="r19"></a>19 | iproute2, `misc/ss.c` [link](https://raw.githubusercontent.com/iproute2/iproute2/dd6815bf8b7754c2199c7fd40186f7daa7ebbd2c/misc/ss.c) | `read` |
| <a id="r20"></a>20 | E. Dumazet, "tcp_cubic: better follow cubic curve after idle period", Linux, September 9, 2015 [link](https://github.com/torvalds/linux/commit/30927520dbae297182990bb21d08762bcc35ce1d.patch) | `read` |
| <a id="r21"></a>21 | ESnet, "Packet Loss", as of January 2025 [link](https://fasterdata.es.net/network-tuning/tcp-issues-explained/packet-loss/) | `read` |
| <a id="r22"></a>22 | E. Dart and others, "The Science DMZ: A Network Design Pattern for Data-Intensive Science", SC13, 2013 [link](https://www.es.net/assets/pubs_presos/sc13sciDMZ-final.pdf) | `read` |
| <a id="r23"></a>23 | A. Ivanov, "Evaluating BBRv2 on the Dropbox Edge Network", December 17, 2019 [link](https://dropbox.tech/infrastructure/evaluating-bbrv2-on-the-dropbox-edge-network) | `read` |
| <a id="r24"></a>24 | D. Zeynali and others, "Promises and Potential of BBRv3", PAM 2024 [link](https://balakrishnanc.github.io/papers/zeynali-pam2024.pdf) | `read` |
| <a id="r25"></a>25 | "BBR's Sharing Behavior with CUBIC and Reno", IFIP Networking 2025 [link](https://arxiv.org/pdf/2505.07741) | `read` |
| <a id="r26"></a>26 | M. Hock, R. Bless, M. Zitterbart, "Experimental Evaluation of BBR Congestion Control", ICNP 2017 [link](https://doc.tm.kit.edu/2017-kit-icnp-bbr-authors-copy.pdf) | `read` |
| <a id="r27"></a>27 | R. Ware and others, "Modeling BBR's Interactions with Loss-Based Congestion Control", IMC 2019 [link](https://www.justinesherry.com/papers/ware-imc2019.pdf) | `read` |
| <a id="r28"></a>28 | Linux 7.4, `net/ipv4/tcp_output.c`, `tcp_cwnd_restart` [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/net/ipv4/tcp_output.c) | `read` |
| <a id="r29"></a>29 | K. Nichols, V. Jacobson and others, RFC 8289, "Controlled Delay Active Queue Management", January 2018 [link](https://www.rfc-editor.org/rfc/rfc8289.txt) | `read` `exp` |
| <a id="r30"></a>30 | T. Hoeiland-Joergensen and others, RFC 8290, "The Flow Queue CoDel Packet Scheduler and Active Queue Management Algorithm", January 2018 [link](https://www.rfc-editor.org/rfc/rfc8290.txt) | `read` `exp` |
| <a id="r31"></a>31 | K. De Schepper, B. Briscoe, G. White, RFC 9332, "Dual-Queue Coupled Active Queue Management (AQM) for L4S", January 2023 [link](https://www.rfc-editor.org/rfc/rfc9332.txt) | `read` `exp` |
| <a id="r32"></a>32 | Linux 7.4, `net/ipv4/tcp_input.c` [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/net/ipv4/tcp_input.c) | `read` |
| <a id="r33"></a>33 | Linux manual page ip-route(8), `initcwnd`, opened on December 31, 2026 [link](https://man7.org/linux/man-pages/man8/ip-route.8.html) | `read` |
