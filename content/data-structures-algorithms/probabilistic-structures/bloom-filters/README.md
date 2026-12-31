<!-- HP-04.30 | deep | M -->
# Bloom Filters
`HP-04.30` [Data Structures & Algorithms](../../README.md) › Data Structures › Probabilistic Structures · about 58 minutes

A Bloom filter answers one question: have I seen this before? It keeps no names, only marks, so 100 million names fit into 125 MB, the space of about 30 phone photos. Its "no" is always right, and its "yes" means "probably". Databases, browsers and Git put it in front of slow work. After this page you can choose its size, build one, and say when you'd better not.

**Needs**: [Hash Maps & Sets](../../hash-based-structures/hash-maps-sets/README.md), [Bit Manipulation](../../math-bits/bit-manipulation/README.md). **Leads to**: [Count-Min Sketch](../count-min-sketch/README.md), [HyperLogLog](../hyperloglog/README.md), [B+ Trees vs LSM Trees](../../../data-storage/engine-internals/b-plus-trees-vs-lsm-trees/README.md), [Design a Concurrent Bloom Filter](../../../low-level-design/concurrency-problems/design-a-concurrent-bloom-filter/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Record Shop with a Cellar</a></td><td>How a board full of pins saves an old man most of his stairs</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">A Walk for Nothing</a></td><td>Why "maybe" is sometimes wrong, why pins must stay, and what to do with a full board</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Pins to Bits</a></td><td>The same board inside a computer, its words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Filter Basics -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Filter Basics</h3>
    <h8>From a key to its bits</h8></td>
    <td nowrap><code>BF-04</code></td><td><a href="#bf-04">Add & Ask</a></td><td>What happens to the bits, step by step, in a filter that fits on one line</td></tr>
    <tr><td nowrap><code>BF-05</code></td><td><a href="#bf-05">One-Sided Error</a></td><td>Why "no" is certain, why "yes" isn't, and the five conditions behind that</td></tr>
    <!-- Size & Error -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Size & Error</h3>
    <h8>How often it's wrong</h8></td>
    <td nowrap><code>SZ-06</code></td><td><a href="#sz-06">Error Rate</a></td><td>The chance of a wrong yes, first with pins and then as a formula</td></tr>
    <tr><td nowrap><code>SZ-07</code></td><td><a href="#sz-07">Bits per Key & Number of Hashes</a></td><td>How much memory an error rate costs, and why neither 1 nor 16 hash functions is right</td></tr>
    <!-- Everyday Use -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Everyday Use</h3>
    <h8>Where filters stand</h8></td>
    <td nowrap><code>US-08</code></td><td><a href="#us-08">A Database Asks Its Files</a></td><td>How ten files are asked for one key without reading ten files</td></tr>
    <tr><td nowrap><code>US-09</code></td><td><a href="#us-09">Settings in Real Systems</a></td><td>What you type to get a filter, and which default surprises people</td></tr>
    <tr><td nowrap><code>US-10</code></td><td><a href="#us-10">When a Filter Pays</a></td><td>One subtraction that tells whether to use a filter at all</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- Inside a Filter -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Inside a Filter</h3>
    <h8>One question, two hashes, five bytes</h8></td>
    <td nowrap><code>SM-11</code></td><td><a href="#sm-11">A No & a Wrong Yes</a></td><td>Mila's no and Ignaz's walk again, now in nanoseconds</td></tr>
    <tr><td nowrap><code>SM-12</code></td><td><a href="#sm-12">Double Hashing</a></td><td>How two hashes make seven places, and when that goes wrong</td></tr>
    <tr><td nowrap><code>SM-13</code></td><td><a href="#sm-13">A Filter in Git, Byte by Byte</a></td><td>Five bytes that Git wrote on this computer, and what each bit says</td></tr>
    <!-- Limits -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Limits</h3>
    <h8>Full boards, empty holes, small filters</h8></td>
    <td nowrap><code>LF-14</code></td><td><a href="#lf-14">Saturation</a></td><td>What happens when more keys come than planned, and four ways out</td></tr>
    <tr><td nowrap><code>LF-15</code></td><td><a href="#lf-15">Deletion & Counting Filters</a></td><td>Why a cleared bit denies somebody else, and what it costs to count instead</td></tr>
    <tr><td nowrap><code>LF-16</code></td><td><a href="#lf-16">Small Filters & the Formula</a></td><td>How far the usual formula is off, and in which direction</td></tr>
    <tr><td nowrap><code>LF-17</code></td><td><a href="#lf-17">Joining Filters</a></td><td>How two filters become one with a single OR, and what doesn't work</td></tr>
    <!-- Speed & Space -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Speed & Space</h3>
    <h8>What a question costs</h8></td>
    <td nowrap><code>CP-18</code></td><td><a href="#cp-18">Cache Lines & Blocked Filters</a></td><td>Why seven looks can mean seven trips to memory, and how to make it one</td></tr>
    <tr><td nowrap><code>CP-19</code></td><td><a href="#cp-19">Space Floor & Relatives</a></td><td>How small any such filter can get, and which others come closer</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Where filters failed or were replaced</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Cloudflare's Duplicate Lines, 2020</a></td><td>A program that got faster when the filter was thrown out</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Git's Two Kinds of Bytes, 2023 to 2024</a></td><td>How the same filter says maybe on one computer and a wrong no on another</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Chrome's Dangerous Websites, 2011 to 2012</a></td><td>Why a sorted list with no errors was smaller than the filter</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From 16 bits to ten files</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Four Steps to a Working Filter</a></td><td>Add and ask, any size, joining, and a database that asks its files</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It & Exercises</a></td><td>Clear a bit, change a seed, and three tasks with answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Errors, formulas, sources</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Ten sentences that sound right and aren't</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>Six formulas with the reference filter put in, and the words in one line each</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A shop for old records with a deep cellar. No computer needed.

<a id="id-01"></a>
## `ID-01` Record Shop with a Cellar
<!-- The Idea | A scene | How a board full of pins saves an old man most of his stairs -->
Cornelius sells old records. The good ones, 1,000 of them, stand in the cellar, 32 steps down. Sixty times a day somebody asks: "Do you have ...?" Fifty times the answer is no. But Cornelius only knows that after he has gone down, looked, and come up again. That takes two minutes, and he has bad knees. Sixty walks are two hours of stairs a day.

![Rows of record crates in red, blue and yellow in a small shop, boxes with more records under them](./figures/record-shop.jpg)

*Figure 1: Nobody knows by heart what's in all these crates. This shop is in Heidelberg, ours is invented. Photo: assillo, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Record_shop_in_Heidelberg.jpg). Scaled down.*

His granddaughter Ayla hangs a board with 100 holes behind the counter, numbered from 00 to 99. She tries it with one crate of ten records, and for this trial let's pretend that they're all there is in the cellar. For each title she works out three holes and puts a pin into each. If there's a pin already, all the better.

![Brown pegboard with rows of round holes at equal distances, all of them empty](./figures/pegboard.jpg)

*Figure 2: A pegboard before the first pin. Each hole can say only one thing: pin or no pin. Photo: Dave Pape, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Pegboard.jpg). Scaled down.*

**How a title becomes a hole.** Start with 0. For each letter, add its place in the alphabet, multiply by 3, and keep only the last two digits. "Winter Moon" begins with W, letter 23: 0 + 23 = 23, times 3 is 69. Then I, letter 9: 69 + 9 = 78, times 3 is 234, keep 34. After the last letter you're at 22. The second rule multiplies by 13 instead and ends at 02, the third by 17 and ends at 46. The same title always gives the same three holes. That's all that matters.

On Monday Mila asks for "Blue Harbor". Ayla's rules say 86, 26 and 42. There's a pin in 86 and one in 42, but hole 26 is **empty**. "We don't have it", says Cornelius, without a single step. He's certain. If "Blue Harbor" were in the cellar, Ayla would have put a pin into hole 26.

![A board with 100 holes, 28 with a pin. Three rings mark the holes of Blue Harbor, one of them, 26, is empty. Three other rings mark the holes of Night Ferry, 22, 82 and 18, all with a pin](./figures/board.svg)

*Figure 3: Ten records left 28 pins, because two holes were wanted twice. One empty hole is enough for a certain no. Three pins are only a maybe. Computed by board.py.*

<a id="id-02"></a>
## `ID-02` A Walk for Nothing
<!-- The Idea |  | Why "maybe" is sometimes wrong, why pins must stay, and what to do with a full board -->
Then Ignaz asks for "Night Ferry". His three holes, 22, 82 and 18, all have a pin. "Maybe", says Cornelius, and goes down.

