<!-- HP-04.81 | deep | L -->
# Cache-Friendly Layouts
`HP-04.81` [Data Structures & Algorithms](../../README.md) › Problem Solving › Optimization · about 78 minutes

Two programs do the same number of steps, and one is ten times as fast, because its data lies where the computer looks next. This decides how quick a database, a game or a network card's driver is. After this page you can lay out data for the job that reads it, write loops that use what's already near, and tell by measuring which of several causes you're looking at.

**Needs**: [Arrays & Dynamic Arrays](../../linear-structures/arrays-dynamic-arrays/README.md), [Big O, Omega & Theta](../../asymptotic-analysis/big-o-omega-theta/README.md). **Leads to**: [CPU Caches (L1, L2, L3)](../../../hardware-silicon/memory-hierarchy/cpu-caches/README.md), [Cache Lines & False Sharing](../../../hardware-silicon/memory-hierarchy/cache-lines-false-sharing/README.md), [SIMD Instructions](../../../hardware-silicon/cpu-execution/simd-instructions/README.md), [Iterator vs Vectorized Execution](../../../data-storage/query-execution/iterator-vs-vectorized-execution/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">One Box per Trip</a></td><td>Why 1,000 birthdays take an hour although each is read in a second</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Boxes with One Kind of Sheet</a></td><td>The same sheets sorted differently: 4 boxes instead of 63, and who pays for it</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Next Box, Unasked</a></td><td>A helper who guesses, a list that can't be guessed, and two boxes that are finished first</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Boxes to Cache Lines</a></td><td>The same cellar inside a computer, its eight words, and where the picture ends</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 21 minutes</td></tr>
    <!-- Cache Lines -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cache Lines</h3>
    <h8>What a line is worth</h8></td>
    <td nowrap><code>CL-05</code></td><td><a href="#cl-05">Cache Line Utilization</a></td><td>How many bytes of each line does the job use, and why this number comes first</td></tr>
    <tr><td nowrap><code>CL-06</code></td><td><a href="#cl-06">Latency, Bandwidth & Prefetching</a></td><td>Why a line costs 100 ns or 2 ns, depending on whether the next one is known</td></tr>
    <tr><td nowrap><code>CL-07</code></td><td><a href="#cl-07">Compulsory, Capacity & Conflict Misses</a></td><td>Three reasons why a line isn't there, and the different cure for each</td></tr>
    <!-- Field Layout -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Field Layout</h3>
    <h8>Records and columns</h8></td>
    <td nowrap><code>FL-08</code></td><td><a href="#fl-08">Array of Structs vs Struct of Arrays</a></td><td>The two basic layouts in code, and which job each of them is made for</td></tr>
    <tr><td nowrap><code>FL-09</code></td><td><a href="#fl-09">Hot/Cold Splitting</a></td><td>Keep the few fields that every job reads together, and send the rest away</td></tr>
    <tr><td nowrap><code>FL-10</code></td><td><a href="#fl-10">AoSoA</a></td><td>Small blocks of columns: the mixed form for SIMD, and what it doesn't give you</td></tr>
    <tr><td nowrap><code>FL-11</code></td><td><a href="#fl-11">Struct Padding & Alignment</a></td><td>Holes that the compiler leaves between fields, and the order that closes them</td></tr>
    <!-- Loop Order -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Loop Order</h3>
    <h8>Walk in order</h8></td>
    <td nowrap><code>LT-12</code></td><td><a href="#lt-12">Loop Interchange</a></td><td>Two loops change places, and the same numbers come in the order of memory</td></tr>
    <tr><td nowrap><code>LT-13</code></td><td><a href="#lt-13">Loop Tiling & Fusion</a></td><td>Finish everything that a piece of data is needed for, while it's near</td></tr>
    <!-- Pointers -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Pointers</h3>
    <h8>Links between places</h8></td>
    <td nowrap><code>PB-14</code></td><td><a href="#pb-14">Arenas & Generational Indexes</a></td><td>How linked things can lie together, and links that survive a move</td></tr>
    <!-- Choosing -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Choosing</h3>
    <h8>A decision</h8></td>
    <td nowrap><code>CH-15</code></td><td><a href="#ch-15">Choosing a Layout</a></td><td>From the job to the layout in four questions, and when to leave everything as it is</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 36 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>Line after line</h8></td>
    <td nowrap><code>SM-16</code></td><td><a href="#sm-16">One Million Birthdays in Slow Motion</a></td><td>What arrives when, for folders and for sheets, in nanoseconds</td></tr>
    <!-- Bytes -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Bytes</h3>
    <h8>The payload</h8></td>
    <td nowrap><code>RB-17</code></td><td><a href="#rb-17">A Record Byte by Byte</a></td><td>One pupil in memory, with every hole, before and after sorting the fields</td></tr>
    <!-- Measured -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Measured</h3>
    <h8>Steps through memory</h8></td>
    <td nowrap><code>ME-18</code></td><td><a href="#me-18">Strides, Measured</a></td><td>How the time per number grows with the distance between two numbers</td></tr>
    <tr><td nowrap><code>ME-19</code></td><td><a href="#me-19">Five Layouts, Measured</a></td><td>What the five layouts really gain, split into memory and SIMD</td></tr>
    <tr><td nowrap><code>ME-20</code></td><td><a href="#me-20">Matrix Product, Measured</a></td><td>The famous example, and how little of its gain is memory on a processor of today</td></tr>
    <!-- Sets -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Sets</h3>
    <h8>When places are missing</h8></td>
    <td nowrap><code>SE-21</code></td><td><a href="#se-21">Power-of-Two Strides</a></td><td>Why a matrix with 2,048 rows is seven times slower than one with 2,050</td></tr>
    <tr><td nowrap><code>SE-22</code></td><td><a href="#se-22">Cache-Oblivious Layouts</a></td><td>Halve the work until it fits, and never ask how large the cache is</td></tr>
    <!-- Links -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Links</h3>
    <h8>From slip to slip</h8></td>
    <td nowrap><code>PL-23</code></td><td><a href="#pl-23">Pointer Chains & Cache-Line-Sized Nodes</a></td><td>What a chain costs, and how a wider node needs fewer trips</td></tr>
    <tr><td nowrap><code>PL-24</code></td><td><a href="#pl-24">TLB Misses, Huge Pages & NUMA</a></td><td>A second kind of cache that can run out: the one for addresses</td></tr>
    <!-- Systems -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Systems</h3>
    <h8>Whole systems</h8></td>
    <td nowrap><code>SY-25</code></td><td><a href="#sy-25">Columnar Storage & Entity Component Systems</a></td><td>Two families of programs that are built around sheets instead of folders</td></tr>
    <tr><td nowrap><code>SY-26</code></td><td><a href="#sy-26">Performance Counters</a></td><td>Let the processor count its own misses, and four ways to misread the result</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What happened to others</h8></td>
    <td nowrap><code>RC-27</code></td><td><a href="#rc-27">Linux: The Fields of a TCP Connection</a></td><td>One struct of 2,664 bytes, new order of its fields, and up to 44 % less work</td></tr>
    <tr><td nowrap><code>RC-28</code></td><td><a href="#rc-28">Zig: 13 Bytes per Node</a></td><td>A compiler stores its tree as arrays, and a look at what really became less</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">SunOS: Every Hot Field in the Same Place</a></td><td>Power-of-two sizes left 91 % of a cache unused, and shifted starts repaired it</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">Linux: Prefetching That Cost Time</a></td><td>A helpful order to the hardware stood in every list loop, until somebody measured it</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A desk that counts</h8></td>
    <td nowrap><code>BY-31</code></td><td><a href="#by-31">Five Layouts, Counted</a></td><td>From one loop over folders to tiles and tickets, in five steps</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Two Ways to Break It</a></td><td>One field too many in the hot part, and a cache with fewer places</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Exercises</a></td><td>Four tasks from easy to hard, with programs as answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-34</code></td><td><a href="#rf-34">Common Mistakes</a></td><td>What people get wrong about layouts, and what's true</td></tr>
    <tr><td nowrap><code>RF-35</code></td><td><a href="#rf-35">Formulas & Glossary</a></td><td>The sums of this page and its words</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
The archive of a large school, in the cellar. No computer needed.

<a id="id-01"></a>
## `ID-01` One Box per Trip
<!-- The Idea | A scene | Why 1,000 birthdays take an hour although each is read in a second -->
Mrs. Engel works on the ground floor of a school with 1,000 pupils. The papers are in the cellar, in boxes. When she needs something, she asks Fabrizio. He goes down and comes back after a minute, and he has one rule: he never carries a single sheet. **He always brings the whole box.**

![Long shelves in an archive, full of gray cardboard boxes with a label on each. In each box stand many sheets that can only be fetched together](./figures/archive-boxes.jpg)

*Figure 1: An archive is a row of boxes. Whoever needs one sheet gets the box in which it lies. Here the state archive in Karlsruhe. Photo: Entbert, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Karlsruhe_Generallandesarchiv_2024-08-03_03.jpg). Scaled down.*

Each pupil has a folder with 16 sheets: address, marks, a doctor's letter, and one with the birthday. Sixteen folders stand in a box. On Mrs. Engel's desk there's room for two boxes.

On Monday she needs all the birthdays, for a calendar. Fabrizio brings the first box. She opens folder after folder and reads one sheet in each, a second per sheet. After 16 seconds she's done with the box, and he's only just on the stairs again. For 1,000 pupils he carries 63 boxes, and that takes more than an hour. Her reading was 17 minutes of it.

