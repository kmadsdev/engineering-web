<!-- AD-08.13 | deep | M -->
# Clock Skew & NTP
`AD-08.13` [Distributed Systems](../../README.md) › Theory › Time & Order · about 71 minutes

Every computer has a clock of its own, and no two of them agree. This page shows how far apart they get, how a computer sets its clock by asking another one over a network, and why the answer is never quite right. It matters wherever two machines write a time on something and a third one compares: a shopping cart, a computer's diary of events (its log), the proof of identity that a website shows (its certificate). After this page you can compute a clock's error from four numbers, say how large the rest of the error can be, build a small time server, and set the alarm that would have saved a customer's coupon.

The surprise comes early: a clock that nobody checks reports an error of zero, all night long, while it drifts away.

**Needs**: [Bandwidth, Latency, Jitter & Packet Loss](../../../networking/network-models/bandwidth-latency-jitter-packet-loss/README.md). **Leads to**: [Monotonic vs Wall Clocks](../monotonic-vs-wall-clocks/README.md), [Bounded Clock Uncertainty (TrueTime)](../bounded-clock-uncertainty/README.md), [Last-Write-Wins](../../conflict-handling/last-write-wins/README.md), [Hybrid Logical Clocks](../hybrid-logical-clocks/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 12 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Two Wills</a></td><td>How the wrong will wins although everybody follows the rules</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Four Times on a Note</a></td><td>How Greta learns how wrong her clock is without a watch</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Fourteen Days Without Jonas</a></td><td>Why the note in the book says zero while the clock runs away</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Tower to Server</a></td><td>What a shopping cart has to do with a will</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 20 minutes</td></tr>
    <!-- Setting a Clock -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Setting a Clock</h3>
    <h8>Ask, compute, correct</h8></td>
    <td nowrap><code>EX-05</code></td><td><a href="#ex-05">Four Timestamps, Offset & Delay</a></td><td>How two subtractions tell a client how wrong it is</td></tr>
    <tr><td nowrap><code>EX-06</code></td><td><a href="#ex-06">Drift & Poll Interval</a></td><td>How far a clock runs away between two questions</td></tr>
    <tr><td nowrap><code>EX-07</code></td><td><a href="#ex-07">Slewing & Stepping</a></td><td>Turn the hand, or let the clock run faster</td></tr>
    <tr><td nowrap><code>EX-08</code></td><td><a href="#ex-08">chrony Configuration</a></td><td>Seven lines that keep a Linux server right</td></tr>
    <tr><td nowrap><code>EX-09</code></td><td><a href="#ex-09">Choosing a Time Service</a></td><td>Whom to ask, and what each choice gets you</td></tr>
    <!-- Order -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Order</h3>
    <h8>What the time is used for</h8></td>
    <td nowrap><code>OR-10</code></td><td><a href="#or-10">Timestamp Order & Last Write Wins</a></td><td>After how many hours the coupon is lost</td></tr>
    <tr><td nowrap><code>OR-11</code></td><td><a href="#or-11">Safe Uses of Wall Time</a></td><td>Which jobs survive a clock that's 50 ms wrong, and which don't</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 28 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>From the last answer to the correction</h8></td>
    <td nowrap><code>SM-12</code></td><td><a href="#sm-12">Night Without an Answer</a></td><td>What server B knows at each moment, and what it doesn't</td></tr>
    <tr><td nowrap><code>SM-13</code></td><td><a href="#sm-13">Error Bound & Asymmetry</a></td><td>Why half the delay is the best bound that anybody can give</td></tr>
    <tr><td nowrap><code>SM-14</code></td><td><a href="#sm-14">NTP Packet Bytes</a></td><td>The 48 bytes that Jonas's note has become</td></tr>
    <tr><td nowrap><code>SM-15</code></td><td><a href="#sm-15">Source Selection (Falsetickers)</a></td><td>How a client finds the liar without knowing the time</td></tr>
    <!-- Clocks & Operation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Clocks & Operation</h3>
    <h8>From quartz to alarm</h8></td>
    <td nowrap><code>OS-16</code></td><td><a href="#os-16">Crystal, Kernel & Virtual Machine Clocks</a></td><td>Where the time in a server comes from, and why it drifts</td></tr>
    <tr><td nowrap><code>OS-17</code></td><td><a href="#os-17">PTP & Hardware Timestamps</a></td><td>How to get from a tenth of a millisecond to below a microsecond</td></tr>
    <tr><td nowrap><code>OS-18</code></td><td><a href="#os-18">Offset Monitoring (chronyc)</a></td><td>Which line of chronyc deserves an alarm</td></tr>
    <tr><td nowrap><code>OS-19</code></td><td><a href="#os-19">Leap Seconds & Smearing</a></td><td>Why some days have had 86,401 seconds, and why that ends in 2027</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three clocks that were wrong</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Linux Leap Second Load, 2012</a></td><td>One missing call, and servers all over the net run hot</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Cloudflare's DNS, 2017</a></td><td>How a measurement of minus one second stopped a name server</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">USNO's Year 2000, 2012</a></td><td>What happens when the station itself is twelve years wrong</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five steps</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Time Server on a Laptop</a></td><td>From two clocks that disagree to four servers that vote</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It</a></td><td>Take away the honest servers one by one</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Four questions, from a sum to a cure</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Eleven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Formulas</a></td><td>Eight sums, each with this page's numbers</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Glossary</a></td><td>The words of this page, with their picture</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Two villages, two clocks and two wills. No computer needed.

<a id="id-01"></a>
## `ID-01` Two Wills
<!-- The Idea | A scene | How the wrong will wins although everybody follows the rules -->
Two villages lie on a hill, one above the other, six minutes apart on foot. Each has a tower with a clock. Nobody owns a watch, so whatever the tower shows is the time.

![A brick church with a tall clock tower between trees. The clock on the tower has Roman numerals](./figures/tower-clock.jpg)
*Figure 1: For everybody who lives below it, this clock is the time. Nobody can see from the street whether it's right. Photo: Acroterion, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Town_Clock_Church_Cumberland_MD1.jpg). Scaled down.*

Old Emil has a house to leave. One morning he goes to the notary of the upper village and makes his will: the house goes to his niece Klara. The notary looks at the tower and writes the time on the paper: 10:00.

On the way out Emil changes his mind. He walks down the hill, and six minutes later he signs a new will at the notary of the lower village: the house goes to his neighbor Nora. This notary looks at their own tower, and writes: 9:56.

![Three pictures. At 10:00 in the upper village Emil leaves the house to Klara. Six minutes later the lower clock shows 9:56, and he leaves it to Nora. In court the judge compares 10:00 with 9:56 and gives the house to Klara](./figures/wills.svg)
*Figure 2: Two honest notaries, one sensible rule, and the wrong heir.*

A year later the two papers lie before a judge. The rule is simple and old: **the later will counts**. 10:00 is later than 9:56, so Klara gets the house. Emil's last wish goes into the bin, and nobody in the room has made a mistake.

The lower clock was ten minutes slow. If it had been three minutes slow, the second will would have said 10:03, and all would have been well. The harm begins when the clocks are further apart than the two events.

<a id="id-02"></a>
## `ID-02` Four Times on a Note
<!-- The Idea |  | How Greta learns how wrong her clock is without a watch -->
Greta looks after the lower clock. She'd like to set it right, but how? The right time hangs at the railway station, up the hill, where it comes in over the telegraph. She can't see that clock from her tower. And nobody can carry the time down to her, because nobody has a watch.

So she sends Jonas with a pencil. He writes down four times:

![Four pictures. Jonas leaves when Greta's clock shows 2:00. He arrives when the station clock shows 2:19 and turns round at 2:20. He is back when Greta's clock shows 2:13. The note now has four times](./figures/walk.svg)
*Figure 3: Two times from her clock, two from the other. No one ever saw both clocks at once.*

Greta reads the note. By her own clock Jonas was away for 13 minutes, from 2:00 to 2:13. One of them he spent at the station. So he walked for 12 minutes, there and back.

If both ways took the same time, that's 6 minutes each. Then he arrived at the station when her own clock showed 2:06. The station showed 2:19. **So her clock is 13 minutes slow.**

That's clever, and it's not quite right. The way up took nine minutes, and the way down only three. In truth the clock is ten minutes slow. Greta can't see this from the note, which only knows that the whole walk took 12 minutes. But she can say how wrong she might be:

- If all 12 minutes were spent on the way up, the clock would be 19 minutes slow.
- If all 12 were spent on the way down, it would be 7 minutes slow.

![A line of minutes. The truth can lie anywhere between 7 and 19. Greta's result, 13, is in the middle. The truth, 10, is inside too](./figures/span.svg)
*Figure 4: Greta doesn't get one number. She gets a middle and a width: 13, give or take 6. Six is half of the walk.*

This is the whole secret, and also its limit. As long as the station's clock is right, **the walk can never add an error larger than half of the time on the road.** So a quick walk is worth more than a slow one. When Jonas stops for a chat on the way, the walk takes half an hour, and the note is worth little. Greta sends him several times and believes the quickest walk.

<a id="id-03"></a>
## `ID-03` Fourteen Days Without Jonas
<!-- The Idea |  | Why the note in the book says zero while the clock runs away -->
How did the clock get ten minutes wrong at all? No clock keeps perfect time. This one loses about 43 seconds a day. That's nothing, as long as Jonas walks every day. Then he fell ill.

![Three pictures. On day 0 Greta's book says wrong by 0, and in truth it is 0. On day 7 the book still says 0, and in truth it is 5 minutes. On day 14 the book says 0, and in truth it is 10 minutes](./figures/book.svg)
*Figure 5: The entry in the book doesn't get wrong. It gets old.*

Greta's book says "wrong by 0", because that was the result of the last walk. Two weeks later it still says so. It would be easy to look at that zero and be content. The number that should worry her is another one: **the last walk was 14 days ago**. With every day the clock may have gone a little further, in a direction that nobody knows.

![The works of an old church clock in an iron frame, with brass wheels, two drums with wire rope and a small white dial](./figures/clockwork.jpg)
*Figure 6: The works of an old church clock in Brunswick. The large drums hold the ropes of the weights that drive it. How fast it runs is set by a pendulum, and a slightly shorter pendulum swings a little faster. Photo: TeWeBs, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:BS_Church_Clock_Weule.JPG). Scaled down.*

Now Jonas is well, he has walked, and the note says 13 minutes. Greta can correct the clock in two ways:

- **Move the hand.** It's done in a second. But 13 minutes are missing from this day, and if the clock had been fast, she would have to turn it back, and some minutes would come twice. Two papers could then carry the same time, or the wrong order again.
- **Let it run a little faster.** She raises the weight on the pendulum by a finger's width, and the clock gains half a minute an hour. After 26 hours it has gained the 13 minutes. No minute is missing, and none comes twice. But for most of these hours the clock is still wrong.

![Three pictures. Moving the hand forward leaves out 13 minutes. Moving it back shows 13 minutes twice. Running half a minute faster in each hour for 26 hours gains 13 minutes, and none is missing or comes twice](./figures/cure.svg)
*Figure 7: Two quick ways that tear a hole into the day or fold it over, and a slow way that does neither.*

And then it's right? Not quite. It was 10 minutes slow and has gained 13. So it was right for a moment after 20 hours, ran past the truth, and now it's 3 minutes fast. That's much better than before. But when Jonas walks again, over the same hill, the note will say "wrong by 0". The walk that made the mistake can't discover it.

One more thing can go wrong: the station's clock itself. If Jonas asks only there, Greta believes whatever it shows. So once in a while he asks at three other places too. If three clocks agree and one says midnight, she knows whom to ignore.

<a id="id-04"></a>
## `ID-04` From Tower to Server
<!-- The Idea |  | What a shopping cart has to do with a will -->
A web shop runs on many computers. You put milk into your cart on your phone, and one computer of the shop, server A, writes down the change and the time. A moment later you add a coupon on your laptop. This request happens to reach another computer, server B. Its clock is a bit slow. The shop's rule is the judge's rule: the newest time counts. So the coupon disappears.

![A phone sends milk to server A, whose clock is a tiny bit ahead. A laptop sends a coupon to server B, whose clock is 50 thousandths of a second slow. A stamps 12:00:00.000, B stamps 11:59:59.980, and cart 42 keeps the newest stamp](./figures/system.svg)
*Figure 8: The milk is the first will, the coupon is the second. Server B is the lower village.*

The distances are smaller. Here the second change comes 30 thousandths of a second after the first, and the slow clock is 50 thousandths behind. Two scales are at work. A minute between the two wills is 5 thousandths of a second between the two changes. And everything about Jonas's illness goes 24 times as fast: a day without Jonas is an hour without an answer.

| Word | In the villages | In plain words |
|---|---|---|
| **Timestamp** | the time on a will | the time that a computer writes on something |
| **Offset** | ten minutes slow | how far a clock is from the right time |
| **Drift** | 43 seconds a day | how fast the offset grows when nobody helps |
| **Time server** | the station's clock | a computer that others ask for the time |
| **NTP** | Jonas and his note | the rules for asking a time server over a network (Network Time Protocol) |
| **Delay** | 12 minutes on the road | how long question and answer were on the way |
| **Error bound** | give or take 6 | how wrong the result can be at most |

**Where the picture stops being true.** A real Jonas would notice that he climbed, and could tell Greta. A message in a network doesn't notice whether its way was slow. And Jonas could simply have carried a watch: a woman in London made a living that way, as you'll see in a moment. A message can't carry a running clock. The walk is also much shorter in a computer, compared with the error: the clock is 50 thousandths of a second off, and the whole trip takes less than one.

**Where you've met it.** Your phone sets its clock by itself, and your laptop too. Two photos from two phones sort themselves in the wrong order. A website suddenly calls itself unsafe, because your laptop believes that it's 2019. And from 1892 until about 1940 Ruth Belville went to the observatory in Greenwich once a week, set a pocket watch by its clock and carried it through London. Her 30 to 40 customers paid to look at it. [[9]](#r9)

**In one breath**: every clock runs a little wrong, so computers keep asking a better clock for the time. The answer is always a bit old when it arrives, so they allow for half of the time it was on the road. That half, plus whatever the better clock itself is wrong, is the most they can be off just after asking. If nobody asks for a while, the clock drifts away without a sign, and whoever sorts things by time then puts them into the wrong order.

How does a computer do this a thousand times a day, and how close does it get?

# Level 2: How it works
The villages have become a shop with many servers. Emil's two wills are now two changes of shopping cart 42.

These words come up all the time from here on:

- A **server** is a computer that answers other computers over a network. A **client** is the one that asks. Towards its time server, server B is the client.
- **ms** is a millisecond, a thousandth of a second. **µs** is a microsecond, a thousandth of that. **ns**, a nanosecond, is a thousandth of a µs.
- **ppm** means parts per million. A clock that's off by 1 ppm gains or loses 1 µs in every second.
- **UTC** is the world's common time, without time zones. **Unix time** is how most computers count it: seconds since the start of 1970.
- **Offset** is how far a clock is, at one moment, from the time that it's compared with: the right time, or a time server's. It's measured in seconds.
- **Skew** is the same distance between any two clocks, such as server A's and server B's. In daily speech people mix the two words.
- **Drift** is how fast an offset changes when nobody corrects the clock. It's a speed, so it's measured in ppm and not in seconds.
- **Jitter** is how much the measured offsets scatter from one question to the next, although the clock hardly moved. NTP's standard takes the best of the latest offsets, squares its difference to each of the others, takes the mean and then the square root. [[1]](#r1)
- A **database** is a program that keeps the shop's data, such as cart 42, on disk and answers other programs' questions about it. Many shops run several copies of it on several machines, so that one may fail.
- **Linux** is the operating system that most servers run, as laptops run Windows or macOS.
- A **firewall** is a program or box that lets some messages through and drops others. NTP's messages travel by **UDP**, a way to send single packets without a receipt, to **port** 123, the number of the door behind which a time server listens.
- A **daemon** is a program that runs in the background all the time. `chronyd` and `ntpd` are the two well-known ones that keep a clock right. The first belongs to a package called **chrony**.
- A **stratum** is a step on the ladder of time servers. Stratum 0 are the sources themselves: atomic clocks, and satellites that carry some. A computer that's wired to one is stratum 1. Whoever asks a stratum 1 server over the network is stratum 2, and so on up to 15. In a message the number 16 means "I have no time myself", and a 0 means that no time is sent at all. [[1]](#r1)

![Atomic clocks and satellites at the top, stratum 0. Below them time servers 1 and 2, stratum 1. Below them North, East and South, stratum 2. At the bottom server A and server B, stratum 3](./figures/strata.svg)
*Figure 9: The station gets its time from the telegraph, and Greta from the station. Here it has four steps. The stratum counts steps, it says nothing about quality.*

B asks three time servers. The shop calls them North, East and South. This is what happens on B, all day long:

1. **Ask.** `chronyd` sends a small message to North, East and South, by default every 64 to 1,024 seconds. [[3]](#r3)
2. **Compute.** From each answer it gets an offset and a delay, as Greta did from her four times.
3. **Choose.** It throws out servers that can't be right, and prefers those with a short way.
4. **Correct.** It lets the clock of the operating system run a little faster or slower until the offset is gone.
5. **Learn.** It notes how fast the clock drifts by itself, and corrects that all the time, also when no answers come.

## Reference clocks
The shop is invented. These values hold on the whole page:

| Parameter | Value | Origin |
|---|---|---|
| Server A | 0.1 ms ahead of the right time | set |
| Server B, untouched | its clock loses 20 ppm = 1.728 s a day | set, calc |
| Server B, after chrony has learned this | 1 ppm is left = 86.4 ms a day, 50.4 ms in 14 hours | set, calc |
| B's last answer | at 22:00, then a firewall rule stops them. 14 hours pass until noon | set |
| Two changes of cart 42 | milk through A, and 30 ms later the coupon through B | set |
| One question | 0.45 ms there, 0.05 ms in the server, 0.15 ms back = 0.60 ms on the road | set |
| Time server North | stratum 2, up to 1.5 ms wrong itself | set, taken apart in [Error Bound](#sm-13) |
| Questions | every 64 s | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="ex-05"></a>
## `EX-05` Four Timestamps, Offset & Delay
<!-- Setting a Clock | Ask, compute, correct | How two subtractions tell a client how wrong it is -->
Jonas's note has four lines, and so has every NTP exchange. The four times are called T1 to T4. T1 and T4 are read from the client's clock, T2 and T3 from the server's.

![Server B sends its question at 0 ms. It reaches North at 0.45 ms. North answers at 0.50 ms with T2 and T3, and the answer is back at 0.65 ms](./figures/exchange.svg)
*Figure 10: The way there takes three times as long as the way back. B only knows the sum, 0.60 ms.*

At noon B's clock is 50.4 ms behind. To keep the numbers short, we count from the moment when B's clock reads T1:

| | Whose clock | Reading | Jonas |
|---|---|---:|---|
| T1, question leaves | B | 0.000 ms | 2:00 |
| T2, question arrives | North | 50.850 ms = 50.4 + 0.45 | 2:19 |
| T3, answer leaves | North | 50.900 ms | 2:20 |
| T4, answer arrives | B | 0.650 ms | 2:13 |

```
delay  = (T4 - T1) - (T3 - T2)        = 0.650 - 0.050            =  0.600 ms
offset = ((T2 - T1) + (T3 - T4)) / 2  = (50.850 + 50.250) / 2    = 50.550 ms
```

The delay is the time that B waited, less the time that North took to answer. The offset is the mean of two views: on the way there, the server seems 50.850 ahead, because the travel time is added. On the way back it seems 50.250 ahead, because the travel time is taken off. In the mean the two travel times cancel, **if they are equal**. [[1]](#r1)

A positive offset means that the client is behind. (Look twice at other tools: `chronyc` prints the same result with the opposite sign, because there a positive number means that the local clock is ahead. [[4]](#r4))

Here the two ways aren't equal, so B gets 50.550 and not 50.400. The error is 0.150 ms, half of the difference between 0.45 and 0.15. And it can't be more than half of the delay, 0.300 ms. For Jonas the same sum gives (19 + 7) / 2 = 13 minutes, an error of 3 and a bound of 6.

<a id="ex-06"></a>
## `EX-06` Drift & Poll Interval
<!-- Setting a Clock |  | How far a clock runs away between two questions -->
Between two of Jonas's walks the clock is on its own. How far it gets depends on two things: how badly it runs, and how long nobody asks.

```text
$ python3 slew.py
...
drift       in 64 s     in 14 h      in a day
  0.1 ppm   0.0064 ms       5.0 ms       8.6 ms
    1 ppm   0.0640 ms      50.4 ms      86.4 ms
   20 ppm   1.2800 ms    1008.0 ms    1728.0 ms
  200 ppm  12.8000 ms   10080.0 ms   17280.0 ms

battery clock (32,768 Hz, turnover 25 C, -0.04 ppm per C squared)
  5 C  -16.0 ppm  -1.38 s a day
 25 C    0.0 ppm   0.00 s a day
 45 C  -16.0 ppm  -1.38 s a day
```

The first table is the one to remember. A fresh clock with 20 ppm loses 1.3 ms between two questions and 1.7 seconds in a day. The daemon notices that the offset grows by the same amount each time, and from then on it corrects the speed of the clock, not only its reading. What's left is 1 ppm or less, because temperature and age keep changing the speed. `chronyd` writes the learned speed into a file, the **drift file**, so that it's known again after a restart.

So B, with its 1 ppm, is 0.064 ms off after 64 seconds, which is nothing, and 50.4 ms after 14 hours, which is a lost coupon. The row with 0.1 ppm is a clock that has learned well and stays at the same temperature. The row with 200 ppm is what Google's database Spanner assumed as the worst case in its paper of 2012, on purpose with a wide margin. [[25]](#r25) The second table is about the small clock that runs on a battery while a server is off. What it is, and why heat and cold make it slow, stands in [Crystal, Kernel & Virtual Machine Clocks](#os-16).

Why not ask every second, then? Each question costs a message, and the answer is no better than half the way there and back. Asking 64 times as often doesn't make 0.3 ms smaller. So `chronyd` starts with 64 seconds and goes up to 1,024 while the clock behaves. [[3]](#r3)

<a id="ex-07"></a>
## `EX-07` Slewing & Stepping
<!-- Setting a Clock |  | Turn the hand, or let the clock run faster -->
Greta had two ways to correct her clock, and so has a daemon. To **step** is to move the hand. To **slew** is to let the clock run a little faster or slower until it's right.

| | Step | Slew |
|---|---|---|
| Done after | one instruction | seconds to hours |
| Time goes back? | yes, if the clock was ahead | never |
| Good for | a machine that has just started, before any program looks at the clock | everything after that |
| What it breaks | programs that subtract two times get a negative or a huge result | durations are off by the slewing speed, for as long as it lasts |

How long does it take to slew? It depends on how much faster the clock may run. Two programs, two answers:

```text
$ python3 slew.py
off by       at 500 ppm (ntpd)   at 83,333 ppm (chrony)
   50.55 ms        101.1 s                 0.61 s
  200.00 ms        400.0 s                 2.40 s
1,000.00 ms      2,000.0 s                12.00 s

...
```

By hand: `ntpd` may add 500 µs to each second, so 50.55 ms take 50,550 / 500 = 101.1 seconds. `chronyd` may add up to 83,333 µs, one twelfth, so 0.61 seconds. [[3]](#r3) These are the shortest possible times. `chronyd` goes slower for small corrections, so as not to disturb the clock more than needed.

When do they step?

- **`ntpd`** slews below 128 ms. An offset that's larger, and stays larger for 300 seconds, is stepped. With the option `-x` this limit is 600 seconds instead of 128 ms, so the last two rows of its column only happen with `-x`. Beyond 1,000 seconds it gives up and exits, unless it was told to accept the first correction. [[6]](#r6)
- **`chronyd`** doesn't step unless its configuration allows it. The line `makestep 1.0 3`, which many ready-made configurations have, allows it: above one second, and only in the first three updates after the start. [[3]](#r3)

**What should a program use to measure how long something took?** Never the time of day, because a step may fall between the two readings. Every system has a second clock for this, the **monotonic clock**, which nobody can set. It only counts up, from some point such as the last start of the machine.

| The question | The clock | In a program |
|---|---|---|
| When did it happen? | wall clock, can jump | Linux `CLOCK_REALTIME`, Python `time.time()`, Java `System.currentTimeMillis()` |
| How long did it take? When is the time limit over? | monotonic clock, never jumps | Linux `CLOCK_MONOTONIC`, Python `time.monotonic()`, Java `System.nanoTime()`, Go `time.Since(start)` |
| The same, and the machine may have been asleep | monotonic clock that counts sleep too | Linux `CLOCK_BOOTTIME` |

Two limits. Slewing reaches the monotonic clock too: Linux protects it from jumps, but not from changes of its speed. [[29]](#r29) While `ntpd` slews at 500 ppm, a measured second is wrong by 0.5 ms, and at `chronyd`'s full speed by 83 ms. And its reading means nothing on another machine, so it can't put the changes of A and B in order. More about it stands in [Monotonic vs Wall Clocks](../monotonic-vs-wall-clocks/README.md).

<a id="ex-08"></a>
## `EX-08` chrony Configuration
<!-- Setting a Clock |  | Seven lines that keep a Linux server right -->
Most of what this level says is configured in one small file, `/etc/chrony.conf`, or `/etc/chrony/chrony.conf` on Debian and Ubuntu:

```
server north.example.net iburst
server east.example.net  iburst
server south.example.net iburst
server west.example.net  iburst
driftfile /var/lib/chrony/drift
makestep 1.0 3
minsources 2
```

| Line | What it does |
|---|---|
| `server NAME iburst` | asks this server. `iburst` sends the first few questions quickly, so that the clock is right soon after the start |
| four servers | one may lie and one may be down, see [Source Selection](#sm-15) |
| `driftfile` | keeps the learned speed. Without it, B starts again with its raw 20 ppm |
| `makestep 1.0 3` | may move the hand only during the first three updates |
| `minsources 2` | doesn't touch the clock unless two servers can be used. The default is 1 [[3]](#r3) |

The shop's servers know only the first three names. West is the fourth, which the advice in [Source Selection](#sm-15) asks for.

Two accidents happen with this file:

- **`minsources` cuts both ways.** With a 4 there instead of the 2, one server that's down is enough to stop all corrections, and the clock drifts like B's. If you copy these lines into a cloud and keep only the provider's one server, take `minsources 2` out, or the clock is never corrected at all.
- **`makestep 1.0 -1`** removes the limit of three updates, so a clock can jump in the middle of a working day, under a running database. Azure's manual advises it all the same, [[14]](#r14) because a virtual machine can be paused and then be many seconds behind. Without it, `chronyd` needs 28 / 0.0833 = 336 seconds for a gap of 28. Choose by what hurts more: a jump, or minutes with the wrong time.

A Linux machine may run neither `chronyd` nor `ntpd`, but **`systemd-timesyncd`**, a small time program that belongs to the system's own service manager. It speaks SNTP, a simple form of NTP that leaves out the comparing of servers. It asks one server, and goes to the next only if that one doesn't answer or if its time may be wrong by more than 5 seconds by its own numbers (its *root distance*, see [Error Bound](#sm-13)). By default it asks every 32 to 2,048 seconds. It never compares several servers, and it steps when an offset is large. [[30]](#r30)[[31]](#r31) That's enough for a laptop. A server whose timestamps decide something needs `chronyd`.

The cost is small. A question and an answer are 76 bytes each with their network headers (48 + 8 for UDP + 20 for IP, **calc**). 10,000 servers that ask 4 time servers every 64 seconds make 625 questions a second, or 48 KB/s in each direction. What costs is the attention: a rule in a firewall that blocks UDP port 123 shows no error anywhere.

<a id="ex-09"></a>
## `EX-09` Choosing a Time Service
<!-- Setting a Clock |  | Whom to ask, and what each choice gets you -->
Whom should B ask? Greta would say: the nearest clock that somebody else looks after. A short way makes a small bound.

| Choice | Error to expect | Take it when |
|---|---|---|
| Public servers over the internet | a few ms, **typ**. The bound is half the way plus what the server itself may be wrong: 31.2 ms for one far server that we asked, 6.4 for a near one, see [Packet Bytes](#sm-14) | laptops, small sites |
| The cloud provider's time service, on or near the machine itself | well below 1 ms, **typ**. An example in Google's manual shows 0.014 ms, with a bound of 0.257 [[32]](#r32) | everything that runs in that cloud |
| Own stratum 1 servers with satellite receivers | a few hundred µs for machines on the same fast local network that ask at least every 1,024 seconds, and a few tens of µs for the stratum 1 server itself. So says NTP's standard of 2010 [[1]](#r1) | own data centers, or if you can't depend on others |
| PTP (Precision Time Protocol), a relative of NTP with help from the network cards | below 1 µs, see [PTP](#os-17) | trading, measuring, databases that wait for clock errors |

Which program? Meta replaced `ntpd` by `chronyd` and showed the change on one server's graph: the offset had moved within ±1.5 ms, and afterwards it stayed in the range of microseconds, with an estimated error in the hundreds of microseconds. [[16]](#r16) `chronyd` is the better choice on a server today. `ntpd` stays where it runs already, or where a receiver needs one of its drivers.

One word first. A few times in the past a day got an extra second, a **leap second**. Some time services show it as a jump, a step of one second. Others **smear** it: they make every second of that day a tiny bit longer, until the extra one is used up.

In a cloud, these are the lines for `chrony.conf` from the providers' manuals, read in December 2026:

| Where | The line | On a day with a leap second |
|---|---|---|
| AWS, every machine | `server 169.254.169.123 prefer iburst minpoll 4 maxpoll 4` [[33]](#r33) | smeared: spread over 24 hours [[19]](#r19)[[21]](#r21) |
| AWS, on supported machines started for precise time | `refclock PHC /dev/ptp_ena poll 0 delay 0.000010 prefer` [[33]](#r33) | **not smeared** [[21]](#r21) |
| Google Cloud | `server metadata.google.internal iburst` [[32]](#r32) | smeared: spread over 24 hours [[32]](#r32) |
| Azure, Linux | `refclock PHC /dev/ptp_hyperv poll 3 dpoll -2 offset 0 stratum 2` [[14]](#r14) | the manual doesn't say |

The two `server` lines ask over the network, as everywhere on this page. The two `refclock` lines read a clock that's attached to the machine, here one that the hardware or the machine below offers as a file in `/dev`. PHC stands for PTP hardware clock. The numbers behind it say how often to read it and how much to trust it. They come from the provider, so copy them as they are. If the file isn't there, `chronyd` has nothing to read, so look first with `ls -l /dev/ptp*`. On AWS it takes a Linux machine, the driver of its network card (ENA) in version 2.10.0 or later with this clock switched on, and a placement group for precise time, which is a setting at the start of the machine. Some machine types in a few regions have the clock without such a group. [[33]](#r33) `minpoll 4 maxpoll 4` means a question every 2⁴ = 16 seconds. (Google prints its line for `ntpd`. chrony has the same directive.)

**Don't mix smeared and plain sources**, so not a cloud's own service and `pool.ntp.org`. Google and Amazon both warn against it. [[32]](#r32)[[21]](#r21) The table shows that even one provider can have both kinds: with both AWS lines in one file, the two sources disagree on the day of a leap second. The reason stands in [Leap Seconds & Smearing](#os-19). This turns the advice "take four servers" around: inside a cloud you ask one service, and trust the provider to do the voting behind it.

<a id="or-10"></a>
## `OR-10` Timestamp Order & Last Write Wins
<!-- Order | What the time is used for | After how many hours the coupon is lost -->
Now the judge. Many databases keep several copies of the data, and when two copies disagree, the change with the newest timestamp counts. This rule is called **last write wins**. Apache Cassandra works this way, with stamps in microseconds. If a request brings no timestamp, the database server that takes it uses its own clock. [[7]](#r7) But the common driver for Java, the library that programs use to talk to it, adds one by default, from the clock of the machine on which the program runs. [[36]](#r36) In the shop these are servers A and B. So find out first *whose* clock decides, and watch that one.

Cart 42 at noon, without an answer from any time server for a while. The laptop has already loaded the cart with the milk in it, and then saves the whole cart with milk and coupon:

```text
$ python3 cart42.py
hours without  error of B  B's bound  stamp of milk    stamp of coupon  the cart keeps
an answer           in ms      in ms  (server A)       (server B)
            0         0.0        1.8  12:00:00.000100  12:00:00.030000  milk and coupon
            4       -14.4       17.6  12:00:00.000100  12:00:00.015600  milk and coupon
            8       -28.8       33.5  12:00:00.000100  12:00:00.001200  milk and coupon
            9       -32.4       37.4  12:00:00.000100  11:59:59.997600  milk, the coupon is gone
           14       -50.4       57.2  12:00:00.000100  11:59:59.979600  milk, the coupon is gone
           24       -86.4       96.8  12:00:00.000100  11:59:59.943600  milk, the coupon is gone

the order turns after (30.0 - 0.1) ms / 1 ppm = 8.31 h
the bound passes 5 ms after (5 - 1.8) ms / 1.1 ppm = 48 min
```

Read the row with 14 hours. The coupon was saved 30 ms *after* the milk. B stamps it 11:59:59.979600, and A had stamped the milk 12:00:00.000100. The database compares, and drops the newer cart. There's no error message, because for the database everything is in order: it got an old change late, and ignored it.

By hand: the coupon loses when B is behind by more than 30 − 0.1 = 29.9 ms. (A is 0.1 ms ahead, which makes it a little worse.) At 1 µs a second that takes 29,900 seconds = 8.31 hours. In the villages the same sum gives 6 minutes / 43 seconds a day = 8.4 days.

What helps, best first:

1. **Don't let the clock decide.** The laptop says which version of the cart it changed, and the database refuses if there's a newer one. This is the same as writing on the second will "this replaces will number 1". See [Optimistic vs Pessimistic Locking](../../../data-storage/isolation-locking/optimistic-vs-pessimistic-locking/README.md).
2. **Never stamp older than what you've seen.** The laptop sends the milk's timestamp along, and B takes at least one more than that. This is the idea of [Hybrid Logical Clocks](../hybrid-logical-clocks/README.md), and [Exercise 4](#by-25) builds it. It only helps if the second change knows about the first. And B must refuse a stamp that lies far in the future, or one broken laptop makes every later change of this cart look old.
3. **Better clocks.** They make it rarer. With an error of 0.1 ms, two changes that are 0.05 ms apart still get the wrong order.

<a id="or-11"></a>
## `OR-11` Safe Uses of Wall Time
<!-- Order |  | Which jobs survive a clock that's 50 ms wrong, and which don't -->
A clock that's 50 ms off isn't bad. It depends on what it's asked. The rule: **compare the error with the smallest difference that matters.**

| Use | Smallest difference that matters | B, 50 ms off | A clock that's 12 years off |
|---|---|---|---|
| Date on an invoice | a day | fine, except in the 50 ms around midnight | wrong |
| Certificate that's valid for weeks | hours | fine | every secure connection fails |
| Login token that's valid for 5 minutes | seconds | fine | all expired, or valid for ever |
| Log lines from two servers side by side | less than a ms | the answer appears before the question | useless |
| Entry in a cache for 60 s | a second | fine | throws all away, or keeps it for years |
| Lock that ends after 10 s | see below | fine with a margin, dangerous without | two owners |
| Which of two changes is newer | as close as they can come | **wrong** | wrong |

Two rows need a word. A lock gives one program the sole right to do something. If it ends by itself after some time, it's called a [lease](../../coordination-services/leases/README.md). Wrong clocks can't break it if each side measures only *how long* with its own monotonic clock, and the holder stops a bit earlier, because the two clocks run at slightly different speeds. A program that's paused after its last look at the clock still can, see [Crystal, Kernel & Virtual Machine Clocks](#os-16). If the two compare *times of day*, the skew counts in full. And some databases are built to know their clocks' error. CockroachDB assumes at most 500 ms between any two nodes, and a node stops itself when it finds that it's off by 80 % of that, 400 ms, against at least half of the others. [[8]](#r8) B with its 50 ms would stay in, and rightly: there the database waits or tries again when two times are too close, and doesn't guess.

What does the last night look like from the inside, and why did no alarm ring?

# Level 3: Under the hood
The night of server B in slow motion, and then every part of it down to the byte and the crystal. The programs here are `chronyd` 4.9 and Linux 6.18.

More values, which only this level needs:

| Parameter | Value | Origin |
|---|---|---|
| Crystal and counter | 25 MHz, multiplied by 120 to a counter of 3 GHz | set |
| North's root delay and root dispersion | 2.0 ms and 0.5 ms: its own way to stratum 1 and what its error may have grown to | set |
| `skew` that B's `chronyd` has estimated | 0.1 ppm | set |
| `maxclockerror` | 1 ppm, the default | [[3]](#r3) |
| Largest bound that the shop accepts | 5 ms | set |

<a id="sm-12"></a>
## `SM-12` Night Without an Answer
<!-- Slow Motion | From the last answer to the correction | What server B knows at each moment, and what it doesn't -->
Greta's book says zero for fourteen days. Here the same thing happens to server B in fourteen hours. The picture shows three numbers inside B. The first is the truth, which B can't see. The other two are what B could tell you.

![Slow motion in ten steps. Server B's true error grows from 0 to 50.4 ms while its last offset stays at 0 and its bound grows to 57.2 ms. Milk is stamped by A and the coupon by B gets an older stamp. Then one exchange with North measures 50.550 ms, and B corrects itself](./figures/night.svg)
*Figure 11: The last offset stays at 0.0 until the first answer comes. Only the bound tells that something is wrong. Values computed by cart42.py, offsets.py and slew.py.*

| Moment | What happens | B's true error | B's bound | B's last offset |
|---|---|---:|---:|---:|
| 22:00 | last answer, then the firewall rule | 0.0 ms | 1.8 ms | 0.0 |
| 22:48 | the bound passes the shop's 5 ms | −2.9 | 5.0 | 0.0 |
| 06:18 | the order of two changes 30 ms apart can turn | −29.9 | 34.7 | 0.0 |
| 12:00:00.000 | milk through A, stamp 12:00:00.000100 | −50.4 | 57.2 | 0.0 |
| 12:00:00.030 | coupon through B, stamp 11:59:59.979600, dropped | −50.4 | 57.2 | 0.0 |
| rule removed, + 0.000 ms | B asks, T1 = 0.000 | −50.4 | 57.2 | 0.0 |
| + 0.450 ms | question arrives, T2 = 50.850 | −50.4 | 57.2 | 0.0 |
| + 0.500 ms | answer leaves, T3 = 50.900 | −50.4 | 57.2 | 0.0 |
| + 0.650 ms | T4 = 0.650, offset 50.550, delay 0.600 | −50.4 | 50.550 ± 1.8 | 50.550 |
| + 0.61 s | caught up at the full speed of 8.3 % | +0.15 | 1.8 | 0.000 at the next exchange |

We let the rule disappear a few seconds after noon, so the error is still 50.4 ms. B asks all its servers at once, and with `minsources 2` it moves the clock only when a second one can be used too. `chronyd` then combines what they say. To keep the sums short, the picture follows North's answer alone. In the last row B is 0.15 ms ahead of the right time, so its true offset is −0.150. The next exchange over the same way adds the same error of +0.150 and measures −0.150 + 0.150 = 0.000 ms (**calc**). **The error that comes from an uneven way is invisible from the inside.**

![B's bound rises from 1.8 to 57.2 ms in 14 hours, B's error from 0 to 50.4 ms. The last offset is a flat line at 0. After 48 minutes the bound passes 5 ms, after 8.31 hours the error passes 29.9 ms](./figures/bound.svg)
*Figure 12: The two dots are 7.5 hours apart. That's the time an alarm on the bound gives you, and an alarm on the offset never rings. Computed by cart42.py.*

<a id="sm-13"></a>
## `SM-13` Error Bound & Asymmetry
<!-- Slow Motion |  | Why half the delay is the best bound that anybody can give -->
Greta's "give or take 6" has a short proof. Call the true offset θ, the way there *out* and the way back *back*:

```
T2 = T1 + θ + out                    T4 = T3 - θ + back
offset = ((T2 - T1) + (T3 - T4)) / 2 = θ + (out - back) / 2
delay  = (T4 - T1) - (T3 - T2)       = out + back
```

So the error is (out − back) / 2. Neither way can take less than nothing, so |out − back| is at most out + back. **The error is at most delay / 2**, as long as North's own clock is right. The proof also assumes that both clocks run at the same speed during the exchange. With 20 ppm between them, 0.65 ms make a difference of 13 ns, so that's fair.

Can a cleverer program do better? Not from these four numbers. Take a second world in which B is 50.55 ms behind and both ways take 0.30 ms. There the four times are 0.000, 50.850, 50.900 and 0.650, exactly the same. B can't know in which of the two worlds it lives.

The program puts numbers on it. In the first part it's the formula, in the second 100,000 rounds with random queues, on average 0.2 ms in each direction:

```text
$ python3 offsets.py
  out   back   offset   delay   error  (out-back)/2   bound
 0.30   0.30   50.400   0.600   0.000         0.000   0.300
 0.45   0.15   50.550   0.600   0.150         0.150   0.300
 0.15   0.45   50.250   0.600  -0.150        -0.150   0.300
 0.60   0.00   50.700   0.600   0.300         0.300   0.300
 0.45   2.15   49.550   2.600  -0.850        -0.850   1.300

100,000 rounds of 8 exchanges, errors outside the bound: 0
error in ms           median     p99
one exchange          0.069   0.458
same, by formula      0.069   0.461
shortest delay of 8   0.020   0.106
```

- **The first row is luck.** Equal ways give no error at all, whatever the delay is.
- **The last row of the first part looks bad and isn't dangerous.** The answer waited 2 ms in a queue. The result is wrong by 0.85 ms, but the delay of 2.6 ms says so.
- **The shortest delay of eight is the one to believe.** Its typical error is less than a third, 0.020 against 0.069 ms. NTP's standard sorts the last eight answers of a server in this way, by delay, and Greta believes the quickest walk. [[1]](#r1)

![300 exchanges as dots. The error is small on the left, where the delay is short, and spreads to both sides on the right. No dot lies outside the two lines at plus and minus half the delay](./figures/wedge.svg)
*Figure 13: A wedge. A short delay leaves no room for a large error. 300 simulated exchanges, from offsets.py.*

The bound has a second part. North isn't perfect either. Every time server sends two numbers along: its **root delay**, the sum of the ways up to stratum 1, and its **root dispersion**, what may have been added by drift and reading errors since then. Together they make the **root distance**: [[1]](#r1)

```
root distance = (own delay + root delay) / 2 + root dispersion = (0.6 + 2.0) / 2 + 0.5 = 1.8 ms
```

And it grows with time, because the clock drifts. `chronyd` adds, for each second since the last answer, the sum of its estimated skew, the remaining frequency error and `maxclockerror`. [[5]](#r5) For B that's 0.1 + 0 + 1 = 1.1 ppm. After 14 hours: 1.8 + 50,400 s × 1.1 µs/s = 1.8 + 55.4 = 57.2 ms. The true error, 50.4 ms, is inside. If the room had become much hotter and the clock had lost 2 ppm, it wouldn't be: a bound is as good as its assumption. The standard is more careful and adds 15 ppm. [[1]](#r1) With that B's bound would be 758 ms at noon.

<a id="sm-14"></a>
## `SM-14` NTP Packet Bytes
<!-- Slow Motion |  | The 48 bytes that Jonas's note has become -->
Jonas's note is 48 bytes long, in the question and in the answer. They travel in one UDP packet to port 123. This is an answer from Google's public time server and one from Apple's, recorded on December 22, 2026:

```text
$ python3 ntp_client.py
time.google.com: leap 0, version 4, mode 4, stratum 1, precision 2^-20 s, from 'GOOG'
   0  240100ec 00000000 00000005 474f4f47
  16  eed5767e 05204d6b eed5767d fcc01605
  32  eed5767e 05204d6c eed5767e 05204d6e
  T2 - T1 = 32.718 ms, T3 - T4 = -29.474 ms, inside the server 0 us
  offset +1.622 ms, delay 62.192 ms, root delay 0.000 ms, root dispersion 0.076 ms
  root distance 31.172 ms
time.apple.com: leap 0, version 4, mode 4, stratum 1, precision 2^-21 s, from 'GPSs'
   0  240106eb 00000000 000000b6 47505373
  16  eed5767b e115c3e3 eed5767e 0d9524bf
  32  eed5767e 0e94a13b eed5767e 0e95a9c6
  T2 - T1 = 3.898 ms, T3 - T4 = -3.382 ms, inside the server 16 us
  offset +0.258 ms, delay 7.280 ms, root delay 0.000 ms, root dispersion 2.777 ms
  root distance 6.417 ms
```

![The 48 bytes in rows of four. LI 0, version 4, mode 4, stratum 1, poll 0, precision ec. Root delay 0, root dispersion 5, reference GOOG. Then four timestamps of eight bytes: reference, T1, T2 and T3](./figures/packet.svg)
*Figure 14: Google's answer, field by field. T4 isn't in it: the client reads it from its own clock when the packet arrives.*

| Bytes | Field | In Google's answer | Meaning |
|---|---|---|---|
| 0 | leap, version, mode | `24` = 00 100 100 | no leap second today, version 4, mode 4 = server. A client sends mode 3 |
| 1 | stratum | `01` | wired to a source |
| 2 | poll | `00` | the question had 0 here too |
| 3 | precision | `ec` = −20 | the clock is read to 2⁻²⁰ s, about 1 µs |
| 4 to 7 | root delay | `00000000` | in units of 1/65,536 s |
| 8 to 11 | root dispersion | `00000005` | 5 / 65,536 s = 0.076 ms |
| 12 to 15 | reference | `474f4f47` | the letters GOOG. Apple's say GPSs |
| 16 to 23 | reference time | `eed5767e 05204d6b` | when its clock was last set |
| 24 to 31 | origin, T1 | `eed5767d fcc01605` | copied from our question |
| 32 to 39 | receive, T2 | `eed5767e 05204d6c` | our question arrived |
| 40 to 47 | transmit, T3 | `eed5767e 05204d6e` | the answer left |

A timestamp has two halves: 32 bits of seconds since 1900, and 32 bits for the fraction, in steps of 0.23 ns. Work out T2 − T1 by hand: `eed5767e` is one second more than `eed5767d`. The fractions are 0.020024 and 0.987306. So 1 + 0.020024 − 0.987306 = 0.032718 s = 32.718 ms, the number in the output.

- **The two servers disagree by 1.4 ms** (+1.622 and +0.258), and both are honest. Google's answer had 62 ms of road, so it allows 31 ms of error. Apple's had 7 ms and allows 3.6, plus 2.8 of its own dispersion. The nearer server is worth more here.
- **T1 comes back unchanged.** So the client knows which question this answers. A stranger who can't see the question can hardly forge the answer. Somebody on the way can, and against that there's NTS, which lets the client check with a secret key that nobody has changed the packet. But NTS doesn't help against somebody who holds the packets back in one direction. That's Greta's hill, made on purpose: no byte changes, and the clock is off by up to half the delay. A limit for the delay keeps this small, and so do servers that are reached over different ways. [[26]](#r26)
- **32 bits of seconds are full on February 7, 2036.** Then the count starts at 0 again, and a client must know from elsewhere in which era of 136 years it lives. `ntp_client.py` reads a small number, one whose first bit is 0, as a time after 2036.

**And if the answer is wrong, or none comes?** A client that computes with whatever arrives is worse than none. `ntp_client.py broken` starts a server on your own computer that makes ten mistakes, after one good answer:

```text
$ python3 ntp_client.py broken
a good answer               used, offset 0 s
no answer at all            no usable answer within 0.5 s
only 20 bytes               no usable answer within 0.5 s
our question sent back      no usable answer within 0.5 s
another T1, then good       used, offset 0 s
stratum 0, code RATE        it sends no time but the message RATE
leap 3, stratum 16          it has no time itself
T3 is zero                  its T3 is missing or lies before T2
kept it 1 s, it says        it says it kept the question longer than we waited
root dispersion 5 s         by its own word it may be wrong by 1 s or more
12 years back, well-formed  used, offset -378,691,200 s
```

There are three kinds of trouble, and each needs its own reaction:

- **Not an answer to our question**: too short, not from a server, another T1. The client throws it away and goes on waiting, because the real answer may still come. If it stopped here, a stranger could keep it from ever getting the time. After its time limit it says so, and the clock stays as it is.
- **An answer without a usable time.** Leap 3 or stratum 16 means "I have no time myself". Stratum 0 carries four letters instead of a time, a so-called kiss code: `RATE` means "you ask too often", and a client has to slow down. For `DENY` and `RSTR` it must stop asking this server. [[1]](#r1) This program asks once and leaves the rest to you. It also refuses an answer that claims to have kept the question longer than the whole trip took: the delay would be negative, and half of it no bound at all.
- **A wrong time in perfect form.** The last row passes every test, and would set the clock back by twelve years. Nothing in a single answer can show this. For that a client needs other servers, or a limit for what it believes.

<a id="sm-15"></a>
## `SM-15` Source Selection (Falsetickers)
<!-- Slow Motion |  | How a client finds the liar without knowing the time -->
Greta asks at four places. How does she know which one lies, if she doesn't know the time herself? She draws each answer as a span, the offset plus and minus its root distance. An honest server's span contains the truth. So **all honest spans overlap**, and a span that doesn't overlap with the majority belongs to a liar. NTP calls the honest ones truechimers and the others falsetickers.

![Three bars for North, East and South overlap between 49.60 and 52.20 ms. The bar of the liar is far to the left, 12 years behind](./figures/overlap.svg)
*Figure 15: The truth, 50.4, lies where the three spans overlap. The liar is as far off as the servers of [RC-22](#rc-22). From sources.py.*

```text
$ python3 sources.py
1 liar alone     1 of 1 agree on -378691200001.80 to -378691199998.20 ms, thrown out: nobody
1 good, 1 liar   1 of 2 agree: no majority, the clock isn't touched
2 good, 1 liar   2 of 3 agree on 48.75 to 52.20 ms, thrown out: Liar1
3 good, 1 liar   3 of 4 agree on 49.60 to 52.20 ms, thrown out: Liar1
2 good, 2 liars  2 of 4 agree: no majority, the clock isn't touched
3 good, 2 liars  3 of 5 agree on 49.60 to 52.20 ms, thrown out: Liar1, Liar2
1 good, 2 liars  2 of 3 agree on -378691200001.80 to -378691199998.20 ms, thrown out: North
```

The algorithm sorts all beginnings and ends of the spans on one line and walks along it. At a beginning it adds one, at an end it takes one off. The highest count wins, if it's more than half of all servers. [[1]](#r1) (The standard also checks the middle of each span, which this program leaves out.)

- **One server is believed, whatever it says.** That's the first row, and the case in [USNO's Year 2000](#rc-22).
- **Two that disagree leave the clock alone.** It drifts, like B.
- **Two liars that agree beat one honest server.** That's the last row. The algorithm counts votes and knows nothing about truth.

To survive one liar you need three servers. The best practice document of the IETF advises four, so that one may also be down. [[2]](#r2) And they should be different: four servers behind one satellite receiver are one server.

<a id="os-16"></a>
## `OS-16` Crystal, Kernel & Virtual Machine Clocks
<!-- Clocks & Operation | From quartz to alarm | Where the time in a server comes from, and why it drifts -->
Greta's clock has a pendulum. A server has a crystal: a thin slice of quartz that bends when a voltage is applied, and swings at a frequency set by its shape. A counter in the processor counts the swings, and the kernel, the core of the operating system, turns the count into a time.

There are usually two crystals in a server:

| | Battery clock | Main crystal |
|---|---|---|
| Frequency | 32,768 per second, 2¹⁵, so 15 halvings give one second | 25 million per second, multiplied to 3 billion |
| Its job | keeps the date while the power is off | all timekeeping while the machine runs |
| Cut tolerance at 25 °C | ±20 ppm [[10]](#r10) | ±10 to ±50 ppm, by version [[11]](#r11) |
| Temperature | slow when warm *and* when cold: up to −0.04 ppm × (T − 25)² [[10]](#r10) | within ±30 ppm from −20 to +70 °C [[11]](#r11) |
| Aging | ±3 ppm in the first year [[10]](#r10) | up to ±5 or ±1 ppm a year, by version [[11]](#r11) |

By hand for a battery clock at 45 °C: −0.04 × 20² = −16 ppm, times 86,400 s = −1.38 s a day. That's the last row in the output of `slew.py`. The cut alone can do as much: 20 ppm for 30 days are 52 s. So a machine that was off for a month may come back almost a minute wrong, and `makestep` in the first updates is there for that.

From swings to nanoseconds: Linux reads the counter, multiplies the difference since the last update by a factor, shifts, and adds the result to a base. NTP doesn't turn a hand. **It changes the factor by a few millionths.** [[13]](#r13) On Intel processors the kernel learns the frequency of the crystal from the processor itself, by the instruction `CPUID` with the number 0x15. [[12]](#r12)

![A steel tube several meters long lies on a bench full of instruments. At its far end a man kneels at the controls](./figures/cesium.jpg)
*Figure 16: The other end of the ladder. This is NBS-6, an atomic clock of the US National Bureau of Standards, with the physicist David Glaze. A second is defined as 9,192,631,770 swings of the radiation of cesium atoms, which are the same everywhere and don't age. Photo: National Institute of Standards and Technology, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Atomic_Clock039.jpg). Scaled down.*

A **virtual machine** has no crystal. It reads the counter of the machine below it, and it can be stopped without noticing. Microsoft's cloud may pause a machine for up to 30 seconds during maintenance. Its documentation gives an example: a pause of 28 seconds, and afterwards the clock in the machine is 28 seconds behind. [[14]](#r14) That's more than 550 times B's error, and it appears at once. Azure has a service that corrects the clock after such a pause, and `chronyd` can use the host's clock as a source, with the `refclock` line of [Choosing a Time Service](#ex-09). [[14]](#r14) A program can't rule this out by looking at the clock before it does something, because the pause can come right after the look. See [Leases](../../coordination-services/leases/README.md) for what follows from that.

<a id="os-17"></a>
## `OS-17` PTP & Hardware Timestamps
<!-- Clocks & Operation |  | How to get from a tenth of a millisecond to below a microsecond -->
NTP's error is the difference between the two ways, and in a data center most of the way is waiting: in the queues of the kernel, the network card and the switches. The Precision Time Protocol, **PTP**, removes the waiting piece by piece. It's as if Jonas's note were stamped at the garden gate and not at the desk, and each shop on the way wrote down how long he stood in line there.

1. **Stamps in the network card.** The time is taken when the packet passes the plug, not when a program reads its clock. This removes the queues of the kernel.
2. **Transparent clocks.** Each switch measures how long the packet stayed inside, and adds that to a field in the packet. The receiver takes it off. [[15]](#r15)
3. **What stays** is the cable. Light needs about 4.9 ns for a meter of fiber. If one direction is 10 m longer, that's 49 ns, and an error of 24.5 ns (**calc**).

How much the switches matter, Meta has shown: when a single switch on the way didn't correct, the measured offset moved from ±100 ns to −400 µs. The company adds what makes it nasty: such an error can't easily be detected. [[15]](#r15) It's Greta's hill again.

PTP isn't a better NTP for everyone. It needs network cards and switches that support it, and somebody who watches all of them. It pays when a database waits out its clock error before it confirms a write, as in [Bounded Clock Uncertainty (TrueTime)](../bounded-clock-uncertainty/README.md). For the 50 ms of server B it would have done nothing: a firewall rule stops PTP as well.

<a id="os-18"></a>
## `OS-18` Offset Monitoring (chronyc)
<!-- Clocks & Operation |  | Which line of chronyc deserves an alarm -->
`chronyc tracking` prints Greta's book. This is the example of chrony's own documentation: [[4]](#r4)

```
Reference ID    : CB00710F (ntp1.example.net)
Stratum         : 3
Ref time (UTC)  : Fri Jan 27 09:49:17 2017
System time     : 0.000006523 seconds slow of NTP time
Last offset     : -0.000006747 seconds
RMS offset      : 0.000035822 seconds
Frequency       : 3.225 ppm slow
Residual freq   : -0.000 ppm
Skew            : 0.129 ppm
Root delay      : 0.013639022 seconds
Root dispersion : 0.001100737 seconds
Update interval : 64.2 seconds
Leap status     : Normal
```

| Line | What it says | On B at noon |
|---|---|---|
| Ref time | when the last answer was used | **22:00 last night** |
| System time | how much of the last correction is still open | about 0 |
| Last offset | the result of the last exchange. Positive means that the local clock was ahead | about 0 |
| RMS offset | the usual size of the last offsets, over a longer time. It grows when the answers scatter, that is with the jitter | small, and just as old |
| Frequency | how fast the clock would drift without `chronyd` | 20 ppm slow |
| Skew | how uncertain that frequency is. Not the distance between two clocks | 0.1 ppm |
| Root delay | all ways up to stratum 1 | 2.6 ms |
| Root dispersion | what may have been added, and grows until the next answer | **55.9 ms** |

The documentation gives the bound: [[4]](#r4)

```
clock error <= |System time| + Root dispersion + Root delay / 2
example:        0.0065 ms    + 1.1007 ms       + 6.8195 ms      = 7.93 ms
B at noon:      0            + 55.94 ms        + 1.30 ms        = 57.24 ms
```

Look at the example again. "6.5 µs slow" is what people quote from this output. The bound is 7.93 ms, about 1,200 times as much. Both are right: the first is a guess, the second a promise.

Three alarms for a server like B:

1. **The bound**, against the smallest difference that matters to your programs. At 5 ms B's alarm rings after (5 − 1.8) ms / 1.1 ppm = 2,909 s = 48 minutes, seven and a half hours before the first coupon can get lost.
2. **The age of the last answer.** `chronyc sources` shows it as `LastRx`, and next to it `Reach`, the last eight questions as bits, written as an octal number. 377 means that all eight were answered. At one question every 64 s it falls to 0 after 512 s, about 9 minutes. At 1,024 s it takes 2.3 hours.
3. **A view from outside.** Let another machine ask B for its time. This finds what B can't know about itself.

What none of them sees: a way that's always longer in one direction, and a majority of servers that are wrong together.

<a id="os-19"></a>
## `OS-19` Leap Seconds & Smearing
<!-- Clocks & Operation |  | Why some days have had 86,401 seconds, and why that ends in 2027 -->
Sometimes the station itself moves the hand. The earth turns a little unevenly, and since 1972 UTC has been kept close to it: now and then a day got one more second, called 23:59:60. That happened 27 times, the last time at the end of 2016. (UTC started 1972 with 10 seconds of distance to the atomic clocks' own count, and today it's 37. [[37]](#r37)) None will come at the end of December 2026. [[18]](#r18)

Unix time has no number for this second, because it counts 86,400 seconds in every day. So Linux steps back by one second when 23:59:60 begins, and shows the second before it twice: [[20]](#r20)

```text
$ python3 leap.py
real time      UTC    Unix time of the server
   0.0 s  23:59:58.0   1,483,228,798.0
   0.5 s  23:59:58.5   1,483,228,798.5
   1.0 s  23:59:59.0   1,483,228,799.0
   1.5 s  23:59:59.5   1,483,228,799.5
   2.0 s  23:59:60.0   1,483,228,799.0   shown for the second time
   2.5 s  23:59:60.5   1,483,228,799.5   shown for the second time
   3.0 s  00:00:00.0   1,483,228,800.0
   3.5 s  00:00:00.5   1,483,228,800.5
   4.0 s  00:00:01.0   1,483,228,801.0
   4.5 s  00:00:01.5   1,483,228,801.5

query of 6 ms across the step: end - start = -994 ms
smeared over 24 h: each second is longer by 11.6 us

clock on the wall   smeared clock minus stepping clock
12:00                 +0.00 s
18:00                 -0.25 s
just before 00:00     -0.50 s
just after 00:00      +0.50 s
06:00                 +0.25 s
12:00                 +0.00 s
two smeared and two plain servers, each +-1.8 ms, stop overlapping 311 s after 12:00
```

![Unix time rises to 0, falls back by one second and rises again. A query that starts just before the step ends 994 ms before it began](./figures/leap.svg)
*Figure 17: A query of 6 ms across the step. By this clock it took minus 994 ms. Computed by leap.py.*

The other way is to spread the second: a **smear**. Google's and Amazon's time services make each second between noon and noon longer by 1 / 86,400, which is 11.6 µs. [[19]](#r19) [[21]](#r21) The length and the place are a choice, and others have chosen differently (see below). No second comes twice, but at midnight these clocks are half a second away from the others, first behind them and then ahead:

```text
$ python3 leap.py
...

clock on the wall   smeared clock minus stepping clock
12:00                 +0.00 s
18:00                 -0.25 s
just before 00:00     -0.50 s
just after 00:00      +0.50 s
06:00                 +0.25 s
12:00                 +0.00 s
two smeared and two plain servers, each +-1.8 ms, stop overlapping 311 s after 12:00
```

![The distance between a smeared and a stepping clock over 24 hours. It falls from 0 at noon to minus 0.5 seconds at midnight, jumps to plus 0.5, and goes back to 0 at the next noon](./figures/smear.svg)
*Figure 18: A clock with this smear is wrong for 24 hours, and never by more than half a second. The other one is right all the time, except that it shows one second twice. Computed by leap.py.*

By hand: at 18:00 a quarter of the smear is over, so 0.25 s. Mixing the two kinds is a trap. In June 2015 some clients had two smeared and two plain sources, saw two against two, and couldn't choose. [[2]](#r2) That's the row "2 good, 2 liars", although nobody lied. With a bound of ±1.8 ms the spans part after only 311 seconds, 3.6 ms / 11.57 µs per second.

**Two different smears don't mix either.** Google's list also names one that begins at midnight and takes 2,000 seconds, used by Bloomberg. [[19]](#r19) At its start it's a full second ahead of UTC, and half a second ahead of Google's (1.0 − 0.5, **calc**). So half a second is the most only for a smear with the leap second in its middle. The IETF's advice: all servers that a client asks have the same smear, or none has one. [[2]](#r2)

| Who | What its time does on that day |
|---|---|
| Google's public servers and Google Cloud | linear smear from noon to noon UTC. Before that it took 20 hours [[19]](#r19)[[32]](#r32) |
| Amazon, over NTP (`169.254.169.123`, `time.aws.com`) | the same smear as Google [[19]](#r19)[[21]](#r21) |
| Amazon, the PTP clock in the machine | no smear, the leap second is added as in UTC [[21]](#r21) |
| Azure | its manual only says that external servers can help to treat leap seconds "in a special way" [[34]](#r34) |
| Many servers in `pool.ntp.org` | a step, says Google, and can't predict it [[32]](#r32) |

**It ends on May 20, 2027.** The General Conference on Weights and Measures, the assembly of the states that keep the meter and the second together, decided this in 2026 in its Resolution 5. From that day UTC runs on without steps, and may differ from the turning of the earth by up to an hour. The decision before it had said "in, or before, 2035", and many manuals still do. One reason for the hurry: the earth has been turning faster, and a *negative* leap second, a day that lacks 23:59:59, was given a chance of 30 % by 2035. There has never been one, so no program has been through it. [[17]](#r17) Unless one is still announced for the few months before that day, the second of 2016 was the last.

<a id="rc-20"></a>
## `RC-20` Linux Leap Second Load, 2012
<!-- Real Cases | Three clocks that were wrong | One missing call, and servers all over the net run hot -->
**What people saw.** At the end of June 30, 2012, UTC got a leap second. After it, Linux servers in many places showed load spikes: they were busy without having work. [[22]](#r22)

**What happened inside.** Linux keeps the time in one place and the alarm clocks of programs in another. These timers, called hrtimers, hold a copy of the distance to the wall clock. When the leap second came, the kernel moved the wall clock back by one second and didn't tell the timers.

| Step | Wall clock | What the timers believe |
|---|---|---|
| before | 23:59:59.9 | the same |
| the leap second | goes back by 1 s | still the old distance, so they are 1 s ahead |
| a program says "wake me in 0.1 s", by the wall clock | | the moment has already passed: it's woken at once |
| the program goes back to sleep | | woken at once again, and so on |

**The cause.** A missing call of a function named `clock_was_set()` in the code for the leap second. It had been there, and was removed in 2007. The leap second at the end of 2008 was the last one before 2012, so the code hardly ever ran. [[22]](#r22)

**What was changed.** The patch of July 10, 2012 puts the call back. It names the workaround that people had found by then: set the clock to the time that it already shows, `date -s "$(date)"`. Setting the clock makes the missing call. [[23]](#r23) The report has a typing error there, `$ data`.

In the villages: the hand on the tower was moved back, and nobody told the man who rings the bell. He keeps ringing for a moment that has already gone by.

<a id="rc-21"></a>
## `RC-21` Cloudflare's DNS, 2017
<!-- Real Cases |  | How a measurement of minus one second stopped a name server -->
**What people saw.** At midnight UTC on January 1, 2017, some websites that use Cloudflare could no longer be found by name. At the peak about 0.2 % of the DNS queries to Cloudflare were affected, and less than 1 % of the HTTP requests got an error. [[24]](#r24)

**What happened inside.** Cloudflare's DNS server, RRDNS, asks other name servers for some customers and remembers how fast each of them answers. It took the time before the question and after the answer and subtracted. Across the leap second the result was negative, as in Figure 17. After a few such values the smoothed answer time was negative too. RRDNS used it to pick a server by lot, with Go's function `rand.Int63n()`. This function stops the program with a panic if its argument isn't positive. RRDNS caught the panic, but the query had failed.

| UTC | |
|---|---|
| 00:00 | impact starts |
| 00:10 | engineers are called |
| 00:34 | the issue is confirmed |
| 01:23 | the fix is in the most affected data center |
| 02:50 | it's in most of the affected data centers |
| 06:45 | impact ends |

**The cause**, in the words of the report: "the belief that time cannot go backwards". Go had no way at the time to read a clock that nobody sets.

**What was changed.** The code stops recording a negative time, and forgets what it knew about this server. Today Go's `time.Now()` carries a second reading from a clock that never goes back, and subtracting two such times uses it. [[27]](#r27) This half of the story belongs to [Monotonic vs Wall Clocks](../monotonic-vs-wall-clocks/README.md).

In the villages: Jonas leaves at 2:00 and is back at 1:59, because somebody turned the hand meanwhile. Greta wants to draw lots for the next errand, and the number of tickets depends on how long the walks took. Now she'd have to draw from fewer than zero tickets. She can't, and the errand isn't done.

<a id="rc-22"></a>
## `RC-22` USNO's Year 2000, 2012
<!-- Real Cases |  | What happens when the station itself is twelve years wrong -->
**What people saw.** On November 19, 2012, computers in company networks jumped back to the year 2000. In networks run by Microsoft's Active Directory, the directory of all users and machines, whatever needed a login ticket (Kerberos) could fail: the copying between the directory servers, and even opening a file on a file server. [[28]](#r28)

**What happened inside.** The US Naval Observatory runs some of the best-known public time servers. Between 21:07 and 21:59 UTC, for 52 minutes, they answered with the year 2000. That's 4,383 days or 378,691,200 seconds too early.

**The cause** lay in two places. Why the servers sent the wrong year isn't in Microsoft's report, and we found no statement by the observatory. What Microsoft describes is why companies followed. A Windows network takes its time from one server at its root. If that server ran Windows Server 2003, it had no limit for a correction, and took over any time it was given. Newer versions ignore an answer that's more than 48 hours off.

**What was changed.** What each company did isn't public. Microsoft's guide tells administrators to correct the time first and look for failed replication afterwards, to give the root server reliable time sources, and to set a limit such as the 48 hours where there's none. [[28]](#r28)

Two rules of this page would each have been enough. **A majority**: with three other sources, one that says 2000 is thrown out, which is the row "3 good, 1 liar". **A limit**: `ntpd` exits when the offset is larger than 1,000 seconds. [[6]](#r6) `chronyd` has such a limit only if you write it, for example `maxchange 1000 1 2`. [[3]](#r3) The limit has a hole, though. Right after its start a daemon is often allowed to accept anything, so a machine that starts during those 52 minutes needs the majority.

In the villages: the station's clock showed midnight at noon, and the village that asked only there went to bed.

# Build your own
A time server and a client in about 100 lines, with a hill between them. You need Python 3.9 or later and nothing else, and no clock of your computer is changed. Save each program under the name that stands in its `$` line, all in one folder. Then open a terminal, go to this folder with `cd`, and type what stands after the `$`.

<a id="by-23"></a>
## `BY-23` Time Server on a Laptop
<!-- Build Your Own | Five steps | From two clocks that disagree to four servers that vote -->
**Step 1: two clocks and two changes.** No network yet. A clock is the true time plus an error that grows. Save this as `step1.py`:

```python
# Step 1: two towers, two clocks, two wills. Nothing is measured yet.
class Clock:
    def __init__(self, ahead, ppm=0):                 # seconds ahead of the right time, and its drift
        self.ahead, self.ppm = ahead, ppm
    def read(self, true_time):                        # what the clock shows at a moment that nobody sees
        return true_time + self.ahead + true_time * self.ppm / 1e6

upper = Clock(ahead=0.0001)                           # server A, 0.1 ms ahead
lower = Clock(ahead=0, ppm=-1)                        # server B, loses 1 us in each second

for hours in (0, 8, 9, 14):
    now = hours * 3600.0                              # B had the right time at 0
    milk = upper.read(now)
    coupon = lower.read(now + 0.030)                  # 30 ms later, on the other server
    winner = "coupon, the later one" if coupon > milk else "milk, the earlier one"
    print(f"after {hours:2d} h: coupon's stamp minus milk's stamp = {(coupon - milk) * 1000:6.1f} ms, the newest stamp has the {winner}")
```

```text
$ python3 step1.py
after  0 h: coupon's stamp minus milk's stamp =   29.9 ms, the newest stamp has the coupon, the later one
after  8 h: coupon's stamp minus milk's stamp =    1.1 ms, the newest stamp has the coupon, the later one
after  9 h: coupon's stamp minus milk's stamp =   -2.5 ms, the newest stamp has the milk, the earlier one
after 14 h: coupon's stamp minus milk's stamp =  -20.5 ms, the newest stamp has the milk, the earlier one
```

The difference shrinks by 1 µs a second. After 8 hours the coupon is still newer, by 1.1 ms. After 9 hours it isn't.

**Step 2: ask for the time.** `serve` starts a time server in the background, whose clock is one second ahead of your computer's. `ask` sends 48 bytes and computes offset and delay. They are the real fields of NTP, on a port that your computer picks.

```python
# Step 2: a real time server and a real client. 48 bytes there, 48 bytes back.
import socket, struct, threading, time

ERA = 2_208_988_800                                   # seconds from 1900 (NTP) to 1970 (Unix)
FORMAT = "!BBbbII4s8I"                                # 4 single bytes, 3 fields of 4 bytes, 4 times of 8 bytes

def to_ntp(t):   return int(t) + ERA, int(t % 1 * 2**32)
def to_unix(s, f): return s - ERA + f / 2**32

def serve(ahead, up=0.0, there=0.0, down=0.0):        # a server whose clock is `ahead` seconds ahead of this computer
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("127.0.0.1", 0))
    def run():
        while True:
            request, client = sock.recvfrom(512)
            time.sleep(up)                            # the way uphill
            t2 = time.time() + ahead
            time.sleep(there)
            t3 = time.time() + ahead
            origin = struct.unpack(FORMAT, request)[-2:]   # the client's T1 goes back unchanged
            answer = struct.pack(FORMAT, 0x24, 2, 6, -20, 0, 0, b"TOWN", *to_ntp(t2), *origin, *to_ntp(t2), *to_ntp(t3))
            time.sleep(down)                          # the way downhill
            sock.sendto(answer, client)
    threading.Thread(target=run, daemon=True).start()
    return sock.getsockname()[1]                      # the port that the system chose

def ask(port, clock=time.time):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(5)
    sock.connect(("127.0.0.1", port))
    t1 = clock()
    sock.send(struct.pack(FORMAT, 0x23, 0, 0, 0, 0, 0, b"", 0, 0, 0, 0, 0, 0, *to_ntp(t1)))
    fields = struct.unpack(FORMAT, sock.recv(512))
    t4 = clock()
    if fields[9:11] != to_ntp(t1): raise ValueError("this isn't the answer to my question")
    t2, t3 = to_unix(*fields[11:13]), to_unix(*fields[13:15])
    return ((t2 - t1) + (t3 - t4)) / 2, (t4 - t1) - (t3 - t2)     # offset, delay

if __name__ == "__main__":
    offset, delay = ask(serve(ahead=1.0))
    print(f"the client is {offset:.2f} s behind the server")
    print("the way there and back took less than 0.02 s:", delay < 0.02)
```

```text
$ python3 step2.py
the client is 1.00 s behind the server
the way there and back took less than 0.02 s: True
```

**Step 3: the hill.** A minute of Jonas's walk is a tenth of a second here. The server waits 0.9 s before it reads its clock, and 0.3 s before it lets the answer go. New is only the call:

```python
# Step 3: a hill. Nine minutes up, one minute there, three minutes down: here 0.9, 0.1 and 0.3 seconds.
from step2 import ask, serve

if __name__ == "__main__":
    offset, delay = ask(serve(ahead=1.0, up=0.9, there=0.1, down=0.3))
    print(f"measured offset {offset:.1f} s, on the road {delay:.1f} s")
    print(f"so the true offset lies between {offset - delay/2:.1f} and {offset + delay/2:.1f} s. It is 1.0 s")
    print(f"error {offset - 1.0:.1f} s = (0.9 - 0.3) / 2")
```

```text
$ python3 step3.py
measured offset 1.3 s, on the road 1.2 s
so the true offset lies between 0.7 and 1.9 s. It is 1.0 s
error 0.3 s = (0.9 - 0.3) / 2
```

This is Greta's note: 13 minutes measured, 7 to 19 possible, 10 true.

**Step 4: correct it without a jump.** Your own clock in software. It gains half a second in each second, until the measured offset is used up.

```python
# Step 4: Greta corrects her clock. It runs faster for a while, and no second is skipped or shown twice.
import time
from step2 import ask, serve

class Clock:                                          # a clock in software, on top of the computer's own
    def __init__(self):
        self.shown, self.last, self.to_gain = time.time(), time.monotonic(), 0.0
    def now(self):
        tick = time.monotonic()
        passed, self.last = tick - self.last, tick
        extra = min(passed * 0.5, self.to_gain)       # half a second more per second. chrony adds at most 0.083, ntpd 0.0005
        self.to_gain -= extra
        self.shown += passed + extra
        return self.shown

def behind(clock): return time.time() + 1.0 - clock.now()   # only we can see this, the client can't

if __name__ == "__main__":
    town, greta = serve(ahead=1.0, up=0.9, there=0.1, down=0.3), Clock()
    offset, _ = ask(town, greta.now)
    print(f"measured: {offset:.1f} s behind. In truth: {behind(greta):.2f} s")
    greta.now()
    greta.to_gain, start = offset, time.monotonic()
    for part in range(1, 6):
        time.sleep(max(0, start + part * 0.52 - time.monotonic()))
        print(f"  after {part * 0.52:.2f} s she is still {behind(greta):5.1f} s behind in truth")
    offset, _ = ask(town, greta.now)
    print(f"measured again: {abs(offset):.1f} s. In truth the clock is {-behind(greta):.1f} s ahead")
```

```text
$ python3 step4.py
measured: 1.3 s behind. In truth: 1.00 s
  after 0.52 s she is still   0.7 s behind in truth
  after 1.04 s she is still   0.5 s behind in truth
  after 1.56 s she is still   0.2 s behind in truth
  after 2.08 s she is still  -0.0 s behind in truth
  after 2.60 s she is still  -0.3 s behind in truth
measured again: 0.0 s. In truth the clock is 0.3 s ahead
```

The last line is the one to think about. The client measures 0.0 and is content. Only `behind()` sees the truth, because it knows how `serve` was called.

**Step 5: four servers, one liar.** Each answer becomes a span. The client looks for the point that lies in the most spans, and believes these servers if they are more than half.

```python
# Step 5: four servers, one of them lies. The client believes what more than half of them can agree on.
from step2 import ask, serve

USNO_JUMP = -378_691_200                              # 4,383 days back, as on November 19, 2012

def select(answers):                                  # {name: (offset, delay)}
    spans = {name: (o - d / 2, o + d / 2) for name, (o, d) in answers.items()}
    best = []
    for low, _ in spans.values():                     # the best overlap begins where some span begins
        inside = [name for name, (a, b) in spans.items() if a <= low <= b]
        if len(inside) > len(best): best = inside
    if 2 * len(best) <= len(spans): return None, []
    return max(spans[n][0] for n in best), best

def survey(servers):
    answers = {name: ask(port) for name, port in servers.items()}
    for name, (offset, delay) in answers.items():
        print(f"  {name}: {offset:14,.1f} s, give or take {delay / 2:.1f}")
    _, believed = select(answers)
    print("  believed:", ", ".join(believed) if believed else "nobody, the clock isn't touched")

if __name__ == "__main__":
    survey({"North": serve(1.0, 0.9, 0.1, 0.3), "East ": serve(1.0, 0.4, 0.1, 0.4),
            "South": serve(1.0, 0.2, 0.1, 0.8), "Liar ": serve(1.0 + USNO_JUMP, 0.4, 0.1, 0.4)})
```

```text
$ python3 step5.py
  North:            1.3 s, give or take 0.6
  East :            1.0 s, give or take 0.4
  South:            0.7 s, give or take 0.5
  Liar : -378,691,199.0 s, give or take 0.4
  believed: North, East , South
```

The three honest servers don't agree exactly, because their ways differ. Their spans overlap, and that's enough.

<a id="by-24"></a>
## `BY-24` Break It
<!-- Build Your Own |  | Take away the honest servers one by one -->
USNO's afternoon, on your laptop. Save this as `break1.py`:

```python
# Break it: fewer honest servers, until the lie wins.
from step2 import ask, serve
from step5 import USNO_JUMP, survey

good = lambda: serve(1.0, 0.4, 0.1, 0.4)
liar = lambda: serve(1.0 + USNO_JUMP, 0.4, 0.1, 0.4)
print("one good, one liar");   survey({"North": good(), "Liar ": liar()})
print("one good, two liars");  survey({"North": good(), "Liar1": liar(), "Liar2": liar()})
print("the liar alone");       survey({"Liar ": liar()})
offset, _ = ask(liar())
print(f"  whoever follows it now jumps back by {-offset / 86_400 / 365.25:.1f} years")
```

```text
$ python3 break1.py
one good, one liar
  North:            1.0 s, give or take 0.4
  Liar : -378,691,199.0 s, give or take 0.4
  believed: nobody, the clock isn't touched
one good, two liars
  North:            1.0 s, give or take 0.4
  Liar1: -378,691,199.0 s, give or take 0.4
  Liar2: -378,691,199.0 s, give or take 0.4
  believed: Liar1, Liar2
the liar alone
  Liar : -378,691,199.0 s, give or take 0.4
  believed: Liar
  whoever follows it now jumps back by 12.0 years
```

With one honest server and one liar, the client does nothing. That's safe for now, and its clock drifts. With two liars that agree, the honest one is thrown out. And the liar alone is simply believed. The last line is what the computers of 2012 did.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Four questions, from a sum to a cure -->
**1. A warmer room.** B's clock now loses 5 ppm after correction, not 1. After how many hours can the coupon be lost? And with the raw 20 ppm?

<details><summary>Answer</summary>

The coupon is lost when B is behind by more than 29.9 ms. 29.9 ms / 5 µs per second = 5,980 s = 1.66 hours. With 20 ppm it takes 25 minutes, 0.42 hours.

```python
# Exercise 1: B drifts by 5 ppm instead of 1. When does the order turn, and how late may the last answer be?
for ppm in (1, 5, 20):
    print(f"{ppm:2d} ppm: the order turns after {29.9e-3 / (ppm * 1e-6) / 3600:5.2f} h")
```

```text
$ python3 ex1.py
 1 ppm: the order turns after  8.31 h
 5 ppm: the order turns after  1.66 h
20 ppm: the order turns after  0.42 h
```

</details>

**2. The hill turned around.** The way there takes 0.3 s and the way back 0.9 s. What does the client measure? Is the result too large or too small?

<details><summary>Answer</summary>

The error is (0.3 − 0.9) / 2 = −0.3 s, so it measures 0.7 s and corrects too little.

```python
# Exercise 2: the hill turned around. Three minutes there, nine minutes back.
from step2 import ask, serve
offset, delay = ask(serve(ahead=1.0, up=0.3, there=0.1, down=0.9))
print(f"measured {offset:.1f} s, the truth is 1.0 s, on the road {delay:.1f} s")
print(f"error {offset - 1.0:.1f} s, and the bound of {delay / 2:.1f} s still holds")
```

```text
$ python3 ex2.py
measured 0.7 s, the truth is 1.0 s, on the road 1.2 s
error -0.3 s, and the bound of 0.6 s still holds
```

</details>

**3. Eight walks.** Queues on the road are random. Is it better to take the mean of eight offsets, or the one with the shortest delay? Guess first, then let a program count.

<details><summary>Answer</summary>

The quickest walk is better on average. But in the single round that's printed first, the mean of all eight happens to win: the eight errors add up to 0.083 ms, so it's off by 0.010 ms, and the quickest walk by 0.060. One round can go either way. That's why the program counts 10,000.

```python
# Exercise 3: eight walks with random waits on the road. Which one is worth believing?
import random
random.seed(5)
def walk():                                           # milliseconds: the time on the road, and the error of the offset
    up, down = 0.15 + random.expovariate(5), 0.15 + random.expovariate(5)
    return up + down, (up - down) / 2

eight = [walk() for _ in range(8)]
for n, (road, error) in enumerate(eight, 1):
    print(f"walk {n}: on the road {road:.3f} ms, error {error:+.3f} ms" + ("   the quickest" if road == min(eight)[0] else ""))
quick = mean = 0.0
for _ in range(10_000):
    eight = [walk() for _ in range(8)]
    quick += abs(min(eight)[1]) / 10_000
    mean += abs(sum(error for _, error in eight) / 8) / 10_000
print(f"10,000 rounds: the quickest walk is wrong by {quick:.3f} ms on average, the mean of all eight by {mean:.3f} ms")
```

```text
$ python3 ex3.py
walk 1: on the road 0.766 ms, error -0.038 ms
walk 2: on the road 1.188 ms, error -0.127 ms
walk 3: on the road 1.080 ms, error -0.121 ms
walk 4: on the road 0.431 ms, error -0.060 ms   the quickest
walk 5: on the road 1.084 ms, error +0.182 ms
walk 6: on the road 0.786 ms, error +0.219 ms
walk 7: on the road 0.483 ms, error +0.035 ms
walk 8: on the road 0.628 ms, error -0.007 ms
10,000 rounds: the quickest walk is wrong by 0.027 ms on average, the mean of all eight by 0.040 ms
```

The mean isn't bad here, because the queues are the same in both directions. With a queue in only one direction, the mean would be off by half of the average wait, and the shortest delay would still find the quiet moments.

</details>

**4. Save the coupon with the bad clock.** B stays 50.4 ms behind. Change how it stamps, so that the coupon still wins. The laptop has seen the milk.

<details><summary>Answer</summary>

The laptop sends the milk's timestamp along with the coupon. B takes its own clock, or one more than what the laptop has seen, whichever is larger. It doesn't trust the laptop blindly: a stamp more than half a second ahead of B's clock is refused. Without this limit, one stamp of next year would win against every change until next year. The price: a server that's further behind than the limit refuses good changes too.

```python
# Exercise 4: keep the bad clock and save the coupon. The stamp may never be older than what the writer has seen.
LIMIT = 500_000                                                                # microseconds a stamp may lie ahead of our clock

def stamp(clock, seen=0):
    if seen > clock + LIMIT: raise ValueError("this stamp is from the future")
    return max(clock, seen + 1)

noon = 12 * 3600 * 10**6
milk = stamp(noon + 100)                                                       # server A, 0.1 ms ahead
plain = stamp(noon + 30_000 - 50_400)                                          # server B, the old way
better = stamp(noon + 30_000 - 50_400, seen=milk)                              # the laptop sends milk's stamp along
print("coupon newer than milk, clock alone:       ", plain > milk)
print("coupon newer than milk, with what was seen:", better > milk, f"(by {better - milk} us)")
try: stamp(noon, seen=noon + 365 * 86_400 * 10**6)
except ValueError as error: print("a laptop sends a stamp of next year:       ", error)
```

```text
$ python3 ex4.py
coupon newer than milk, clock alone:        False
coupon newer than milk, with what was seen: True (by 1 us)
a laptop sends a stamp of next year:        this stamp is from the future
```

This saves every change that *knows* about the one before. If the laptop hadn't loaded the cart with the milk, there would be nothing to send along, and the order would be left to the clocks again.

</details>

The other programs of this page print its tables: `cart42.py`, `slew.py`, `offsets.py`, `sources.py`, `leap.py`, and `ntp_client.py`, which also asks a real server if you give it a name.

# Reference
For looking things up.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | To look up | Eleven sentences that sound right -->
| People say | It's like this |
|---|---|
| "We run NTP, so our clocks are the same" | They're close, as long as answers come. B ran NTP all night |
| "The offset is 0.0, so the clock is right" | It's the result of the last exchange. Look at its age and at the bound |
| "The clock is right after a correction" | It's right up to half the difference of the two ways, and the next measurement can't show the rest |
| "Asking more often makes it more exact" | It limits the drift. The error of an uneven way stays |
| "Two time servers are safer than one" | If they disagree, nobody can say who's right. Take four |
| "A lower stratum is a better clock" | It only counts steps. A stratum 1 server 62 ms away gives a weaker bound than a stratum 2 server next door |
| "With microseconds in the timestamp we know the order" | The digits say how finely it's written, not how right it is. B's stamp had six digits after the point and was 50 ms wrong |
| "Daylight saving time moves the server's clock" | Unix time doesn't know time zones. Only the display changes |
| "End time minus start time is the duration" | Only on the monotonic clock. The wall clock may be set in between, and the result was −994 ms |
| "The cloud's time service plus `pool.ntp.org` is safer than one of them" | On a day with a leap second they are up to half a second apart |
| "Leap seconds will always be with us" | They end on May 20, 2027 |

<a id="rf-27"></a>
## `RF-27` Formulas
<!-- Reference |  | Eight sums, each with this page's numbers -->
| What | Formula | Here |
|---|---|---|
| Delay | (T4 − T1) − (T3 − T2) | 0.600 ms |
| Offset | ((T2 − T1) + (T3 − T4)) / 2 | 50.550 ms |
| Error of the offset | (out − back) / 2 | 0.150 ms |
| Root distance | (delay + root delay) / 2 + root dispersion | 1.8 ms |
| Bound after a time without answers | root distance + time × (skew + residual + `maxclockerror`) | 57.2 ms after 14 h |
| Drift | time × ppm: 1 ppm = 86.4 ms a day | 50.4 ms in 14 h |
| Time to slew | offset / speed | 101 s at 500 ppm |
| Time until an order can turn | (gap − other clock's lead) / drift | 8.31 h |

<a id="rf-28"></a>
## `RF-28` Glossary
<!-- Reference |  | The words of this page, with their picture -->
| Word | Meaning | In the villages |
|---|---|---|
| Asymmetry | the way there and the way back take different times | uphill nine minutes, downhill three |
| Dispersion | the part of the bound that grows with time | the age of the entry in the book |
| Drift | how fast an offset changes, in ppm. Also called frequency error | 43 seconds a day |
| Falseticker | a time server outside the majority | the clock that says midnight |
| Jitter | how much measured offsets scatter from one question to the next | the notes of eight walks differ |
| Monotonic clock | a clock that nobody can set, for durations | |
| Offset | distance of a clock from the time that it's compared with, at one moment. NTP: positive if the client is behind | 13 measured, 10 in truth |
| PTP | a protocol like NTP with stamps in network cards and switches | a stamp at the garden gate |
| Root distance | the error bound up to stratum 1 | give or take 6, plus the station's own |
| Skew | distance between two clocks at one moment. In chrony's output: the uncertainty of the frequency | ten minutes between the towers |
| Slew | correct by running faster or slower | a shorter pendulum |
| Smear | spread a leap second over many hours | |
| Step | set the clock at once | moving the hand |
| Stratum | number of steps to an atomic clock or satellite, 1 to 15. 16: no time. 0 in a message: no time, but a code | telegraph, station, tower |
| UTC | the world's common time | the time in the telegraph |

**Three words with two meanings.** In papers on network measurement, *offset* is clock minus true time, so it's positive when the clock is ahead. *Skew* is there what this page calls drift, a difference in speed, and *drift* is how fast this speed changes itself. RFC 2330 defines them so, and says that it follows NTP's older standard, RFC 1305. [[35]](#r35) Before you compare two numbers, look at the unit: a distance is in seconds, a speed in ppm.

<a id="rf-29"></a>
## `RF-29` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 5905, Network Time Protocol Version 4, 2010 [link](https://www.rfc-editor.org/rfc/rfc5905.txt) | `read` |
| <a id="r2"></a>2 | RFC 8633, Network Time Protocol Best Current Practices, 2019 [link](https://www.rfc-editor.org/rfc/rfc8633.txt) | `read` |
| <a id="r3"></a>3 | chrony 4.9, chrony.conf(5) [link](https://chrony-project.org/doc/4.9/chrony.conf.html) | `read` |
| <a id="r4"></a>4 | chrony 4.9, chronyc(1) [link](https://chrony-project.org/doc/4.9/chronyc.html) | `read` |
| <a id="r5"></a>5 | chrony 4.9, reference.c, get_root_dispersion() [link](https://raw.githubusercontent.com/mlichvar/chrony/4.9/reference.c) | `read` |
| <a id="r6"></a>6 | ntp.org, Clock State Machine, ntpd 4.2.8 [link](https://www.ntp.org/documentation/4.2.8-series/clock/) | `read` |
| <a id="r7"></a>7 | Apache Cassandra 5.0 documentation, Data Manipulation [link](https://cassandra.apache.org/doc/5.0/cassandra/developing/cql/dml.html) | `read` |
| <a id="r8"></a>8 | CockroachDB documentation, Operational FAQs, read in December 2026 [link](https://www.cockroachlabs.com/docs/stable/operational-faqs) | `read` |
| <a id="r9"></a>9 | Royal Museums Greenwich, The Greenwich Time Lady: Ruth Belville, 2023 [link](https://www.rmg.co.uk/stories/time/greenwich-time-lady-ruth-belville) | `read` |
| <a id="r10"></a>10 | Epson FC-135, data sheet of a 32,768 Hz crystal [link](https://mouser.com/datasheet/2/137/1699449-465441.pdf) | `read` |
| <a id="r11"></a>11 | Epson FA-238, data sheet of a MHz crystal [link](https://download.epsondevice.com/td/pdf/brief/FA-238_en.pdf) | `read` |
| <a id="r12"></a>12 | Linux 6.18, arch/x86/kernel/tsc.c [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/arch/x86/kernel/tsc.c) | `read` |
| <a id="r13"></a>13 | Linux 6.18, kernel/time/timekeeping.c [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/kernel/time/timekeeping.c) | `read` |
| <a id="r14"></a>14 | Microsoft, Time sync for Linux VMs in Azure, read in December 2026 [link](https://learn.microsoft.com/en-us/azure/virtual-machines/linux/time-sync) | `read` |
| <a id="r15"></a>15 | Meta, How Precision Time Protocol is being deployed at Meta, 2022 [link](https://engineering.fb.com/2022/11/21/production-engineering/precision-time-protocol-at-meta/) | `read` |
| <a id="r16"></a>16 | Meta, NTP: Building a more accurate time service at Facebook scale, 2020 [link](https://engineering.fb.com/2020/03/18/production-engineering/ntp-service/) | `read` |
| <a id="r17"></a>17 | BIPM, Resolution 5 of the 28th CGPM, 2026 [link](https://www.bipm.org/en/cgpm-2026/resolution-5) | `read` |
| <a id="r18"></a>18 | IERS, Bulletin C 72, July 2026 [link](https://hpiers.obspm.fr/iers/bul/bulc/bulletinc.dat) | `read` |
| <a id="r19"></a>19 | Google, Leap Smear, read in December 2026 [link](https://developers.google.com/time/smear) | `read` |
| <a id="r20"></a>20 | Linux 6.18, kernel/time/ntp.c, second_overflow() [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/kernel/time/ntp.c) | `read` |
| <a id="r21"></a>21 | Amazon, Precision clock and time synchronization on your EC2 instance, read in December 2026 [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/set-time.html) | `read` |
| <a id="r22"></a>22 | LWN.net, Leaping seconds and looping servers, July 2012 [link](https://lwn.net/Articles/504744/) | `read` |
| <a id="r23"></a>23 | John Stultz, timekeeping: Fix leapsecond triggered load spike issue, Linux commit 4873fa070ae8, July 10, 2012 [link](https://github.com/torvalds/linux/commit/4873fa070ae84a4115f0b3c9dfabc224f1bc7c51.patch) | `read` |
| <a id="r24"></a>24 | Cloudflare, How and why the leap second affected Cloudflare DNS, January 1, 2017 [link](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/) | `read` |
| <a id="r25"></a>25 | Corbett and others, Spanner: Google's Globally-Distributed Database, OSDI 2012 [link](https://www.usenix.org/system/files/conference/osdi12/osdi12-final-16.pdf) | `read` |
| <a id="r26"></a>26 | RFC 8915, Network Time Security for the Network Time Protocol, 2020 [link](https://www.rfc-editor.org/rfc/rfc8915.txt) | `read` |
| <a id="r27"></a>27 | Go 1.27.5, package time, Monotonic Clocks [link](https://pkg.go.dev/time@go1.27.5) | `read` |
| <a id="r28"></a>28 | Microsoft, Fixing When Your Domain Traveled Back In Time, November 23, 2012 [link](https://techcommunity.microsoft.com/blog/askds/did-your-active-directory-domain-time-just-jump-to-the-year-2000/255877) | `read` |
| <a id="r29"></a>29 | Linux man-pages, clock_gettime(2), read in December 2026 [link](https://man7.org/linux/man-pages/man2/clock_gettime.2.html) | `read` |
| <a id="r30"></a>30 | systemd 263, timesyncd.conf(5) [link](https://www.freedesktop.org/software/systemd/man/latest/timesyncd.conf.html) | `read` |
| <a id="r31"></a>31 | systemd 263, systemd-timesyncd.service(8) [link](https://www.freedesktop.org/software/systemd/man/latest/systemd-timesyncd.service.html) | `read` |
| <a id="r32"></a>32 | Google Cloud, Configure NTP on a compute instance, read in December 2026 [link](https://docs.cloud.google.com/compute/docs/instances/configure-ntp) | `read` |
| <a id="r33"></a>33 | Amazon, Set the time reference on your EC2 instance to use the local Amazon Time Sync Service, read in December 2026 [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configure-ec2-ntp.html) | `read` |
| <a id="r34"></a>34 | Microsoft, Time sync for Windows VMs in Azure, read in December 2026 [link](https://learn.microsoft.com/en-us/azure/virtual-machines/windows/time-sync) | `read` |
| <a id="r35"></a>35 | RFC 2330, Framework for IP Performance Metrics, section 10, 1998 [link](https://www.rfc-editor.org/rfc/rfc2330.txt) | `read` |
| <a id="r36"></a>36 | DataStax Java Driver 4.17 for Apache Cassandra, Query timestamps [link](https://docs.datastax.com/en/developer/java-driver/4.17/manual/core/query_timestamps/index.html) | `read` |
| <a id="r37"></a>37 | IERS, leap-seconds.list, read in December 2026 [link](https://hpiers.obspm.fr/iers/bul/bulc/ntp/leap-seconds.list) | `read` |