![Four pictures. Ignaz asks for Night Ferry. Cornelius sees pins in holes 22, 82 and 18 and says maybe. In the cellar he doesn't find it. The pins belong to Winter Moon, Broken Parade and Green Highway](./figures/walk.svg)

*Figure 4: Three other records happened to put their pins into just these holes. The board kept their traces, not their names. The price of this mistake is one walk.*

So the board can be wrong, but only in one direction. A wrong "maybe" costs two minutes. A wrong "no" would send a customer away although the record is there, and that never happens, as long as Ayla pins every record before it goes down and never pulls a pin out.

**Never?** On Wednesday "Blue Harbor" comes in. Its holes 86 and 42 have a pin, and Ayla adds one in 26. On Thursday Mila buys it. May Ayla pull its three pins out again?

![Three pictures. Ayla pins Blue Harbor, only hole 26 is new. After the sale she pulls all three pins. Ignaz asks for Salt Window, hole 86 is empty, and Cornelius says they don't have it, although it stands in the cellar](./figures/pull.svg)

*Figure 5: The pin in hole 86 also belonged to "Salt Window", and the one in 42 to "Broken Parade". Now the board says no to two records that are there.*

So the pins of sold records have to stay, and the board fills up:

- **At the start** all 1,000 records go on a large board with 10,000 holes. Each record still gets three pins. Ayla keeps the last four digits instead of two. One hole in four has a pin. About 2 in 100 questions for a missing record end in a walk for nothing. Of 60 walks a day, 11 are left: 10 for records that are there and about one for nothing.
- **Three years later** the cellar still holds 1,000 records, but each year 1,000 were sold and 1,000 others came. The board has seen 4,000 titles. Seven holes in ten have a pin, and every third missing record is a "maybe". That's 17 useless walks a day.
- **With a new board every year** it never gets that far. Within the year the board sees 2,000 titles, the useless walks rise from one a day to about five, and then it starts again.

![Two pictures. Ayla lets the pins stay when a record is sold. Once a year she hangs up an empty board and pins the records that are in the crates today](./figures/newboard.svg)

*Figure 6: The cure. No pin is ever pulled out of a board in use. The whole board is replaced by a new one, made from what's really in the cellar, and until it hangs, the old one stays.*

<a id="id-03"></a>
## `ID-03` From Pins to Bits
<!-- The Idea |  | The same board inside a computer, its words, and where you used it today -->
A computer has a cellar too. What it's working on lies in its **memory**, which answers in a ten-millionth of a second. Everything that has to survive when the power is off lies on its **disk**, and that's about a thousand times slower. A question to another computer is slower still. Much of what it looks for there doesn't exist. So programs hang a board in front, and it's called a **Bloom filter**, after Burton Bloom, who described it in 1970.

| In the shop | In the computer | In plain words |
|---|---|---|
| A hole, with or without a pin | **Bit** | The smallest thing a computer can store: 0 or 1 |
| The board | **Bloom filter** | A long row of bits, all 0 at the start |
| A title | **Key** | What you ask for: a name, a number, an address |
| One of Ayla's rules | **Hash function** | A calculation that turns a key into a number, always the same one for the same key |
| A walk for nothing | **False positive** | The filter says "maybe", and the thing isn't there |
| Share of missing records that cost a walk | **Error rate** | How often that happens, chosen before the first pin |
| The stairs | **Disk read**, **network request** | The slow work that a "no" saves |

- **Where the picture stops being true.** Cornelius sees the whole board at a glance. A computer has to fetch hole after hole. Real filters often have millions or billions of holes, and usually more than three rules. And for 1,000 titles a real shop would do better with an alphabetical list. The board wins when the list gets too long to keep at hand.
- **Where you've met it.** Programs that keep the data of websites and shops often ask such a filter before they read from the disk. If you've searched for something that doesn't exist, one of them may have answered. Chrome kept its list of dangerous websites in one until 2012.

**In one breath**: Every record leaves three pins on the board before it goes down to the cellar, always in the same three holes for the same title. If one of its holes is empty, the record isn't there, for certain, and nobody has to walk. If all three have a pin, it's only a maybe, because other records can have put them there, so somebody goes and looks.

How many holes does a board need, and how many rules, so that the walks for nothing stay as rare as you want?

# Level 2: How it works
The shop grows into a marketplace on the internet: 100 million records in the cellars of thousands of sellers. A **server**, a computer that answers the questions of others, keeps their data in files on its disk. Three more words. A **byte** is 8 bits, and 1 MB is a million bytes. A **database** is a program that stores data and finds it again. To **add** a key is to set its bits, to **ask** for one is to look at them.

```mermaid
flowchart LR
  Q["A customer asks<br/>for one record"] --> H["Hash functions<br/>make 7 places"]
  H --> F["Filter in memory<br/>all 7 bits set?"]
  F -->|"one bit is 0"| N["Certain no<br/>no disk read"]
  F -->|"all bits are 1"| D["Read the file<br/>on the disk"]
  D --> Y["Found"]
  D --> W["Not there:<br/>false positive"]
```

*Figure 7: The way of one question. Only a maybe reaches the disk, and only there is the truth.*

1. The server computes the places of the key.
2. It looks at these bits, one after the other. At the first 0 it stops: no.
3. If all are 1, it reads the file. Most of the time the record is there. If not, that was the walk for nothing.

## Reference filter
| Parameter | Value | Origin |
|---|---|---|
| Keys, n | 100,000,000 records | set |
| Bits, m | 1,000,000,000 = 125 MB, so 10 bits per key | set |
| Hash functions, k | 7 | calc |
| Error rate, p | 0.82 % | calc |
| One look into memory | 100 ns (a **nanosecond**, ns, is a billionth of a second) | typ |
| One read from the server's disk, a flash disk (SSD) without moving parts | 100 µs (a **microsecond**, µs, is 1,000 ns) | set |
| Time to ask the filter in the sums of [`US-10`](#us-10) | 0.5 µs | set |
| Small filter, to follow by hand | 16 bits, 2 hash functions, 3 titles | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="bf-04"></a>
## `BF-04` Add & Ask
<!-- Filter Basics | From a key to its bits | What happens to the bits, step by step, in a filter that fits on one line -->
Adding is pinning, asking is looking for an empty hole. Here is the whole thing in a filter with 16 bits, places 0 to 15, and two hash functions.

```text
$ python3 step1.py
add Winter Moon   places [12, 15]  0000000000001001
add Salt Window   places [3, 2]    0011000000001001
add Golden Radio  places [7, 8]    0011000110001001
ask Winter Moon   places [12, 15]  maybe
ask Blue Harbor   places [11, 8]   certainly not
ask Night Ferry   places [15, 7]   maybe
```

![A row of 16 bits. Winter Moon sets places 12 and 15, Salt Window 3 and 2, Golden Radio 7 and 8. Blue Harbor asks for 11 and 8, place 11 is empty. Night Ferry asks for 15 and 7, both are set by others](./figures/sixteen.svg)

*Figure 8: Three titles set six bits. "Night Ferry" finds both of its bits set, one by "Winter Moon" and one by "Golden Radio". Computed by step1.py.*

- **From a title to a place.** The hash function makes a very large number from the title. `% 16` keeps the remainder of dividing by 16, which is a place from 0 to 15. Ayla's "keep the last two digits" was the same trick with 100. How a program sets and reads one bit is in [Bit Manipulation](../../math-bits/bit-manipulation/README.md).
- **Adding twice changes nothing.** The bits are set already. So the filter can't count, and it can't say how many keys it holds.
- **Nothing can be read back.** The six bits say nothing about which titles set them. That's why the filter is so small.

Sources: [[1]](#r1)

<a id="bf-05"></a>
## `BF-05` One-Sided Error
<!-- Filter Basics |  | Why "no" is certain, why "yes" isn't, and the five conditions behind that -->
Cornelius trusts an empty hole and mistrusts three pins. The reason is one sentence: a key that was added has all its bits set, and nobody ever sets a bit back.

| | The filter says no | The filter says maybe |
|---|---|---|
| **The key was added** | can't happen | right |
| **The key was never added** | right, and the disk is spared | false positive, 0.82 % of these questions |

"Can't happen" isn't luck. It needs five things, and whoever runs a filter has to keep them.

| Condition | If it's broken |
|---|---|
| Whoever adds and whoever asks compute the same places | certain no for things that are there ([`RC-21`](#rc-21)) |
| No bit is ever cleared | the same ([`LF-15`](#lf-15)) |
| No bit gets lost while it's set. A bit can't be written alone: the program reads a byte, changes it and writes it back | Two writers read the same byte at the same moment, each adds its own bit, and the second one writes over the first. So let only one write, or use the processor's atomic OR, which reads, changes and writes in one go |
| The filter is never older than the data. A new key goes into the filter first, and into both while a new one is built | The filter denies what came last. The same happens if you load yesterday's copy after a restart |
| The key is written the same way each time | "night ferry" and "Night Ferry" are two keys |

**The 0.82 % count only questions for missing keys.** If 100 % of your customers ask for things that exist, the filter is never wrong, and never useful.

Sources: [[1]](#r1)[[2]](#r2)

<a id="sz-06"></a>
## `SZ-06` Error Rate
<!-- Size & Error | How often it's wrong | The chance of a wrong yes, first with pins and then as a formula -->
A stranger gets a wrong maybe if all his holes happen to have a pin. So the question is only: how full is the board?

**With pins.** Ayla's large board has 10,000 holes, and 1,000 records put 3,000 pins in. Not 30 % of the holes are taken, because some pins fall into a hole that has one.

1. One pin misses a certain hole with a chance of 9,999 in 10,000 = 0.9999.
2. All 3,000 pins miss it with 0.9999 × 0.9999 × ..., 3,000 times: 0.9999³⁰⁰⁰ = 0.741. So 74.1 % of the holes stay empty, and 25.9 % have a pin.
3. A stranger has three holes. All three have a pin with 0.259 × 0.259 × 0.259 = 0.0174 = **1.7 %**, about 2 in 100.

Real titles with Ayla's homemade rules behave nearly like that:

```text
$ python3 board.py large
titles   holes with a pin   wrong maybe   by the formula
 1,000        2,593 of 10,000       1.4 %           1.7 %
 2,000        4,501 of 10,000       9.9 %           9.2 %
 3,000        5,915 of 10,000      22.1 %          20.9 %
 4,000        6,996 of 10,000      35.1 %          34.1 %
```

**As a formula.** (The table in [`SZ-07`](#sz-07) works without it.) With n keys, m bits and k hash functions, the filter gets k × n pins. Step 2 is then (1 − 1/m) multiplied with itself kn times. There's a shortcut for that. The number e = 2.718 is a constant like π, and it turns up wherever a tiny chance is repeated often: 0.9999 multiplied 10,000 times is 0.368, which is 1/e. For 3,000 times it's e to the power of −3,000/10,000 = 0.741, the same 74.1 % as above. So the share of empty bits is e^(−kn/m), the share of set bits is 1 minus that, and a wrong yes needs k set bits:

p = (1 − e^(−kn/m))ᵏ

For the reference filter kn/m is 7 × 100,000,000 / 1,000,000,000 = 0.7. Then e^(−0.7) = 0.4966, so 50.34 % of the bits are set, and 0.5034⁷ = 0.0082 = **0.82 %**. A program that asked 10 million strangers counted 0.8193 % (Figure 9).

Sources: [[2]](#r2). Arithmetic: **calc**, [board.py](board.py), [measure.py](measure.py)

<a id="sz-07"></a>
## `SZ-07` Bits per Key & Number of Hashes
<!-- Size & Error |  | How much memory an error rate costs, and why neither 1 nor 16 hash functions is right -->
You choose the size of the board before the first pin. Two rules are enough: **ten bits per key give about 1 % error, and each further 5 bits divide the error by ten.** It doesn't matter how long the keys are.

![Error rate against bits per key on an axis with powers of ten. The points counted by a program lie on the computed curve, from 39 percent at 2 bits to 0.007 percent at 20 bits](./figures/bits.svg)

*Figure 9: Each step down divides the error by ten and costs about 5 bits per key. The points are counted with a million keys and ten million strangers each, by measure.py.*

**Think of coins.** In a well-sized filter half of the bits are set. So each hash function is a coin toss: heads, the stranger's hole has a pin. Six heads in a row happen once in 64 times, seven once in 128. An error of 1 in 100 lies between them, at 6.64 tosses. That number is called log₂(1/p), and it's the number of hash functions you need. Each toss costs 1.44 bits of memory per key.

| Error rate p | Bits per key, 1.44 × log₂(1/p) | Hash functions, log₂(1/p) | 100 million keys |
|---:|---:|---:|---:|
| 10 % | 4.8 | 3 | 60 MB |
| 1 % | 9.6 | 7 | 120 MB |
| 0.1 % | 14.4 | 10 | 180 MB |
| 0.01 % | 19.2 | 13 | 240 MB |

**One row by hand**, for 1 %: 1.44 × 6.64 = 9.6 bits per key. 100 million keys × 9.6 bits / 8 = 120 MB. The names themselves, at 50 bytes each, would be 5,000 MB.

**Why seven?** More hash functions mean more holes to check, so a stranger is caught more easily. But each key also puts in more pins, and the board fills up. Between the two lies a best value, and there half of the bits are set:

![Error rate against the number of hash functions at 10 bits per key. It falls from 9.5 percent at one function to 0.82 percent at seven and rises to 2.7 percent at sixteen](./figures/hashes.svg)

*Figure 10: Too few functions check too little, too many fill the board. Around the best value the curve is flat: 5 functions give 0.94 %, 7 give 0.82 %. Counted by measure.py with 10 bits per key.*

The best k is 0.69 × bits per key, rounded. The 0.69 comes from the formula of [`SZ-06`](#sz-06): the share of empty bits, e^(−kn/m), is one half when kn/m is 0.69. With one more digit it's 0.693. The other way round, k pins per key need 1 / 0.693 = 1.44 bits each, and that's the 1.44 of the table. Since 5 or 6 are nearly as good and cost less work, a program may take fewer: RocksDB's code computes with 6 at 10 bits per key [[15]](#r15).

Sources: [[2]](#r2). Arithmetic: **calc**, [measure.py](measure.py)

<a id="us-08"></a>
## `US-08` A Database Asks Its Files
<!-- Everyday Use | Where filters stand | How ten files are asked for one key without reading ten files -->
Many databases never change a file. New rows go into a new file, and after a while one key can be in any of ten files. That's a shop with ten cellars, and each has a board of its own at the counter. Such a database is called an [LSM tree](../../../data-storage/engine-internals/b-plus-trees-vs-lsm-trees/README.md). RocksDB, LevelDB and Cassandra work like this.

![An opened hard disk. A thin arm with a small head at its tip reaches over a stack of shiny round platters](./figures/hard-disk.jpg)

*Figure 11: The stairs of a computer. In a [hard disk](../../../hardware-silicon/storage-hardware/hard-disks/README.md) like this one, the arm has to move and the platter has to turn before the first byte comes, and that takes thousands of microseconds: at 7,200 turns a minute, half a turn alone is 4,200 µs. The sums here use a flash disk with 100 µs: quicker, and still the long way. Photo: Eric Gaba, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Seagate_ST33232A_hard_disk_inner_view.jpg). Scaled down.*

**The oldest example is of this kind.** In 1970 Bloom imagined a program that decides where 500,000 words may be split at the end of a line. For nine words in ten simple rules are enough, the others stand in a dictionary on the disk. A small filter of the 50,000 exceptions in memory, wrong for 1 stranger in 16, leaves 50,000 + 450,000 / 16 = 78,000 reads instead of 500,000: 84 % less [[1]](#r1). A wrong yes does no harm: the word isn't in the dictionary, and the rules apply.

Take the marketplace with its 100 million records in 10 files of 10 million each. Every file has its own filter with 10 bits per key, in memory. One read takes 100 µs.

| Somebody asks for ... | Without filters | With filters |
|---|---:|---:|
| a record that nobody sells | 10 reads = 1,000 µs | 10 × 0.0082 = 0.08 reads = 8 µs |
| a record that's in one file, on average the fifth or sixth to be asked | 5.5 reads = 550 µs | 1 + 4.5 × 0.0082 = 1.04 reads = 104 µs |

Asking the ten filters comes on top: at most 10 × 0.5 µs = 5 µs for the missing record, still 13 µs instead of 1,000.

The program from [`BY-23`](#by-23) does this with ten small files and an error rate of 1 %:

```text
$ python3 step4.py
20,000 questions each       reads without filter   with filter
records that are there                   110,000        20,899
records that aren't                      200,000         2,032
```

- **Errors add up.** Ten filters are ten chances to be wrong. About 8 in 100 questions for a missing record still cost at least one useless read: 1 − 0.9918¹⁰ = 7.9 %.
- **A filter knows single keys only.** "All records from 1970 to 1975" isn't one key. For ranges the plain filter doesn't help.
- **The files are tidied up from time to time.** The database reads several old files, writes the rows that still count into one new file, and builds a new filter for it. That's Ayla's new board, and nobody has to remember it.

Sources: [[1]](#r1)[[14]](#r14)[[17]](#r17). Arithmetic: **calc**

<a id="us-09"></a>
## `US-09` Settings in Real Systems
<!-- Everyday Use |  | What you type to get a filter, and which default surprises people -->
You rarely write a filter yourself. You switch it on, and you choose either bits per key or an error rate.

| System | Setting | What you get | Look out for |
|---|---|---|---|
| RocksDB | `NewBloomFilterPolicy(10)` | 10 bits per key | without it there's no filter: `filter_policy` is empty by default [[16]](#r16) |
| Cassandra 5.0 | `bloom_filter_fp_chance = 0.01` | about 1 % error | the default is 0.01, but 0.1 with "leveled compaction", one of its ways to merge files [[17]](#r17) |
| Redis | `BF.RESERVE models 0.001 1000000` | 0.1 % error for a million keys, in a filter with the name `models` | when it's full, it adds further filters by itself, unless you say `NONSCALING` [[23]](#r23) |
| Git | `git commit-graph write --reachable --changed-paths` | 10 bits for each file or folder that a commit, one saved step of the work, changed | the version of its hash ([`RC-21`](#rc-21)) [[9]](#r9) |

**Where the filters live.** All of them together take memory: about 10 % of a server's RAM is common with RocksDB [[14]](#r14). RocksDB loads a filter when it opens the file and keeps it until the file is closed. With `cache_index_and_filter_blocks=true` the filters share a limited piece of memory with other data and can be pushed out of it. Then a question may need a disk read just to see the filter. `optimize_filters_for_hits` leaves out the filters of the last and largest group of files. That saves memory, and it fits if most keys that are asked for exist.

**A number to check yourself.** Cassandra's manual says that 0.01 needs "about three times as much memory" as 0.1 [[17]](#r17). The formula says 9.6 bits against 4.8, so twice as much. Compute the size before you argue about it.

<a id="us-10"></a>
## `US-10` When a Filter Pays
<!-- Everyday Use |  | One subtraction that tells whether to use a filter at all -->
The board pays because the stairs are long and most answers are no. Take away one of the two, and it's only one more thing to look at.

**Saved per question = share of missing keys × (1 − p) × time of the slow work − time to ask the filter**

| Case, with 0.5 µs to ask the filter | Saved per question |
|---|---:|
| 9 of 10 keys are missing, disk 100 µs | 0.9 × 0.9918 × 100 − 0.5 = **88.8 µs** |
| 1 of 100 is missing, disk 100 µs | 0.01 × 0.9918 × 100 − 0.5 = **0.5 µs** |
| Every key is there | **−0.5 µs**, a loss |
| 9 of 10 are missing, but the slow work is a table in memory, 0.1 µs | 0.9 × 0.9918 × 0.1 − 0.5 = **−0.4 µs**, a loss |

Don't use one if

- **a wrong yes can't be checked.** If "maybe" means "this customer is blocked", 0.82 % of the innocent are blocked. A filter needs a second place that knows the truth, or work where a small loss is fine.
- **the keys are few or short.** A thousand titles fit into a [set](../../hash-based-structures/hash-maps-sets/README.md), a table that stores each title and is never wrong. If a key has only 4 bytes, a sorted list can be smaller than the filter ([`RC-22`](#rc-22)).
- **things leave all the time.** Pins can't be pulled.
- **nobody knows how many keys will come.** Then plan for the growth first ([`LF-14`](#lf-14)).
- **strangers choose the keys**, and the hash has no secret. They can fill the filter, or aim at a wrong yes ([`LF-14`](#lf-14)).

You can now choose a size and predict its error. But how long does one question really take, what do the bytes of a real filter look like, and what happens when two computers don't agree on the rules?

# Level 3: Under the hood
One question to the filter in slow motion, the bytes of a real filter, its limits, and three programs that met them.

## Reference: the machines
| Name | What it is | Used for |
|---|---|---|
| **REF-M** | one core of a server processor, 100 ns for one look into main memory (**typ**), 100 µs for one read from its flash disk, 5 ns for the two hashes of a key (**set**) | the slow motion |
| **LAB-MAC** | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns. 12 MB of L2 cache per group of cores, clang `-O2` | every measured time |

**Words of this level.** **Cache**: small, fast memory in the processor, which keeps what was used last. **Cache line**: the piece in which memory travels into it, 64 bytes on most servers, 128 on LAB-MAC. **Seed**: a start value of a hash function; another seed makes another function. Bytes are written in hexadecimal, two characters each: `a2` is 10 × 16 + 2 = 162, or 1010 0010 in bits.

<a id="sm-11"></a>
## `SM-11` A No & a Wrong Yes
<!-- Inside a Filter | One question, two hashes, five bytes | Mila's no and Ignaz's walk again, now in nanoseconds -->
Mila gets her no after two looks. Ignaz's question passes all seven and pays for the disk as well. The same two people as in the shop ask the reference filter now. "Blue Harbor" is record 1000000002, "Night Ferry" is record 1000000054, and both aren't among the 100 million. The places and bits come from the real filter of 125 MB in [speed.py](speed.py), the times are arithmetic for REF-M.

![Slow motion in seven steps. Mila's question finds a set bit, then an empty one, and ends after 205 nanoseconds. Ignaz's question finds seven set bits, goes to the disk and comes back empty after 100.7 microseconds](./figures/slow.svg)

*Figure 12: Mila's no comes about 490 times faster than a disk read. For Ignaz it only adds 0.7 µs to the wait.*

| Time | Whose question | What happens |
|---:|---|---|
| 0 ns | Mila | The key is hashed, twice, in 5 ns |
| 105 ns | Mila | Place 626,056,071: the bit is 1, go on |
| 205 ns | Mila | Place 284,984,365: the bit is **0**. Certain no, the disk isn't touched |
| 0 ns | Ignaz | Hashed, 5 ns |
| 105 ns | Ignaz | Place 467,290,709: 1 |
| 705 ns | Ignaz | The seventh place, 818,426,660: also 1. Maybe |
| 100.7 µs | Ignaz | The file is read. No such record: a walk for nothing |

- **A no needs few looks.** Half of the bits are 0, so each look ends the search with a chance of one half. On average that's 1 + 0.5 + 0.25 + ... = 2 looks. The program counted 2.00.
- **A yes always takes all seven**, a right one as well as a wrong one.
- **The table is pessimistic.** It does one look after the other. A real processor starts several at once ([`CP-18`](#cp-18)).

Arithmetic: **calc**, [speed.py](speed.py)

<a id="sm-12"></a>
## `SM-12` Double Hashing
<!-- Inside a Filter |  | How two hashes make seven places, and when that goes wrong -->
Ayla works out each hole with a rule of its own. Seven good hash functions for each key would cost seven times the work, so real filters compute two numbers, a and b, and take steps:

place 0 = a, place 1 = a + b, place 2 = a + 2b, ... each modulo the number of bits

Kirsch and Mitzenmacher proved in 2008 that this costs nothing in a large filter: the error rate goes to the same value as with k independent functions [[3]](#r3). In a small filter it does cost something. The program filled thousands of small filters both ways, with 10 bits per key and 7 places:

```text
$ python3 measure.py few
keys  bits  filters   7 independent   2 hashes   by formula
   10    100  250000        0.892 %     1.262 %     0.819 %
  100   1000   25000        0.828 %     0.868 %     0.819 %
 1000  10000    2500        0.818 %     0.824 %     0.819 %
10000 100000     250        0.824 %     0.817 %     0.819 %
```

- **Why small filters suffer.** With 100 bits, two strangers can easily have the same a and nearly the same b, or a b that jumps back and forth between few places. With 10,000 bits that hardly happens.
- **b must not be 0**, or all seven places are the same one. It's nearly as bad if b shares a large divisor with the number of bits: with 100 bits and b = 25 the steps meet only four places. The programs of this page make b odd (`| 1`). That rules out both if the number of bits is a power of two, and in any other large filter it leaves so few bad values that nobody notices.
- **The hash has to be long enough.** A hash of 32 bits knows only 4.29 billion values. With 100 million keys, 2.3 % of these values are taken, and a stranger with the same value as a key gets a yes from any filter. The reference filter with such a hash was wrong in 3.050 % of the questions for missing keys instead of 0.820 %. RocksDB's code names about 40 million keys as the point from which a hash of 32 bits is a bad idea [[15]](#r15). Its first full filters never got below about 0.1 % error, not even with 100 bits per key [[14]](#r14).

What makes a hash function good is the subject of [Hash Functions](../../hash-based-structures/hash-functions/README.md).

Sources: [[3]](#r3)[[15]](#r15). Measured: [measure.py](measure.py), [speed.py](speed.py)

<a id="sm-13"></a>
## `SM-13` A Filter in Git, Byte by Byte
<!-- Inside a Filter |  | Five bytes that Git wrote on this computer, and what each bit says -->
You may have a Bloom filter on your own disk. Git can store one for each commit, with the paths that the commit changed. `git log -- some/file` then skips every commit whose filter says no, without opening it.

The program makes a repository, commits three files, lets Git write its filters, and reads them from the file `.git/objects/info/commit-graph`:

```text
$ python3 git_filter.py
git version 2.50.1 (Apple Git-155)
head   00000002 00000007 0000000a
filter aa a2 fe 11 a6
cellar                  [5, 15, 9, 3, 37, 7, 1]       maybe
cellar/Winter Moon.txt  [13, 28, 3, 34, 9, 24, 39]    maybe
cellar/Salt Window.txt  [23, 22, 21, 20, 19, 18, 17]  maybe
cellar/Golden Radio.txt [1, 15, 5, 19, 33, 7, 21]     maybe
cellar/Night Ferry.txt  [26, 22, 2, 22, 2, 22, 18]    certainly not
cellar/Blue Harbor.txt  [36, 17, 38, 19, 0, 21, 2]    certainly not
20 of 40 bits are set
```

| Bytes | Value | Meaning |
|---|---|---|
| `00000002` | 2 | version of the hash: MurmurHash3 with 32 bits, as its author defined it |
| `00000007` | 7 | places per path |
| `0000000a` | 10 | bits per path |
| `aa a2 fe 11 a6` | 40 bits | the filter: 4 paths × 10 bits. The fourth path is the folder `cellar`, which also changed |

![The 40 bits of the filter in five bytes. Twenty are set. The place 26 of Night Ferry falls into the byte 11 and is empty](./figures/gitbytes.svg)

*Figure 13: Place 26 is bit 2 of byte 3, because 26 = 3 × 8 + 2. The byte is `11`, so only its bits 0 and 4 are set. "Night Ferry" was certainly not changed here. Computed by git_filter.py.*

- **Two seeds, seven places.** a and b are the same function with the seeds `293ae76f` and `7e646e2c`. Place i is ((a + i × b) mod 2³²) mod 40: Git cuts the sum to 32 bits first [[10]](#r10). Whoever leaves that out looks at other bits and denies files that did change.
- **Repeats.** "Night Ferry" gets 26, 22, 2, 22, 2, 22, 18. Seven places, but only four different ones. That's double hashing in a small filter, here together with the cut.
- **The manual and the file differ.** Git's manual says that a filter is rounded up to words of 64 bits [[9]](#r9). This one has 5 bytes: the code counts in units of 8 bits [[10]](#r10).
- **Large commits get no useful filter.** With more than 512 changed paths Git stores one byte with all bits set, so the answer is always maybe [[9]](#r9).

Sources: [[9]](#r9)[[10]](#r10). Program: [git_filter.py](git_filter.py)

<a id="lf-14"></a>
## `LF-14` Saturation
<!-- Limits | Full boards, empty holes, small filters | What happens when more keys come than planned, and four ways out -->
Nothing breaks when a filter gets too many keys. No error, no message, no line in a log. It only says "maybe" more and more often, until it's useless and still costs time. That's Cornelius after three years.

![Error rate while a filter is filled beyond its plan. At the planned number of keys it is 0.8 percent, at twice the number 14 percent, at four times 64 percent](./figures/fill.svg)

*Figure 14: Planned for a million keys at 10 bits each. Twice as many keys give 17 times as many errors. Counted by measure.py with ten million strangers per point.*

One thing never changes: even at five times the plan, no key was denied. The program asked for each one, 20.75 million in all, and counted 0 wrong noes.

| Way out | When it fits | What it costs |
|---|---|---|
| Build a new filter from the keys that are there | you still have the keys, as a database does when it merges files | one pass over all keys, and the old filter stays in use meanwhile |
| Add a second, larger filter when the first is full, as Redis does [[23]](#r23) | nobody can say how many keys will come | every question for a missing key asks all filters. Redis gives each new one more hash functions, to keep the error rate that you asked for. Without that, the errors of all of them would add up |
| Two filters that take turns: when the new one is full, throw the old one away, as Akamai does, which keeps copies of websites close to their readers [[19]](#r19) | old keys may be forgotten, for example "asked for recently?" | twice the memory and twice the looks |
| Plan for twice the keys | the growth is known | twice the memory from the first day |

**A stranger can fill it on purpose.** Somebody who knows the hash function can choose keys that each hit seven empty bits. If all keys of a full filter came from them, 70 % of the bits would be set instead of 50 %, and the error would be 0.7⁷ = 8.2 %, ten times the plan (**calc**). With a smaller share of such keys it's less. They can also search at home for keys that get a wrong yes: about one in 122 does. The cure is a secret in the hash ([`BY-24`](#by-24), exercise 3).

**Count the set bits, not the keys.** The share of set bits is the honest gauge. At the planned size it's 50 %. The error rate right now is that share to the power of k.

Sources: [[19]](#r19)[[23]](#r23). Measured: [measure.py](measure.py)

<a id="lf-15"></a>
## `LF-15` Deletion & Counting Filters
<!-- Limits |  | Why a cleared bit denies somebody else, and what it costs to count instead -->
Pulling out the pins of "Blue Harbor" made "Salt Window" invisible. The same happens with 1,000 keys, of which 100 are deleted by clearing their bits:

```text
$ python3 delete.py
highest counter: 5
bits cleared:   370 of the 900 records left are denied
counted down:   0 of 900 are denied
'stranger 31' deleted, never added: 5 of 900 are denied
```

- **Clearing bits** broke 370 of the 900 keys that should have stayed. A filter with one wrong no is worth nothing, because all its use rests on the certain no.
- **A counting filter** has a small counter in each place instead of a bit. Adding counts up, deleting counts down, and 0 means empty. With 4 bits per counter the memory is **four times as large**: 38 bits per key instead of 9.6 at 1 %.
- **Can 4 bits overflow?** They count to 15. In a filter of the right size, the chance that any of m counters gets to 16 is at most 1.37 × 10⁻¹⁵ × m [[2]](#r2). With a billion counters that's about 1 in 700,000. A counter that does reach 15 has to stay there forever. If it went on to 0 instead, as a plain 4-bit number does, the filter would deny up to 16 keys at once.
- **Deleting something that was never added** breaks it all the same. In the last line of the output, one such deletion denies 5 other keys. The filter itself can't refuse it, because it said "maybe" to that key.

If you need to delete, a **cuckoo filter** is often the better choice. It stores a short fingerprint of each key in a table and can take it out again, under the same condition that the key really was added. Its inventors show that it needs less memory than a Bloom filter when the error rate is below 3 % [[20]](#r20). And it can be full: then an insert fails, where a Bloom filter only gets worse.

Sources: [[2]](#r2)[[20]](#r20). Program: [delete.py](build/delete.py)

<a id="lf-16"></a>
## `LF-16` Small Filters & the Formula
<!-- Limits |  | How far the usual formula is off, and in which direction -->
The formula of [`SZ-06`](#sz-06) promises a little too much. In the tiny filters of this table the real error is 2 to 15 % higher than computed, in the one with 1,000 bits 0.9 %, and in a large one you'll never see it.

```text
$ python3 small.py
  bits  keys  hashes     exact   (1-(1-1/m)^kn)^k   (1-e^(-kn/m))^k   exact / last
    16     3       2   10.531 %           10.308 %           9.779 %          1.077
    64     6       7    0.686 %            0.621 %           0.597 %          1.148
   100    10       3    1.785 %            1.764 %           1.741 %          1.025
   100    10       7    0.894 %            0.839 %           0.819 %          1.091
 1,000   100       7    0.827 %            0.821 %           0.819 %          1.009
```

- **The first step** from e^(−kn/m) to (1 − 1/m)^(kn) is ordinary rounding.
- **The second is a real mistake**, which was repeated in many publications after 1970 until Bose and others showed it in 2008 [[4]](#r4). Christensen and others then corrected their calculation in 2010 [[25]](#r25). The formula uses the average share of set bits. But some filters happen to be fuller than others, and because the share is taken to the power of k, the fuller ones add more errors than the emptier ones save.
- **What to do with it.** If you give each of a million users a filter of 100 bits, compute the exact value, and add what double hashing costs: together 1.26 % instead of 0.82 % at 100 bits. For a filter of a megabyte use the formula.

Sources: [[4]](#r4)[[25]](#r25). Program: [small.py](small.py)

<a id="lf-17"></a>
## `LF-17` Joining Filters
<!-- Limits |  | How two filters become one with a single OR, and what doesn't work -->
Two shops with boards of the same size and the same rules can join them: a hole gets a pin if it has one on either board. In a computer that's one OR for each byte, and the result is **bit for bit** the filter that all keys together would have made. So ten servers can each build a part, and only the filters travel: 125 MB each instead of all the names.

| Filter of 16 bits | Places 0 to 15 |
|---|---|
| North has "Winter Moon": 12, 15 | `0000 0000 0000 1001` |
| South has "Salt Window": 3, 2 | `0011 0000 0000 0000` |
| North OR South | `0011 0000 0000 1001` |

That's the line `0011000000001001`, which the program in [`BF-04`](#bf-04) printed after adding both titles to one filter.

- **The same size, the same number of hashes, the same hash function, the same seed**, or the result is garbage. Nothing in the bits shows it. The program of [`BY-23`](#by-23) therefore sends these values along, with a sample of the hash.
- **The joined filter is fuller.** If both were planned for a million keys and hold a million different ones each, the result holds two million: 13.8 % error instead of 0.8 %. Plan each part for the whole.
- **AND isn't the filter of the common keys.** It keeps every bit of them, so it never denies one. But it also keeps bits that two different keys set on the two sides, so it's wrong more often than a fresh filter.
- **RocksDB doesn't join its filters** when it merges files. It builds a new one from the keys, which keeps the bits per key and the error where they were planned [[14]](#r14).

Sources: [[2]](#r2)[[14]](#r14)

<a id="cp-18"></a>
## `CP-18` Cache Lines & Blocked Filters
<!-- Speed & Space | What a question costs | Why seven looks can mean seven trips to memory, and how to make it one -->
Cornelius sees all holes at a glance, a processor doesn't. In a filter that's larger than its cache, each of the seven places lies in another cache line, and each line is a trip to main memory. A **blocked** filter avoids that: the first hash picks one line, and all places of the key lie inside it.

![Above, seven bits in seven different cache lines out of twelve. Below, seven bits side by side in one cache line](./figures/blocks.svg)

*Figure 15: A no needs two trips on average in the plain filter and one in the blocked filter. A yes needs seven or one.*

```text
$ python3 speed.py
ns per question, best of 25   for a no   for a yes
plain, 125 MB, stops at a 0       52.2        35.1
plain, 125 MB, all 7 looks        37.8        37.5
blocks, 125 MB                    36.1        24.8
plain, 1 MB, stops at a 0         26.2        10.8
plain, 1 MB, all 7 looks          11.4        11.3
alone: plain, all 7 looks        180.0       178.4
alone: blocks, all 7 looks       144.9       135.7
adding a key: plain 41.4 ns, blocks 29.3 ns
```

The first five lines are the time per question when many questions come in a row, and the processor works on several at once. In the two lines with "alone", each question waits for the answer to the last one. All rows take turns in 25 short rounds, and each number is the fastest round, on LAB-MAC. Differences of less than a third mean nothing here. The filter of 1 MB fits into the cache, the others don't.

- **Seven looks don't take 7 × 100 ns.** The processor starts the next look before the last one is back, so they overlap. A question that's alone has its yes after 178.4 ns. The 705 ns of [`SM-11`](#sm-11) are what it would be if each look waited for the last.
- **Many questions overlap, too.** With a long line of them, a core finishes one yes every 35.1 ns. That's a rate, not a waiting time.
- **A no takes longer than a yes**, although it needs two looks instead of seven: 52.2 against 35.1 ns in the large filter, 26.2 against 10.8 ns in the small one. The processor has to guess at which look the search will end, and it often guesses wrong. Then it throws away what it had begun. The control run always looks at all seven places, without a jump, and has nothing to guess. There a no takes as long as a yes: 37.8 and 37.5 ns in the large filter, 11.4 and 11.3 ns in the small one.
- **Blocks save memory trips, not guesses.** In a row, a yes needs 24.8 ns instead of 35.1. Its no still has to guess and takes 36.1 ns. For a question that's alone, the two designs are too close to call.
- **A filter in the cache beats both**: 11.4 ns for a no without guessing. If your filter doesn't fit, ask first whether it has to be one large one.

**The price is a little more error.** Some blocks get more keys than others, and the full ones are wrong more often:

```text
$ python3 measure.py blocked
bits per key  hashes        plain  blocks of 512
           6       4     5.6086 %     5.7618 %
           8       6     2.1601 %     2.3493 %
          10       7     0.8193 %     0.9627 %
          12       7     0.3305 %     0.4160 %
          14       7     0.1477 %     0.1946 %
          16       7     0.0695 %     0.1006 %
keys that were added and denied: 0
```

At 10 bits per key that's 0.96 % instead of 0.82 %. RocksDB builds its filters this way, with 6 places and 0.957 % measured by its authors [[15]](#r15). The files of Parquet use blocks of 256 bits, with exactly one place in each of eight words of 32 bits, so that a processor can check all eight with a few instructions. There 1 % costs 10.5 bits per key instead of 9.6 [[18]](#r18).

Sources: [[15]](#r15)[[18]](#r18). Measured on LAB-MAC: [speed.py](speed.py), [measure.py](measure.py)

<a id="cp-19"></a>
## `CP-19` Space Floor & Relatives
<!-- Speed & Space |  | How small any such filter can get, and which others come closer -->
No filter with error p can use fewer than log₂(1/p) bits per key, however clever it is. A Bloom filter needs 1.44 times that [[2]](#r2). For 1 % the floor is 6.64 bits, and a Bloom filter takes 9.6.

| Filter | Bits per key at 1 % | Add later? | Delete? | Condition |
|---|---:|---|---|---|
| Floor for all | 6.6 | | | |
| Ribbon [[14]](#r14) | about 7 | no | no | all keys known before it's built, and building takes more processor time |
| Xor [[21]](#r21) | 1.23 × log₂(1/p) = 8.2 | no | no | all keys known before |
| Bloom | 9.6 | yes | no | none |
| Counting Bloom | 38 | yes | yes | only delete what was added |

The files of an LSM tree never change, so all keys are known before the filter is built. That's why RocksDB can offer Ribbon filters. For a filter that grows while it's in use, neither of the two is possible.

**One row by hand.** Xor stores one fingerprint for each of 1.23 × n places. For 1 % a fingerprint needs log₂(100) = 6.64 bits: 1.23 × 6.64 = 8.2. Real programs take whole bits, for example 7 or 8.

Sources: [[2]](#r2)[[14]](#r14)[[21]](#r21)[[22]](#r22)

<a id="rc-20"></a>
## `RC-20` Cloudflare's Duplicate Lines, 2020
<!-- Real Cases | Where filters failed or were replaced | A program that got faster when the filter was thrown out -->
A programmer at Cloudflare had text files with a billion lines and wanted each line only once. A few lost lines were fine, so a Bloom filter seemed made for it: a line that gets a "maybe" is taken for a repeat [[5]](#r5).

**What they saw.** On a file with 40 million lines, sorting had taken 2 minutes and the filter 12 seconds. But only counting the lines took 0.45 seconds.

![Two bars. With the Bloom filter 2 seconds of hashing and 10 seconds in the filter. With the hash table 2 seconds of hashing and about 4 seconds in the table](./figures/cloudflare.svg)

*Figure 16: Hashing costs the same in both. The rest is mostly waiting for memory. Source: Cloudflare's report [[5]](#r5), for 40 million lines.*

**What happened inside.** The filter had 128 MiB and 8 hashes per line. It didn't fit into the processor's cache, so most looks went to main memory: 40 million × 8 = 320 million looks, and the processor counted 280 million misses. The arithmetic for the hash took 2 of the 12 seconds.

**What they tried.** One hash function instead of eight. To be wrong only once in 10,000 lines, that needed 64 GiB of memory: 22 seconds to prepare it, and 11 more to work.

**What was changed.** The filter was replaced by a plain hash table that stores a 64-bit hash of each line, with about one trip to memory per line. The hashing still takes 2 seconds, the memory about 4. A later version asks for the memory of several lines ahead of time and needs 2.1 seconds in all. The table is even more exact: with 40 million lines, a single wrong match anywhere has a chance of 1 in 23,000.

**In the shop**: the stairs were gone. Cornelius had the records next to him, and looking at eight holes took longer than looking into the crate.

Sources: [[5]](#r5)

<a id="rc-21"></a>
## `RC-21` Git's Two Kinds of Bytes, 2023 to 2024
<!-- Real Cases |  | How the same filter says maybe on one computer and a wrong no on another -->
Ayla and Cornelius have to use the same rules. In Git, two programs that seemed to use the same rule didn't.

**What was found.** Git's own version of MurmurHash3 gave other numbers than everybody else's as soon as a path had a character outside plain English, such as the ë in `Zoë.txt`. Within one Git everything fitted together, because it wrote and read with the same mistake. The commit that repairs it names two readers for whom it doesn't fit: other implementations of MurmurHash3, and Git itself when it was built with the other kind of `char` [[11]](#r11).

**What happened inside.** The function joins four bytes to one number. In the language C, a byte of type `char` is signed on some computers (−128 to 127) and unsigned on others (0 to 255). The first byte of ë is `c3`: 195 or −61. As −61 it fills all higher bits of the number with ones, and the hash is a different one.

```mermaid
sequenceDiagram
  participant A as Git where<br/>char is signed
  participant F as commit-graph file
  participant B as a reader with the<br/>correct MurmurHash3
  A->>F: commit adds Zoë.txt<br/>bits 2 4 6 8 10 12 14
  B->>F: was Zoë.txt changed?<br/>looks at bits 11 and 27
  F-->>B: bit 11 is 0
  Note over B: certainly not:<br/>the commit is skipped
```

*Figure 17: Both sides did what they believed to be the same. The answer is a wrong no, the one mistake that a Bloom filter can't make by itself.*

You can see it on your own computer. Here Git writes a filter with its old version 1, and the program asks once with the mistake and once without:

```text
$ python3 git_filter.py old
git version 2.50.1 (Apple Git-155)
head   00000001 00000007 0000000a
filter 5c d7 e6 64
asked with the hash as Git's version 1 computes it here, where char is signed
cellar/Zoë.txt          [2, 4, 6, 8, 10, 12, 14]      maybe
asked with the hash as its authors define it
cellar/Zoë.txt          [11, 27, 11, 27, 11, 27, 11]  certainly not
cellar/Night Ferry.txt  [2, 30, 26, 22, 18, 14, 10]   maybe
```

**What was changed.** Git 2.46, released on 29 July 2024 [[24]](#r24), brought version 2 of the format with the correct function [[12]](#r12). The version stands in the first four bytes of the filter data, so a reader knows which rule to use. Old filters can't be repaired, only computed again. In Git 2.56.1, version 1 is still written if a repository has no filters yet, unless you set `commitGraph.changedPathsVersion` to 2 [[13]](#r13). Do that only when every Git that reads the repository knows version 2. The manual says that a future Git will no longer read version 1 [[9]](#r9).

- **Git's own texts name opposite sides.** The manual says the bug appears where `char` is signed [[9]](#r9), the release notes say filters were broken where it's unsigned [[12]](#r12). For the function, the signed side computes wrongly. For the files, the two kinds can't read each other.
- **No victim is named.** The commit message describes the mismatch, not somebody who lost a line of history.

**In the shop**: Ayla counts ë as a letter of its own, Cornelius doesn't. He finds an empty hole and sends the customer away.

Sources: [[9]](#r9)[[11]](#r11)[[12]](#r12)[[13]](#r13)[[24]](#r24). Program: [git_filter.py](git_filter.py)

<a id="rc-22"></a>
## `RC-22` Chrome's Dangerous Websites, 2011 to 2012
<!-- Real Cases |  | Why a sorted list with no errors was smaller than the filter -->
Chrome warns you before it opens a dangerous website. For that it kept a list on each computer: not addresses, but the first 4 bytes of their hashes, called prefixes. The list was in a Bloom filter.

**What they saw.** In February 2011 a programmer measured their own copy: almost 650,000 prefixes, 1.93 MB for the filter. A sorted list that stores only the distance from each prefix to the next needed 1.27 MB, and had no false positives. Its price was time: a question took about 3.5 times as long [[6]](#r6).

**What happened inside.** The filter had about 25 bits for each prefix, so it was nearly never wrong. A wrong yes meant one more request to Google's servers, and a reviewer wondered whether the limit was so strict to spare them [[6]](#r6). But a prefix has only 32 bits to begin with, so the filter saved a mere 22 % compared with writing them all down. The list does better, because sorted numbers lie close together: 2³² / 650,000 = 6,608 on average, and such a distance fits into 16 bits instead of 32.

| | Bits per prefix (**calc**) | Prefixes it wrongly claims to hold |
|---|---:|---|
| Written down, 4 bytes each | 32 | none |
| Bloom filter, 20 hashes | 24.9 | about 7 in a million |
| Sorted list with 16-bit distances | 16.4 | none |

**Never wrong about the prefixes, that is.** A harmless address can have the same first 4 bytes as a dangerous one: 650,000 / 2³² = 0.000151, so 151 in a million do (**calc**), with either design. The 7 in a million of the filter came on top. So little could be gained there, and the gain was memory.

**One more find in the same discussion**: the filter used 20 hash functions, and the best number for 25 bits is 17. It worked more than necessary and was a little less exact.

**What was changed.** The list first ran beside the filter, to compare their answers [[6]](#r6). A change written at the end of August 2012 and merged on 8 September replaced the filter: with the next update of the list, Chrome wrote the sorted list and deleted the filter's file [[7]](#r7).

**In the shop**: the titles were only four letters long. Then a list takes no more room than a board, and it shows the title itself.

Sources: [[6]](#r6)[[7]](#r7)[[8]](#r8)

# Build your own
Python 3.9 or later, nothing to install. Four steps from 16 bits to a database, and then you break it. Make a folder and save each program there under the name that stands in its command: `step1.py`, `step2.py` and so on. The later ones import `step2.py`, so they have to lie next to it.

<a id="by-23"></a>
## `BY-23` Four Steps to a Working Filter
<!-- Build Your Own | From 16 bits to ten files | Add and ask, any size, joining, and a database that asks its files -->
**Step 1: 16 bits and two hashes.** `blake2b` is a hash function of Python's standard library. It makes 16 bytes from any text, and they're cut into two large numbers. It's slower than what real filters use, and good enough here. Python's own `hash()` won't do, because it gives other numbers for the same text in every new run. The signs `|=`, `>>` and `&` set and read single bits. Save it as `step1.py`. `python3 step1.py` prints the six lines of [`BF-04`](#bf-04).

```python
# Step 1: a filter of 16 bits with two hashes.
import hashlib

bits = 0                                     # 16 places, all empty


def places(title):
    d = hashlib.blake2b(title.encode(), digest_size=16).digest()
    return [int.from_bytes(d[:8], "big") % 16, int.from_bytes(d[8:], "big") % 16]


def add(title):
    global bits
    for p in places(title):
        bits |= 1 << p                       # put a pin in, or leave the one that's there


def maybe(title):
    return all(bits >> p & 1 for p in places(title))


def show():                                  # place 0 on the left
    return "".join(str(bits >> p & 1) for p in range(16))


if __name__ == "__main__":
    for title in ("Winter Moon", "Salt Window", "Golden Radio"):
        add(title)
        print(f"add {title:13} places {places(title)!s:9} {show()}")
    for title in ("Winter Moon", "Blue Harbor", "Night Ferry"):
        print(f"ask {title:13} places {places(title)!s:9} {'maybe' if maybe(title) else 'certainly not'}")
```

**Step 2: any size.** You say how many keys will come and which error you accept. The filter works out the rest with the two formulas of [`SZ-07`](#sz-07). Two hashes make all places.

```python
# Step 2: a filter of any size. You say how many keys will come and which error you accept.
import hashlib
import math


class Bloom:
    def __init__(self, keys, error):
        if keys < 1 or not 0 < error < 1:
            raise ValueError("needs at least one key and an error between 0 and 1")
        self.bits = math.ceil(keys * math.log(1 / error) / math.log(2) ** 2)
        self.hashes = max(1, round(self.bits / keys * math.log(2)))
        self.data = bytearray((self.bits + 7) // 8)

    def places(self, key):
        d = hashlib.blake2b(key.encode(), digest_size=16).digest()
        a, b = int.from_bytes(d[:8], "big"), int.from_bytes(d[8:], "big") | 1
        return [(a + i * b) % self.bits for i in range(self.hashes)]     # two hashes make all places

    def add(self, key):
        for p in self.places(key):
            self.data[p >> 3] |= 1 << (p & 7)

    def __contains__(self, key):
        return all(self.data[p >> 3] >> (p & 7) & 1 for p in self.places(key))


if __name__ == "__main__":
    cellar = Bloom(keys=20_000, error=0.01)
    print(f"{cellar.bits:,} bits = {len(cellar.data):,} bytes, {cellar.hashes} hashes")
    for i in range(20_000):
        cellar.add(f"record {i}")
    denied = sum(f"record {i}" not in cellar for i in range(20_000))
    wrong = sum(f"stranger {i}" in cellar for i in range(200_000))
    print(f"asked for  20,000 records that are there: {denied} denied")
    print(f"asked for 200,000 that aren't:            {wrong:,} wrong yes = {wrong / 2000:.2f} %")
    assert denied == 0
```

```text
$ python3 step2.py
191,702 bits = 23,963 bytes, 7 hashes
asked for  20,000 records that are there: 0 denied
asked for 200,000 that aren't:            2,043 wrong yes = 1.02 %
```

No record is denied, and the strangers get a wrong yes as often as planned.

**Step 3: send and join.** A filter without its size and its hash is useless, so they travel with it. The sample is the last place of one agreed word. The reader computes it again with its own hash and refuses the filter if the number differs. The word has to be one on which the two sides could disagree: with "Night Ferry" as the sample, neither Git's mistake nor the program `Latin` below would be noticed. `load` also refuses a filter that was cut off.

```python
# Step 3: send a filter to another computer, and join two filters into one.
import struct

from step2 import Bloom

HEAD = ">4sQBQ"                              # name of the format, bits, hashes, a sample of the places


def sample(f):
    return f.places("Zoë")[-1]               # a letter outside of plain English, or mistakes stay hidden


def save(f):
    return struct.pack(HEAD, b"BLM1", f.bits, f.hashes, sample(f)) + f.data


def load(raw, kind=Bloom):
    size = struct.calcsize(HEAD)
    if len(raw) < size:
        raise ValueError("cut off")
    name, bits, hashes, expected = struct.unpack(HEAD, raw[:size])
    if name != b"BLM1":
        raise ValueError("another format")
    if bits < 1 or hashes < 1 or len(raw) - size != (bits + 7) // 8:
        raise ValueError("size doesn't fit")
    f = kind.__new__(kind)
    f.bits, f.hashes, f.data = bits, hashes, bytearray(raw[size:])
    if sample(f) != expected:
        raise ValueError("made with another hash")
    return f


def union(f, g):
    if (f.bits, f.hashes) != (g.bits, g.hashes):
        raise ValueError("different sizes can't be joined")
    both = load(save(f))
    both.data = bytearray(x | y for x, y in zip(f.data, g.data))
    return both


class Latin(Bloom):                          # a program that stores the same letters as other bytes
    def places(self, key):
        return super().places(key.encode("latin-1").decode("utf-8", "replace"))


if __name__ == "__main__":
    north, south = Bloom(20_000, 0.01), Bloom(20_000, 0.01)
    for i in range(10_000):
        north.add(f"record {i}")
        south.add(f"record {i + 10_000}")
    raw = save(south)
    print("sent:", raw[:21].hex(" "), f"+ {len(raw) - 21:,} bytes")
    both = union(north, load(raw))
    at_once = Bloom(20_000, 0.01)
    for i in range(20_000):
        at_once.add(f"record {i}")
    print("joined equals the filter of all 20,000:", both.data == at_once.data)
    print("Latin puts Night Ferry in the same places:", Latin(20_000, 0.01).places("Night Ferry") == north.places("Night Ferry"))
    for text, broken, kind in (("cut off", raw[:-1], Bloom), ("read by Latin", raw, Latin)):
        try:
            load(broken, kind)
        except ValueError as e:
            print(f"{text}: refused, {e}")
```

```text
$ python3 step3.py
sent: 42 4c 4d 31 00 00 00 00 00 02 ec d6 07 00 00 00 00 00 00 9b 37 + 23,963 bytes
joined equals the filter of all 20,000: True
Latin puts Night Ferry in the same places: True
cut off: refused, size doesn't fit
read by Latin: refused, made with another hash
```

**Step 4: a database that asks its files.** Ten files, ten filters. `python3 step4.py` prints the table of [`US-08`](#us-08): 200,000 reads become 2,032.

```python
# Step 4: a database that asks its files. Ten files, each with its own filter.
from step2 import Bloom

FILES, KEYS = 10, 2_000


class File:
    def __init__(self, rows):
        self.rows, self.filter = rows, Bloom(len(rows), 0.01)
        for key in rows:
            self.filter.add(key)


class Database:
    def __init__(self, files, use_filter):
        self.files, self.use_filter, self.reads = files, use_filter, 0

    def get(self, key):
        for file in self.files:              # the newest file first
            if self.use_filter and key not in file.filter:
                continue                     # certainly not in this file: no read
            self.reads += 1                  # here a real database reads the disk
            if key in file.rows:
                return file.rows[key]
        return None
```

The rest of [step4.py](build/step4.py) fills the files, asks both kinds of questions and prints the table.

<a id="by-24"></a>
## `BY-24` Break It & Exercises
<!-- Build Your Own |  | Clear a bit, change a seed, and three tasks with answers -->
**Break it by deleting.** `python3 delete.py` clears the bits of 100 keys and counts who's denied. Its output stands in [`LF-15`](#lf-15).

```python
# Break it: delete a key by clearing its bits. Then the cure with counters.
from step2 import Bloom

f = Bloom(1_000, 0.01)
counters = bytearray(f.bits)                 # a real one packs each counter into 4 bits
for i in range(1_000):
    f.add(f"record {i}")
    for p in f.places(f"record {i}"):
        counters[p] += 1
print("highest counter:", max(counters))

for i in range(100):                         # the first 100 are sold
    for p in f.places(f"record {i}"):
        f.data[p >> 3] &= ~(1 << (p & 7)) & 255
        counters[p] -= 1
rest = [f"record {i}" for i in range(100, 1_000)]
print("bits cleared:  ", sum(k not in f for k in rest), "of the 900 records left are denied")
print("counted down:  ", sum(any(counters[p] == 0 for p in f.places(k)) for k in rest), "of 900 are denied")

wrong = next(f"stranger {i}" for i in range(10_000) if all(counters[p] for p in f.places(f"stranger {i}")))
for p in f.places(wrong):                    # delete something that was never added
    counters[p] -= 1
print(f"{wrong!r} deleted, never added:",
      sum(any(counters[p] == 0 for p in f.places(k)) for k in rest), "of 900 are denied")
```

**Break it with a seed.** This fault takes hours to find. Two servers run the same program. One builds the filter, the other one asks it. Each test on a single server passes, because writer and reader are the same process there. But Python's `hash()` mixes a random start value, the seed, into every text, and each process draws a new one. So the same title gets other places. The heart of [seeds.py](build/seeds.py), which then starts both servers:

```python
class Seeded(Bloom):
    def places(self, key):
        return [hash((key, i)) % self.bits for i in range(self.hashes)]
```

```text
$ python3 seeds.py
hash     asked by the same server     0 of 1,000 denied
hash     asked by another server    958 of 1,000 denied
blake2b  asked by the same server     0 of 1,000 denied
blake2b  asked by another server      0 of 1,000 denied
```

On the other server the filter denies almost everything that's there. Nothing in the data looks broken. Compare the places of a few agreed keys on both sides first, as step 3 does, and take some with unusual letters.

**Exercise 1.** A mail service keeps 5,000,000 leaked addresses in a database, and a day brings 2,000,000 questions for addresses that aren't among them. How large is a filter with 0.1 % error, and how many useless questions are left?

<details><summary>Answer</summary>

5,000,000 × 14.4 bits / 8 = 9 MB, 10 hash functions, and 2,000,000 × 0.001 = 2,000. [ex1.py](build/ex1.py) asks step 2 for the same.

```text
$ python3 ex1.py
9.0 MB, 10 hashes
2,000 useless questions to the database a day, instead of 2,000,000
```

</details>

**Exercise 2.** A cache should store a file only at its second request. Names come without end, so one filter fills up. Build one with two filters that take turns, as Akamai does. What does it forget? (What the rule saved on Akamai's servers stands in [Content Delivery Networks](../../../networking/proxies-cdns/content-delivery-networks/README.md).)

<details><summary>Answer</summary>

The heart of [ex2.py](build/ex2.py), which then sends 100,000 names through it:

```python
class Before:
    def __init__(self, keys, error):
        self.size = keys, error
        self.new, self.old, self.count = Bloom(*self.size), Bloom(*self.size), 0

    def seen(self, key):                     # answers, and remembers the key
        if key in self.new:
            return True
        known = key in self.old
        if self.count == self.size[0]:       # full: the oldest marks go
            self.old, self.new, self.count = self.new, Bloom(*self.size), 0
        self.new.add(key)
        self.count += 1
        return known
```

```text
$ python3 ex2.py
last 10,000 names: two filters 109 wrong yes, one filter 9,942
asked again at once: True - asked again after 40,000 others: False
```

After 100,000 names a single filter that was planned for 10,000 is wrong nearly always. The two that take turns stay near 1 %. The price is in the last line: a name that came 40,000 names ago is forgotten. The pair remembers between 10,000 and 20,000 names.

</details>

**Exercise 3.** Your filter holds 5,000 keys with an error rate of 1 %. It protects a slow database from questions for things that don't exist. A stranger knows your program and your keys. How many tries does each wrong yes cost, and how do you stop them?

<details><summary>Answer</summary>

About 1 / 0.01 = 100 tries, done at home, and each find goes through to the database as often as they like. With a secret key in the hash they can't compute the places, and what they found fits by chance only, about once in 100.

The filter with a secret from [ex3.py](build/ex3.py), and what happens to 1,000 keys that a stranger found for the open one:

```python
class Secret(Bloom):
    secret = os.urandom(16)

    def places(self, key):
        d = hashlib.blake2b(key.encode(), digest_size=16, key=self.secret).digest()
        a, b = int.from_bytes(d[:8], "big"), int.from_bytes(d[8:], "big") | 1
        return [(a + i * b) % self.bits for i in range(self.hashes)]
```

```text
$ python3 ex3.py
97 tries for each wrong yes
the 1,000 found keys pass the open filter: 1000
they pass the filter with a secret:        fewer than 40
```

The secret has to be the same on all servers that share a filter, and it must not travel inside the filter.

</details>

The other programs of this page print the tables of Levels 2 and 3: [board.py](board.py), [measure.py](measure.py) with `bits`, `hashes`, `fill`, `few` or `blocked`, [small.py](small.py), [git_filter.py](git_filter.py) and [speed.py](speed.py), which with `count` prints the places of Mila and Ignaz.

# Reference
The mistakes, the formulas and words, and the sources.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | Errors, formulas, sources | Ten sentences that sound right and aren't -->
| People say | Correct is |
|---|---|
| "It's wrong in 1 % of all questions" | In 1 % of the questions for **missing** keys. For keys that are there it's never wrong |
| "When it's full, it refuses new keys" | It takes every key and gets worse without a word ([`LF-14`](#lf-14)) |
| "To delete a key, clear its bits" | That denies others: 370 of 900 in the test ([`LF-15`](#lf-15)) |
| "More hash functions make it more exact" | Only up to 0.69 × bits per key. After that they fill the board |
| "Long names need a larger filter" | Only the number of keys and the error rate count |
| "Ten files with 1 % each, so 1 % in all" | Up to 10 % of the questions for missing keys cost a useless read |
| "It's always faster than a hash table" | Not if both are in memory and the filter doesn't fit into the cache ([`RC-20`](#rc-20)) |
| "A no is quicker than a yes, because it stops early" | It needs fewer looks. On the computer measured here it still took longer ([`CP-18`](#cp-18)) |
| "It's always the smallest" | Not for short keys ([`RC-22`](#rc-22)), and others come closer to the floor ([`CP-19`](#cp-19)) |
| "It has no wrong no, that's mathematics" | The mathematics needs the same hash on both sides ([`RC-21`](#rc-21)) |

Sources: the topics named, **calc**

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | Six formulas with the reference filter put in, and the words in one line each -->
| Quantity | Formula | Reference filter |
|---|---|---|
| Share of set bits | 1 − e^(−kn/m) | 50.34 % |
| Error rate | (1 − e^(−kn/m))ᵏ | 0.82 % |
| Bits per key for error p | 1.44 × log₂(1/p) | 9.6 for 1 % |
| Best number of hashes | 0.69 × m/n | 6.9, so 7 |
| Floor for any filter | log₂(1/p) bits per key | 6.6 for 1 % |
| Looks for a no | about 2 at the best k | 2.00 |

| Word | Meaning |
|---|---|
| n, m, k, p | number of keys, bits and hash functions, error rate |
| False positive | the filter says maybe, and the key was never added |
| False negative | a no for a key that was added. A correct Bloom filter has none |
| Double hashing | all places from two hashes: a, a + b, a + 2b, ... |
| Saturation | so many bits are set that most answers are maybe |
| Counting filter | counters instead of bits, so that keys can be deleted |
| Blocked filter | all bits of a key lie in one cache line |
| Fingerprint | a few bits of a key's hash, stored instead of the key |

Arithmetic: **calc**

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Burton H. Bloom, "Space/Time Trade-offs in Hash Coding with Allowable Errors", Communications of the ACM 13(7), 1970 [link](https://crystal.uta.edu/~mcguigan/cse6350/papers/Bloom.pdf) | `read` |
| <a id="r2"></a>2 | Andrei Broder, Michael Mitzenmacher, "Network Applications of Bloom Filters: A Survey", Internet Mathematics 1(4) [link](https://www.eecs.harvard.edu/~michaelm/postscripts/im2005b.pdf) | `read` |
| <a id="r3"></a>3 | Adam Kirsch, Michael Mitzenmacher, "Less Hashing, Same Performance: Building a Better Bloom Filter", Random Structures & Algorithms 33, 2008 [link](https://www.eecs.harvard.edu/~michaelm/postscripts/rsa2008.pdf) | `read` |
| <a id="r4"></a>4 | Prosenjit Bose and others, "On the False-Positive Rate of Bloom Filters", Information Processing Letters, 2008 [link](https://cglab.ca/~morin/publications/ds/bloom-submitted.pdf) | `read` |
| <a id="r5"></a>5 | Marek Majkowski, "When Bloom filters don't bloom", Cloudflare, 2 March 2020 [link](https://blog.cloudflare.com/when-bloom-filters-dont-bloom/) | `read` |
| <a id="r6"></a>6 | Chromium code review 6286072, "PrefixSet as an alternate to BloomFilter for safe-browsing", February 2011 [link](https://codereview.chromium.org/6286072) | `read` |
| <a id="r7"></a>7 | Chromium code review 10896048, "Transition safe browsing from bloom filter to prefix set", August 2012 [link](https://codereview.chromium.org/10896048) | `read` |
| <a id="r8"></a>8 | Chromium 40.0.2214.91, `prefix_set.h` [link](https://raw.githubusercontent.com/chromium/chromium/40.0.2214.91/chrome/browser/safe_browsing/prefix_set.h) | `read` |
| <a id="r9"></a>9 | Git 2.56.1, `gitformat-commit-graph` [link](https://raw.githubusercontent.com/git/git/v2.56.1/Documentation/gitformat-commit-graph.adoc) | `read` |
| <a id="r10"></a>10 | Git 2.46.0, `bloom.c` [link](https://raw.githubusercontent.com/git/git/v2.46.0/bloom.c) | `read` |
| <a id="r11"></a>11 | Git, commit ba5a81d, "commit-graph: new Bloom filter version that fixes murmur3" [link](https://github.com/git/git/commit/ba5a81d52b9a4c4608b6a645d2cc6f508bcb66b4) | `read` |
| <a id="r12"></a>12 | Git 2.46 release notes [link](https://raw.githubusercontent.com/git/git/v2.46.0/Documentation/RelNotes/2.46.0.txt) | `read` |
| <a id="r13"></a>13 | Git 2.56.1, configuration of the commit-graph [link](https://raw.githubusercontent.com/git/git/v2.56.1/Documentation/config/commitgraph.adoc) | `read` |
| <a id="r14"></a>14 | RocksDB wiki, "RocksDB Bloom Filter", opened 31 December 2026 [link](https://raw.githubusercontent.com/wiki/facebook/rocksdb/RocksDB-Bloom-Filter.md) | `read` |
| <a id="r15"></a>15 | RocksDB 11.14.0, `bloom_impl.h` [link](https://raw.githubusercontent.com/facebook/rocksdb/v11.14.0/util/bloom_impl.h) | `read` |
| <a id="r16"></a>16 | RocksDB 11.14.0, `table.h` [link](https://raw.githubusercontent.com/facebook/rocksdb/v11.14.0/include/rocksdb/table.h) | `read` |
| <a id="r17"></a>17 | Apache Cassandra 5.0.6, "Bloom Filters" [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.6/doc/modules/cassandra/pages/managing/operating/bloom_filters.adoc) | `read` |
| <a id="r18"></a>18 | Apache Parquet format 2.11.0, `BloomFilter.md` [link](https://raw.githubusercontent.com/apache/parquet-format/apache-parquet-format-2.11.0/BloomFilter.md) | `read` |
| <a id="r19"></a>19 | Bruce Maggs, Ramesh Sitaraman, "Algorithmic Nuggets in Content Delivery", ACM SIGCOMM CCR 45(3), 2015 [link](https://people.cs.umass.edu/~ramesh/Site/HOME_files/CCRpaper_1.pdf) | `read` |
| <a id="r20"></a>20 | Bin Fan and others, "Cuckoo Filter: Practically Better Than Bloom", CoNEXT 2014 [link](https://www.cs.cmu.edu/~dga/papers/cuckoo-conext2014.pdf) | `read` |
| <a id="r21"></a>21 | Thomas Mueller Graf, Daniel Lemire, "Xor Filters: Faster and Smaller Than Bloom and Cuckoo Filters", 2019 [link](https://arxiv.org/abs/1912.08258) | `read` |
| <a id="r22"></a>22 | Peter Dillinger, Stefan Walzer, "Ribbon filter: practically smaller than Bloom and Xor", 2021 [link](https://arxiv.org/abs/2103.02515) | `read` |
| <a id="r23"></a>23 | RedisBloom 2.8.2, "Bloom filter" [link](https://raw.githubusercontent.com/RedisBloom/RedisBloom/v2.8.2/docs/docs/bloom-filter.md) | `read` |
| <a id="r24"></a>24 | Taylor Blau, "Highlights from Git 2.46", GitHub, 29 July 2024 [link](https://github.blog/open-source/git/highlights-from-git-2-46/) | `read` |
| <a id="r25"></a>25 | Ken Christensen, Allen Roginsky, Miguel Jimeno, "A New Analysis of the False-Positive Rate of a Bloom Filter", Information Processing Letters, 2010 [link](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=903775) | `read` |