![Three pictures. Fabrizio brings a box with 16 folders. Mrs. Engel reads one sheet of each folder in 16 seconds. Then she sits and waits while he's on the stairs](./figures/folders.svg)

*Figure 2: Fabrizio carries 256 sheets, and she looks at 16 of them. The rest made the trip for nothing.*

She could learn to read twice as fast, and she'd still need more than 70 minutes, because most of the time is the stairs. What counts is how many boxes come up, and how much of each box she uses.

<a id="id-02"></a>
## `ID-02` Boxes with One Kind of Sheet
<!-- The Idea |  | The same sheets sorted differently: 4 boxes instead of 63, and who pays for it -->
In the holidays Mrs. Engel has everything sorted anew. Not a single sheet is added or thrown away. But now a box holds only one kind: 256 birthdays, one after the other, in the order of the pupils. The next box holds addresses.

![Above, one box with 16 folders, one sheet in each is colored. Below, one box in which all 256 sheets are colored. 63 boxes against 4](./figures/sheets.svg)

*Figure 3: The same sheets, sorted for the question. Above, 1 sheet of 16 is useful, below every one.*

Now all the birthdays lie in 4 boxes, and Fabrizio walks 4 times instead of 63. The calendar is finished after 21 minutes, and most of that is reading.

Then a mother calls and wants **everything** about her daughter Emma. With folders that was one box: here's Emma's folder. Now her 16 sheets lie in 16 different boxes, and Fabrizio walks 16 times.

So neither way is the better one. **Folders are good for one pupil with everything, boxes of one kind are good for one thing about everybody.** You have to know the question before you sort.

<a id="id-03"></a>
## `ID-03` The Next Box, Unasked
<!-- The Idea |  | A helper who guesses, a list that can't be guessed, and two boxes that are finished first -->
Fabrizio thinks along. When she has asked for box 1 and then for box 2, he fetches box 3 before she says a word. So while she still reads, he's already walking.

![Three pictures. She asked for boxes 1 and 2, he already brings 3. Then she asks for 17, 58 and 24, and he can't guess. Then she waits for each box](./figures/ahead.svg)

*Figure 4: In a row, the next box can be guessed. Criss-cross it can't, and she waits a full minute for every single one.*

On Tuesday somebody hands her a slip that says: "Look at pupil 268." In that folder lies the next slip: "Now pupil 919." And so on through the whole school. Now nobody can help her. Which box comes next is known only when the box before it lies open. With 1,000 pupils that's more than 16 hours of stairs, for the same 1,000 looks.

| 1,000 birthdays | Boxes | If she asks for each box | If he thinks ahead |
|---|---:|---:|---:|
| from folders | 63 | 79 min 40 s | 63 min 08 s |
| from boxes with one kind | 4 | 20 min 40 s | 17 min 40 s |

Look at the first row. His guessing saves only a quarter of an hour there, because he's still carrying 63 boxes, one after the other. A good guess takes away the waiting **for the first look** at a box. It doesn't make him carry more.

On Wednesday each of the 64 new pupils of year 5 needs a partner in year 6, and she compares each with each. Year 5 fills four boxes, year 6 as well, and only two boxes fit on the desk. If she takes the first pupil and goes through all of year 6, then the second pupil and all of year 6 again, Fabrizio carries **260 boxes**. Then she sees it: she keeps one box of each year on the desk and does **all** pairs that these two allow, before one is taken away. That's 16 pairs of boxes, and only **20** trips.

![A square of 4 by 4 fields. Left, a line runs through all four columns for each pupil. Right, one field after the other is finished](./figures/pairs.svg)

*Figure 5: 4,096 comparisons both times. Left she crosses all four boxes of year 6 for each pupil, right she finishes one pair of boxes after the other.*

<a id="id-04"></a>
## `ID-04` From Boxes to Cache Lines
<!-- The Idea |  | The same cellar inside a computer, its eight words, and where the picture ends -->
In a computer, Mrs. Engel is the processor. It can add two numbers in less than a billionth of a second. The cellar is the main memory. It's huge and far away: one answer takes about as long as several hundred additions. So a small, fast store sits right beside the processor, like the desk, and it's called a **cache**. And nobody ever carries a single number from the cellar. Always a box comes, with everything that lies next to it.

| In the archive | In the computer | In plain words |
|---|---|---|
| The box | **Cache line** | The piece that memory hands over at once: 64 neighboring bytes in most servers, 128 on a new Mac. |
| The desk | **Cache** | A small, quick store next to the processor. What lies here costs next to nothing. |
| A trip to the cellar | **Cache miss** | Something isn't in the cache, and the processor has to wait for memory. |
| Folder, boxes of one kind | **Layout** | The order in which the same data lies in memory. |
| A folder | **Record** | Everything about one thing, side by side. |
| Fabrizio thinks ahead | **Prefetching** | The hardware sees a pattern and fetches the next line unasked. |
| A slip that names the next pupil | **Pointer** | A number that says where the next thing lies. Until it has arrived, nobody knows where to go. |
| All pairs of two boxes first | **Tiling** | Cut the work so that a piece of data is used up while it's near. |

- **Where the picture stops being true.** The box of a computer is much smaller: 64 bytes hold only a single folder with 16 numbers. The desk is larger, with room for hundreds of boxes, and nobody chooses what's cleared away: a fixed rule does it, and it can choose badly. And a computer has many helpers on the stairs at once, so it can ask for ten boxes criss-cross if it knows all ten numbers beforehand. Only the slip that names the next slip stops them all.
- **Where you've met it.** A game that moves thousands of figures without jerking, a table with a million rows whose sum appears at once, a photo that turns by 90 degrees without a pause: behind each of them somebody can have thought about which numbers lie next to each other.

**In one breath**: Memory never brings one number, it always brings a box of neighbors, and the trip costs more than the work. So put next to each other what's needed together, and go through it in order, so that the next box can be fetched before you ask. The number of steps says little about the time, the number of boxes, and whether they can be guessed, says much more.

How do you arrange real records and real loops so that few boxes come, and what does each arrangement cost you elsewhere?

# Level 2: How it works
The school's idea now runs for a whole country: a register with 1,000,000 pupils, in one program. These words are used from here on:

- **Byte**: room for a letter or a small number. It consists of eight **bits**, each 0 or 1. **Field**: one item of a record, such as the birthday. All our fields are whole numbers of 4 bytes.
- **Address**: the number of a byte in memory. **Array**: things of equal size, one directly behind the other. **Struct**: the word of the language C for a record, a fixed group of fields side by side.
- **ns**: nanosecond, a billionth of a second. **Cycle**: one tick of the processor's clock, 0.27 ns on our server.
- **Core**: the part of a processor that runs one program at a time. Next to it lie its caches: **L1**, small and fastest, then **L2**, then **L3**, each larger and slower than the one before.
- **KiB, MiB**: 1,024 bytes, and 1,024 times that. MB is a million bytes, GB a billion.
- **Compiler**: the program that turns written code into the processor's instructions, for C a command called `cc`. **Kernel**: the innermost part of an operating system such as Linux. **Thread**: one line of work inside a program. Several can run on several cores at once.
- **SIMD**: one instruction that does the same thing with several numbers at once, for example eight additions.

```mermaid
flowchart LR
  C["Core<br/>adds in 1 cycle"] --- L1["L1<br/>32 KiB, 4 cycles"]
  L1 --- L2["L2<br/>1 MiB, 14 cycles"]
  L2 --- L3["L3<br/>32 MiB, about 50"]
  L3 --- M["Main memory<br/>about 370 cycles"]
```

*Figure 6: The way to a number on our server. A line that's found at one station goes no further, and on its way back it's kept at the stations before.*

What happens when the program reads one birthday:

1. The core asks L1 for an address. L1 knows which lines it holds. If the line is there, the number comes after 4 cycles.
2. If not, L2 is asked, then L3, then main memory. That's the miss.
3. The **whole line** comes back, 64 bytes, and L1 keeps it. An older line has to go.
4. The next 15 numbers of this line are now in L1. If the program wants them, they cost next to nothing. If it doesn't, they came for nothing.
5. Meanwhile the hardware compares the last misses. If they form a row, it fetches the next lines unasked.

How a cache finds a line and decides which one leaves is told in [CPU Caches](../../../hardware-silicon/memory-hierarchy/cpu-caches/README.md). Here the question is what you can do about it.

## Reference register
| Parameter | Value | Origin |
|---|---|---|
| Register | 1,000,000 pupils, 16 fields of 4 bytes each: id, birthday, class, street, house, city, phone, doctor, math, language, science, art, sport, absent, fees, total | set |
| Size | 64 bytes per pupil, 64 MB in all | calc |
| Job **birthdays** | how many were born on day 100 of the year? Reads 1 field of each pupil | set |
| Job **marks** | total = math + language. Touches 3 fields of each pupil | set |
| Job **letter** | everything about one pupil, all 16 fields. The pupils come criss-cross | set |
| Server REF-M | one core at 3.7 GHz. Lines of 64 bytes. L1 32 KiB with 8 places per set, L2 1 MiB, L3 32 MiB | set, as in [CPU Caches](../../../hardware-silicon/memory-hierarchy/cpu-caches/README.md) |
| Its main memory | the first answer after about 100 ns, then about 37 GB/s for one core, so a line every 64 / 37 = 1.73 ns | typ, calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Times marked "measured" come from another machine, a Mac with lines of 128 bytes, whose table stands at the start of Level 3.

<a id="cl-05"></a>
## `CL-05` Cache Line Utilization
<!-- Cache Lines | What a line is worth | How many bytes of each line does the job use, and why this number comes first -->
Fabrizio carried 256 sheets for 16 looks. The same share can be computed for each job and each layout before you write a line of code, and it's the first thing to compute: **useful bytes divided by bytes that came**.

![Two rows of memory cut into lines of 64 bytes. Above, each line holds one pupil and one colored field. Below, one line holds 16 colored fields](./figures/line.svg)

*Figure 7: The birthday is 4 of the 64 bytes in a folder, so above 15 of 16 bytes come for nothing. Below, one line brings 16 birthdays.*

For the job birthdays on REF-M:

- **Folders**: one pupil fills one line. 1,000,000 lines, 64 MB, and 4 / 64 = 6.25 % of it is useful.
- **Boxes of one kind**: 16 birthdays fill one line. 1,000,000 / 16 = 62,500 lines, 4 MB, and 100 % is useful.

That's a factor of 16 in lines. It's a factor of 16 in time only if memory is what the program waits for. At 37 GB/s the 64 MB take 1.73 ms and the 4 MB 0.11 ms. But the core also has to compare a million numbers, and one per cycle takes 0.27 ms. So with the second layout the core has become the slow part, as Mrs. Engel's reading did, and the gain is 1.73 / 0.27 = 6.4. (SIMD can lift that limit again. The measurement in Level 3 shows both.)

**The useful share isn't the hit rate**, the share of reads that find their line in the cache. A program that reads the same birthday sixteen times misses once and hits 15 times. That's 15 / 16 = 94 % hits, and still 64 bytes came for 4.

<a id="cl-06"></a>
## `CL-06` Latency, Bandwidth & Prefetching
<!-- Cache Lines |  | Why a line costs 100 ns or 2 ns, depending on whether the next one is known -->
One box takes a minute. But if the boxes are known beforehand, one arrives after the other, and nobody waits a minute for each. Memory has two prices too:

- **Latency**: how long the first line takes, about 100 ns on REF-M, or 370 cycles.
- **Bandwidth**: how much arrives per second once it flows, 37 GB/s for one core, or one line every 1.73 ns.

Between the two lies a factor of 100 / 1.73 = 58. Which price you pay depends on one question: **does anybody know the next address before the current line has arrived?**

| How the addresses come | Who knows the next one | Price per line |
|---|---|---|
| One after the other, forward or backward | the prefetcher, after a few misses | bandwidth |
| In equal steps, such as every 256 bytes | the prefetcher, up to a certain distance | bandwidth, but most of each line is wasted |
| Criss-cross, but from a list of numbers | the core itself: it reads ahead in the list and starts many misses at once | in between |
| Each address stands in the line before it, as in a linked list | nobody | latency, every time |

A **prefetcher** is a small circuit that watches the misses. Where it gives up differs from processor to processor, so a borderline case has to be measured. A pattern that starts anew all the time, such as many tiny arrays, ends before it has learned anything.

Prefetching hides latency. It creates no bandwidth: in the scene, thinking ahead saved a quarter of an hour with folders, and 63 boxes were still 63 trips. That's why a high useful share pays even where the guesses are perfect. [Latency Numbers](../../../system-design/capacity-estimation/latency-numbers/README.md) has the times of all levels, down to a trip across the ocean, and [Latency vs Throughput](../../../system-design/core-trade-offs/latency-vs-throughput/README.md) the general rule.

<a id="cl-07"></a>
## `CL-07` Compulsory, Capacity & Conflict Misses
<!-- Cache Lines |  | Three reasons why a line isn't there, and the different cure for each -->
"The box isn't on the desk" can have three reasons, and each has a cure of its own. Whoever mixes them up repairs the wrong thing.

| Miss | In the archive | Cure |
|---|---|---|
| **Compulsory**: the line was never here | the first time she needs this box | pack more useful bytes into each line, walk in order so that it's fetched ahead |
| **Capacity**: it was here, but too much came in between | all of year 6 passes over a desk with two places | do more with a line while it's here: tiling, fewer passes, smaller records |
| **Conflict**: there was room, but not for this line | each box may stand on certain places of the desk only, and those are taken | change the distances, or copy the piece to a place of its own |

The third one needs a sentence more. A line can't lie just anywhere in a cache. Its address decides about its **set**, a small group of places, 8 in our L1. REF-M's L1 has 32 KiB / (64 bytes × 8 places) = 64 sets. Addresses that lie 64 × 64 = 4,096 bytes apart fall into the same set. So nine lines at such a distance push each other out, while the other 504 places stand empty. L2 has sets as well. You'll see in Level 3 how that makes one size of a matrix seven times slower than its neighbors.

<a id="fl-08"></a>
## `FL-08` Array of Structs vs Struct of Arrays
<!-- Field Layout | Records and columns | The two basic layouts in code, and which job each of them is made for -->
Folders and boxes of one kind have names in programming. **Array of structs** (AoS) puts whole records one behind the other. **Struct of arrays** (SoA) has one array per field, and pupil 7 is the seventh entry in each.

```c
/* AoS: folders */                        /* SoA: one array per field */
struct Pupil {                            struct Pupils {
    int32_t id, birthday, class_,             int32_t *id, *birthday, *class_,
            /* 12 more */  total;                     /* 12 more */  *total;
};                                        };
struct Pupil pupil[1000000];              struct Pupils pupils;

for (int i = 0; i < n; i++)               for (int i = 0; i < n; i++)
    c += pupil[i].birthday == 100;            c += pupils.birthday[i] == 100;
```

The two loops do the same steps. Here are all five layouts of this page:

![Five rows of memory, each with the colored fields birthday, math, language and total. Folders: the colors are far apart. Sheets: each color lies together. Blocks: 16 of each color side by side. Hot and cold: the four colors side by side, the gray rest elsewhere. Loose folders: records at scattered places, with arrows to them](./figures/layouts.svg)

*Figure 8: The same pupils five times. The colored fields are what the jobs birthdays and marks need, gray is the rest.*

And here's how many lines each layout moves, counted by a program that you'll build further down, for lines of 64 bytes:

```text
$ python3 run.py step2
lines of 64 bytes, for 10,000 pupils or 1,000 letters
layout          birthdays    marks  letters
folders             10000    10000     1000
sheets                625     1875    16000
blocks of 16          625     1875    16000
hot and cold         2500     2500     2500
loose folders       11250    11250     2000
all five agree: 27 birthdays on day 100, letters 3898712070
```

- **birthdays**: sheets win by 16 to 1, as computed above. Hot and cold lies in between.
- **marks**: three arrays are three rows to walk along, 3 × 625 lines. Prefetchers follow several rows at once.
- **letters**: now it's the other way round. A letter from folders is one line. From sheets it's 16 lines, for the same 64 bytes.
- **Loose folders**, each somewhere in memory with a pointer to it, need more lines than tidy folders in every column. This is what a list of objects looks like in many languages. A Python list, for example, holds only addresses, and even each number is an object somewhere else. NumPy arrays are sheets.

SoA has three more costs. To add a pupil, 16 arrays have to grow. A function that gets "a pupil" now needs a number and 16 arrays. And a pupil that is changed while others read is changed at 16 places.

<a id="fl-09"></a>
## `FL-09` Hot/Cold Splitting
<!-- Field Layout |  | Keep the few fields that every job reads together, and send the rest away -->
Often a record has a few fields that everybody reads and many that hardly anybody needs. Then you don't have to take everything apart. Mrs. Engel would keep one thin folder per pupil with the four sheets that she always needs, and leave the thick rest in the cellar.

```c
struct Hot  { int32_t birthday, math, language, total; };    /* 16 bytes: 4 pupils per line */
struct Cold { int32_t id, class_, street; /* 9 more */ };    /* 48 bytes, same position i in a second array */
```

On REF-M the walk over all birthdays now reads 1,000,000 × 16 / 64 = 250,000 lines instead of a million. A letter needs one line of the hot array and one or two of the cold one: 48 bytes often lie across a border, so the table above counts 2.5 lines per letter. That's the bargain: four times better for the common jobs, a little worse for the rare one.

- **Put the position in both arrays, not a pointer.** A pointer in each hot record would cost 8 bytes, half as much again as the four fields.
- **Which fields are hot is a measurement and not an opinion.** It also changes: a new feature that reads `city` in the main loop brings the cold array back in, and nobody notices. The section "Two Ways to Break It" shows how one field more spoils it, and the Linux case how the kernel guards against that.
- **When it loses**: if the common job reads most fields anyway, or takes single records criss-cross. Then you've turned one miss into two.

<a id="fl-10"></a>
## `FL-10` AoSoA
<!-- Field Layout |  | Small blocks of columns: the mixed form for SIMD, and what it doesn't give you -->
There's a middle way: take 16 pupils, sort their fields by kind, and put this block down. Then come the next 16. It's called **array of structs of arrays** (AoSoA), or tiled layout.

```c
struct Block { int32_t id[16], birthday[16], class_[16] /* 13 more */; };    /* 1 KiB */
struct Block block[62500];     /* pupil i: block[i / 16].birthday[i % 16] */
```

- **What it gives**: a SIMD instruction finds its 4, 8 or 16 equal fields side by side, and yet all fields of a pupil lie within 1 KiB. So a job that touches all fields walks along **one** row in memory instead of 16, and a block can be handed to another core or written to a file as one piece. In ispc, a language made for SIMD, the word `soa<8>` in front of a type is enough [[5]](#r5).
- **What it doesn't give**: a letter still needs 16 lines of 64 bytes, as the table shows, because each field of a pupil is in another line. And for one field of all pupils you jump from block to block. That's no loss in lines, but the measurement in Level 3 shows that it isn't as quick as a plain array.
- **The width**: at least as wide as the SIMD instruction, and best a full line, 64 / 4 = 16 fields of 4 bytes.

<a id="fl-11"></a>
## `FL-11` Struct Padding & Alignment
<!-- Field Layout |  | Holes that the compiler leaves between fields, and the order that closes them -->
A box with badly packed folders holds fewer of them. In memory the gaps come from a rule: a number of 8 bytes should start at an address that's divisible by 8, one of 4 at a multiple of 4. That's its **alignment**, and it keeps a number from lying across the border of two lines. The compiler fills the gap in front of such a field with unused bytes, the **padding**.

![A record of 48 bytes in the order in which the fields were written, with 23 empty bytes. Below, the same fields sorted by size, 32 bytes with 7 empty ones](./figures/padding.svg)

*Figure 9: The same seven fields. Above, small fields stand in front of large ones, and 23 of 48 bytes are holes. Below, sorted by size, the record has 32 bytes.*

```c
struct Written { char grade; double fees; char section; int32_t birthday; int16_t room; int64_t phone; char bus; };   /* 48 bytes */
struct Sorted  { double fees; int64_t phone; int32_t birthday; int16_t room; char grade, section, bus; };             /* 32 bytes */
```

- **The simple rule**: sort the fields by size, largest first. Then holes can only be at the end. For a million pupils 48 MB become 32 MB, and two whole records fit on a line of 64 bytes.
- **Who does it for you**: C doesn't. Its standard demands that fields lie in the order in which they're declared [[1]](#r1). The language Rust promises no order and may sort them, unless the program asks for C's order with `#[repr(C)]` [[2]](#r2). For Go there's an analyzer called `fieldalignment` that finds such structs [[3]](#r3), for C and C++ the program `pahole` prints the holes of every struct in a compiled program [[4]](#r4).
- **When size isn't the best order**: fields that are read together belong together, also if that costs a hole. And two fields that **different cores write** should be on different lines, or the cores take the line away from each other: [False Sharing](../../../hardware-silicon/memory-hierarchy/cache-lines-false-sharing/README.md).
- **Array starts**: an array of 64-byte records helps only if it begins at a multiple of 64. `malloc`, C's usual way to get memory, often promises only a multiple of 16. `aligned_alloc(64, size)` hands out memory that begins at a multiple of 64. Otherwise each record lies on two lines.

<a id="lt-12"></a>
## `LT-12` Loop Interchange
<!-- Loop Order | Walk in order | Two loops change places, and the same numbers come in the order of memory -->
Data can lie well and still be read badly. A **matrix**, a table of numbers, is stored row by row in C, Python's NumPy, Rust and most others. (Fortran, MATLAB and R store column by column.) So neighbors in a row are neighbors in memory, and neighbors in a column lie a whole row apart.

![A table of 4 rows and 8 columns. Left, the path goes along the rows and touches 4 lines. Right, it goes down the columns and touches a new line at each step](./figures/loops.svg)

*Figure 10: Each row is one line of memory here. Left, 8 numbers per line. Right, each step needs another line, and if the desk is too small, each line comes up to 8 times.*

```c
for (int j = 0; j < n; j++)              for (int i = 0; i < n; i++)
    for (int i = 0; i < n; i++)              for (int j = 0; j < n; j++)
        s += a[i][j];     /* down */             s += a[i][j];     /* across */
```

For 2,000 × 2,000 numbers of 8 bytes on REF-M: across, one line brings 8 numbers, so 4,000,000 / 8 = 500,000 lines come. Down, a column touches 2,000 lines, that's 128 KB. L1 has 32 KiB. When the next column starts, its lines have left L1 again, and all 4,000,000 steps miss it.

- **The rule**: the innermost loop runs along the direction in which the data lies.
- **When you may do it**: if the order of the steps doesn't change the result. Sums of whole numbers don't care. Sums of decimal numbers change in the last digits. A loop in which each step needs the result of the one above it may not be turned at all.
- **Compilers** can exchange loops, but seldom dare to, because they'd have to prove all that. Don't count on it, and look at the machine code if it matters.

<a id="lt-13"></a>
## `LT-13` Loop Tiling & Fusion
<!-- Loop Order |  | Finish everything that a piece of data is needed for, while it's near -->
Sometimes no order of the loops is good. To compare each with each, or to turn a matrix, one side always goes the wrong way. Then Mrs. Engel's trick helps: finish one pair of boxes, then take the next. This is **tiling** (or blocking).

```c
for (int I = 0; I < n; I += T)               /* tile after tile */
    for (int J = 0; J < n; J += T)
        for (int i = I; i < min(I + T, n); i++)
            for (int j = J; j < min(J + T, n); j++)
                to[j][i] = from[i][j];       /* a matrix that's turned */
```

**How large may a tile be?** All lines that are needed more than once have to fit into L1 together. For turning, that's one line per row of the target tile and the row that's being read. With T = 8 on REF-M, 8 lines of 8 numbers each: every line that comes is used up completely. For a matrix product a whole T × T tile of numbers is used again and again, so T² × 8 bytes ≤ 32 KiB, T ≤ 64. Take half of L1 or less, because other data wants room too: T = 40 needs 12.5 KiB.

**Fusion** is the same idea for loops that follow each other. Three passes over 64 MB, one for the total, one for the average, one for the best mark, bring 192 MB from memory. One pass that does all three brings 64 MB. If the steps should stay apart in the code, cut the data instead: all three passes over the first 1,000 pupils (64 KB, that fits into L2), then over the next 1,000. Databases do exactly this, as you'll see in [Columnar Storage](#sy-25).

- **When tiling loses**: if everything fits into the cache anyway, the extra loops only cost time. If the tile meets a power of two, its own rows push each other out: the topic on [Power-of-Two Strides](#se-21).
- **When fusion loses**: if one loop now walks along so many arrays that the prefetcher loses track, or if the fused loop can no longer be done with SIMD.

<a id="pb-14"></a>
## `PB-14` Arenas & Generational Indexes
<!-- Pointers | Links between places | How linked things can lie together, and links that survive a move -->
A list, a tree or a graph is held together by slips that name the next place. You can't always avoid that, but you can decide where the places are.

- **An arena** is one large piece of memory from which all nodes are taken, one behind the other. Nodes that are created together then lie together, and in the best case the walk through the list is a walk through the arena. Freeing is simple as well: everything at once.
- **Numbers instead of addresses.** If all nodes lie in one array, "the next one is number 17" is enough. A number of 4 bytes reaches 4 billion nodes, a pointer needs 8. The nodes get smaller, and the array can be moved, saved or sent as a whole, because the numbers stay right.
- **Tidying up.** After many insertions and deletions the order of the walk and the order in memory have nothing in common any more. Copy the nodes in the order of the walk into a new array, and they do again.

A number has a weak spot. Emma leaves the school, her slot 5 is given to Noah, and whoever still holds "5" now reads Noah's marks. The cure is a **generational index**: each slot counts how often it was emptied, and the link carries this count.

```c
struct Ticket { int32_t slot; uint32_t turn; };          /* Emma: {5, 0}.  After she left: {5, 1} belongs to Noah */
struct Node *open_ticket(struct Ticket t) {
    return t.slot >= 0 && t.slot < N && turn_of[t.slot] == t.turn ? &node[t.slot] : NULL;
}
```

With a count of 32 bits the old ticket would fit again after 4 billion changes of the same slot. If 8 bits are used to save room, that happens after 256. And a ticket protects against a reused slot, not against another thread that empties it right after the check.

<a id="ch-15"></a>
## `CH-15` Choosing a Layout
<!-- Choosing | A decision | From the job to the layout in four questions, and when to leave everything as it is -->
Write down the jobs before you choose: which fields, in which order, how often. Then ask in this order:

```mermaid
flowchart TB
  A{"Does the data fit<br/>into L1, or does<br/>the job run rarely?"} -->|yes| K["Keep the simple<br/>array of records"]
  A -->|no| B{"Is the next address<br/>known beforehand?"}
  B -->|no| P["Arena, tidy up,<br/>or larger nodes"]
  B -->|yes| C{"How many fields<br/>does the job use?"}
  C -->|most of them| D{"Walk over many<br/>records with SIMD?"}
  D -->|yes| E["AoSoA"]
  D -->|no| K
  C -->|a fixed few| H["Hot/cold splitting"]
  C -->|a few, but each<br/>job different ones| S["Struct of arrays"]
```

*Figure 11: Four questions. Two ways lead to the same advice: leave it simple. Loose objects with pointers remain for records of different kinds, as long as there are few of them.*

**What about both at once?** You can keep folders **and** sheets. Then every change is written twice, and somebody has to make sure that the two never contradict each other. That's a real design (a database with rows and an additional store in columns), but it's a decision about correctness and no longer only about speed.

**How often does a job have to run?** Counted in lines of 64 bytes, a walk over a million birthdays saves 1,000,000 − 62,500 = 937,500 lines with sheets, and one letter costs 15 lines more. So sheets win as long as there are fewer than 937,500 / 15 = 62,500 letters per walk. With the 128 bytes of our Mac it's 468,750 / 15 = 31,250. The clock there gives two other answers: about 37,600 letters if their numbers are known beforehand, because the 16 misses of a letter then overlap with those of the next, and about 14,160 if each letter waits for the one before. (What the walk saves there includes SIMD.) So counting lines gives you the size of the answer, and the clock the answer.

So much for the rules. But how long does it take, step by step, when the lines really come in, and do the measured times follow the number of lines at all?

# Level 3: Under the hood
The same register, now with times, bytes and machine code. First the machine on which everything here was measured, because its lines are twice as long as those of the server above.

## Reference: the measuring machine
| Parameter | LAB-MAC | REF-M, for comparison |
|---|---|---|
| Processor | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | Zen 4 at 3.7 GHz, 0.27 ns |
| Cache line | **128 bytes** (`sysctl hw.cachelinesize`): 2 pupils, or 32 birthdays | 64 bytes: 1 pupil, or 16 birthdays |
| L1 for data | 128 KiB = 1,024 lines, 8 places per set (measured below), so 128 sets | 32 KiB = 512 lines, 8 places, 64 sets |
| L2 | 12 MiB, shared by some cores | 1 MiB |
| Same set in L1 | every 128 × 128 = 16,384 bytes | every 64 × 64 = 4,096 bytes |
| Page (the unit in which memory is mapped) | 16 KiB | 4 KiB |
| Compiler | Apple clang 21, `cc -O2`. It may use SIMD, "one at a time" means that this was switched off for the loop | |

All programs lie next to this page. [measure.py](measure.py) compiles and starts them, on a Mac. The variants take turns, the smallest time of each row counts, and gaps under a third are treated as a tie. Before a clock runs, `python3 measure.py layouts check` and `matrix check` compare the results: five layouts at 9 sizes, eight ways of a matrix product at 130 sizes, all equal.

<a id="sm-16"></a>
## `SM-16` One Million Birthdays in Slow Motion
<!-- Slow Motion | Line after line | What arrives when, for folders and for sheets, in nanoseconds -->
Mrs. Engel waits a minute for the first box, reads 16 sheets, and waits again. With boxes of one kind she never waits a second time. Here are the same two mornings on REF-M, with 100 ns for the first line, one line every 1.73 ns after that, and one cycle of 0.27 ns per birthday.

![Animation in eight steps. Two desks side by side. Left, lines with one pupil each arrive and the core waits after each. Right, one line brings 16 birthdays, and the next one lies there before the core needs it](./figures/birthdays.svg)

*Figure 12: Left the core waits for each line, right the lines wait for the core. Computed by timeline.py.*

| Time | Folders | Sheets |
|---:|---|---|
| 0 ns | the first line is asked for | the same |
| 100 ns | line 0 is here: pupil 1 | line 0 is here: pupils 1 to 16 |
| 100.3 ns | pupil 1 done. The core has nothing to do | pupil 1 done, on with the second |
| 101.7 ns | line 1 arrives: pupil 2 | line 1 arrives too, and has to wait. The core is at pupil 7 |
| 104.4 ns | 3 pupils done | 16 done, line 0 is used up, line 1 lies ready |
| 200 ns | 58 done. In each 1.73 ns the core worked for 0.27 | 370 done, without a pause |
| end | 1.73 ms: memory sets the pace | 0.27 ms: the core sets the pace |

```text
$ python3 timeline.py lines
...
all 1,000,000: folders 1.73 ms, sheets 0.27 ms
if each line waited for the one before: 100 and 6.5 ms
```

The last line is the chain of slips, where nobody can guess. Here two things prevent such waiting: the prefetcher, and the core itself, which reads ahead in the program and asks for several lines at once. The model doesn't tell them apart. It assumes that the lines flow from the second one on, and that no other core wants the memory.

![A narrow green circuit board, front and back, with nine black memory chips in a row and 30 contacts along its lower edge](./figures/memory-1mb.jpg)

*Figure 13: One megabyte of memory from the days of 30 pins, front and back. Its description says 70 ns. Photo: Mister rf, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Panasonic_JMMIM_4MO9S.jpg). Scaled down.*

Look at the chips: the last two digits, 07, stand for 70 ns, the time until a chip answers. A server of today needs about 100 ns for the whole way from the core to memory and back. The two numbers don't measure the same distance, but they show why this page exists. Memory has become a hundred thousand times larger and delivers far more bytes per second. It hardly answers sooner. All that progress lies in the bandwidth, and only a layout that can be guessed gets at it.

<a id="rb-17"></a>
## `RB-17` A Record Byte by Byte
<!-- Bytes | The payload | One pupil in memory, with every hole, before and after sorting the fields -->
A folder with gaps between the sheets looks tidy from outside. Here's one pupil as the machine stores it, written by [bytes.c](build/bytes.c). The program first fills the record with `ee`, so every `ee` that's left is a byte that no field uses.

```text
$ python3 run.py bytes
as written: 48 bytes
  00  37 ee ee ee ee ee ee ee
  08  00 00 00 00 00 20 5e 40
  16  42 ee ee ee 64 00 00 00
  24  cc 00 ee ee ee ee ee ee
  32  3e b0 54 00 00 00 00 00
  40  01 ee ee ee ee ee ee ee
sorted by size: 32 bytes
  00  00 00 00 00 00 20 5e 40
  08  3e b0 54 00 00 00 00 00
  16  64 00 00 00 cc 00 37 42
  24  01 ee ee ee ee ee ee ee
offsets as written: grade 0, fees 8, section 16, birthday 20, room 24, phone 32, bus 40
```

| Bytes, as written | Field | Read it like this |
|---|---|---|
| 0: `37` | grade | the character "7". Seven holes follow, because `fees` needs a multiple of 8 |
| 8 to 15: `00 00 00 00 00 20 5e 40` | fees | the decimal number 120.5. The smallest byte stands first (little-endian), so read it backwards: 40 5e 20 ... |
| 16: `42` | section | "B", then three holes |
| 20 to 23: `64 00 00 00` | birthday | 0x64 = day 100 |
| 24 and 25: `cc 00` | room | 0xcc = 204, then six holes |
| 32 to 39: `3e b0 54 00 ...` | phone | 0x54b03e = 5,550,142 |
| 40: `01` | bus | takes the bus, then seven holes |

- **Why seven holes at the end?** In an array the next record follows directly, and its `fees` must lie at a multiple of 8 again. So the size of a struct is rounded up to its largest alignment.
- **On lines of 64 bytes** the version with 48 bytes begins at 0, 48, 96, 144. The second one covers bytes 48 to 95 and lies across the border at 64. Of four records two lie on two lines. The one with 32 bytes never does.
- **Removing the last 7 bytes** by force (`__attribute__((packed))`) gives 25 bytes. Then numbers do lie across borders, and some processors refuse such an address or read it slowly. The compiler lets you take a pointer to such a field, at most with a warning, but reading through it isn't defined in C. The better way to 25 bytes is one array per field, because in an array of `char` nothing needs a hole. The Zig compiler won three bytes per node in exactly this way, as its case shows.

<a id="me-18"></a>
## `ME-18` Strides, Measured
<!-- Measured | Steps through memory | How the time per number grows with the distance between two numbers -->
Mrs. Engel's question "how much of each box do I use?" can be measured directly: walk through 256 MiB and read one number of 4 bytes every S bytes. The distance S is called the **stride**.

```text
$ python3 measure.py order stride
one number every S bytes of 256 MiB, smallest of 73 rounds
       S  ns per number  GB/s of lines
       4           0.82            4.9
       8           0.82            9.7
      16           0.82           19.5
      32           0.83           38.6
      64           1.07           59.7
     128           2.87           44.7
     256           3.21           39.9
     512           3.49           36.7
    1024           3.85           33.3
clock 2.45 GHz
```

![A curve over the stride from 4 to 1,024 bytes. It's flat up to 32 bytes, rises steeply between 64 and 128, and then climbs slowly](./figures/stride.svg)

*Figure 14: Up to 32 bytes the time is the core's own, from 128 bytes on each number costs a whole line. Measured by order.c.*

- **Up to 32 bytes: 0.82 ns, two cycles.** The loop itself needs that long, as its machine code shows: one instruction widens the running sum to 64 bits and adds the next number, and that takes two cycles. The sheets read one at a time, in the next topic, are added without widening, and take one cycle. Memory keeps up, although it delivers eight times as much at 32 bytes as at 4.
- **From 64 to 128 bytes the time jumps** from 1.07 to 2.87 ns. From 128 on, each number has a line for itself, and 31 of 32 numbers that arrive aren't used.
- **Beyond that it stays nearly flat.** Even at 1,024 bytes a line costs about 4 ns and not more than 100. Partly the core asks for many lines at once, since it can compute all the addresses. But the prefetcher follows such steps too, as a control shows in which the core can't: in a chain where each line names the one eight lines further on, a step takes 11.0 ns, and in a shuffled chain 132.8.
- **Not explained**: with a stride of 64 the machine moves more bytes per second than with 128, although both need every line. We tried no control for that.

For REF-M the bend would lie at 64 bytes. Nobody has measured this program there for this page.

<a id="me-19"></a>
## `ME-19` Five Layouts, Measured
<!-- Measured |  | What the five layouts really gain, split into memory and SIMD -->
Now the three jobs with a clock. Before each run the program reads 128 MiB of something else, so that nothing of ours lies in a cache.

```text
$ python3 measure.py layouts jobs
1,000,000 pupils, ns per pupil, smallest of 62 rounds, caches emptied before each run
layout                          birthdays    marks  letters  letters alone
folders                              1.07     1.10     22.3           97.6
sheets                               0.07     0.17     48.9          168.1
blocks of 16                         0.39     0.95     48.6          158.2
hot and cold                         0.28     0.43     29.3          122.3
loose folders                        3.60     3.81     35.8          168.1
sheets, one number at a time         0.42
hot, one number at a time            0.43
one pass over the sheets saves 1.00 ms
a letter costs 27 ns more if its number is known beforehand: equal at 37600 letters per pass
a letter costs 71 ns more if it waits for the one before: equal at 14160 letters per pass
clock 2.45 GHz
```

"Letters" takes 100,000 pupils from a list in random order. In "letters alone" the next pupil is known only when the letter before is finished, like Mrs. Engel's slips.

- **Birthdays: 1.07 against 0.07 ns.** In lines the ratio is 16. In time it can be more or less, because two things changed at once. The control run splits them: sheets **one number at a time** take 0.42 ns, which is one cycle per pupil. So about a factor of 2.5 comes from the lines that no longer have to come, and the rest from SIMD, which needs its numbers side by side.
- **The compiler used SIMD on the folders as well.** Its machine code collects 16 birthdays with 16 separate loads and then compares four at a time. It hardly helps here, since memory sets the pace: 1.07 ns for 64 bytes are about 60 GB/s.
- **Blocks of 16 are slower than sheets**, 0.39 ns. In a block `birthday` shares its line of 128 bytes with `id`, so twice as many lines come, and each jump to the next block skips seven others. We didn't measure the two apart.
- **Letters alone** cost 97.6 ns with folders and 168.1 ns with sheets. That's less than twice as much for 16 times the lines. The 16 addresses are all known at once, so the core starts 16 misses side by side, and waits about as long as for one. Counting lines alone would have predicted a disaster.
- **Marks also write.** A line that's changed normally crosses the way to memory twice, in and out again: [CPU Caches](../../../hardware-silicon/memory-hierarchy/cpu-caches/README.md#mw-10) tells why. Counted like that, sheets move 4 + 4 MB for the two subjects and 4 + 4 MB for `total`, folders 64 MB in and 64 MB out. That's 16 against 128 MB, a factor of 8. Measured it's 1.10 against 0.17 ns. (Whether this Mac really fetches a line that's overwritten completely, we didn't measure.)
- **Loose folders** are more than three times slower than folders in a row, even with a list of addresses that the core can read ahead. For a letter alone they're about as slow as sheets, although they need only two lines: first the address has to come, and only then can the folder be asked for.

How large must a register be before all this matters? Here the birthdays are read again and again, so that everything that fits into a cache stays there:

```text
$ python3 measure.py layouts sizes
birthdays, ns per pupil, smallest of 56 rounds, second and later passes
   pupils   folders     loose  sheets, one    sheets
     1000      0.18      0.25         0.42      0.05
     4000      0.74      0.92         0.41      0.05
    16000      0.82      0.92         0.41      0.05
    64000      0.82      0.92         0.41      0.06
   256000      1.05      1.46         0.41      0.06
  1000000      1.07      3.35         0.42      0.06
  4000000      1.07      4.39         0.42      0.07
  8000000      1.10      4.53         0.42      0.07
clock 2.45 GHz
```

![Four curves over the number of pupils, from 1,000 to 8 million. Sheets stay flat. Folders jump at 4,000 pupils and hardly rise after that. Loose folders rise steeply after 64,000](./figures/sizes.svg)

*Figure 15: 1,000 folders are 64 KB and fit into L1, and there folders beat sheets read one at a time. 256,000 folders are 16 MB, more than L2 holds. Measured by layouts.c.*

**Small data seldom matters.** In L1 the folders are nearly free: 0.18 ns per pupil. In L2 they already cost almost as much as from memory, and yet a walk over 16,000 of them takes only 16,000 × 0.82 ns, about 13 µs. Nobody notices that, unless it runs thousands of times a second. Loose folders cost about as much as tidy ones up to 64,000 pupils, that's 4 MB. Above L2 they fall behind, and at a million they're three times slower. That's why this kind of slowness never shows up in tests with small data.

<a id="me-20"></a>
## `ME-20` Matrix Product, Measured
<!-- Measured |  | The famous example, and how little of its gain is memory on a processor of today -->
Every course shows it: three loops multiply two matrices, somebody exchanges two of them, and the program is many times faster. "Because of the cache", says the course. How much of it is?

```c
for (int i = 0; i < n; i++)                        for (int i = 0; i < n; i++)
    for (int j = 0; j < n; j++)                        for (int k = 0; k < n; k++)
        for (int k = 0; k < n; k++)                        for (int j = 0; j < n; j++)
            c[i][j] += a[i][k] * b[k][j];                      c[i][j] += a[i][k] * b[k][j];
```

On the left, `b[k][j]` runs down a column, a new line at each step. On the right all three run across. Here are 1,500 × 1,500 numbers. Each matrix has 18 MB and doesn't fit into L2.

```text
$ python3 measure.py matrix product
1500 x 1500 doubles, 75 of 1500 outer rounds, smallest of 10 runs
order                                   ns per step  whole product
i j k: across A, down B                        1.57          5.3 s
  the same with four sums                      0.58          1.9 s
i j k, B turned: across, across                1.13          3.8 s
  the same with four sums                      0.41          1.4 s
j k i: down C, down A                          1.78          6.0 s
i k j: across, one number at a time            0.42          1.4 s
i k j: across, two at a time                   0.20          0.7 s
i k j in tiles of 100 x 100                    0.17          0.6 s
clock 2.45 GHz
```

![Bars for eight ways to multiply. i j k takes about 1.6 ns per step, with four sums 0.6, i k j 0.4, with SIMD 0.2, in tiles a little less](./figures/product.svg)

*Figure 16: From the slowest to the fastest order lies a factor of ten. The largest part of it is a chain of additions and SIMD, not memory. Measured by matrix.c.*

Read it from top to bottom, one change at a time:

1. `i j k` down a column: 1.57 ns per step.
2. **Turn B first**, so that both walk across: 1.13 ns. That's what memory alone was worth, less than a third of the time.
3. Why is it still slow? In `i j k` all products go into **one** sum. Each addition waits for the one before it, and an addition of decimal numbers takes about 3 cycles. The control: **four sums** side by side, added up at the end. Same data, same order, and now 0.41 ns. So the chain was the brake.
4. `i k j` has no chain, because each step adds to another number of C: 0.42 ns, the same as the four sums. With SIMD 0.20 ns.
5. **Tiles** of 100 × 100: 0.17 ns. That's a tie with the row above. On this machine, plain `i k j` leaves nothing for them to win at this size.

The compiler isn't allowed to do step 3 by itself: with decimal numbers, another order of additions gives another last digit. (`-ffast-math` allows it, for the whole file.)

**It was different once.** Ulrich Drepper measured the same product in 2007, with 1,000 × 1,000 numbers. Turning B brought him from 16.8 to 3.9 billion cycles, so 4.3 times faster, a tiled version 5.8 times, and SIMD on top of it 10.6 times [[7]](#r7). For him memory was the main part. Today's cores fetch further ahead and keep hundreds of steps in the air. So don't repeat the reason from a book. Run the control.

<a id="se-21"></a>
## `SE-21` Power-of-Two Strides
<!-- Sets | When places are missing | Why a matrix with 2,048 rows is seven times slower than one with 2,050 -->
A program turns pictures, and all is well. Then somebody buys a camera with 2,048 × 2,048 points, and the same program is seven times slower per point. With 2,050 it's fast again. This is the fault that takes hours, because nothing in the code is wrong.

```text
$ python3 measure.py matrix sizes
turning n x n doubles without tiles, ns per number, smallest of 40 rounds
       n       ns
    1000     0.70
    1022     0.57
    1024     5.98
    1026     0.58
    2000     1.26
    2032     1.25
    2046     1.05
    2047     1.05
    2048     7.75
    2049     1.13
    2050     1.09
    2064     1.25
    2096     1.24
    3000     1.43
    3070     1.46
    3072     6.25
    3074     1.24
2048, two unused numbers at the end of each row        1.11
2048, tiles of 16                                      5.54
2048, tiles of 8                                       1.97
2048, only reading, column by column                   3.48
2050, only reading, column by column                   1.26
clock 2.45 GHz
```

![Time per number over the size of the matrix. All sizes lie near 1 ns, only 1,024, 2,048 and 3,072 shoot up to between 6 and 8](./figures/powers.svg)

*Figure 17: One row more or less makes it seven times faster. Each dot is one size, measured by matrix.c.*

The reason lies in the cache's places. A row of 2,048 numbers has 2,048 × 8 = 16,384 bytes. On this Mac exactly every 16,384 bytes the same set of L1 comes again. So all 2,048 numbers of a column want into **one** set, and a set has few places. How many? That can be seen if a program goes round and round over k lines:

```text
$ python3 measure.py order ways
going round over k lines, each address read from the line before, smallest of 319 rounds
     k   16,384 bytes apart   16,512 bytes apart      128 bytes apart
     1               1.2 ns               1.2 ns               1.2 ns
     4               1.2 ns               1.2 ns               1.2 ns
     8               1.2 ns               1.2 ns               1.2 ns
     9               6.5 ns               1.2 ns               1.2 ns
    10               6.3 ns               1.2 ns               1.2 ns
    16               6.3 ns               1.2 ns               1.2 ns
    64               6.4 ns               1.2 ns               1.2 ns
   128               6.5 ns               1.2 ns               1.2 ns
   256               9.0 ns               3.7 ns               1.2 ns
   512              10.2 ns               3.7 ns               1.2 ns
  1024              55.1 ns               3.7 ns               1.2 ns
  2048              58.1 ns               9.6 ns               2.2 ns
clock 2.45 GHz
```

Look at the first column. Eight lines at a distance of 16,384 bytes are as quick as one. With the ninth, **every** step costs 6.5 ns: each line has left L1 just before its turn comes again. If each line lies 128 bytes further along, as in the second column, 128 of them fit without trouble. (From 256 on that column rises a little too, although L1 has the room. Those lines lie on 256 different pages, and the core has only 160 page addresses close at hand: [Page Tables & the TLB](../../../operating-systems-virtualization/memory-management/page-tables-the-tlb/README.md). The third column is the control: the same number of lines side by side, on few pages, stays at one price up to 1,024.)

![A cache as 128 rows with 8 places each. Left, all lines of a column crowd into one row and the rest is empty. Right, with two unused numbers per row, they spread over all rows](./figures/sets.svg)

*Figure 18: Left 2,048 lines want 8 places. Right each row of the matrix is 16 bytes longer, and the lines spread out.*

What helps, all from the table above:

- **Two unused numbers at the end of each row**: 1.11 ns instead of 7.75. Same data, same steps, only the distance is another one. That's the control that proves the cause.
- **Tiles of 16 hardly help**, 5.54 ns. Their 16 rows want into one set with 8 places. **Tiles of 8** do: 1.97 ns. A tile that was computed from the size of L1 alone is wrong here.
- **Copy the tile** into a small array of its own, whose rows lie side by side. It works for every size, and a paper of 1991 already advises it [[6]](#r6). Exercise 4 tries it.

It isn't only writing that suffers. Just **reading** down the columns takes 3.48 ns at 2,048 and 1.26 at 2,050.

**Why is it so expensive, if L2 is there to help?** Because L2 has sets as well. The last row of the table of rounds shows it: 2,048 lines at a distance of 16,384 bytes cost 58.1 ns per step, those that lie a little apart 9.6. With 2,050 rows a column doesn't fit into L1's 1,024 lines either, but then L2 has it. With 2,048 rows it's pushed out there too, and comes from much farther away.

On REF-M the same distance is 4,096 bytes, so there 512 numbers of 8 bytes per row are enough. Its L2 has 1 MiB / (64 × 8) = 2,048 sets, and lines at that distance reach 32 of them, 256 places. That's why images, tables and buffers with "round" sizes are the usual victims.

<a id="se-22"></a>
## `SE-22` Cache-Oblivious Layouts
<!-- Sets |  | Halve the work until it fits, and never ask how large the cache is -->
Which tile is right for L1, for L2, for L3, and on the computer of a customer? There's an answer that doesn't need to know: **cut the matrix in half, always along its longer side, and turn the halves in the same way.** Sooner or later a piece fits into L2, later one fits into L1, whatever their sizes are. Such methods are called cache-oblivious. Frigo, Leiserson, Prokop and Ramachandran introduced the idea in 1999 [[8]](#r8).

```c
void turn(int i0, int i1, int j0, int j1) {
    if (i1 - i0 <= 16 && j1 - j0 <= 16) { /* two plain loops */ }
    else if (i1 - i0 >= j1 - j0) { int m = (i0 + i1) / 2; turn(i0, m, j0, j1); turn(m, i1, j0, j1); }
    else                         { int m = (j0 + j1) / 2; turn(i0, i1, j0, m); turn(i0, i1, m, j1); }
}
```

```text
$ python3 measure.py matrix tiles
turning a matrix of doubles, ns per number, smallest of 6 rounds
      tile  4000 x 4000  4096 x 4096
         1         7.12         7.88
         2         2.99         4.81
         4         1.91         2.43
         8         1.64         1.96
        16         1.18         5.59
        32         1.03         5.75
        64         1.19         5.80
       128         1.13         8.15
       256         1.31         8.12
       512         1.24         7.90
      1024         1.56         7.87
  no tiles         4.77         8.13
    halves         0.93         5.59
clock 2.45 GHz
```

![Two curves over the tile size. At 4,000 the time falls to 1 ns between tiles of 16 and 512. At 4,096 only tiles of 4 and 8 help, and from 16 on the time jumps up again](./figures/tiles.svg)

*Figure 19: At 4,000 nearly every tile from 16 to 512 is good, so the exact size doesn't matter. At 4,096 only small ones are. Measured by matrix.c.*

At 4,000 the halves are as good as the best tile, and nobody had to try twelve sizes. At 4,096 they're as bad as tiles of 16 to 64, 5.59 ns, where tiles of 8 reach 1.96: the method knows nothing about sets, and its smallest piece is 16 wide. The theory counts with a cache in which every line may lie anywhere.

The same idea works for the data itself. If the numbers of a matrix are stored in the order of the halves (Z-order, also called Morton order), each square piece lies together in memory. Maps and textures on graphics cards are stored like that. The price: the address of a neighbor has to be computed from mixed bits, and a walk along a row becomes slower.

<a id="pl-23"></a>
## `PL-23` Pointer Chains & Cache-Line-Sized Nodes
<!-- Links | From slip to slip | What a chain costs, and how a wider node needs fewer trips -->
Tuesday's slips, on the Mac: 2,097,152 nodes of 128 bytes, one per line. Each line holds the address of the next.

```text
$ python3 measure.py order walk
200,000 of 2,097,152 nodes of 128 bytes, ns per node, smallest of 114 rounds
links, to every eighth line             11.0
links, in order                          7.6
links, shuffled inside each page        32.0
links, shuffled everywhere             132.8
numbers, in order                        3.6
numbers, shuffled                        4.7
numbers, shuffled, fetched ahead         3.8
clock 2.45 GHz
```

![Six bars. Links in order take 5 to 12 ns, shuffled inside each page about 30, shuffled everywhere more than 100. Numbers from a list take 4 to 5 ns in every order](./figures/chains.svg)

*Figure 20: It isn't the disorder that costs more than 100 ns. It's that the next address is known only after the last line. Measured by order.c.*

Compare the third row with the fifth. Both visit the same lines in the same random order. As a **chain** a step takes 132.8 ns, from a **list of numbers** 4.7 ns. The core reads ahead in the list and has more than 20 misses under way at once. (Other programs use the memory too: in six runs links in order took 5 to 12 ns, and the shuffled ones 108 to 135.) So "random access is slow" is only half the truth: random and **dependent** is slow. If your program knows its next hundred keys, let it have them all in an array.

An order from the program ("fetch this, I'll need it", **software prefetching**, the last row) gains nothing here worth naming, because the core does it already. The case of the Linux lists below shows how it can even cost time.

If a chain can't be avoided, make it shorter. A search among 1,000,000 keys halves the rest about 20 times. Put as many keys into a node as fit on a line, and each trip decides between many ways:

- Binary search over keys of 4 bytes on REF-M: 20 looks. The last 4 fall on one line, so up to 17 lines.
- Nodes with 16 keys = 64 bytes: each look at a node leads to one of 17 children. 17⁵ = 1,419,857, so 5 lines are enough.

Seventeen against five, but don't expect three times the speed: the upper lines of a binary search are used all the time and lie in the cache. Measured with keys of 8 bytes on this Mac, nodes with 16 keys were in the end about as fast as the sorted array: [Binary Search Trees](../../trees/binary-search-trees/README.md). More examples in which only the layout decides: [Binary Search](../../algorithm-paradigms/binary-search/README.md) with its keys in another order, [Heaps](../../trees/heaps-priority-queues/README.md), [Graph Representations](../../graphs/graph-representations/README.md) and [Binary Trees](../../trees/binary-trees-traversals/README.md).

<a id="pl-24"></a>
## `PL-24` TLB Misses, Huge Pages & NUMA
<!-- Links |  | A second kind of cache that can run out: the one for addresses -->
The labels on the shelves can be a problem of their own: before Fabrizio can walk, somebody has to look up in which aisle the box stands. Programs use addresses that aren't the real ones. Memory is mapped in **pages**, 4 KiB on REF-M and 16 KiB on the Mac, and the **TLB** remembers the last translations. On REF-M it knows 3,072 pages, so 3,072 × 4 KiB = 12 MiB. For anything beyond that, up to four more reads come before the actual one: [Page Tables & the TLB](../../../operating-systems-virtualization/memory-management/page-tables-the-tlb/README.md).

A column of our 4,000 × 4,000 matrix touches 4,000 different pages, since each row has 32,000 bytes. This Mac's TLB holds 3,072 as well. If that's the limit, the time must rise when so many rows are written in turn. And if pages are the cause and not rows, the bend must move as soon as several rows share a page. So here are the same steps three times, and only the distance between two rows changes:

```text
$ python3 measure.py matrix pages
writing down the columns, ns per number, smallest of 94 rounds
           32,000 bytes      8,000 bytes      4,016 bytes
  rows  from row to row  from row to row  from row to row
  1000             1.41             0.64             0.58
  2000             1.45             0.99             0.95
  2400             1.42             1.13             1.10
  2800             2.06             1.14             1.12
  3200             2.94             1.15             1.12
  3600             4.25             1.19             1.15
  4000             4.61             1.19             1.15
  5000                -             1.17             1.15
  6000                -             1.19             1.17
  7000                -             2.57             1.19
  8000                -             2.58             1.20
clock 2.45 GHz
```

- **32,000 bytes, a page for each row**: up to 2,400 rows nothing happens, 1.42 ns. Then it climbs, to 4.61 ns at 4,000.
- **8,000 bytes, two rows per page**: now 6,000 rows are fine, 1.19 ns, and 7,000 aren't, 2.57. They lie on 7,000 × 8,000 / 16,384 = 3,418 pages, the 6,000 on 2,930.
- **4,016 bytes, four rows per page**: no bend at all. 8,000 rows are only 1,961 pages.

So it's the number of pages. (The first column bends a little before 3,072, and the numbers that are read need a few entries too. We didn't look further into that.) Tiles cure it without knowing anything about pages: they work on a few rows at a time.

- **Pages in order.** In the table of the chains above, nodes that are shuffled only **inside** each page take 32.0 ns instead of 132.8. If you can't sort completely, sort roughly. (Fewer lookups of pages is one reason. Better guesses may be another, we didn't separate them.)
- **Huge pages** of 2 MiB let the same 3,072 entries reach 6 GiB. Linux gives them to large areas by itself or on request, depending on the setting [[18]](#r18). They help with jumps through large data, not with walks. What they cost is on their own page: [Huge Pages](../../../operating-systems-virtualization/memory-management/huge-pages/README.md).
- **NUMA.** A server with two processors has two memories, and the one at the other processor answers later. Linux by default places a page near the core that **first writes** to it. So if one thread fills the whole register and 32 others read it, everything lies on one side. Let each thread fill its own part. More: [NUMA](../../../hardware-silicon/memory-hierarchy/numa/README.md).

<a id="sy-25"></a>
## `SY-25` Columnar Storage & Entity Component Systems
<!-- Systems | Whole systems | Two families of programs that are built around sheets instead of folders -->
Some systems have decided for boxes of one kind, once and for all.

**Databases for reports** read few columns of many rows. Equal things side by side also compress better. The second step is **vectorized execution**: MonetDB/X100 (2005) doesn't hand one row after the other through the query, and not whole columns either, but pieces of about 1,000 values. That's enough for tight loops with SIMD, and small enough that all intermediate results stay in the cache. Its authors tried sizes from 1 to 4 million: 1,000 was the best, everything between 128 and 8,000 worked well, and beyond the cache it got worse [[17]](#r17). It's the fusion from Level 2, with the data cut into pieces. [Row vs Columnar Layout](../../../data-storage/engine-internals/row-vs-columnar-layout/README.md) is the page for it.

**Game engines** move thousands of things 60 times a second, each time the same step for all. In an **entity component system** a tree or a player is only a number. Position, speed and health lie in arrays of their own, and a "system" walks over the arrays that it needs. [Entity Component Systems](../../../internet-platforms/game-engines/entity-component-systems/README.md) is the page for it.

| 100 million rows, 50 columns of 8 bytes | Rows side by side | Columns side by side |
|---|---:|---:|
| Two columns of all rows | 100 M × 400 bytes = 40 GB | 100 M × 16 bytes = 1.6 GB |
| One row, all columns, lines of 64 bytes | 400 / 64 = 6.25, so 7 lines | 50 lines |

Both pay for it in the same coin. Inserting a row touches as many places as there are columns, so such databases collect new rows elsewhere first and sort them in later.

<a id="sy-26"></a>
## `SY-26` Performance Counters
<!-- Systems |  | Let the processor count its own misses, and four ways to misread the result -->
Before you rearrange anything, find out whether memory is what the program waits for. Processors count their misses themselves. On Linux `perf` reads these counters. (Not run for this page, because our Mac has no Linux.)

```bash
perf stat -r 5 -e cycles,instructions,L1-dcache-loads,L1-dcache-load-misses ./register
perf record -e L1-dcache-load-misses ./register
perf report
```

The first line runs the program five times and prints means with their spread. The other two show **where** the misses happen. First look at instructions per cycle: a core that finishes 0.3 instructions per cycle waits for something, one with 3 doesn't.

- **Shares lie, totals don't.** If you remove useless hits, the miss rate rises while the program gets faster. Count misses per pupil and compare that with the lines you computed.
- **More counters than the hardware has** means that they take turns, and `perf` multiplies up: final count = raw count × time enabled / time running. That's an estimate, as its own guide says [[19]](#r19). If a percentage stands behind a line, ask for fewer events.
- **A fetched line may not count.** Depending on the processor, a line that the prefetcher brought in time isn't a miss, although it used bandwidth. Our folders would look healthy then.
- **A miss isn't always a wait.** Thirty misses at once take about as long as one, as the chains showed. The proof is always the clock.

Without counters, two experiments tell you much. Make the data ten times smaller: if the time per element falls sharply, it was memory. And read the elements in random order: if it hardly gets slower, it wasn't.

<a id="rc-27"></a>
## `RC-27` Linux: The Fields of a TCP Connection
<!-- Real Cases | What happened to others | One struct of 2,664 bytes, new order of its fields, and up to 44 % less work -->
**What they saw.** For every connection Linux keeps a struct, `tcp_sock`. In version 6.5 it had 2,664 bytes, that's 42 lines of 64. Engineers at Google listed which fields the kernel touches while data simply flows (the fast path): 396 bytes. They were spread over 12 lines, and by their own table 8 would do [[20]](#r20).

**What happened inside.** Fields had been added over the years in the order of time or of topic, "and sometimes by cacheline access", as Coco Li's patch series puts it [[10]](#r10). With thousands of connections, the next packet usually belongs to another one, so its lines have probably left the small, fast L1 and L2 and come from L3 or from memory. The fewer lines, the fewer such trips. (This is our reading: the letter doesn't say from where they come.)

**What was changed.** In December 2023 the fields were sorted anew, into six groups: only sent, only received, or both, and each of these once for fields that are mostly read and once for fields that are written [[9]](#r9). Not a single algorithm was touched.

```c
__cacheline_group_begin(tcp_sock_read_txrx);
u32 tsoffset;        /* timestamp offset */
u32 snd_wnd;         /* The window we expect to receive */
u32 mss_cache;       /* Cached effective mss, not including SACKS */
u32 snd_cwnd;        /* Sending congestion window */
```

![Pairs of bars for five numbers of connections. On AMD the CPU time per round trip falls by 35 to 44 %, on Intel by about 5 % at most, and at 1,000 connections it rises by 3 %](./figures/tcp.svg)

*Figure 21: The same patches on two machines, CPU time per round trip. Source: the cover letter of the series, version 7 [[10]](#r10).*

**What it gained** depends on the machine. On an AMD server with IPv4 the CPU time per round trip fell by 35 to 44 %. At 20,000 connections that's 0.0002713 / 0.0001584 = 1.7 times as many round trips for the same work. On an Intel server (IPv6) it was 1 to 5 %, and at 1,000 connections it became 3 % **worse** [[10]](#r10). The letter doesn't say why the two differ so much. These are the measurements of the authors for the whole series, which sorted other structs too, on a test that only sends small messages back and forth.

**What keeps it that way.** The new groups are checked when the kernel is built. If somebody moves a field out of its group, or a group grows beyond its size, the build fails [[12]](#r12):

```c
CACHELINE_ASSERT_GROUP_MEMBER(struct tcp_sock, tcp_sock_read_txrx, snd_cwnd);
CACHELINE_ASSERT_GROUP_SIZE(struct tcp_sock, tcp_sock_read_txrx, 32);
```

Even so, two months later fields had to be moved: `scaling_ratio` is read on both paths and wasn't in the group for them [[11]](#r11).

**In the language of the archive**: somebody noted for a week which sheets were really used, put them into one thin folder, and hung a sign on it that says what may go in.

<a id="rc-28"></a>
## `RC-28` Zig: 13 Bytes per Node
<!-- Real Cases |  | A compiler stores its tree as arrays, and a look at what really became less -->
**What they wanted.** A compiler reads a program and builds a tree from it: this is an addition, these are its two sides. In January 2021 Andrew Kelley, the author of the language Zig, rebuilt how the new Zig compiler stores this tree. The aims were less memory and faster parsing [[13]](#r13).

**What was changed.** Three ideas of this page in one design:

| Field of a node | Bytes | Example: `a * b` |
|---|---:|---|
| tag | 1 | "multiplication" |
| main token | 4 | number of the word `*` in the list of words |
| left side | 4 | **number** of the node `a`, not its address |
| right side | 4 | number of the node `b` |

- **Numbers instead of pointers**: 4 bytes instead of 8.
- **Struct of arrays**: as records, 1 + 12 bytes would become 16 because of the padding. As four arrays they stay 13.
- **Hot and cold**: the few nodes with more than two children put the rest into a second array. And a word of the program needs only 5 bytes, its kind and where it begins. Its end can be found again when somebody asks.

**What it gained**, by his own measurement of the parser alone: 22 % less time, 26 % fewer cycles, 28 % fewer **instructions** and 15 % fewer cache misses [[13]](#r13). The change went in on February 25, 2021.

**Look at the third number.** The cycles fell about as much as the instructions. So a good part of the gain can simply be less work, such as fewer requests for memory, and the cache misses alone don't explain it. The report doesn't separate the two. It's a gain from a denser layout all the same, but "faster because of the cache" would claim more than was measured.

**In the language of the archive**: no more folders with gaps, and on each slip a short number instead of a full address.

<a id="rc-29"></a>
## `RC-29` SunOS: Every Hot Field in the Same Place
<!-- Real Cases |  | Power-of-two sizes left 91 % of a cache unused, and shifted starts repaired it -->
**What they saw.** In 1994 Jeff Bonwick of Sun described how the operating system SunOS handed out memory for its own records: in sizes that are powers of two, each at a multiple of its size. An *inode*, the record about a file, had about 300 bytes and got 512 [[14]](#r14).

**What happened inside.** The busy fields of an inode stand in its first 48 bytes. So in each block of 512 bytes, only bytes 0 to 47 were in demand, and in every inode at the same place.

![Two rows of memory blocks. Above, every hot part lies at the start of a 512-byte block, so all fall on the same 9 % of the cache. Below, the starts are shifted, and the hot parts spread out](./figures/slab.svg)

*Figure 22: Above, all hot parts meet on 48 of every 512 bytes of the cache. Below, each group of records starts a little later. Drawn after Bonwick's example.*

48 / 512 = 9 % of the cache did all the work for inodes, the rest lay fallow. That's the matrix with 2,048 rows, in an operating system. The large server SPARCcenter 2000 had a second trouble with it: two buses to memory took turns every 256 bytes, so the hot halves of all inodes went over the same bus.

**What was changed.** The new *slab allocator* puts records of one kind side by side, 300 bytes each, without rounding to a power of two. And each new group of them starts a few bytes later than the last, which Bonwick called **coloring**.

**What it gained.** On that server, with a test for file servers, the imbalance between the buses fell from 43 to 17 %, and the misses of the first cache by 13 % [[14]](#r14). The comparison is old allocator against new one, and coloring was only one of the differences.

**In the language of the archive**: every thin folder was meant for the same place on the desk. Now they stand a hand's breadth apart.

<a id="rc-30"></a>
## `RC-30` Linux: Prefetching That Cost Time
<!-- Real Cases |  | A helpful order to the hardware stood in every list loop, until somebody measured it -->
**What they saw.** For years, Linux's loop over a linked list contained an order to fetch the next node ahead. In September 2010 Andi Kleen proposed to throw it out, and hardly anybody answered. In May 2011 Linus Torvalds profiled one of his favorite jobs, building the kernel, and found the prefetch instructions at the top of the list. Without them the job was faster [[16]](#r16).

```c
#define list_for_each(pos, head) \
    for (pos = (head)->next; prefetch(pos->next), pos != (head); pos = pos->next)

#define hlist_for_each(pos, head) \
    for (pos = (head)->first; pos && ({ prefetch(pos->next); 1; }); pos = pos->next)
```

**What happened inside.** The first loop goes round in a ring, and its last node leads back to `head`. The second one is for the lists in hash tables, and these end with the address 0 [[21]](#r21). Such lists are short, so often the **only** address that was fetched ahead was 0. The processor tried to translate it, found nothing in the TLB, and each time that cost about 20 cycles, as Ingo Molnar measured. Without these empty orders it was better, but still slower than with no orders at all: the prefetchers in the hardware did their work anyway and were only disturbed. In all, the orders cost about 0.5 % on his test [[16]](#r16).

**What was changed.** On May 19, 2011 Torvalds took them out of the lists. His message says: "normally the downsides are bigger than the upsides" [[15]](#r15). Who wants to prefetch in a loop of their own may still do so.

**The rule.** For an address that stands in the node just loaded, a prefetch comes too late: the loop itself asks for it a moment later. It helps when you know the address **long** before you need it, the core doesn't, and you've measured it. On our Mac even the known addresses gained nothing, as the last row of the chains shows.

**In the language of the archive**: somebody had told Fabrizio to run after every sheet, also when there was no next one. He was quicker without the advice.

# Build your own
You'll build a cache that counts instead of hurrying. It tells you for each layout how many lines come, the same number on every computer. You need Python 3.9 and a C compiler, the command `cc`. On a Mac `xcode-select --install` brings it, on Debian or Ubuntu `sudo apt install build-essential`, and on Windows the Linux that runs inside it (WSL). Everything is in the folder [build](build/). Go there in a terminal. The little starter [run.py](build/run.py) compiles one step with `cc -O2` and runs it: `python3 run.py step1`. A word like `LINE=128` behind it builds the counted cache with other sizes: `LINE` is the bytes per line, `SETS` the number of sets, `WAYS` the places per set.

<a id="by-31"></a>
## `BY-31` Five Layouts, Counted
<!-- Build Your Own | A desk that counts | From one loop over folders to tiles and tickets, in five steps -->
**Step 1: the desk.** `look` is called with every address that the program touches. It works out the line and its set, and if the line isn't there, that's a trip. The line that was unused for longest leaves. Put this into `desk.h`:

```c
/* desk.h: a cache that only counts. It holds SETS x WAYS lines, and in each set the line unused for longest leaves */
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef LINE
#define LINE 64                       /* bytes per line. 64 x 8 x 64 bytes = 32 KiB, the L1 cache of REF-M */
#endif
#ifndef SETS
#define SETS 64
#endif
#ifndef WAYS
#define WAYS 8
#endif
static uintptr_t desk[SETS][WAYS];
static long trips, guessed;           /* guessed: the line before it is still here, so a helper could have known */

static int place(uintptr_t line) {
    for (int w = 0; w < WAYS; w++) if (desk[line % SETS][w] == line) return w;
    return -1;
}
static void look(const void *p, size_t bytes) {
    uintptr_t line = (uintptr_t)p / LINE, end = ((uintptr_t)p + bytes - 1) / LINE;
    for (; line <= end; line++) {
        uintptr_t *set = desk[line % SETS];
        int w = place(line);
        if (w < 0) { trips++; guessed += place(line - 1) >= 0; w = WAYS - 1; }
        for (; w > 0; w--) set[w] = set[w - 1];
        set[0] = line;                /* the newest stands in front */
    }
}
static void clear_desk(void) { memset(desk, 0, sizeof desk); trips = guessed = 0; }
static void *room(size_t bytes) {     /* zeroed memory that begins at a multiple of 16 KiB */
    size_t whole = (bytes + 16383) / 16384 * 16384;
    void *p = aligned_alloc(16384, whole);
    if (!p) { puts("no memory"); exit(1); }
    return memset(p, 0, whole);
}
```

And the first job, 1,000 birthdays from folders and from sheets, [step1.c](build/step1.c):

```c
/* Step 1: the birthdays of 1,000 pupils, once from folders and once from sheets */
#include "desk.h"
enum { N = 1000, FIELDS = 16, BIRTHDAY = 1 };
typedef struct { int32_t v[FIELDS]; } Folder;

int main(void) {
    Folder *folder = room(N * sizeof *folder);
    int32_t *birthdays = room(N * sizeof *birthdays);
    clear_desk();
    for (int i = 0; i < N; i++) look(&folder[i].v[BIRTHDAY], 4);
    printf("folders %5ld lines of %d bytes, %.1f %% of the bytes are birthdays\n", trips, LINE, 100.0 * N * 4 / (trips * LINE));
    clear_desk();
    for (int i = 0; i < N; i++) look(&birthdays[i], 4);
    printf("sheets  %5ld lines of %d bytes, %.1f %% of the bytes are birthdays\n", trips, LINE, 100.0 * N * 4 / (trips * LINE));
}
```

```text
$ python3 run.py step1
folders  1000 lines of 64 bytes, 6.2 % of the bytes are birthdays
sheets     63 lines of 64 bytes, 99.2 % of the bytes are birthdays
```

A folder of 64 bytes fills a line, so it's 1,000 against 63. Now make the box as large as in the archive, 16 folders of 64 bytes:

```text
$ python3 run.py step1 LINE=1024
folders    63 lines of 1024 bytes, 6.2 % of the bytes are birthdays
sheets      4 lines of 1024 bytes, 97.7 % of the bytes are birthdays
```

There are Fabrizio's 63 boxes and 4 boxes. Nothing in the program changed, only the size of what comes at once.

**Step 2: five layouts, one program.** The jobs never know where a field lies. They ask `field`, and this function **is** the layout. At the end the program compares the answers, and the factor `k + 1` in `letters` would notice two fields that changed places. ([step2.c](build/step2.c))

```c
/* Step 2: five layouts of the same 10,000 pupils, three jobs, one answer */
#include "desk.h"
enum { N = 10000, LETTERS = 1000, BIRTHDAY = 1, MATH = 8, LANGUAGE = 9, TOTAL = 15 };
typedef struct { int32_t v[16]; } Folder;
typedef struct { int32_t v[16][16]; } Block;
static Folder *folder, *loose, **where;
static int32_t *sheet[16];
static Block *block;
static int32_t (*hot)[4], (*cold)[12];
static const int HOT[16] = {-1, 0, -1, -1, -1, -1, -1, -1, 1, 2, -1, -1, -1, -1, -1, 3};   /* field -> place in hot */

/* where field k of pupil i lies: this function IS the layout */
static int32_t *field(int layout, int i, int k) {
    switch (layout) {
    case 0: return &folder[i].v[k];
    case 1: return &sheet[k][i];
    case 2: return &block[i / 16].v[k][i % 16];
    case 3: if (HOT[k] >= 0) return &hot[i][HOT[k]];
            for (int f = 0, place = 0; ; f++) { if (f == k) return &cold[i][place]; place += HOT[f] < 0; }
    default: look(&where[i], sizeof where[i]); return &where[i]->v[k];
    }
}
static int32_t get(int l, int i, int k) { int32_t *p = field(l, i, k); look(p, 4); return *p; }
static void put(int l, int i, int k, int32_t x) { int32_t *p = field(l, i, k); look(p, 4); *p = x; }

static long birthdays(int l) { long c = 0; for (int i = 0; i < N; i++) c += get(l, i, BIRTHDAY) == 100; return c; }
static long marks(int l) { for (int i = 0; i < N; i++) put(l, i, TOTAL, get(l, i, MATH) + get(l, i, LANGUAGE)); return 0; }
static long letters(int l) {               /* k + 1 notices two fields that changed places */
    long s = 0;
    for (int j = 0; j < LETTERS; j++) { int i = j * 7919L % N; for (int k = 0; k < 16; k++) s += (long)get(l, i, k) * (k + 1) * (j + 1); }
    return s;
}
int main(void) {
    folder = room(N * 64); loose = room(N * 64); where = room(N * sizeof *where); block = room((N + 15) / 16 * sizeof *block);
    hot = room(N * 16); cold = room(N * 48);
    for (int k = 0; k < 16; k++) sheet[k] = room(N * 4);
    for (int i = 0; i < N; i++) {
        where[i] = &loose[i * 3331L % N];                       /* 3,331 and 10,000 share no factor: each place once */
        for (int k = 0; k < 16; k++) for (int l = 0; l < 5; l++)
            *field(l, i, k) = k == BIRTHDAY ? (i * 211 + 7) % 365 + 1 : (i * 31 + k * 17) % 100;
    }
    static const char *name[5] = {"folders", "sheets", "blocks of 16", "hot and cold", "loose folders"};
    long (*job[3])(int) = {birthdays, marks, letters}, want[3];
    printf("lines of %d bytes, for 10,000 pupils or 1,000 letters\n%-14s %10s %8s %8s\n", LINE, "layout", "birthdays", "marks", "letters");
    for (int l = 0; l < 5; l++) {
        printf("%-14s", name[l]);
        for (int j = 0; j < 3; j++) {
            long (*run)(int) = job[j]; clear_desk(); long answer = run(l);
            if (l == 0) want[j] = answer; else if (answer != want[j]) { puts(" WRONG"); return 1; }
            printf(" %*ld", j ? 8 : 10, trips);
        }
        puts("");
    }
    printf("all five agree: %ld birthdays on day 100, letters %ld\n", want[0], want[2]);
}
```

You know its output from [Level 2](#fl-08). With lines of 128 bytes, as on a new Mac, it looks like this:

```text
$ python3 run.py step2 LINE=128
lines of 128 bytes, for 10,000 pupils or 1,000 letters
layout          birthdays    marks  letters
folders              5000     5000     1000
sheets                313      939    16000
blocks of 16          625     1250     8000
hot and cold         1250     1250     2250
loose folders       10625    10625     1891
all five agree: 27 birthdays on day 100, letters 3898712070
```

Folders gain, because now two pupils come at once. Letters from sheets gain nothing: their 16 fields are still 16 places. And blocks of 16 are twice as good at letters, since two fields share a line.

**Step 3: the order of loops.** First Wednesday's 4,096 pairs with a desk for two boxes, then a matrix that's turned. The program is [step3.c](build/step3.c), and this is its core:

```c
static void turn(int n, int tile) {
    for (int I = 0; I < n; I += tile) for (int J = 0; J < n; J += tile)
        for (int i = I; i < I + tile && i < n; i++) for (int j = J; j < J + tile && j < n; j++) {
            look(&from[i * n + j], 8); look(&to[j * n + i], 8);
            to[j * n + i] = from[i * n + j];
        }
}
```

```text
$ python3 run.py step3
4,096 pairs: 260 boxes pupil by pupil, 20 box by box

turning n x n doubles, lines of 64 bytes per number
    n   no tiles       32       16        8
  256       1.12     1.12     0.29     0.25
  258       0.25     0.30     0.31     0.35
  512       1.12     1.12     1.12     0.26
  514       1.13     0.30     0.35     0.35
```

- 260 and 20, as in the archive.
- 256 rows are a power of two: more than one line per number, and 258 rows need a quarter of that. With 512 even tiles of 16 fail, and tiles of 8 save it. That's the same picture as the clock showed on the Mac, on a cache of another size.
- At 514 it's 1.13 without tiles. A column has 514 lines, and the desk holds 512. This time it's capacity and not conflict, and any tile helps.

**Step 4: links without addresses.** 20,000 nodes of 8 bytes in one array, chained criss-cross. Then they're copied in the order of the chain. At the end, Emma's ticket is tried after she left. ([step4.c](build/step4.c), here the heart of it.)

```c
static long walk(int32_t first) {
    long s = 0;
    for (int32_t i = first; i != NONE; i = node[i].next) { look(&node[i], sizeof *node); s = s * 31 % 1000003 + node[i].pupil; }
    return s;
}
static Node *open_ticket(Ticket t) { return t.slot >= 0 && t.slot < N && turn_of[t.slot] == t.turn ? &node[t.slot] : NULL; }
```

```text
$ python3 run.py step4
criss-cross:  20000 lines,      0 of them could be guessed
tidied:        2500 lines,   2499 of them could be guessed, the same chain

slot 5, Emma's ticket:    open
after she left, hers:     refused
slot 5, Noah's ticket:    open
```

Tidied, eight nodes share a line, and all lines but the first can be guessed. The counter calls a line guessable if the line before it is still on the desk.

**Step 5: a clock.** Counting explains, but only time convinces. ([step5.c](build/step5.c))

```c
/* Step 5: a clock instead of a counter. Birthdays of 4,000,000 pupils, smallest of 15 rounds */
#include "desk.h"
#include <time.h>
enum { N = 4000000 };
typedef struct { int32_t v[16]; } Folder;
static volatile int32_t sink;                                /* without it the compiler deletes the loops */
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }

int main(void) {
    Folder *folder = room(N * sizeof *folder);
    int32_t *sheet = room(N * sizeof *sheet);
    for (int i = 0; i < N; i++) folder[i].v[1] = sheet[i] = (i * 211LL + 7) % 365 + 1;
    double f = 1e18, s = 1e18;
    for (int round = 0; round < 15; round++) {               /* they take turns: a slow moment hits both */
        int32_t c = 0; double t = now();
        for (int i = 0; i < N; i++) c += folder[i].v[1] == 100;
        sink = c; t = now() - t; if (t < f) f = t;
        c = 0; t = now();
        for (int i = 0; i < N; i++) c += sheet[i] == 100;
        sink = c; t = now() - t; if (t < s) s = t;
    }
    printf("folders %.2f ns per pupil, sheets %.2f ns: %.0f times faster\n", f / N, s / N, f / s);
}
```

```text
$ python3 run.py step5
folders 1.09 ns per pupil, sheets 0.07 ns: 16 times faster
```

This is LAB-MAC. If the factor comes out near 16 here, that's not the 16 of the lines: part of it is SIMD, as [the control run](#me-19) shows. Your numbers will differ.

<a id="by-32"></a>
## `BY-32` Two Ways to Break It
<!-- Build Your Own |  | One field too many in the hot part, and a cache with fewer places -->
**One field more.** The hot part has 16 bytes, four fields. Somebody needs `city` in the main loop and adds it. It's only 4 bytes. ([break.c](build/break.c))

```text
$ python3 run.py break
hot part                   all 10,000   1,000 pupils
4 fields, 16 bytes               2500           1000
5 fields, 20 bytes               3125           1250
5 fields, padded to 32           5000           1000
16 fields, 64 bytes             10000           1000
```

The walk over everything costs a quarter more, as expected. But look at the right column: single pupils cost a quarter more as well, although each one still has only 20 bytes. Some of them now lie across the border of two lines. Of 16 records in a row, the ones that begin at byte 48, 52, 56 or 60 of a line do. Padded to 32 bytes none does, but then the walk costs twice as much as at the start. Nothing failed, no test turned red, and the program is slower. That's why the Linux kernel checks the size of its groups when it's built.

**Half the desk.** Tiles of 8 saved the matrix with 512 rows. What do they do on a processor whose L1 has 4 places per set, so 16 KiB in all?

```text
$ python3 run.py step3 WAYS=4
...
    n   no tiles       32       16        8
  256       1.12     1.12     1.12     0.28
  258       0.77     0.30     0.35     0.36
  512       1.12     1.12     1.12     1.12
  514       1.13     0.64     0.61     0.59
```

Now tiles of 8 fail at 512 as well. And at 258, where everything was fine, a column no longer fits: 258 lines on a desk for 256. A tile that's right on one processor is wrong on another. The number that decides is **sets that the rows reach × places per set**. Here every row falls into one set, so it's 4, before it was 8. (The same 32 KiB cut into 128 sets of 4 give 2 × 4 = 8 again, and 32 sets of 16 give 16. Try `WAYS=4 SETS=128` and `WAYS=16 SETS=32`.)

<a id="by-33"></a>
## `BY-33` Exercises
<!-- Build Your Own |  | Four tasks from easy to hard, with programs as answers -->
**1. (easy)** A job needs 2 of 16 fields. Which share of the bytes is useful with folders, which with sheets? From how many fields on are folders just as good?

<details><summary>Answer</summary>

[ex1.c](build/ex1.c) computes it:

```text
$ python3 run.py ex1
  fields    folders     sheets
       1      6.2 %    100.0 %
       2     12.5 %    100.0 %
       4     25.0 %    100.0 %
       8     50.0 %    100.0 %
      16    100.0 %    100.0 %
```

2 of 16 fields are 12.5 % with folders. Counted in bytes, sheets are never worse in a walk over all pupils, and equal at 16 of 16. But sheets then need 16 rows for the prefetcher to follow, and inserting touches 16 places, so near the end folders are the better choice.
</details>

**2. (easy)** A record has the fields `int8_t open; int64_t id; int8_t paid; int32_t price;` in this order. How many bytes does it take, and what's the best you can do?

<details><summary>Answer</summary>

[ex2.c](build/ex2.c) asks the compiler:

```text
$ python3 run.py ex2
a 24, b 16, c 16 bytes, the fields alone 14
```

As written (a): 1 byte, 7 holes, 8 bytes, 1 byte, 3 holes, 4 bytes = 24. Largest first (b): 8 + 4 + 1 + 1 = 14, rounded up to a multiple of 8 = 16. The order `price, open, paid, id` (c) reaches 16 too, with its holes in the middle.
</details>

**3. (medium)** The register has 10,000 pupils and lines of 64 bytes. For each walk over all birthdays there are L letters. For which L are folders and sheets equal, counted in lines?

<details><summary>Answer</summary>

[ex3.c](build/ex3.c) counts:

```text
$ python3 run.py ex3
the pass costs 10000 lines with folders, 625 with sheets
a letter costs 1 line with folders, 16 with sheets
equal at 625 letters per pass
```

(10,000 − 625) / 15 = 625. With fewer letters per walk sheets win, with more of them folders. In time the limit can lie higher or lower, depending on whether the next letter is known beforehand: [Choosing a Layout](#ch-15) has both numbers for a Mac.
</details>

**4. (hard)** Tiles of 16 fail at 512 rows. Save them without changing the tile size or the matrix.

<details><summary>Answer</summary>

Collect each tile in a small array of its own. Its 16 rows lie side by side in 2 KiB, so they never fight for one set. This is the heart of [ex4.c](build/ex4.c):

```c
        for (int I = 0; I < n; I += T) for (int J = 0; J < n; J += T) {
            int h = n - I < T ? n - I : T, w = n - J < T ? n - J : T;
            for (int i = 0; i < h; i++) for (int j = 0; j < w; j++) {      /* across the source, turned into our own tile */
                look(&from[(I + i) * n + J + j], 8); look(&own[j * T + i], 8);
                own[j * T + i] = from[(I + i) * n + J + j];
            }
            for (int j = 0; j < w; j++) for (int i = 0; i < h; i++) {      /* and out again, row by row */
                look(&own[j * T + i], 8); look(&to[(J + j) * n + I + i], 8);
                to[(J + j) * n + I + i] = own[j * T + i];
            }
        }
```

```text
$ python3 run.py ex4
  256   0.25 lines per number
  258   0.32 lines per number
  512   0.26 lines per number
  514   0.35 lines per number
```

About a quarter of a line per number is the least that's possible here: each number is read once and written once, and 8 of them share a line, so 2 / 8 = 0.25. The copy costs steps in L1 instead. With 256 and 512 rows it's a bargain, with 258 the plain loops were already better.
</details>

To see the tables of Level 3 on your own Mac: `python3 measure.py layouts jobs`, and the other words that it prints when you start it without any. The computed times come from `python3 timeline.py lines` and `python3 timeline.py scene`.

# Reference
For looking things up.

<a id="rf-34"></a>
## `RF-34` Common Mistakes
<!-- Reference | To look up | What people get wrong about layouts, and what's true -->
| Often heard | What's true |
|---|---|
| "Struct of arrays is faster." | For few fields of many records. For one record with everything it needs 16 lines instead of 1. |
| "Random access is slow." | Dependent access is. With addresses known beforehand the same random lines took under 5 ns instead of more than 100. |
| "The other loop order is faster because of the cache." | On our Mac mostly because of a chain of additions and SIMD. In 2007 it was mostly memory. Measure with a control. |
| "Powers of two are good sizes." | For distances in memory they're the worst: all lines want the same 8 places. |
| "The tile must fit into L1, that's all." | Its rows must also find places in their sets. |
| "Big O tells which one is faster." | It says how the time grows. All variants on this page for one job have the same O, and lie up to a factor of about 50 apart. See [Big O](../../asymptotic-analysis/big-o-omega-theta/README.md). |
| "I'll lay out everything like this." | If the data fits into L1, or the job runs once a day, simple code is worth more. |

<a id="rf-35"></a>
## `RF-35` Formulas & Glossary
<!-- Reference |  | The sums of this page and its words -->
| What | Formula | Example |
|---|---|---|
| Useful share | bytes the job uses / bytes of the lines that come | 4 / 64 = 6.25 % |
| Lines of a walk | records × bytes per record / line size | 10⁶ × 64 / 64 = 1,000,000 |
| Time of a walk | the larger of lines × line size / bandwidth and records × work | max(1.73 ms, 0.27 ms) |
| Sets | cache size / (line size × ways) | 32 KiB / (64 × 8) = 64 |
| Critical distance | sets × line size | 64 × 64 = 4,096 bytes |
| Tile of a matrix product | T² × bytes per number ≤ half of L1 | 40² × 8 = 12.5 KiB |
| Levels of a search tree | log(keys + 1) / log(keys per node + 1), rounded up | 5 for 10⁶ keys, 16 per node |

| Word | Meaning |
|---|---|
| Arena | a large piece of memory from which nodes are taken one after the other |
| AoS, SoA, AoSoA | array of structs, struct of arrays, small blocks of columns |
| Hot, cold | fields that nearly every job reads, and those that hardly any does |
| Line | the unit in which memory comes, 64 or 128 bytes |
| Set, way | the group of places in which a line may lie, and one of these places |
| Stride | the distance in bytes between two reads that follow each other |
| Tile, block | a piece of the work that's finished before the next one begins |
| TLB | the cache for translated addresses |
| Working set | all lines that a program needs during a stretch of its work |

<a id="rf-36"></a>
## `RF-36` Sources
<!-- Reference |  | Where every number comes from -->
`read`: opened, and the fact is in its text. Everything marked **calc**, measured or shown as output was made for this page.

| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | ISO/IEC 9899:2024, working draft N3220, section 6.7.3.2, on the order of members [link](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf) | `read` |
| <a id="r2"></a>2 | The Rust Reference, "Type layout", opened in December 2026 [link](https://doc.rust-lang.org/reference/type-layout.html) | `read` |
| <a id="r3"></a>3 | Go tools, analyzer fieldalignment [link](https://pkg.go.dev/golang.org/x/tools/go/analysis/passes/fieldalignment) | `read` |
| <a id="r4"></a>4 | pahole, manual page [link](https://raw.githubusercontent.com/acmel/dwarves/23e59e8f21bdfb0320e55476b3de3b16496655a8/man-pages/pahole.1) | `read` |
| <a id="r5"></a>5 | Intel ISPC Performance Guide, "Use Structure of Arrays Layout When Possible" [link](https://ispc.github.io/perfguide.html) | `read` |
| <a id="r6"></a>6 | Lam, Rothberg, Wolf, "The Cache Performance and Optimizations of Blocked Algorithms", ASPLOS 1991 [link](https://suif.stanford.edu/papers/lam-asplos91.pdf) | `read` |
| <a id="r7"></a>7 | Drepper, "What Every Programmer Should Know About Memory", 2007, section 6.2.1 and table 6.2 [link](https://www.akkadia.org/drepper/cpumemory.pdf) | `read` |
| <a id="r8"></a>8 | Demaine, "Cache-Oblivious Algorithms and Data Structures", 2002 [link](https://erikdemaine.org/papers/BRICS2002/paper.pdf) | `read` |
| <a id="r9"></a>9 | Linux, commit d5fed5addb2b, "tcp: reorganize tcp_sock fast path variables", December 2023 [link](https://api.github.com/repos/torvalds/linux/commits/d5fed5addb2b6bc13035de4338b7ea2052a2e006) | `read` |
| <a id="r10"></a>10 | Li, "Analyze and Reorganize core Networking Structs to optimize cacheline consumption", cover letter of version 7, November 13, 2023 [link](https://lwn.net/Articles/951321/) | `read` |
| <a id="r11"></a>11 | Linux, commit 119ff04864a2, "tcp: move tp->scaling_ratio to tcp_sock_read_txrx group", February 2024 [link](https://api.github.com/repos/torvalds/linux/commits/119ff04864a24470b1e531bb53e5c141aa8fefb0) | `read` |
| <a id="r12"></a>12 | Linux 6.8, net/ipv4/tcp.c, tcp_struct_check [link](https://raw.githubusercontent.com/torvalds/linux/v6.8/net/ipv4/tcp.c) | `read` |
| <a id="r13"></a>13 | Zig, pull request 7920, "stage2: rework AST memory layout", 2021 [link](https://api.github.com/repos/ziglang/zig/pulls/7920) | `read` |
| <a id="r14"></a>14 | Bonwick, "The Slab Allocator: An Object-Caching Kernel Memory Allocator", USENIX Summer 1994, section 4 [link](https://people.eecs.berkeley.edu/~kubitron/courses/cs194-24-S14/hand-outs/bonwick_slab.pdf) | `read` |
| <a id="r15"></a>15 | Linux, commit e66eed651fd1, "list: remove prefetching from regular list iterators", May 19, 2011 [link](https://api.github.com/repos/torvalds/linux/commits/e66eed651fd18a961f11cda62f3b5286c8cc4f9f) | `read` |
| <a id="r16"></a>16 | Corbet, "The problem with prefetch", LWN.net, May 2011 [link](https://lwn.net/Articles/444336/) | `read` |
| <a id="r17"></a>17 | Boncz, Zukowski, Nes, "MonetDB/X100: Hyper-Pipelining Query Execution", CIDR 2005 [link](https://www.cidrdb.org/cidr2005/papers/P19.pdf) | `read` |
| <a id="r18"></a>18 | Linux documentation, "Transparent Hugepage Support" [link](https://docs.kernel.org/admin-guide/mm/transhuge.html) | `read` |
| <a id="r19"></a>19 | perf tutorial, "Multiplexing and scaling events" [link](https://perfwiki.github.io/main/tutorial/) | `read` |
| <a id="r20"></a>20 | Linux, commit 14006f1d8fa2, documentation of the fields on the fast path, December 2023 [link](https://api.github.com/repos/torvalds/linux/commits/14006f1d8fa24a2320781ad503ca1cba92e940d2) | `read` |
| <a id="r21"></a>21 | Linux 2.6.39, include/linux/list.h, before the change [link](https://raw.githubusercontent.com/torvalds/linux/v2.6.39/include/linux/list.h) | `read` |
