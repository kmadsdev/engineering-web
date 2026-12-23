<!-- AD-07.06 | deep | M -->
# Back-of-the-Envelope Math
`AD-07.06` [System Design](../../README.md) › Design Process › Capacity Estimation · about 62 minutes

Four or five numbers, multiplied on the back of an envelope, tell you whether a plan needs one machine or a thousand, before anybody has built or bought anything. Engineers do this in the first five minutes of a design, and so does anybody who feeds a village for an evening. After this page you can carry an estimate from people to money, say how wrong it may be, and name the one number that's worth measuring first.

**Needs**: nothing for Level 1 and 2. [Latency Numbers](../latency-numbers/README.md) helps. **Leads to**: [Average & Peak Traffic](../average-peak-traffic/README.md), [Storage & Bandwidth Growth](../storage-bandwidth-growth/README.md), [Capacity Planning](../../../reliability-performance/performance-practice/capacity-planning/README.md), [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Sausages for 5,000</a></td><td>How six short lines turn a crowd into a shopping list</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Nine O'Clock</a></td><td>Why a plan that's right on average leaves 1,800 people hungry</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Call to the Next Village</a></td><td>How one phone call makes an unsure plan much safer</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Festival to App</a></td><td>What the guests, the grills and the fridges are in a computer system</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Numbers & Units -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Numbers & Units</h3>
    <h8>Before you multiply</h8></td>
    <td nowrap><code>NU-05</code></td><td><a href="#nu-05">Six Lines for Praça</a></td><td>How "50 million people, 10 times a day" becomes a monthly bill</td></tr>
    <tr><td nowrap><code>NU-06</code></td><td><a href="#nu-06">Seconds per Day & Rounding</a></td><td>How to turn "per day" into "per second" in your head</td></tr>
    <tr><td nowrap><code>NU-07</code></td><td><a href="#nu-07">Bits, Bytes & Powers of Two</a></td><td>Why a network card seems eight times faster than it is</td></tr>
    <!-- Estimation Steps -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Estimation Steps</h3>
    <h8>From people to dollars</h8></td>
    <td nowrap><code>ES-08</code></td><td><a href="#es-08">Average & Peak</a></td><td>How 50 M users become 17,000 requests in a second</td></tr>
    <tr><td nowrap><code>ES-09</code></td><td><a href="#es-09">CPU to Machines</a></td><td>From 85 busy vCPUs to 54 machines, with one zone gone</td></tr>
    <tr><td nowrap><code>ES-10</code></td><td><a href="#es-10">Bandwidth</a></td><td>How 17,000/s of 40 KB fill a cable, and which limit comes first</td></tr>
    <tr><td nowrap><code>ES-11</code></td><td><a href="#es-11">Disk Space</a></td><td>Why a year of posts needs six times its size</td></tr>
    <tr><td nowrap><code>ES-12</code></td><td><a href="#es-12">Cost per User</a></td><td>What one person costs, and which part of the bill is worth a fight</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 28 minutes</td></tr>
    <!-- Doubt -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Doubt</h3>
    <h8>How wrong can it be</h8></td>
    <td nowrap><code>SM-13</code></td><td><a href="#sm-13">Estimate in Slow Motion</a></td><td>How the range of the result grows with each line</td></tr>
    <tr><td nowrap><code>SM-14</code></td><td><a href="#sm-14">Dominant Input</a></td><td>Which of six inputs is worth an afternoon of measuring</td></tr>
    <tr><td nowrap><code>SM-15</code></td><td><a href="#sm-15">Error Propagation & Logarithms</a></td><td>Why four guesses that are off by 2 are rarely off by 16 together</td></tr>
    <tr><td nowrap><code>SM-16</code></td><td><a href="#sm-16">Median, Mean & a Safe Number</a></td><td>Why the middle value is enough in only half of the cases</td></tr>
    <tr><td nowrap><code>SM-17</code></td><td><a href="#sm-17">Calibration of Guesses</a></td><td>Why a "90 % sure" range is right in only 41 % of the cases</td></tr>
    <!-- Real Bytes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Bytes</h3>
    <h8>What the numbers are made of</h8></td>
    <td nowrap><code>PA-18</code></td><td><a href="#pa-18">Feed Answer Byte by Byte</a></td><td>How much of 40 KB is text that somebody wrote</td></tr>
    <tr><td nowrap><code>PA-19</code></td><td><a href="#pa-19">Row Byte by Byte</a></td><td>What a database adds to a post, and why 2 KB is a special size</td></tr>
    <!-- Checks -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Checks</h3>
    <h8>Is it plausible</h8></td>
    <td nowrap><code>CH-20</code></td><td><a href="#ch-20">Top-Down, Bottom-Up & Published Numbers</a></td><td>How a second way to the same number finds a mistake in the first</td></tr>
    <tr><td nowrap><code>CH-21</code></td><td><a href="#ch-21">Limits off the List</a></td><td>What an envelope can't show: a connection limit, one hot key, a lock</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What it cost to be wrong</h8></td>
    <td nowrap><code>RC-22</code></td><td><a href="#rc-22">Pokémon GO, July 2016</a></td><td>How a worst case of 5 times met a reality of 50</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">Mars Climate Orbiter, 23 September 1999</a></td><td>How a missing unit lost a spacecraft</td></tr>
    <tr><td nowrap><code>RC-24</code></td><td><a href="#rc-24">Gimli Glider, 23 July 1983</a></td><td>How a jet took off with less than half of its fuel</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Type it yourself</h8></td>
    <td nowrap><code>BY-25</code></td><td><a href="#by-25">Estimator in Four Steps</a></td><td>How a chain of multiplications learns units, ranges and priorities</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Break It</a></td><td>How to repeat last year's festival, and how a unit error passes unnoticed</td></tr>
    <tr><td nowrap><code>BY-27</code></td><td><a href="#by-27">WhatsApp Check & Exercises</a></td><td>Does the method hit a real system? Then four tasks with answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-28</code></td><td><a href="#rf-28">What People Get Wrong</a></td><td>Eight beliefs that make envelopes fail</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Formulas</a></td><td>Every step with one worked number</td></tr>
    <tr><td nowrap><code>RF-30</code></td><td><a href="#rf-30">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A village festival, a sausage stall and an old envelope. No computer needed.

<a id="id-01"></a>
## `ID-01` Sausages for 5,000
<!-- The Idea | A scene | How six short lines turn a crowd into a shopping list -->
On Saturday the village has its summer festival. 5,000 tickets are sold, the band plays from six to eleven, and Frieda runs the food stall. The man who rents out grills is on the phone tonight and wants to know: how many?

![A hand with tongs turns sausages on a long black grill. Next to them a pile of raw ones waits for a free place](./figures/grill.jpg)
*Figure 1: A grill has a fixed number of places, and a sausage needs its minutes. More hungry people don't make it faster. Photo: Rick888chen, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Taiwanese_sausage_with_sticky_rice.jpg). Scaled down.*

Nobody can know the answer exactly. But Frieda knows a few smaller things. A grill holds 40 sausages, and they need 8 minutes. So it can be filled seven and a half times in an hour, and that makes 300 sausages. She takes an old envelope and writes on its back.

![The back of an envelope with six handwritten lines. 5,000 guests times one sausage is 5,000. In five hours that's 1,000 an hour, times 3 when the band stops is 3,000. One grill makes 300 an hour, so 10 grills and 2 spare are 12. Six windows with a spare one, five fridges, 5,800 euros or 1.16 a guest](./figures/envelope.svg)
*Figure 2: Each line takes the result of an earlier one and multiplies or divides it once. After six lines a crowd has become a shopping list.*

1. **How much in all?** 5,000 guests, about one sausage each.
2. **How much in the worst hour?** 1,000 an hour would be the usual pace. When the band stops, three times as many come.
3. **How many grills?** 3,000 in that hour, 300 from each grill: 10. She adds 2 spare ones.
4. **How many windows to hand them out?** One helper hands out a sausage every 6 seconds, 600 an hour: 5 windows. She adds a spare one here too, because helpers also need a break.
5. **How many fridges?** 5,000 sausages of 100 grams are 500 kilograms, and a fridge holds 100: 5 fridges.
6. **How much money?** A sausage with its bun costs her 1 euro, a grill 50 and a fridge 40: 5,800 euros, or 1.16 for each guest.

The last line holds a surprise. The sausages are 5,000 of the 5,800 euros. If Frieda haggled for an hour about the price of the grills, she could save a few euros. A sausage that's ten cents cheaper saves 500.

<a id="id-02"></a>
## `ID-02` Nine O'Clock
<!-- The Idea |  | Why a plan that's right on average leaves 1,800 people hungry -->
Last year Jonas ran the stall. He was careful too, and every number on his envelope was correct. He only left out three words: "when the band stops".

![Four pictures of Jonas next to his four grills, with a dot for every 100 people. He plans with 1,200 an hour. At half past eight 7 dots stand there and nobody waits. At nine 30 dots come, and 18 of them are red because they get nothing. At ten the 18 stand in a long line](./figures/average.svg)
*Figure 3: For three hours the plan looks perfect. It fails in the one hour that everybody will talk about.*

1,000 an hour is the *average* of the evening. But look at the hours one by one: there wasn't a single one in which 1,000 people came.

![Dots for the people of each hour: 3, 5, 7, 30 and 5 dots of 100 people. A line shows that four grills can serve 12 dots an hour. In the hour from nine to ten 18 dots are above it, in red. A second line shows ten grills, which can serve all 30](./figures/evening.svg)
*Figure 4: Four grills are too many for four of the five hours, and far too few for one. Ten are just enough.*

At ten, 1,800 people are in line, and four grills need an hour and a half for them. At eleven the festival is over, and 1,100 still haven't eaten.

Frieda plans for the busiest hour. She pays for it: before nine, most of her grills stand empty. And she thinks of one more thing. A gas bottle feeds two grills. If one bottle runs empty at nine, two grills go cold. That's why there are 2 spare ones. With all twelve she has a little air, and with ten it would be tight, but nobody would go home hungry.

![Frieda's stall from above. Six gas bottles with two grills each, five fridges, and six windows with three people waiting at each](./figures/stall.svg)
*Figure 5: The stall for the busiest hour. If a gas bottle runs empty, ten grills are left, and those are just enough.*

<a id="id-03"></a>
## `ID-03` Call to the Next Village
<!-- The Idea |  | How one phone call makes an unsure plan much safer -->
"How sure are you?", asks the man with the grills. Frieda looks at her envelope again, line by line.

The 5,000 guests are certain: those are sold tickets. The 40 places on a grill she has counted herself. But "one sausage each" is a guess. It could be half of that, or two. With half a sausage each she needs 5 grills, and with two she needs 20.

So her honest answer isn't "10 grills". It's "between 5 and 20, probably about 10". And now she also knows what to do next. She doesn't count the places on the grill again. She calls the next village, which had its festival last week, and asks how many sausages they sold for how many guests. "About one each", they say. One question about the *least certain* number made the plan better than an evening of careful work on the others.

<a id="id-04"></a>
## `ID-04` From Festival to App
<!-- The Idea |  | What the guests, the grills and the fridges are in a computer system -->
An app is a food stall that never closes. People come, each wants something small, and somebody has to make it. The people who run it ask Frieda's questions, in the same order.

| At the festival | In an app |
|---|---|
| 5,000 guests | the people who use it on one day |
| a sausage | one question to the app, such as "show me what's new" |
| nine o'clock, when the band stops | the evening, when everybody is on the sofa |
| a grill: 40 places, 8 minutes | a machine that can answer only so many questions at once |
| two spare grills, because a gas bottle can run empty | spare machines, because a whole building can lose its power |
| the window where sausages are handed out | the cable through which the answers leave |
| the fridge | the disks on which everything is kept |
| 1.16 euros for each guest | the cost for each person who uses it |

These words are used from here on:

| Word | At the festival | In plain words |
|---|---|---|
| **Estimate** | the envelope | a calculation with numbers that are only roughly known |
| **Average** | 1,000 an hour | everything, divided by the time |
| **Peak** | 3,000 an hour at nine | the busiest time |
| **Capacity** | 300 an hour from a grill | the most that one helper, grill or machine can do |
| **Spare** | 2 more grills | what you have so that something may break |
| **Unit** | "an hour", "euros", "kilograms" | the word behind the number, without which it means nothing |
| **Range** | "between 5 and 20" | how far off the estimate may be |

**Where the picture stops being true.** Hungry people stand in line. People with a slow app tap again, so the worst hour gets even worse. A grill has a free place or it hasn't, but a computer gets slower and slower before it's full. And the festival is over at eleven: Frieda can guess once and be done. An app opens again tomorrow, so its first guess can be compared with a real evening, and corrected.

**Where you've met it.** How many pizzas for twelve people? Does the paint last for the room? Will we make it to the station by six? You multiply a few rough numbers, add something for safety, and decide. Nobody waits for the exact answer.

**In one breath**: multiply a few rough numbers, how many people, how much each of them wants, and how much one machine can do, and you know the size of a thing before you build it. Plan for the busiest hour and not for the average, and keep something spare. Then ask which of your numbers is the wildest guess, and find out that one first.

How does an engineer do this for 50 million people, with seconds instead of hours?

# Level 2: How it works
The festival grows: 50 million guests a day, and the stall never closes.

The new stall is called Praça, an invented social app. Whoever opens it sees their *feed*, the newest 20 posts of the people they follow. These words are used from here on:

- **Request**: one question from a phone to a computer, with its answer. Opening the feed is one request, one sausage.
- **Server** or **machine**: a computer that answers requests. Praça rents them by the hour.
- **CPU**: the part of a computer that calculates. A server has several workers in it. The cloud rents them out as **vCPUs**, and each does one thing at a time. That's a place on the grill.
- **CPU time**: how long one worker is busy with one request, here 5 milliseconds (ms, thousandths of a second).
- **Zone**: a building full of servers with its own power. That's the gas bottle.
- **Cloud**: a company with many buildings full of servers that rents them out by the hour.
- **Bit** and **byte** (B): a bit is a single yes or no, the smallest piece of data. Eight of them are a byte, the space for one letter. **Gbit/s** is a billion bits per second. 1 KB = 1,000 bytes, 1 MB a million, 1 GB a billion, 1 TB a thousand billion.
- **Disk** and **memory**: a disk keeps data for years, also without power. Memory is much faster and smaller, and it's empty when the power goes.
- **Index**: a sorted list that finds a post quickly, like the register at the end of a book.
- **Transfer**: data that leaves the cloud towards the phones. The cloud company charges for each GB, and the more you send in a month, the cheaper the next GB gets.
- **M** is a million, and **/s** means "per second".

What happens when one person opens the app:

1. The phone sends a request. It waits its turn at one of the machines.
2. One worker of the machine is busy with it for 5 ms.
3. It needs 20 posts. They lie on disks, where their authors put them earlier.
4. The answer, 40 KB, leaves through the cable to the phone.

Each of these stations gets its own line on the envelope, and line 6 adds up what they cost.

![Phones on the left send a request to 54 machines in three zones. The machines work 5 ms on it, take 20 posts from the disks on the right, and send 40 KB back through the cable. The parts are labeled guests, grills, gas bottle, window and fridge](./figures/parts.svg)
*Figure 6: Praça's parts, with their names from the festival. The numbers are the steps of the list above.*

## Reference app
All values of Praça are invented for this page, but they fit together, and you'll replace them with your own.

| Parameter | Value | Origin |
|---|---|---|
| Daily users | 50 M, each opens the feed 10 times | set |
| Feed opens | 500 M a day = 5,787/s on average, 17,000/s at the peak | set, calc |
| Posts | 10 M a day = 116/s, 2 KB each with everything that belongs to them | set, calc |
| Feed answer | 20 posts of 2 KB = 40 KB | set |
| CPU per open | 5 ms, a guess until somebody measures it on a busy machine | set |
| Time inside a machine per open | 8.6 ms: 5 of CPU and 3.6 of waiting, for data and for a free worker | set |
| Machine | 4 vCPUs, $0.192 an hour | set |
| Zones | 3. After losing one, the rest may be 60 % busy at the peak | set |
| Disk | $0.08 per GB and month, a cheap store for backups $0.023 | set |
| What disks need on top | × 1.4 for indexes and old versions, × 3 copies, at most 70 % full | set |
| Transfer to the internet, per GB | $0.09 up to 10,240 GB a month, $0.085 up to 51,200, $0.07 up to 153,600, then $0.05 | set |
| Month, year | 730 hours, 365 days | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="nu-05"></a>
## `NU-05` Six Lines for Praça
<!-- Numbers & Units | Before you multiply | How "50 million people, 10 times a day" becomes a monthly bill -->
Somebody says in a meeting: "50 million people will open the app 10 times a day. Can we afford that?" Frieda's six lines answer it, and the next topics take them one by one.

```text
1  50 M users x 10 opens          = 500 M a day
2  500 M / 86,400 s               = 5,787/s                  = 17,000/s at the peak, x 2.94
3  x 5 ms of CPU                  = 85 busy vCPUs            = 54 machines with a spare zone
4  x 40 KB                        = 5.4 Gbit/s at the peak   = 608 TB a month
5  10 M posts x 2 KB x 365        = 7.3 TB a year            = 44 TB of disk
6  machines + disks + transfer    = 7,569 + 3,504 + 34,308   = $45,381 a month
```

[estimate.py](estimate.py) computes the same (**calc**):

```text
$ python3 estimate.py bill
5,787/s on average, 17,000/s at the peak, 85 busy vCPUs, 54 machines
5.44 Gbit/s, 608 TB out a month, 43.8 TB of disk after a year
compute 7569 + disks 3504 + transfer 34308 = 45381 dollars a month
```

$45,381 for 50 M people is a tenth of a cent for each. Some things aren't on the envelope yet, and with them it may be three times as much ([Cost per User](#es-12)). So the answer to the meeting is "yes, if each person brings in more than about a third of a cent a month". Whether the bill is 45,000 or 140,000 doesn't change that answer. 4 million would.

<a id="nu-06"></a>
## `NU-06` Seconds per Day & Rounding
<!-- Numbers & Units |  | How to turn "per day" into "per second" in your head -->
Frieda divides by 5 hours. Praça divides by a day, and a day has 86,400 seconds. In your head, divide by 100,000 instead, which only moves the comma, and add a sixth.

| Per day | / 100,000 | plus a sixth | Exact (**calc**) |
|---:|---:|---:|---:|
| 1 M | 10 | 11.7 | 11.57/s |
| 10 M, Praça's posts | 100 | 117 | 115.7/s |
| 500 M, Praça's opens | 5,000 | 5,833 | 5,787/s |
| 1 billion | 10,000 | 11,667 | 11,574/s |

- **One number to keep**: a million a day is about 12 a second.
- **Longer spans**: a month has 2.6 M seconds, a year 31.5 M.
- **Round every input to one digit.** 6,000 × 3 × 5 ms = 90 busy vCPUs, against 85 with exact numbers. An estimate with four digits claims a precision that its inputs don't have. Rounding a typical number makes it 14 % too large or too small. The worst case is 1.49: it becomes 1, and a third is gone (**calc**). So keep two digits for everything between 1 and 2.
- **Write large numbers with their size**: 50 M × 10 = 500 M. Whoever counts zeros loses one.

This page prints 5,787 and not 6,000 only so that you can follow each number from table to table.

<a id="nu-07"></a>
## `NU-07` Bits, Bytes & Powers of Two
<!-- Numbers & Units |  | Why a network card seems eight times faster than it is -->
A sausage can be counted in pieces or in kilograms, and it's a bad idea to mix the two. Data has the same problem. Files are counted in bytes, because a letter fits into one. Networks are sold in bits, because a cable carries one bit after the other, and the number looks larger. A byte has 8 bits. A cable with "10 Gbit/s" moves at most 1.25 GB in a second.

| Link | In bytes | Left for your data, 94.1 % (**calc**) | Feeds of 40 KB per second |
|---|---:|---:|---:|
| 1 Gbit/s | 125 MB/s | 118 MB/s | 2,941 |
| 10 Gbit/s | 1.25 GB/s | 1.18 GB/s | 29,406 |
| 25 Gbit/s | 3.13 GB/s | 2.94 GB/s | 73,516 |

The missing 6 % are packaging. Data travels in **packets**, pieces with an address on them. On the usual kind of cable, a full packet and the gap behind it take as long as 1,538 bytes, and 1,448 of those are your data ([Bandwidth, Latency, Jitter & Packet Loss](../../../networking/network-models/bandwidth-latency-jitter-packet-loss/README.md)). **Rule**: divide Gbit/s by 10 and you have GB/s. That covers the 8 and most of the rest.

A second trap: memory is counted in powers of two. 1 KiB is 2 × 2 × ... ten times = 1,024 bytes, and the gap to 1,000 grows with each size.

| Counted in twos | Counted in tens | Gap (**calc**) | Where you meet it |
|---|---|---:|---|
| 1 KiB = 1,024 bytes | 1 KB | 2.4 % | |
| 1 MiB | 1 MB | 4.9 % | a chip's own small memory of 12 MiB |
| 1 GiB | 1 GB | 7.4 % | 16 GiB of memory = 17.2 GB |
| 1 TiB | 1 TB | 10.0 % | a "1 TB" drive shows 0.91 TiB |

In an estimate, ignore this gap. In an order for hardware, write the unit. The factor of 8 you may never ignore.

<a id="es-08"></a>
## `ES-08` Average & Peak
<!-- Estimation Steps | From people to dollars | How 50 M users become 17,000 requests in a second -->
This is where Jonas went wrong. Praça's average is 5,787 opens a second. In the evening it's 17,000.

![A line over 24 hours. About 600 opens a second at four in the morning, about 6,000 at noon, 17,000 at half past eight in the evening. The dashed average lies at 5,787. From 17 to 23 o'clock the background is marked: eight machines are too few](./figures/day.svg)
*Figure 7: Praça's band stops at half past eight in the evening. The average is close to the truth for only a few hours. One value per hour, set, printed by estimate.py.*

| Step | Calculation | Result (**calc**) |
|---|---|---:|
| Opens per day | 50 M × 10 | 500 M |
| Average | 500 M / 86,400 | 5,787/s |
| Peak | 5,787 × 2.94 | 17,000/s |
| The same peak from the day curve | the hour from 20 to 21 has 12.24 % of 500 M opens = 61.2 M, / 3,600 s | 17,000/s |

What would Jonas have bought? 5,787/s × 5 ms = 28.9 busy vCPUs, so 8 machines of 4. They end at 6,400 opens a second. That's too few for six hours of every day, and one open in four comes too much (**calc**):

```text
$ python3 estimate.py day
opens/s by hour: 3333 1944 1111 694 556 833 1944 3889 5000 4722 4444 4722 6111 5833 4722 4722 5278 6667 9167 13056 17000 16111 10833 6194
8 machines end at 6,400/s: too few for 6 hours, 124 M of 500 M opens = 25%
planned with the average and all spare: 21 machines, at the peak 101% busy
```

The last line is a warning too. Suppose he adds all the usual spare to the average. Then he has 21 machines with 84 vCPUs, and the evening needs 85 of them. They're overloaded every evening, with all three zones up: the peak has eaten the whole spare.

- **Count the people who come today**, not everybody who has ever registered. Only they cause load.
- **One tap can be many requests.** Here one open is one request. An app that asks for the list, 20 posts and 20 pictures one by one sends 41 for the same open.
- **Where does 2.94 come from?** It's chosen so that the peak is a round 17,000. It's close to the festival's 3, and in a running system you read it from yesterday's curve. How it comes about, and why some products have 20, is in [Average & Peak Traffic](../average-peak-traffic/README.md).

<a id="es-09"></a>
## `ES-09` CPU to Machines
<!-- Estimation Steps |  | From 85 busy vCPUs to 54 machines, with one zone gone -->
A grill makes 300 sausages an hour because each needs 8 minutes of one of its 40 places. A vCPU answers 200 feeds a second because each needs 5 ms of it. So requests per second, times the seconds that each needs, is the number of busy vCPUs.

```text
17,000/s x 0.005 s                        = 85 busy vCPUs
/ 0.60 allowed after losing a zone        = 141.7 vCPUs in the two zones that remain
/ 2 zones = 70.8, / 4 per machine = 17.7  = 18 machines per zone
x 3 zones                                 = 54 machines = 216 vCPUs
```

85 is the smallest number that could ever work, with every vCPU busy all the time. Rent more, for two reasons. People don't come evenly. If the machines are nearly always busy, a line from a bad second is never worked off before the next bad second, and it gets longer and longer ([Queueing & Utilization](../../../reliability-performance/performance-laws/queueing-utilization/README.md)), so 60 % is the goal. And a whole zone can fail: that's the gas bottle.

![Three zones of 18 machines. Zone C has no power. The machines in zones A and B are filled to 59 percent](./figures/zones.svg)
*Figure 8: The worst evening that was planned for. A third of the machines is gone, and the others still have room.*

| Moment | Machines | Busy (**calc**) |
|---|---:|---:|
| Average second | 54 | 28.9 / 216 = 13 % |
| Evening peak | 54 | 85 / 216 = 39 % |
| Evening peak, one zone gone | 36 | 85 / 144 = 59 % |

- **CPU time isn't waiting time.** The person at the phone waits 38 ms for the feed. For 8.6 of them the request is inside a machine, 5 computing and 3.6 waiting. The rest is 23 ms for the way there and back and 6.4 for the 40 KB themselves ([Latency Numbers](../latency-numbers/README.md)).
- **How many opens are in the machines at the same moment?** If 10 guests a minute come into a shop and each stays 3 minutes, 30 are inside. In the same way 17,000 a second, each inside for 8.6 ms, are 17,000 × 0.0086 = 146 at once ([Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md)).
- **Measure CPU time on a busy machine.** On many machine types two vCPUs share one core, the physical worker in the chip. On others each vCPU has a core for itself [[1]](#r1). If two share, a request that was measured alone looks faster than it is in the evening.
- **The spare zone is the expensive part.** Without it, 142 vCPUs = 36 machines would do. It costs 18 machines, 50 % more.

<a id="es-10"></a>
## `ES-10` Bandwidth
<!-- Estimation Steps |  | How 17,000/s of 40 KB fill a cable, and which limit comes first -->
The window of the stall: how much goes out in the busiest second? Requests per second, times bytes per answer, times 8 bits.

| Question | Calculation | Result (**calc**) |
|---|---|---:|
| Peak | 17,000 × 40 KB × 8 | 5.44 Gbit/s |
| Average | 5,787 × 40 KB × 8 | 1.85 Gbit/s |
| Out per month | 5,787 × 40 KB × 2.628 M s | 608 TB |
| In per month | 116 × 2 KB × 2.628 M s | 0.6 TB |

The peak decides how thick the cables must be. The average pays the bill, because transfer is sold by the GB.

**Which limit comes first?** Take one big server with 32 vCPUs, each with its own core, and a network card of 25 Gbit/s. Its CPU ends at 32 / 0.005 = 6,400 opens a second. Its card ends at about 73,500. The CPU gives up 11 times earlier, so a faster card would be wasted money. For a server that only sends films it's the other way round. At the festival: 12 grills and one window would be just as useless as one grill and 6 windows.

<a id="es-11"></a>
## `ES-11` Disk Space
<!-- Estimation Steps |  | Why a year of posts needs six times its size -->
Frieda's fridges are filled once and empty on Sunday. Praça's fridge is never emptied. Every day 10 M posts come in, and all of them stay.

![Four bars. 7.3 TB of posts, 10.2 with indexes, 30.7 with three copies, 43.8 with room to spare](./figures/disk.svg)
*Figure 9: The posts themselves are the smallest part. Most of the disk holds copies and air. Computed by estimate.py.*

| Step | Factor | After one year (**calc**) |
|---|---:|---:|
| The posts: 10 M × 2 KB × 365 | | 7.3 TB |
| Indexes, and leftovers of old versions of a post | × 1.4 | 10.2 TB |
| 3 copies, one in each zone | × 3 | 30.7 TB |
| Disks at most 70 % full | / 0.7 | 43.8 TB |

- **Space isn't the only limit.** 17,000 opens × 20 posts = 340,000 posts are read each second at the peak, 680 MB, while people write only 340 new posts in the same second. A disk can only do so many reads a second. Most opens want new posts, and one day of them is 10 M × 2 KB = 20 GB, which fits into the memory of one or two machines. Such a store in memory is called a **cache** ([Cache-Aside](../../caching-strategies/cache-aside/README.md)).
- **For an unknown system** start with a factor of 6 and expect 3 to 10 (**typ**). Where the 1.4 comes from is counted byte by byte in Level 3.
- **Copies aren't backups.** Whoever deletes a post by mistake deletes it in all three. A backup in a cheap store at $0.023 per GB adds 7.3 TB = $168 a month.
- **How this grows over five years** is in [Storage & Bandwidth Growth](../storage-bandwidth-growth/README.md).

<a id="es-12"></a>
## `ES-12` Cost per User
<!-- Estimation Steps |  | What one person costs, and which part of the bill is worth a fight -->
Multiply each thing by its price, add, and divide by the people. The sum says whether you can pay it. The price per person says whether the product can.

| Part | Calculation | Dollars a month (**calc**) | Share |
|---|---|---:|---:|
| Machines | 54 × $0.192 × 730 h | 7,569 | 17 % |
| Disks | 43,800 GB × $0.08 | 3,504 | 8 % |
| Transfer to the internet | 608,333 GB in four price steps | 34,308 | 76 % |
| **Sum** | | **45,381** | |

Transfer by hand: 10,240 × 0.09 + 40,960 × 0.085 + 102,400 × 0.07 + 454,733 × 0.05 = 922 + 3,482 + 7,168 + 22,737 = $34,308, with the cents.

- **Per person**: $45,381 / 50 M = $0.0009 a month, about one cent a year.
- **The transfer is Praça's sausage.** Frieda learned that the grills are a tenth of her costs. Here a programmer who makes the program twice as fast saves $3,785 a month. One who makes the answer half as large saves $15,208, four times as much.
- **What's missing**: the machines for the database and the cache, logs, support, a second system for tests, people. Multiply a bill like this by 2 to 3 before you show it to anyone (a rule of thumb, **set**).
- **At a hundredth of the traffic** everything turns around: about $550 of transfer and three small machines. Then the largest cost is the salary of whoever runs it.

The six lines give one number each. But "10 opens" was a guess, and so were the 5 ms. How far can the $45,381 be off, and what do 40 KB and 2 KB really consist of?

# Level 3: Under the hood
How wrong Praça's envelope can be and why, what its bytes consist of, and what no envelope shows.

<a id="sm-13"></a>
## `SM-13` Estimate in Slow Motion
<!-- Doubt | How wrong can it be | How the range of the result grows with each line -->
Frieda told the man with the grills: "between 5 and 20, probably about 10". Praça's envelope deserves the same honesty. So each input gets a **range**: a factor by which the truth may lie above or below, in 90 of 100 cases.

| Input | Middle | Range, 90 % (**set**) | Why |
|---|---:|---|---|
| Users a day | 50 M | ÷ or × 1.2 | counted, but next year's growth isn't |
| Opens per user | 10 | ÷ or × 2 | a guess, like the one sausage each |
| Seconds of a day | 86,400 | exact | |
| Peak factor | 2.94 | ÷ or × 1.5 | seen at a similar app |
| CPU per open | 5 ms | ÷ or × 2 | the program isn't finished |
| Size of an answer, size of a post | 40 KB, 2 KB | ÷ or × 2 each | only for the bill |

![Slow motion in six steps. Each line of the estimate gets a bar with its middle value, and the wider the bar, the wider the range. 50 M users is narrow. Times 10 opens is much wider. Divided by 86,400 seconds stays the same. Times 2.94 is a little wider. Times 5 ms is the widest, 29 to 249 busy vCPUs. The machines have the same width, 18 to 156](./figures/steps.svg)
*Figure 10: Known numbers don't widen the range, guesses do. The width of a bar is its factor on a logarithmic scale, computed by estimate.py.*

The same six steps, as [estimate.py](estimate.py) prints them (lowest, middle, highest):

```text
$ python3 estimate.py steps
50 M users a day         41,666,667     50,000,000     60,000,000   within a factor of 1.20
x 10 opens each         244,174,587    500,000,000  1,023,857,573   within a factor of 2.05
/ 86,400 seconds              2,826          5,787         11,850   within a factor of 2.05
x 2.94 at the peak            7,461         17,000         38,733   within a factor of 2.28
x 5 ms of CPU                    29             85            249   within a factor of 2.93
machines                         18             53            156   within a factor of 2.93
all four wrong in the same direction: 7.2
```

| Step | What happens | At the festival |
|---:|---|---|
| 1 | The number of people is nearly certain | sold tickets |
| 2 | One guess, and the range jumps from 1.2 to 2.05 | "one sausage each" |
| 3 | A division by a known number changes the value and not the doubt | five hours |
| 4 | A smaller guess adds little, from 2.05 to 2.28 | how many come when the band stops |
| 5 | The second big guess: 2.93 | how long a sausage needs, if she had never grilled one |
| 6 | Rules (60 % busy, a spare zone) turn vCPUs into machines | 2 spare grills |

One row by hand: after line 2 the factor is 2.05 and not 1.2 × 2 = 2.4, and at the end it's 2.93 and not 7.2. Why errors grow more slowly than their product is the topic after the next one. The middle is 53 here and 54 on the envelope, because machines come in whole numbers and in three equal zones.

"Between 18 and 156 machines" sounds weak. It's a useful answer all the same: not one, and not a thousand. The design for 20 machines is the same as for 150. A design for 5,000 would be another one.

<a id="sm-14"></a>
## `SM-14` Dominant Input
<!-- Doubt |  | Which of six inputs is worth an afternoon of measuring -->
Frieda didn't count the places on her grill twice. She made one phone call about the wildest guess. Which call is it for Praça? Take the envelope, change **one** input to both ends of its range, and write down what the result does. Drawn as bars, the longest on top, this is called a **tornado chart**.

![Six bars around the line at 45,381 dollars, longest first. Opens per user: 26,388 to 83,366. Size of the answer: 30,172 to 75,797. Users: 39,050 to 53,146. CPU per open: 41,596 to 52,949. Peak factor: 42,858 to 49,165. Size of a post: 43,629 to 48,885](./figures/tornado.svg)
*Figure 11: Two of six guesses can almost double the bill. The other four move it much less. Computed by estimate.py.*

```text
$ python3 estimate.py inputs
opens  x or / 2      26,388   83,366   moves the bill by  56,978
kb     x or / 2      30,172   75,797   moves the bill by  45,625
users  x or / 1.2    39,050   53,146   moves the bill by  14,096
cpu    x or / 2      41,596   52,949   moves the bill by  11,353
peak   x or / 1.5    42,858   49,165   moves the bill by   6,307
kb_in  x or / 2      43,629   48,885   moves the bill by   5,256
answer packed to 35 %: transfer 14,537 instead of 34,308, bill 25,610
all at once: 90 % between 23,412 and 106,680, middle 47,073, mean 53,757
```

One row by hand: 20 KB instead of 40 halves the transfer to 304,167 GB. That costs 11,571 for the first 153,600 GB + 150,567 × 0.05 = $19,100 instead of $34,308. The bill falls by $15,208, to $30,172. It doesn't fall by half of the transfer, because the first gigabytes are the dearest.

**All six at once** is the last line. If every input is wrong within its range, the bill lies between $23,000 and $107,000 in 90 of 100 worlds. The middle is $47,000 and the mean $54,000. So the answer to the meeting holds: it's tens of thousands, not millions.

- **Measure the size of the answer first.** Opens per user move the bill more, but only a running product can tell you. An answer you can weigh today ([Feed Answer Byte by Byte](#pa-18)).
- **The answer decides what to work on.** Packing the text of the answer to 35 % of its size saves almost $20,000 a month. Making the program twice as fast saves $3,785. Without this picture a team argues about the programming language.
- **The dominant input changes with the question.** For the number of machines, opens and CPU time count equally, and the size of the answer doesn't matter at all. So name the question first.
- **A sum is kinder than a product.** The machines may be off by a factor of 2, and the bill moves by 17 % at most, because they're a small part of it.

<a id="sm-15"></a>
## `SM-15` Error Propagation & Logarithms
<!-- Doubt |  | Why four guesses that are off by 2 are rarely off by 16 together -->
Four friends each guess a number, and each may be off by a factor of 2. Multiply the four. In the worst case the result is off by 2 × 2 × 2 × 2 = 16. But for that, all four must be wrong in the same direction. Usually one guesses too high and another too low, and their errors cancel in part.

To see how much, change the ruler. On this ruler each step to the right is a doubling: 1, 2, 4, 8, 16. "A factor of 2 too high" is one step to the right, "too low" is one step to the left. Multiplying has become walking.

![Two rulers on which each step is a doubling. Above, four arrows walk to the right and end at 16 times. Below, two arrows cancel each other and the walk ends at 4 times](./figures/doublings.svg)
*Figure 12: Four errors of one step each end four steps away only if all of them walk in the same direction.*

The number of steps is called the **logarithm**: log₂(16) = 4, because 2 × 2 × 2 × 2 = 16. With coins instead of friends, 2 of the 16 possible walks go four steps in one direction, 8 end two steps away, and 6 end where they began (**calc**).

How far does such a walk go in general? Independent steps add like the two short sides of a right-angled triangle. One step east and one step north leave you √(1² + 1²) = 1.41 steps from the start, and not 2. So square the steps, add them, take the root:

```text
four guesses, 1 step each          sqrt(1 + 1 + 1 + 1) = 2 steps       = a factor of 2^2 = 4
all wrong in the same direction    1 + 1 + 1 + 1       = 4 steps       = a factor of 2^4 = 16

Praca's machines, in steps         users   log2(1.2) = 0.26            squared 0.07
                                   opens   log2(2)   = 1.00                    1.00
                                   peak    log2(1.5) = 0.58                    0.34
                                   CPU     log2(2)   = 1.00                    1.00
                                   sqrt(2.41) = 1.55 steps             = a factor of 2^1.55 = 2.93
```

Here 400,000 sets of four guesses are drawn at random, each guess within a factor of 2 in 90 % of the cases. The formula says 4 and 16:

```text
$ python3 estimate.py doubt
independent       90 % within a factor of  4.01, mean / median 1.43
all off together  90 % within a factor of 16.05, mean / median 4.14
a 90 % range that catches 41 % of the truths is 3.1 times too narrow: a factor of 2 should have been 8.3
```

| Guesses, a factor of 2 each | Independent, 2^√n | All in one direction, 2ⁿ |
|---:|---:|---:|
| 1 | 2.0 | 2 |
| 2 | 2.7 | 4 |
| 4 | 4.0 | 16 |
| 9 | 8.0 | 512 |

- **The worst guess rules the root.** One input that's off by 10 (3.3 steps) and three that are off by 2 give √(11 + 3) = 3.7 steps, a factor of 13. Measuring the bad one leaves 3.3. Measuring a good one leaves 12.
- **When the root is wrong**: if one hopeful person made all the guesses, or two inputs share a cause. On the day of a success, users and opens per user both rise. Then the errors walk together, and 16 is the honest number.
- **Splitting a guess helps only if you know the parts better.** One direct guess within a factor of 3 beats a chain of nine guesses within 2 each, which ends at 8.

<a id="sm-16"></a>
## `SM-16` Median, Mean & a Safe Number
<!-- Doubt |  | Why the middle value is enough in only half of the cases -->
Frieda's guess of 10 grills lies between 5 and 20. That range isn't even: it's 5 below and 10 above. An estimate that's a product can be "half" or "twice", and twice is farther away than half. So the results form a hill with a long tail to the right.

![A histogram with a hill between 20 and 60 machines and a long tail to the right, up to 240. Lines mark the median at 54, the mean at 67, and 123 machines, which are enough in 90 of 100 worlds. An orange curve lies on the bars](./figures/machines.svg)
*Figure 13: Praça's machines in 200,000 possible worlds. The bars are drawn at random by estimate.py, the orange curve is the formula. 1 % of the worlds need more than 240 and aren't shown.*

```text
$ python3 estimate.py machines
drawn:   90 % between 21 and 156, median 54, mean 67.2
formula: 90 % between 18.1 and 155.9, median 53.1, mean 65.8 (not rounded up)
  54 machines are enough in 51% of the worlds, formula 51%
  90 machines are enough in 79% of the worlds, formula 79%
 123 machines are enough in 90% of the worlds, formula 90%
 156 machines are enough in 95% of the worlds, formula 95%
54 machines, all zones up, every vCPU busy: 92%, one zone gone: 79%
```

- **Median**: half of the worlds need fewer, half need more. That's the 54 of the envelope. Its other name is "enough in one case out of two".
- **Mean**: the average of all worlds, 67. The few very large results pull it up. In formula: mean = median × e^(σ²/2), with σ = ln(2.93) / 1.645 = 0.654, so 53.1 × 1.24 = 65.8. Rounding up to three equal zones adds the last machine. If you add up the budgets of many projects, add means, because medians come out too low.
- **A safe number**: for "enough in 90 of 100 worlds" go 1.28 σ to the right: 53.1 × e^(1.28 × 0.654) = 123 machines.
- **Spare capacity isn't there for a wrong estimate.** With 54 machines, all zones up and every vCPU busy all the time, Praça survives in 92 % of the worlds. But then the spare zone and the 60 % are used up, and that's no place to run a service.

Should Praça rent 123 machines? No. Machines can be rented within minutes, so start with 54, measure, and be *able* to go to 123: that means the limits of the cloud account, the price and the database. If they had to be bought half a year ahead, 123 would be the better number. What it costs to be wrong decides which number of the hill you take. That's [Capacity Planning](../../../reliability-performance/performance-practice/capacity-planning/README.md).

<a id="sm-17"></a>
## `SM-17` Calibration of Guesses
<!-- Doubt |  | Why a "90 % sure" range is right in only 41 % of the cases -->
"I'm 90 % sure that it's between 5 and 20." If you say that about a hundred things, about ninety of them should be true. People who can do that are called *calibrated*, and most aren't.

In a study by McKenzie and others, students and people who work in the IT industry gave 90 % ranges for questions about their university and about the IT industry. The first group of questions, all of them percentages, was answered with ranges that held the truth in 41 % of the cases [[2]](#r2). In their own field, people did hardly better: 44 % against 41 %. The experts' guesses were closer to the truth, but their ranges were narrower too, and the two effects canceled out.

![Two squares of 100 dots. On the left 90 dots are filled: what people said. On the right 41 are filled: how often the truth was inside](./figures/calibration.svg)
*Figure 14: People said "I'm 90 % sure" and were right in 41 of 100 cases. Numbers from the study [[2]](#r2).*

What does this mean for the envelope? If the guesses are bell-shaped on the ruler of doublings, a range that catches 41 % is 3.1 times too narrow. Whoever said "within a factor of 2" should have said "within a factor of 8" (**calc**, last line of the `doubt` output above). So:

- **Ask for the ends, not for the middle.** "At which number would you be shocked?", once upwards and once downwards.
- **Look for a reason why you're wrong** before you write the range down. Is there a day like nine o'clock?
- **Keep the old envelopes.** Compare each with what came. Ten estimates with their results tell you your own factor, and nobody else can.
- **Widen what nobody has measured.** 1.2 is fine for a number from yesterday's log. A factor of 2 is brave for a program that doesn't exist yet.

<a id="pa-18"></a>
## `PA-18` Feed Answer Byte by Byte
<!-- Real Bytes | What the numbers are made of | How much of 40 KB is text that somebody wrote -->
Frieda put a sausage on the scales: 100 grams. So let's weigh an answer. [answer.py](answer.py) builds a feed of 20 posts, as Praça's servers would send it. The texts come from "Alice's Adventures in Wonderland" [[3]](#r3), so that they're real English, and everything else is made up. This is the first of the 20 posts, in full:

```text
$ python3 answer.py 0
{
  "id": 9120000000000000,
  "type": "post",
  "created_at": "2026-12-22T19:59:07.000Z",
  "author": {
    "id": 31787888,
    "handle": "reader_3937",
    "display_name": "Reader 1",
    "verified": false,
    "avatar_url": "https://img.praca.example/695985aa3d539e39ac1940221147947c/w96.jpg?e=1766430000&s=47e630b2420b0901c5687fcaf6bae307"
  },
  "text": "So she was considering in her own mind (as well as she could, for the hot day made her feel very sleepy and stupid), whether the pleasure of making a daisy-chain would be worth the trouble of getting up and picking the daisies, when suddenly a White Rabbit with pink eyes ran close by her.",
  "language": "en",
  "media": [
    {
      "kind": "image",
      "width": 1080,
      "height": 1350,
      "small_url": "https://img.praca.example/37a93dc7adf4dc06559403cc045dee4f/w360.jpg?e=1766430000&s=e9d4b773d65a718adb6fc9152f0d4472",
      "large_url": "https://img.praca.example/37a93dc7adf4dc06559403cc045dee4f/w1080.jpg?e=1766430000&s=b1f568554aa6f7036144e88a5dc26f5a"
    },
    {
      "kind": "image",
      "width": 1080,
      "height": 1350,
      "small_url": "https://img.praca.example/001555e267affed2a5b9d90abafd6ab8/w360.jpg?e=1766430000&s=ab0b2bdf40dec236a1da0f0f3f099d71",
      "large_url": "https://img.praca.example/001555e267affed2a5b9d90abafd6ab8/w1080.jpg?e=1766430000&s=36f0835baed311bd100aa57b9bd9a3f2"
    }
  ],
  "counts": {
    "likes": 4048,
    "comments": 53,
    "shares": 0
  },
  "viewer": {
    "liked": false,
    "saved": false,
    "follows_author": true
  },
  "rank_score": 0.3528417944908142
}
```

On the wire the line breaks and spaces between the fields are gone. All 20 posts together, sorted by what the bytes are for:

```text
$ python3 answer.py
text that people wrote      22,830 bytes   57%
addresses of pictures        8,195 bytes   20%
field names                  4,768 bytes   12%
numbers, true and false      1,579 bytes    4%
names, dates, language       1,393 bytes    3%
brackets, colons, commas     1,266 bytes    3%
20 posts together           40,031 bytes, 2,002 per post
after gzip                  14,171 bytes, 35% of it
```

![Six bars. Text that people wrote 22.8 KB, addresses of pictures 8.2, field names 4.8, numbers 1.6, names and dates 1.4, brackets and commas 1.3](./figures/answer.svg)
*Figure 15: A little more than half of the answer is what somebody wrote. The rest tells the phone what is what. Computed by answer.py.*

- **"2 KB per post" is now a count**: 40,031 / 20 = 2,002 bytes. The texts were chosen so that it comes out there. Weigh a real answer of your own app instead: the browser's developer tools show the size of each.
- **An address of a picture has 114 to 116 bytes**, as much as a short sentence. 70 of them make 8 KB. 32 signs of each are a signature that proves the address is genuine, and random signs like these can be packed to little more than half.
- **Field names repeat 20 times**, `"follows_author"` and all. That looks wasteful, and packing removes nearly all of it.
- **Packed with gzip, 35 % are left.** Phones and browsers unpack it by themselves. For Praça that's $14,537 instead of $34,308 of transfer, and a bill of $25,610 (**calc**, estimate.py). It costs CPU time in return, and that input should then be measured again.
- **The pictures aren't in it**, only their addresses. One picture of 200 KB weighs as much as five feeds. They come from another system, a [Content Delivery Network](../../../networking/proxies-cdns/content-delivery-networks/README.md).

<a id="pa-19"></a>
## `PA-19` Row Byte by Byte
<!-- Real Bytes |  | What a database adds to a post, and why 2 KB is a special size -->
Frieda's sausages come in boxes, and the boxes need space in the fridge too. In a database each post is a **row**, and PostgreSQL packs each row like this. It was asked for the raw bytes of one small post with [row.sql](row.sql), on version 17.10:

```sql
CREATE TABLE one (id bigint, author_id bigint, created_at timestamptz, visibility smallint, body text);
INSERT INTO one VALUES (9120000000000000, 31000042, '2026-12-22 19:59:07+00', 1, 'Fireworks at nine!');
SELECT lp_len AS bytes, t_hoff AS header, encode(t_data, 'hex') AS columns FROM heap_page_items(get_raw_page('one', 0));
```

```text
 bytes | header |                                          columns
-------+--------+--------------------------------------------------------------------------------------------
    69 |     24 | 00005a7897662000ea05d90100000000c098f22c3d06030001002746697265776f726b73206174206e696e6521
```

![A row in three strips. 24 bytes of header, then id, author and time with 8 bytes each, then 2 bytes of visibility, one length byte, 18 bytes of text and 3 empty bytes](./figures/row.svg)
*Figure 16: The post says 18 letters. Its row takes 72 bytes.*

| Bytes (hexadecimal, two signs each) | What | Value |
|---|---|---|
| not shown, 24 | header: which transaction wrote the row and which one deleted it, its place, flags. 23 bytes and one to fill up [[4]](#r4) | |
| `00005a7897662000` | `id`, lowest byte first | 9,120,000,000,000,000 |
| `ea05d90100000000` | `author_id` | 31,000,042 |
| `c098f22c3d060300` | `created_at`, millionths of a second since 1 January 2000 | 22 December 2026, 19:59:07 |
| `0100` | `visibility` | 1 |
| `27` | length of the text with this byte, times 2, plus 1 | (0x27 - 1) / 2 = 19 |
| `4669...6521` | `body` | Fireworks at nine! |

- **Alignment.** A number of 8 bytes must begin at a multiple of 8, and so must each row. So 69 becomes 72. The order of the columns matters: three small and three large columns, mixed, took 72 bytes, and with the large ones first 54 (part B of the program).
- **Outside the row**: 4 bytes in the list at the start of the page say where the row lies [[4]](#r4). And each index holds one entry for it.

Now posts of three sizes, 10,000 of each. The indexes exist from the start and grow with every post, as in a running system. The numbers are bytes for one post:

```text
  name  | raw  | heap | other | pkey | author | search | without_search | with_search
--------+------+------+-------+------+--------+--------+----------------+-------------
 small  |  126 |  158 |     3 |   24 |     40 |    236 |           1.79 |        3.67
 2 KB   | 1966 | 2048 |     3 |   24 |     40 |    919 |           1.08 |        1.54
 2.1 KB | 2126 |  134 |  2680 |   24 |     40 |    708 |           1.35 |        1.69
```

`raw` is the data alone, `heap` the table, `other` its side storage. `pkey` finds a post by its number, `author` all posts of a person in order, and `search` finds posts by their words.

- **Small rows are mostly packaging**: 126 bytes of data need 225, a factor of 1.79, and 3.67 with search.
- **2 KB fits exactly.** A page has 8,192 bytes, four rows of 1,996 fill it, and 8,192 / 4 = 2,048.
- **A little more than 2 KB falls off an edge.** When a row is wider than about 2 KB, PostgreSQL compresses its long fields or moves them to a second table called TOAST [[5]](#r5). Here most texts moved, and the 160 bytes more cost 763. Every read of the text now takes a second lookup.
- **Finding posts by their words is the expensive index**, almost half as large as the posts. Built in one go at the end, it had only 446 bytes a post instead of 919. That it's smaller for 2.1 KB fits its format: it stores distances between the places of posts [[6]](#r6), and sixty short rows on a page lie closer together than four long ones.
- **So where does the 1.4 come from?** 1.08 without search and 1.54 with it. Add dead rows: an `UPDATE` writes a new version and leaves the old one, and PostgreSQL cleans a table only after 20 % of its rows are dead [[7]](#r7). That's up to 0.2 × 1.04 = 0.21 more: 1.29 to 1.75. The 1.4 lies between, and it's too low for an app that finds posts by their words. It was a guess, and now it's a count with a condition.

<a id="ch-20"></a>
## `CH-20` Top-Down, Bottom-Up & Published Numbers
<!-- Checks | Is it plausible | How a second way to the same number finds a mistake in the first -->
Frieda has two ways to her number of guests in the rush. From above: 5,000 guests, one sausage each, three times the average. From below: last year Jonas's four grills ran without a break from nine to eleven and made 2,400 sausages, and 1,100 people got none. So 3,500 came in those two hours, which fits the 3,000 and 500 of the envelope. If both ways end near each other, the number is probably fine. If not, one of them has a mistake, and now you know that before Saturday.

```mermaid
flowchart TB
    U["Top-down<br/>50 M users x 10 opens"] --> R{"How much comes?<br/>17,000/s"}
    L["Bottom-up<br/>log of 50,000 testers"] --> R
    C["Top-down<br/>5 ms of CPU per open"] --> P{"What can one do?<br/>480/s"}
    M["Bottom-up<br/>load on one test machine"] --> P
    R --> E["17,000 / 480 = 36,<br/>+ a spare zone = 54"]
    P --> E
```

*Figure 17: Two questions, and each has a second way to its answer that shares nothing with the first.*

By hand, from above: one machine does 4 vCPUs / 0.005 s × 0.60 = 480 a second. From below, somebody sends requests to one real machine until it's 60 % busy, and counts. That checks the 5 ms and nothing else. A mistake in the 17,000 needs its own second way: let 50,000 people try the app, a thousandth of all, and their log should show about 17 opens a second in the evening.

**A published system is the best check.** Stack Overflow published one whole day, 9 February 2016 [[8]](#r8):

| Quantity | Stack Overflow, one day [[8]](#r8) | Per request (**calc**) | Praça | Praça / theirs |
|---|---:|---:|---:|---:|
| Requests | 209,420,973 | 2,424/s | 5,787/s | 2.4 |
| Bytes sent | 1.24 TB | 5.9 KB | 40 KB | 6.8 |
| Time in the program | 1,609,944,301 ms | 7.7 ms | 5 ms of CPU | 0.65 |
| Main web servers | 9 | 269/s each | 107/s each | 0.4 |

- **CPU is plausible.** Their 7.7 ms contain waiting for the database, so the CPU part is smaller.
- **The bytes need a reason.** 6.8 times more per request? Many of their requests are small calls. Per page shown it's 18.7 KB, and a factor of 2 remains. As the answer dominates the bill, it's the thing to measure.
- **The machines are explained.** Theirs are whole servers, Praça's are slices of 4 vCPUs.

Three checks need no other company:

1. **Back to one person.** 608 TB / 50 M users = 12 MB a month for each. A phone plan survives that.
2. **From the other end.** $45,381 for 15.2 billion opens a month = 3 dollars for a million.
3. **Against common sense.** If the chain says that everybody opens the app 240 times a day, a unit is wrong.

<a id="ch-21"></a>
## `CH-21` Limits off the List
<!-- Checks |  | What an envelope can't show: a connection limit, one hot key, a lock -->
Suppose Frieda has her 12 grills, 6 windows and 5 fridges, and one cash box. Paying takes 6 seconds, so 600 people an hour can pay, and 3,000 come. Her envelope is correct in every line, and the evening fails. An estimate answers only for the lines that are on it.

In a system these lines are missing most often:

| Limit | Why the envelope doesn't show it | For Praça (**calc**) |
|---|---|---|
| **Connections** | they grow with the number of machines, not with the load | 54 machines × 20 open connections each (**set**) = 1,080. PostgreSQL allows 100 unless somebody changes it [[9]](#r9) |
| **One hot key** ([Hot Keys](../../cache-operations/hot-keys/README.md)) | the envelope divides the load by all machines, but one popular thing lies on one of them | if the singer's new post is in every second feed (**set**), its place is read 17,000 / 2 = 8,500 times a second, and more machines don't change that |
| **A lock**: only one at a time may change this | the work is short, but it can't be done side by side | if all likes of a post are counted in one row, and each change takes 1 ms (**set**), one post takes 1,000 likes a second, with 54 machines or 5,000 |
| **A limit of the system or the account** | nobody thinks of it before it's reached | open files, threads, machines per account |

**Amazon Kinesis, 25 November 2020.** Kinesis is a service that takes in streams of data. Its team made it *larger* that day, by adding a small number of servers to the front row. Each server there keeps one thread, a line of work, for each of the other servers. So with n servers, each one has n - 1 threads for this, and the new servers pushed *all* of them over the maximum that the operating system was set to allow. The servers couldn't build their maps of the system any more, and requests failed. It took from the morning until 10:23 in the evening to repair everything. The repair was fewer, larger servers and an alarm on the number of threads [[10]](#r10). How many threads were allowed isn't in the report.

The rule from this: for each kind of thing on the envelope ask "what grows with the *number of machines*, and what's its maximum?" In the language of the festival: the seventh window was one too many for the only extension cord.

<a id="rc-22"></a>
## `RC-22` Pokémon GO, July 2016
<!-- Real Cases | What it cost to be wrong | How a worst case of 5 times met a reality of 50 -->
**What people saw.** Within 15 minutes of the start in Australia and New Zealand, far more people played than the makers, Niantic, had expected. The start in the United States was planned for the next day. "Issues emerged around the game's stability", writes Google, whose cloud carried the game [[11]](#r11).

**What had been estimated.** Before the start, the teams had written down a target for the traffic and, very sensibly, a worst case: about 5 times the target. What came was 50 times the target.

![Three bars. Target 1, worst case 5, what came 50](./figures/pokemon.svg)
*Figure 18: The worst case was ten times too small. Traffic relative to the target, from Google's account [[11]](#r11).*

| When | What happened [[11]](#r11) |
|---|---|
| Before the start | target 1, worst case about 5 |
| 15 minutes after the start in Australia and New Zealand | traffic is far above the expectation, Niantic asks Google for reinforcement |
| The day after | the start in the United States was planned for this day |
| The next days | capacity is added, one problem after another is solved, the entrance (the load balancer) is replaced while people play |
| Two weeks after the United States | start in Japan with three times as many new players, without an incident |

**Which line was it?** Line 1, how many come. No care with the other lines would have helped: 50 times is 5.6 doublings, and the range allowed 2.3. A game with a famous name, given away free, isn't a counted number like sold tickets.

**What helped** was not a better estimate but the ability to be wrong. The machines were rented and could grow, "many tens of thousands of cores" in the end [[11]](#r11). The rule: for a number that nobody can know, plan what you'll do at 10 times the worst case, and find out what breaks first. At the festival: 5,000 were expected, 250,000 stood at the gate, and the man with the grills had more in his truck.

<a id="rc-23"></a>
## `RC-23` Mars Climate Orbiter, 23 September 1999
<!-- Real Cases |  | How a missing unit lost a spacecraft -->
**What people saw.** The orbiter had flown to Mars for nine months. On 23 September 1999 it passed behind the planet and was never heard from again.

**What happened inside.** Small thrusters turned the spacecraft now and then, and each firing pushed it a little off its path. A program on the ground, `SM_FORCES`, wrote down how strong each push was, in pound-seconds. The document between the teams demanded newton-seconds, and the navigation program took the numbers as such. One pound of force is 4.45 newtons. So each push was taken as 4.45 times too weak [[12]](#r12).

![Three heights above Mars. 226 km planned, 80 km the lowest that could be survived, 57 km what the later calculation gave, inside the red area](./figures/orbiter.svg)
*Figure 19: The error was small on every day. After nine months it was 169 km. Heights from the board's report [[12]](#r12).*

| When | What happened [[12]](#r12) |
|---|---|
| 11 December 1998 | launch |
| First four months | the files have other mistakes and aren't used. The navigators calculate by hand, with times from e-mails |
| April 1999 | the files work. Within a week it becomes apparent that they contain strange values |
| Until September | the question is asked by e-mail and not followed to its end |
| 23 September 1999 | the orbiter is lost |
| 29 September 1999 | the factor of 4.45 is found |

**Which line was it?** Not a guess at all: every number was measured, and the calculation was right. The unit was missing in the file. **The root cause**, says the board, was the failure to use metric units in one ground file. The rule: a number that crosses from one team to another carries its unit in its name (`impulse_newton_seconds`), and somebody calculates one value in a second way. At the festival: the note says "500" for the sausages, Frieda means kilograms, and the butcher reads pounds.

<a id="rc-24"></a>
## `RC-24` Gimli Glider, 23 July 1983
<!-- Real Cases |  | How a jet took off with less than half of its fuel -->
**What people saw.** Air Canada's flight 143 from Montreal to Edmonton, with 61 passengers and 8 crew, was at 41,000 feet when warning lights came on. The Boeing 767 had run out of fuel about halfway. The pilots glided it down to a disused airbase at Gimli in Manitoba. Nobody died, and nobody was seriously hurt [[13]](#r13).

**What happened inside.** The fuel gauges didn't work that day, so the fuel was measured with sticks under the wings, and calculated by hand. The sticks said 7,682 liters. The flight needed 22,300 kilograms. The 767 was new and counted in kilograms, while the older planes of the fleet counted in pounds. The paper showed "1.77" as the weight of a liter, without a unit. It was pounds [[13]](#r13).

```text
as they calculated                              as it was
7,682 l x 1.77           = 13,597 "kg"          7,682 l x 1.77 / 2.2      =  6,180 kg
22,300 - 13,597          =  8,703 "kg" missing  22,300 - 6,180            = 16,120 kg missing
8,703 / 1.77             =  4,916 l to add      16,120 / 1.77 x 2.2       = 20,036 l to add
```

The man with the fuel truck rounded up and pumped 5,000 liters. That's 5,000 × 1.77 / 2.2 = 4,023 kg, so about 10,200 kg were in the tanks, 46 % of the fuel for the flight.

![Two bars. What everybody read: 13,597 plus 8,703 is 22,300 kg. What was in the tanks: 6,180 plus 4,023, about 10,200 kg](./figures/gimli.svg)
*Figure 20: Every sum was right, and less than half of the fuel was there. Calculated with the numbers of the board of inquiry [[13]](#r13).*

| When | What happened [[13]](#r13) |
|---|---|
| Before the flight | the gauges are blank. The rules didn't allow a takeoff like that |
| Montreal | sticks, 1.77, and 5,000 liters are added instead of 20,000 |
| Ottawa | a second check with sticks, and with the same wrong factor |
| Over Red Lake, Ontario | the engines stop |
| Gimli | landing without engines |

**Which line was it?** The conversion. And look at Ottawa: they checked, but in the *same way*. A second calculation with the same factor finds nothing. **What was changed**: Air Canada took the misleading name "specific gravity" off the fuel form and calls the number a weight conversion factor. The board also recommended sticks that show kilograms. The rule: a check must come from another direction. A liter of water weighs one kilogram, and fuel floats on water. So a liter can't weigh 1.77 kilograms. At the festival: whoever hears "one sausage weighs 1.8 kilograms" doesn't need a calculator.

# Build your own
An estimator in four small programs. It starts as Frieda's envelope and ends by telling you which number to measure.

<a id="by-25"></a>
## `BY-25` Estimator in Four Steps
<!-- Build Your Own | Type it yourself | How a chain of multiplications learns units, ranges and priorities -->
You need Python 3.9 or later and nothing else. Put all files into one folder.

**Step 1: a chain.** The envelope as 15 lines. Each number has one name and stands in one place.

```python
"""Step 1: the festival, a chain of multiplications. Run: python3 chain.py"""
guests, each, hours, rush = 5000, 1, 5, 3          # rush: the busiest hour is 3 times a usual one
places, minutes = 40, 8                            # one grill

sausages = guests * each
usual = sausages / hours
busiest = usual * rush
one_grill = places * 60 / minutes

print(f"{sausages:,} sausages, {usual:,.0f} in a usual hour, {busiest:,.0f} in the busiest")
print(f"one grill makes {one_grill:.0f} an hour")
print(f"planned with the average: {usual / one_grill:.1f} grills")
print(f"planned with the rush:    {busiest / one_grill:.1f} grills")
```

```text
$ python3 chain.py
5,000 sausages, 1,000 in a usual hour, 3,000 in the busiest
one grill makes 300 an hour
planned with the average: 3.3 grills
planned with the rush:    10.0 grills
```

Both plans come from the same numbers. The only difference is `* rush`.

**Step 2: numbers with a unit.** The program can't know yet that `usual` is per hour. Now each number carries its unit, as powers: `open=1, user=-1` is "opens per user". Multiplying adds the powers, so `user` and `per user` cancel. Adding is allowed only if both units are the same.

```python
"""Step 2: numbers that carry their unit. Run: python3 units.py"""
class Q:
    """Q(10, open=1, user=-1) is 10 opens per user."""
    def __init__(self, n, **unit):
        self.n, self.unit = n, {u: p for u, p in unit.items() if p}

    def __mul__(self, other):
        other = other if isinstance(other, Q) else Q(other)
        names = {**self.unit, **other.unit}
        return Q(self.n * other.n, **{u: self.unit.get(u, 0) + other.unit.get(u, 0) for u in names})

    def __truediv__(self, other):
        other = other if isinstance(other, Q) else Q(other)
        return self * Q(1 / other.n, **{u: -p for u, p in other.unit.items()})

    def __add__(self, other):
        if self.unit != other.unit:
            raise TypeError(f"can't add {self} and {other}")
        return Q(self.n + other.n, **self.unit)

    def __repr__(self):
        top = " ".join(u for u, p in self.unit.items() if p > 0)
        low = " ".join(u for u, p in self.unit.items() if p < 0)
        number = f"{self.n:,.0f}" if self.n >= 100 else f"{self.n:.3g}"
        return f"{number} {top}" + (f" per {low}" if low else "")

if __name__ == "__main__":
    users = Q(50e6, user=1, day=-1)                # 50 M different people each day
    opens = Q(10, open=1, user=-1)
    day = Q(86400, second=1, day=-1)
    work = Q(0.005, cpu_second=1, open=-1)
    rate = users * opens / day
    print("rate:", rate)
    print("at the peak:", rate * 2.94)
    print("work:", rate * 2.94 * work)             # CPU seconds per second = busy vCPUs
    print("day the wrong way round:", users * opens * day)
    print("seconds and bytes:", end=" ")
    try:
        Q(5, second=1) + Q(40000, byte=1)
    except TypeError as error:
        print("refused,", error)
```

```text
$ python3 units.py
rate: 5,787 open per second
at the peak: 17,014 open per second
work: 85.1 cpu_second per second
day the wrong way round: 43,200,000,000,000 open second per day
seconds and bytes: refused, can't add 5 second and 40,000 byte
```

Read the third line. CPU seconds per second: that's the number of busy vCPUs, 85. The fourth line has the day upside down. It gives a number without any complaint, but its unit is "open second per day", and nobody ordered that. **The unit that's left over is the test**: if it isn't what you wanted, the formula is wrong.

**Step 3: ranges.** A guess becomes 40,000 random values, one for each possible world. Each world multiplies its own values. `random.gauss` draws numbers from the *bell curve*: most lie near the middle, few far away. Its second value says how wide the bell is, and 90 % of all draws lie within 1.645 times that width, for every bell. That's where the 1.645 comes from. The guess is made on the ruler of doublings from Level 3, with `log` to go onto the ruler and `exp` to come back. At the end, sort the results: the 5th and the 95th of 100 are the ends of the range. The class `Q` needs no change, because `Draws` can be multiplied like a number.

```python
"""Step 3: a range instead of one value. Run: python3 ranges.py"""
import math, random
from units import Q

class Draws:
    """The same number in 40,000 possible worlds."""
    def __init__(self, values): self.values = values
    def __mul__(self, other):
        if isinstance(other, Draws):
            return Draws([a * b for a, b in zip(self.values, other.values)])
        return Draws([a * other for a in self.values])
    __rmul__ = __mul__
    def __rtruediv__(self, one): return Draws([one / a for a in self.values])

def guess(middle, factor, **unit):
    """In 90 of 100 worlds the value lies between middle / factor and middle x factor."""
    step = math.log(factor) / 1.645                # 90 % of a bell curve lie within 1.645 steps
    return Q(Draws([middle * math.exp(random.gauss(0, step)) for _ in range(40000)]), **unit)

def spread(q):
    v = sorted(q.n.values)
    low, middle, high = (v[int(len(v) * share)] for share in (.05, .5, .95))
    return low, middle, high, math.sqrt(high / low)

def chain(**known):
    """Praça's machines before rounding, line by line. A known input has no range."""
    random.seed(6)
    given = dict(users=(50e6, 1.2), opens=(10, 2), peak=(2.94, 1.5), cpu=(0.005, 2))
    f = {name: guess(m, 1 if name in known else x) for name, (m, x) in given.items()}
    yield "users a day", (x := f["users"])
    yield "x opens each", (x := x * f["opens"])
    yield "/ 86,400 s", (x := x / 86400)
    yield "x peak", (x := x * f["peak"])
    yield "x CPU seconds", (x := x * f["cpu"])
    yield "= machines", x * (1 / 0.6 * 3 / 2 / 4)  # 60 % busy, 3 zones for 2, 4 vCPUs each

if __name__ == "__main__":
    for name, q in chain():
        low, middle, high, factor = spread(q)
        print(f"{name:14} {low:>12,.0f} {middle:>12,.0f} {high:>12,.0f}   a factor of {factor:.2f}")
```

```text
$ python3 ranges.py
users a day      41,711,232   50,036,186   59,989,829   a factor of 1.20
x opens each    243,612,432  499,688,821 1,034,242,647   a factor of 2.06
/ 86,400 s            2,820        5,783       11,970   a factor of 2.06
x peak                7,393       16,962       38,844   a factor of 2.29
x CPU seconds            29           85          252   a factor of 2.94
= machines               18           53          157   a factor of 2.94
```

That's the slow motion of Level 3, up to small differences because the values are random: the formula says 2.05, 2.28 and 2.93.

**Step 4: what to measure first.** Pretend that one input is known exactly, and look how much doubt is left. The input that leaves the least is the one for your phone call.

```python
"""Step 4: which input should you measure first? Run: python3 first.py"""
from ranges import chain, spread

def doubt(**known):
    *_, (name, machines) = chain(**known)
    return spread(machines)[3]

print(f"nothing measured: the machines are known within a factor of {doubt():.2f}")
left = {name: doubt(**{name: True}) for name in ("users", "opens", "peak", "cpu")}
for name, factor in sorted(left.items(), key=lambda pair: pair[1]):
    print(f"{name + ' measured:':16} {factor:.2f}")
print(f"opens and cpu:   {doubt(opens=True, cpu=True):.2f}")
```

```text
$ python3 first.py
nothing measured: the machines are known within a factor of 2.94
opens measured:  2.28
cpu measured:    2.29
peak measured:   2.72
users measured:  2.90
opens and cpu:   1.56
```

Opens and CPU are worth the same here (the formula gives 2.28 for both). So take the one that you can measure this afternoon: the CPU time, with one test machine. Counting the users again would be a wasted day.

<a id="by-26"></a>
## `BY-26` Break It
<!-- Build Your Own |  | How to repeat last year's festival, and how a unit error passes unnoticed -->
Two mistakes, both made on purpose. The first is Jonas's evening, hour by hour. The second is a dashboard that shows "500 M opens" without saying for which time. Somebody reads it as "per hour".

```python
"""Break it: plan with the average, and forget a unit. Run: python3 break_it.py"""
from units import Q

arriving = {18: 300, 19: 500, 20: 700, 21: 3000, 22: 500}
for grills in (4, 10, 12):
    line, longest = 0, 0
    for hour, people in arriving.items():
        line = max(0, line + people - grills * 300)    # nobody goes home hungry before 23:00
        longest = max(longest, line)
        if grills == 4:
            print(f"  {hour + 1}:00  {people:>5,} came, {line:>5,} still in line")
    print(f"{grills} grills: longest line {longest:,}, without a sausage at 23:00: {line:,}")
assert sum(arriving.values()) == 5000

opens = 500e6                                          # per day? per hour? The number doesn't say
print(f"read per hour: {opens / 3600:,.0f}/s, so {opens * 24 / 50e6:.0f} opens per person and day")
dashboard = Q(500e6, open=1, day=-1)
print("with its unit: ", dashboard / Q(3600, second=1, hour=-1))
```

```text
$ python3 break_it.py
  19:00    300 came,     0 still in line
  20:00    500 came,     0 still in line
  21:00    700 came,     0 still in line
  22:00  3,000 came, 1,800 still in line
  23:00    500 came, 1,100 still in line
4 grills: longest line 1,800, without a sausage at 23:00: 1,100
10 grills: longest line 0, without a sausage at 23:00: 0
12 grills: longest line 0, without a sausage at 23:00: 0
read per hour: 138,889/s, so 240 opens per person and day
with its unit:  138,889 open hour per day second
```

- **4 grills**: the line grows to 1,800 in one hour and is still 1,100 at eleven. Until nine nothing had shown it.
- **10 or 12 grills**: no line in this simple model, which spreads the guests evenly within each hour. Real guests come in bursts, and ten grills without a free minute would get a line. The two spare ones are for the gas bottle.
- **Read per hour**: 138,889/s instead of 5,787. With the peak and all the rules that's 1,275 machines instead of 54 (**calc**), for $178,704 a month instead of $7,569. Every later step is flawless. "240 opens per person and day" would have shown it.
- **With its unit**, the last line has an "hour" too many above and a "day" too many below. The number is as wrong as before, but now it says so.

Too few machines show up in the first test. Too many show up in no alarm at all, so this second mistake can live for years.

<a id="by-27"></a>
## `BY-27` WhatsApp Check & Exercises
<!-- Build Your Own |  | Does the method hit a real system? Then four tasks with answers -->
WhatsApp published its numbers in early 2014: 465 M users a month, 19 billion messages in and 40 billion out each day, and at the peak 342,000 in and 712,000 out per second [[14]](#r14). So try it: take only the 465 M, guess the rest, and compare.

```python
"""Check the method against a real system: WhatsApp, early 2014. Run: python3 whatsapp.py"""
import random
from ranges import guess, spread

random.seed(6)
monthly = 465e6                                        # published
daily = guess(0.7, 1.3)                                # share of them who come on a day
sent = guess(40, 2)                                    # messages each of them sends
peak = guess(3, 1.5)
day = daily * sent * monthly
second = day / 86400 * peak
for name, q, real in (("messages in a day", day, 19e9), ("in the peak second", second, 342e3)):
    low, middle, high, factor = spread(q)
    print(f"{name:20} {low:>16,.0f} {middle:>16,.0f} {high:>16,.0f}   published {real:>14,.0f}")
print(f"real peak factor: {342e3 / (19e9 / 86400):.2f}, per monthly user and day: {19e9 / monthly:.0f} messages")
```

```text
$ python3 whatsapp.py
messages in a day       6,202,035,954   13,004,071,611   27,543,512,011   published 19,000,000,000
in the peak second            192,590          451,786        1,052,717   published        342,000
real peak factor: 1.56, per monthly user and day: 41 messages
```

Both published numbers lie inside the ranges. But look at the last line. The real peak factor was 1.56, and the guess said 2 to 4.5. That guess was *wrong*. The result is good because another one, the number of messages, was too low, and the two errors canceled. That's the root of Level 3 at work, and also a warning: a result that fits doesn't prove each line. (Whoever wrote these guesses had seen the published numbers before. Yours are a more honest test.)

**1. Next year's festival.** 8,000 guests, but only 4 hours. Everything else stays. How many grills, windows and fridges, and how much for each guest?

<details><summary>Answer</summary>

8,000 / 4 = 2,000 an hour, × 3 = 6,000 in the busiest. That's 20 grills + 2 spare, 10 windows + 1 spare, and 800 kg = 8 fridges. The money: 8,000 + 22 × 50 + 8 × 40 = 9,420 euros.

```text
$ python3 answers.py 1
6,000 an hour, 22 grills, 11 windows, 8 fridges, 9,420 euros, 1.18 a guest
```

60 % more guests need twice the grills for the rush, because the evening is shorter. The price for each guest hardly moves.
</details>

**2. Pictures.** Praça sends the pictures itself. For each open, 5 pictures of 200 KB are really shown. What happens to the cable and to the bill?

<details><summary>Answer</summary>

An open now weighs 40 + 5 × 200 = 1,040 KB, 26 times as much.

```text
$ python3 answers.py 2
141 Gbit/s at the peak, 15,817 TB and 794,725 dollars a month
```

17,000 × 1,040 KB × 8 = 141 Gbit/s, and the transfer alone costs 23 times as much as before. It isn't 26 times, because the additional gigabytes are the cheap ones. With this line on the envelope the project looks for another way to send pictures before it writes any code.
</details>

**3. Two estimates.** Your envelope says 53 machines within a factor of 2.93. A colleague tested one machine and says 40 within a factor of 1.5. What do you write down?

<details><summary>Answer</summary>

Not the middle between them. The narrower range deserves more weight: one divided by the square of its steps. The mean is taken on the ruler of doublings, with logarithms, because the ranges are factors.

```text
$ python3 answers.py 3
41 machines within a factor of 1.46
```

The result lies close to the colleague's and is a little surer than theirs alone. This is right only if the two share no input. If both use the same guess of users, the doubt about that remains whole.
</details>

**4. One measurement.** Praça runs for a week, and now the opens are counted: 8 for each user. How many machines are enough in 90 of 100 worlds, and what was the counting worth?

<details><summary>Answer</summary>

The middle falls to 8/10. The doubt of the opens is gone, and users, peak and CPU leave a factor of 2.28.

```text
$ python3 answers.py 4
middle 42.5, enough in 90 of 100 worlds: 80.8, so 81 machines instead of 123
saved: 5,887 dollars a month
```

About half of the saving comes from the smaller number and the other half from the smaller doubt: with 10 opens counted exactly it would be 101, or 102 in three equal zones.
</details>

The program behind the four answers is [answers.py](build/answers.py):

<details><summary>answers.py</summary>

```python
"""Answers of the exercises. Run: python3 answers.py 1   (or 2, 3, 4)"""
import math, sys

def festival(guests, hours, rush=3):
    busiest = guests / hours * rush
    grills, windows, fridges = math.ceil(busiest / 300) + 2, math.ceil(busiest / 600) + 1, math.ceil(guests * 0.1 / 100)
    euros = guests * 1 + grills * 50 + fridges * 40
    print(f"{busiest:,.0f} an hour, {grills} grills, {windows} windows, {fridges} fridges, {euros:,} euros, {euros / guests:.2f} a guest")

def photos(kb=40 + 5 * 200):
    average = 50e6 * 10 / 86400
    gb = average * kb * 730 * 3600 / 1e6
    dollars = 10240 * .09 + 40960 * .085 + 102400 * .07 + (gb - 153600) * .05
    print(f"{17000 * kb * 8 / 1e6:.0f} Gbit/s at the peak, {gb / 1000:,.0f} TB and {dollars:,.0f} dollars a month")

def combine(*estimates):
    weights = [1 / math.log(factor) ** 2 for middle, factor in estimates]        # a narrow range counts more
    middle = sum(w * math.log(m) for w, (m, f) in zip(weights, estimates)) / sum(weights)
    print(f"{math.exp(middle):.0f} machines within a factor of {math.exp(1 / math.sqrt(sum(weights))):.2f}")

def after_counting(opens=8):
    middle = 50e6 * opens / 86400 * 2.94 * 0.005 / 0.6 * 3 / 2 / 4
    doubt = math.sqrt(sum(math.log(f) ** 2 for f in (1.2, 1.5, 2)))              # users, peak and CPU stay unsure
    safe = middle * math.exp(1.2816 * doubt / 1.645)                             # 90 of 100 worlds lie below
    machines = math.ceil(safe / 3) * 3
    print(f"middle {middle:.1f}, enough in 90 of 100 worlds: {safe:.1f}, so {machines} machines instead of 123")
    print(f"saved: {(123 - machines) * 0.192 * 730:,.0f} dollars a month")

{"1": lambda: festival(8000, 4), "2": photos, "3": lambda: combine((53, 2.93), (40, 1.5)), "4": after_counting}[sys.argv[1]]()
```
</details>

More programs of this page: [estimate.py](estimate.py) prints all tables of Praça, [answer.py](answer.py) weighs a feed, [row.sql](row.sql) looks into PostgreSQL.

# Reference
For looking up: the common mistakes, the formulas and the sources.

<a id="rf-28"></a>
## `RF-28` What People Get Wrong
<!-- Reference | Look it up | Eight beliefs that make envelopes fail -->
| People say | It's different because |
|---|---|
| "On average it fits" | nobody comes in an average hour. Plan with the peak, pay with the average |
| "More digits are more exact" | 5,787 isn't better than 6,000 if one input is off by 2 |
| "Four guesses, each off by 2, so off by 16" | only if all are wrong in the same direction. Independent ones: about 4 |
| "Our estimate is the likely number, so we're safe with it" | it's the median: too small in half of the cases |
| "I'm 90 % sure" | in the study it was 41 % [[2]](#r2). Widen the range, or measure |
| "We checked it twice" | in Ottawa they did, with the same wrong factor. A check needs another way |
| "The estimate fits the real system, so our inputs are right" | errors cancel. WhatsApp's peak factor was far off, and the result was fine |
| "Everything on the envelope fits, so it will work" | the limit that breaks first may have no line: connections, one hot key, a lock, threads |

<a id="rf-29"></a>
## `RF-29` Formulas
<!-- Reference |  | Every step with one worked number -->
| Formula | Worked (**calc**) |
|---|---|
| Rate = per day / 86,400 | 500 M / 86,400 = 5,787/s |
| Peak = average × peak factor | 5,787 × 2.94 = 17,000/s |
| Busy vCPUs = rate × CPU seconds | 17,000 × 0.005 = 85 |
| Rented vCPUs = busy / target × zones / (zones - 1) | 85 / 0.6 × 3 / 2 = 212.5, as whole machines 216 |
| Gbit/s = rate × KB × 8 / 10⁶ | 17,000 × 40 × 8 / 10⁶ = 5.44 |
| TB per month = average rate × KB × 2.628 / 1,000 | 5,787 × 40 × 2.628 / 1,000 = 608 |
| Disk = raw × indexes × copies / fill | 7.3 × 1.4 × 3 / 0.7 = 43.8 TB |
| Open requests = rate × seconds each | 17,000 × 0.0086 = 146 |
| Doubt in steps = √(sum of log₂(factor)²) | four factors of 2: √4 = 2 steps = a factor of 4 |
| σ = ln(factor for 90 %) / 1.645 | ln(2.93) / 1.645 = 0.654 |
| Mean = median × e^(σ²/2) | 53.1 × 1.24 = 65.8 |
| Enough in 90 of 100 = median × e^(1.28 σ) | 53.1 × 2.31 = 123 |

<a id="rf-30"></a>
## `RF-30` Sources
<!-- Reference |  | Where every number comes from -->
The prices and all values of Praça and the festival are **set**. The method itself is shown in a talk by a Google engineer [[15]](#r15), where a page of 30 small pictures is estimated in two ways.

| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Amazon EC2 User Guide, "CPU options for Amazon EC2 instances", as of 22 December 2026 [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-optimize-cpu.html), with its table of threads per core for each type [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cpu-options-supported-instances-values.html) | `read` |
| <a id="r2"></a>2 | C. McKenzie, M. Liersch, I. Yaniv, "Overconfidence in interval estimates: What does expertise buy you?", Organizational Behavior and Human Decision Processes, 2008 [link](https://pages.ucsd.edu/~cmckenzie/McKenzieetal2008OBHDP.pdf) | `read` |
| <a id="r3"></a>3 | L. Carroll, "Alice's Adventures in Wonderland", Project Gutenberg eBook 11 [link](https://www.gutenberg.org/files/11/11-0.txt) | `read` |
| <a id="r4"></a>4 | PostgreSQL 17, "Database Page Layout" [link](https://www.postgresql.org/docs/17/storage-page-layout.html) | `read` |
| <a id="r5"></a>5 | PostgreSQL 17, "TOAST" [link](https://www.postgresql.org/docs/17/storage-toast.html) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17.10, ginpostinglist.c [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/access/gin/ginpostinglist.c) | `read` |
| <a id="r7"></a>7 | PostgreSQL 17, "Automatic Vacuuming" [link](https://www.postgresql.org/docs/17/runtime-config-autovacuum.html) | `read` |
| <a id="r8"></a>8 | N. Craver, "Stack Overflow: The Architecture - 2016 Edition", 17 February 2016 [link](https://nickcraver.com/blog/2016/02/17/stack-overflow-the-architecture-2016-edition/) | `read` |
| <a id="r9"></a>9 | PostgreSQL 17, "Connections and Authentication", max_connections [link](https://www.postgresql.org/docs/17/runtime-config-connection.html) | `read` |
| <a id="r10"></a>10 | Amazon, "Summary of the Amazon Kinesis Event in the Northern Virginia (US-EAST-1) Region", November 2020 [link](https://aws.amazon.com/message/11201/) | `read` |
| <a id="r11"></a>11 | L. Stone, "Bringing Pokémon GO to life on Google Cloud", Google Cloud Blog, 2016 [link](https://cloud.google.com/blog/products/containers-kubernetes/bringing-pokemon-go-to-life-on-google-cloud) | `read` |
| <a id="r12"></a>12 | NASA, "Mars Climate Orbiter Mishap Investigation Board Phase I Report", 10 November 1999 [link](https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf) | `read` |
| <a id="r13"></a>13 | G. Lockwood, "Final Report of the Board of Inquiry Investigating the Circumstances of an Accident Involving the Air Canada Boeing 767 Aircraft C-GAUN", 1985, copy of the FAA [link](https://www.faa.gov/sites/faa.gov/files/2024-12/AirCanada143_C-GAUN.pdf) | `read` |
| <a id="r14"></a>14 | T. Hoff, "How WhatsApp Grew to Nearly 500 Million Users, 11,000 cores, and 70 Million Messages a Second", High Scalability, March 2014, notes on a talk by WhatsApp's Rick Reed [link](https://highscalability.com/how-whatsapp-grew-to-nearly-500-million-users-11000-cores-an/) | `read` |
| <a id="r15"></a>15 | J. Dean, "Designs, Lessons and Advice from Building Large Distributed Systems", LADIS 2009, slides "Back of the Envelope Calculations" [link](https://www.cs.cornell.edu/projects/ladis2009/talks/dean-keynote-ladis2009.pdf) | `read` |
