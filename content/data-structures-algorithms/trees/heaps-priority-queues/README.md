<!-- HP-04.22 | deep | L -->
# Heaps & Priority Queues
`HP-04.22` [Data Structures & Algorithms](../../README.md) › Data Structures › Trees · about 73 minutes

A heap always knows which thing comes next, and it knows it without sorting the rest. The timers of web servers and the route in your navigation app rest on it. After this page you can explain the trick at dinner, use the heaps of Python, Java, C++ and Go without their traps, say when something else is better, and build one yourself that survives canceled and changed entries.

**Needs**: [Arrays & Dynamic Arrays](../../linear-structures/arrays-dynamic-arrays/README.md). **Leads to**: [Heapsort](../../sorting-selection/heapsort/README.md), [Shortest Paths (Dijkstra, Bellman-Ford, A*)](../../graph-algorithms/shortest-paths/README.md), [K-Way Merge](../../coding-patterns/k-way-merge/README.md), [Priority Inversion](../../../low-level-design/concurrency-challenges/priority-inversion/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">The Dyer's Rack</a></td><td>How to know which pot is next without sorting all the cards</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">One Card In, One Card Out</a></td><td>How the rule survives a new pot and a finished one, with two swaps each</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Three Things Go Wrong</a></td><td>A canceled pot, a changed time, and two pots with the same time</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Rack to Heap</a></td><td>The same rack inside a computer, its eight words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 20 minutes</td></tr>
    <!-- Binary Heap -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Binary Heap</h3>
    <h8>One rule and one array</h8></td>
    <td nowrap><code>BH-05</code></td><td><a href="#bh-05">The Heap Rule</a></td><td>What the rule promises, and what it leaves open</td></tr>
    <tr><td nowrap><code>BH-06</code></td><td><a href="#bh-06">The Rack as an Array</a></td><td>How two small sums replace all pointers, counted from 0 and from 1</td></tr>
    <tr><td nowrap><code>BH-07</code></td><td><a href="#bh-07">Push</a></td><td>A new entry starts at the end and climbs past every later one</td></tr>
    <tr><td nowrap><code>BH-08</code></td><td><a href="#bh-08">Pop</a></td><td>The last entry fills the top and sinks, always past the smaller child</td></tr>
    <tr><td nowrap><code>BH-09</code></td><td><a href="#bh-09">Cost Against Other Ways</a></td><td>When a sorted list is faster, measured from 10 to a million entries</td></tr>
    <!-- Priority Queues -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Priority Queues</h3>
    <h8>In daily use</h8></td>
    <td nowrap><code>PQ-10</code></td><td><a href="#pq-10">Library Heaps</a></td><td>Which end is on top, and what happens with things that can't be compared</td></tr>
    <tr><td nowrap><code>PQ-11</code></td><td><a href="#pq-11">Equal Ranks</a></td><td>Why three equal timers come out as A, C, B, and the number that puts it right</td></tr>
    <tr><td nowrap><code>PQ-12</code></td><td><a href="#pq-12">Cancel & Change</a></td><td>Two ways to reach an entry in the middle: a mark, or a table of places</td></tr>
    <tr><td nowrap><code>PQ-13</code></td><td><a href="#pq-13">The K Largest</a></td><td>How to find the ten best of a million with a heap of ten places</td></tr>
    <tr><td nowrap><code>PQ-14</code></td><td><a href="#pq-14">Median With Two Heaps</a></td><td>How the middle of a stream stays known when the values keep coming</td></tr>
    <tr><td nowrap><code>PQ-15</code></td><td><a href="#pq-15">Starvation</a></td><td>When urgent jobs keep coming, the others wait without end</td></tr>
    <tr><td nowrap><code>PQ-16</code></td><td><a href="#pq-16">Choosing a Priority Queue</a></td><td>Heap, sorted list, buckets or tree: which one for which job</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 30 minutes</td></tr>
    <!-- Under the Rule -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Under the Rule</h3>
    <h8>Rows and compares</h8></td>
    <td nowrap><code>UH-17</code></td><td><a href="#uh-17">Timers in Slow Motion</a></td><td>One timer comes in, one fires, one is canceled, step by step</td></tr>
    <tr><td nowrap><code>UH-18</code></td><td><a href="#uh-18">Climb Height</a></td><td>Why a random new entry climbs about one row, however large the heap is</td></tr>
    <tr><td nowrap><code>UH-19</code></td><td><a href="#uh-19">Building in One Go</a></td><td>Why a heap from a million mixed entries costs less than two million compares</td></tr>
    <tr><td nowrap><code>UH-20</code></td><td><a href="#uh-20">The Moving Hole</a></td><td>What fast libraries change in the textbook's loop, and what each change is worth</td></tr>
    <!-- Memory -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Memory</h3>
    <h8>Lines and rows</h8></td>
    <td nowrap><code>ME-21</code></td><td><a href="#me-21">Entries as Bytes</a></td><td>The seven timers byte by byte, and which children lie on the same memory line</td></tr>
    <tr><td nowrap><code>ME-22</code></td><td><a href="#me-22">Four Children</a></td><td>Half the rows for more compares, and from which size on that pays</td></tr>
    <!-- Changing Entries -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Changing Entries</h3>
    <h8>Marks and tables</h8></td>
    <td nowrap><code>CE-23</code></td><td><a href="#ce-23">Index Tables & Decrease-Key</a></td><td>How to change a key in the middle, and why route planners often don't</td></tr>
    <tr><td nowrap><code>CE-24</code></td><td><a href="#ce-24">Canceled Timers</a></td><td>A server with 50 open requests and 30,000 timers in its heap</td></tr>
    <tr><td nowrap><code>CE-25</code></td><td><a href="#ce-25">Changed in Place</a></td><td>The error that nobody reports: a timer that fires hours too late</td></tr>
    <!-- Beyond the Heap -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Beyond the Heap</h3>
    <h8>Other shapes</h8></td>
    <td nowrap><code>BW-26</code></td><td><a href="#bw-26">Timing Wheels</a></td><td>Setting and canceling timers at a cost that doesn't grow</td></tr>
    <tr><td nowrap><code>BW-27</code></td><td><a href="#bw-27">Other Heaps</a></td><td>Fibonacci, pairing and mergeable heaps, and when an array isn't enough</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What really happened</h8></td>
    <td nowrap><code>RC-28</code></td><td><a href="#rc-28">Python's Event Loop, 2014</a></td><td>20,000 canceled timers behind a single live one</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">Go's Timers, 2016 to 2024</a></td><td>A million connections, one heap, and the lock that all cores waited for</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">Kafka's Purgatory, 2015</a></td><td>Why a message system moved its waiting requests from a heap into wheels</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Type it yourself</h8></td>
    <td nowrap><code>BY-31</code></td><td><a href="#by-31">A Heap in Five Steps</a></td><td>From two loops to a timer queue that cancels, and a heap that knows its places</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Break It</a></td><td>Change a card in place, and see who finds it</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Exercises</a></td><td>Four tasks from two minutes to an evening, with answers that run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-34</code></td><td><a href="#rf-34">Common Mistakes</a></td><td>What people get wrong about heaps, and why</td></tr>
    <tr><td nowrap><code>RF-35</code></td><td><a href="#rf-35">Formulas</a></td><td>Places, rows, compares and memory at a glance</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Glossary</a></td><td>The words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A yard in which wool is dyed, on a morning with seven pots. No computer needed.

<a id="id-01"></a>
## `ID-01` The Dyer's Rack
<!-- The Idea | A scene | How to know which pot is next without sorting all the cards -->
Zenobia dyes wool. Up to 31 pots stand in her yard, and each one has its own time. The yellow has to come out at 10:20, the blue only at 14:05. If a pot is taken out too late, its color is spoiled. So all day long Zenobia has one question: **which pot is next?**

![A large metal pot full of red dye. Wool hangs over a stick and steams](./figures/dye-pot.jpg)

*Figure 1: Wool in a pot of dye, in the workshop of a family in Teotitlán del Valle, Mexico. Nothing about the pot says when the wool has to come out, so somebody has to keep the times. Photo: Thelmadatter, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:GutierrezWorkshopTeotitlan025.jpg). Scaled down.*

Each pot has a card with its color and its time. What does she do with the cards?

- **A pile.** A new card is thrown on top, that's easy. But for each "which is next?" she has to look through the whole pile.
- **One long line, in order.** Her helper Tibor used to do that. The next pot was always at the front. But for a new card in the middle, he had to move all the cards behind it, one after the other.

Zenobia does something in between. On the wall hangs a rack with holes for the cards. The holes are in rows, one row below the other: a single hole in the top row, two in the next, then four, eight and sixteen. Each hole has two others below it, except in the lowest row. And there's a single rule:

> **No card is later than the two below it.**

![A rack with five rows of 1, 2, 4, 8 and 16 holes. Seven cards hang in the first three rows: 10:20 on top, 10:50 and 10:35 below it, then 14:05, 11:15, 12:40 and 10:45](./figures/rack.svg)

*Figure 2: The rack at ten o'clock. Follow any line downward, and the times never get earlier. So the earliest of all is on top.*

Now look at what the rule does **not** say. The second row is 10:50 and 10:35, which isn't in order. The gray card with 10:45 hangs at the very bottom, although it's earlier than the orange one above it to the left. The rack isn't sorted. It's half sorted, and for the question "which is next?" that's enough.

But the yellow pot comes out at 10:20, and new pots come in. How does the rule survive that?

<a id="id-02"></a>
## `ID-02` One Card In, One Card Out
<!-- The Idea |  | How the rule survives a new pot and a finished one, with two swaps each -->
A new card starts at the bottom and climbs. When the top card is gone, the last card takes its place and sinks. That's all.

![Six pictures of the rack. Green, 10:30, comes in under 14:05 and changes places with it, then with 10:50, and stays under 10:20. Then yellow leaves. Blue, 14:05, goes to the top, changes places with green and then with orange](./figures/in-and-out.svg)

*Figure 3: Pictures 1 to 3 show a card that comes in, 4 to 6 one that goes out. Each time only the cards along one line move.*

- **A pot comes in.** At 10:12 Zenobia puts green wool into a pot. It has to come out at 10:30. The card goes into the first free hole, which is under the blue one. 10:30 is earlier than 14:05, so they change places. It's earlier than 10:50 too: again. Above it now hangs 10:20, which is earlier. Stop.
- **A pot comes out.** At 10:20 the yellow wool is done, and its card leaves the top. Zenobia takes the **last** card, the blue one, and hangs it there, because then no hole is left open in the middle. Of course it's much too late for the top. So she looks at the two below, 10:30 and 10:35, and changes places with **the earlier one**. Then once more, with 10:50. Now nothing hangs below the blue card.

Why always with the earlier one? If brown with 10:35 went to the top, green with 10:30 would hang below it. The rule would be broken at once.

And how much work is it? The rack has five rows. A card can climb at most four times and sink at most four times, even with all 31 pots. A second rack below, with as many cards again, would add just one row. Tibor's line would become twice as long.

<a id="id-03"></a>
## `ID-03` Three Things Go Wrong
<!-- The Idea |  | A canceled pot, a changed time, and two pots with the same time -->
The rack answers one question very well. It's bad at all others, and the same morning shows it three times.

![Three pictures. A customer cancels the red wool, and Zenobia doesn't know where its card hangs. Tibor changes the blue card from 14:05 to 10:40 and leaves it under 10:50. Zenobia holds two cards with 10:45 and asks who was here first](./figures/trouble.svg)

*Figure 4: The rack knows the first card. It doesn't know where a color hangs, it doesn't notice when somebody writes on a card, and it can't say which of two equal ones is older.*

1. **At 10:26 a customer cancels the red wool.** Where is the red card? The rule says only that it isn't above any earlier one. Zenobia would have to look through the whole rack.
2. **At 10:28 Tibor changes a time.** The blue wool shall be paler, so it has to come out at 10:40 and not at 14:05. He finds the card, writes 10:40 on it, and leaves it where it hangs: under the orange one with 10:50. Nothing happens. At 10:30, 10:35 and 10:45 the right pots come out. At 10:50 the orange card leaves the top, and only then does the blue one come up. Its wool has been in the pot for ten minutes too long.
3. **Two pots say 10:45.** The gray one was here first, then came a pink one. Which of them comes to the top first? The rule allows both. It depends on the swaps, and so it isn't always the one that was here first.

![Three pictures. Zenobia writes red on a list of canceled pots. Tibor lets the changed blue card climb past 10:50, until 10:30 hangs above it. Each card carries a number, and of two equal times the smaller number goes first](./figures/cures.svg)

*Figure 5: Each trouble has its own small cure. None of them puts the whole rack in order.*

- **Canceled:** Zenobia writes "red" on a list and leaves the card alone. One day it comes to the top, she sees it on the list and throws it away. Until then it takes up a hole.
- **Changed:** Whoever changes a card has to move it at once, up or down, just like a new one. The dangerous thing about Tibor's mistake was that nobody noticed it for 22 minutes.
- **Equal:** Each new card gets the next number. If two times are the same, the smaller number goes first.

<a id="id-04"></a>
## `ID-04` From Rack to Heap
<!-- The Idea |  | The same rack inside a computer, its eight words, and where you used it today -->
A computer is full of things with a time. Think of the computer that sends out the pages of a website, which is called a **server**. It talks with thousands of visitors at once, and to each of them it gives, say, 30 seconds. If somebody doesn't answer by then, it stops waiting. Nobody wants to look through thousands of time limits to find the one that ends next. So programs hang them in a rack like Zenobia's. It's called a **heap**.

![Left, three visitors who ask and get answers. In the middle a server program with a clock that shows 10:12. Right, the rack with seven cards. Four arrows join program and rack: look who's next, push a new wait, pop one whose time is up, cancel one that is done before](./figures/parts.svg)

*Figure 6: The same yard, with a program in Zenobia's place. The customer who cancels the red wool is here a visitor whose answer came in time.*

| In the yard | In the computer | In one sentence |
|---|---|---|
| A card | **Entry** | One thing that waits: a time limit, a job, a place on a map. |
| The time on the card | **Key** | The number that decides who goes first: a time, a rank, a distance. |
| "Which pot is next?" | **Priority queue** | Any tool to which you give things in any order, and which always hands back the most urgent one. |
| The rack with its rule | **Heap** | The most common way to build a priority queue. |
| No card is later than the two below it | **Heap rule** | It holds at every place, and that's all that is in order. |
| A new card climbs | **Push** | Put one in. |
| The top card leaves, the last one sinks | **Pop** | Take the first one out. |
| The list of canceled pots | **Lazy deletion** | Mark it now, and throw it away when it comes up. |

Tibor has a counterpart too: any other part of the program that can write on the cards. And the numbers on the cards come from a counter.

- **Where the picture stops being true.** Zenobia sees her whole rack at a glance. A computer sees nothing at a glance: it compares two cards at a time, and it's these compares that we'll count. Its rack has no holes on a wall either, only a long row of places, and it can grow. And a rack for a million cards has 20 rows. The computer keeps a few things close at hand, as on a desk, and the rest farther away, as in a cellar. The lowest rows lie in the cellar.
- **Where you've met it.** A program that waits for many things at once asks all the time which wait ends next. A navigation app that looks for the fastest way asks again and again: which of the crossings that I've seen is the nearest one?

**In one breath**: If all you want to know is who's next, you don't have to sort. It's enough that nobody hangs under somebody later, because then the first one is always on top. A new one climbs from the bottom, the last one sinks from the top, and even with a million cards that's at most 19 swaps.

How do you store such a rack without strings and nails, what does a push cost in microseconds, and what do the heaps that come with your programming language do with canceled, changed and equal entries?

# Level 2: How it works
The yard becomes a program. It's a server with many timers: "if no answer has come by then, give up". One minute in the yard is one **millisecond** (ms, a thousandth of a second) here, counted from ten o'clock. So the yellow card, 10:20, is the timer 20, and the blue one, 14:05, is 245.

The words of this level. An **array** is a line of numbered places in memory. The program reaches each place directly by its number, its **index**. An **entry** is what lies at one place. A **compare** is the question "is this one smaller than that one?". A **byte** is the unit of memory: a number up to 18 quintillion fits into 8 of them. One byte has 8 **bits**, each a 0 or a 1. A **µs** (microsecond) is a millionth of a second, a **ns** (nanosecond) a thousandth of that. A **library** is code that comes with a language. **log₂ n** is how often you can halve n until 1 is left: 10 for a thousand, 20 for a million.

Figure 6 shows the parts: the server program, its clock, and the heap with one entry per wait. One timer goes this way through them:

1. The program **pushes** the entry with its key, for example 30. It climbs to its place.
2. The program looks at the entry on top, without taking it out. It sleeps until that time, or until something else happens.
3. The time has come. The program **pops** the entry, and does what's written in it.
4. If the answer comes before that, the program **cancels** the timer instead.

## Reference timers
| Parameter | Value | Origin |
|---|---|---|
| Small heap | 7 timers: 20, 50, 35, 245, 75, 160, 45 ms | set |
| Order | the smallest key on top (a **min-heap**) | set |
| Large heap | 1,000,000 entries | set |
| Rows of the large heap | 20, because 2^19 = 524,288 ≤ 1,000,000 < 2^20 = 1,048,576 | calc |
| One entry | 8 bytes of time and 8 bytes of number = 16 bytes | set |
| Large heap in memory | 1,000,000 × 16 bytes = 16 MB | calc |
| Server | 1,000 requests a second, answered after 50 ms, time limit 30 s | set |
| Computer for all measurements | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns. Python 3.15.3, Java 26, Apple clang 21 | measured |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="bh-05"></a>
## `BH-05` The Heap Rule
<!-- Binary Heap | One rule and one array | What the rule promises, and what it leaves open -->
Zenobia's rule, written for a computer: **no entry is smaller than the one above it**. The one above is called the **parent**, the two below are its **children**, and all that hang under an entry, down to the last row, are its **subtree**. The place on top is the **root**.

What follows from it, and what doesn't:

| Question | Answer |
|---|---|
| Where's the smallest? | At the top. Going up from any entry, the keys never get larger, and every way up ends there. |
| Where's the second smallest? | One of the two children of the top. |
| Where's the third smallest? | In row 2 or 3. It has at most two others above it. |
| Where's the largest? | Somewhere without children. That's half of all entries. |
| Is 160 in it? | Unknown. In the worst case, all entries have to be looked at. |
| All in order? | Only by popping one after the other. |

There are many heaps with the same content. Seven different keys can hang in the rack in 80 ways, and all of them follow the rule. (The smallest is on top. Choose 3 of the other 6 for the left side: 20 ways. Each side of three can hang in 2 ways: 20 × 2 × 2 = 80.) Sorted, there's only one way. That freedom is what makes a heap cheap: a push has to find *a* right place, not *the* right place.

If the largest shall be on top, turn the rule around. That's a **max-heap**. Everything else on this page stays the same.

<a id="bh-06"></a>
## `BH-06` The Rack as an Array
<!-- Binary Heap |  | How two small sums replace all pointers, counted from 0 and from 1 -->
Read the rack row by row, from the left, and write the cards side by side. That line of cards is the whole heap. No entry has to know where its children are, because their places can be calculated.

![The seven cards in a rack with the places 0 to 6, and below it the same seven as a line of cells: 20, 50, 35, 245, 75, 160, 45. Two arrows go from place 1 to places 3 and 4](./figures/array.svg)

*Figure 7: Place 1 has its children at 3 and 4. No strings are stored, only the seven numbers.*

| | Counting from 0 | Counting from 1 |
|---|---|---|
| Children of place i | 2i + 1 and 2i + 2 | 2i and 2i + 1 |
| Parent of place i | (i − 1) / 2, rounded down | i / 2, rounded down |
| Has children | if 2i + 1 < n | if 2i ≤ n |
| Last one with children | n / 2 − 1, rounded down after dividing | n / 2, rounded down |
| Used by | the libraries of Python, Java, Go and C++ | many textbooks, and Node.js, the program that runs JavaScript on servers |

**Why it works.** Try it from 1. The rows begin at the places 1, 2, 4, 8, always twice as far, because each row has twice as many places as the one above it. Place 5 is the second one of its row, so in the next row two children of place 4 come before its own. Place 8 + 2 = 10 is its first child, and that's 2 × 5. In general (skip this if you like): row r begins at 2^r. The entry with k others to its left in its row lies at 2^r + k. Under those k lie 2k children, so its own first child is at 2^(r+1) + 2k. That's exactly 2 × (2^r + k). From 0, everything is shifted by one: 2 × (i + 1) − 1 = 2i + 1.

**Why there are no gaps.** Zenobia fills the holes from the left and always takes the last card out. So the entries lie at 0 to n − 1, without a hole between them. An array that can grow at the end is all that a heap needs, and its costs are those of [Arrays & Dynamic Arrays](../../linear-structures/arrays-dynamic-arrays/README.md).

**The most common mistake** is to mix the two columns. Whoever counts from 0 and uses 2i finds that place 0 is its own child.

Sources: [[2]](#r2)[[3]](#r3)[[4]](#r4)[[17]](#r17)

<a id="bh-07"></a>
## `BH-07` Push
<!-- Binary Heap |  | A new entry starts at the end and climbs past every later one -->
A new entry goes to the end of the array. Then it's compared with its parent, and as long as it's smaller, they change places. This is called **sift-up**.

Push 30 into the seven timers:

| Step | Array | What happened |
|---|---|---|
| start | `20 50 35 245 75 160 45` | |
| append | `20 50 35 245 75 160 45 `**`30`** | place 7, parent is (7 − 1) / 2 = 3 |
| swap | `20 50 35 `**`30`**` 75 160 45 245` | 30 < 245. Now at place 3, parent 1 |
| swap | `20 `**`30`**` 35 50 75 160 45 245` | 30 < 50. Now at place 1, parent 0 |
| stop | the same | 30 < 20 is false |

**Why is it right after that?** Only the entries on the way up have moved. Take the first swap: 30 moves up and 245 down. Under place 3 there was nothing but the new one, so that's fine. In the second, 50 takes the place of 30. Everything below it hung under 50 before, so nothing there is smaller than 50. And the other child of place 1, 75, was no smaller than 50, so it's certainly no smaller than 30.

**Cost**: one compare per row, so at most log₂ n, rounded down. For a million entries that's 19. Most entries need far fewer: a new one climbs about one row on average, and it doesn't matter how large the heap is ([Climb Height](#uh-18) has the reason).

<a id="bh-08"></a>
## `BH-08` Pop
<!-- Binary Heap |  | The last entry fills the top and sinks, always past the smaller child -->
The smallest entry leaves from the top. The last one of the array takes its place, so that no gap stays, and then sinks: as long as one of its children is smaller, it changes places with **the smaller of the two**. This is called **sift-down**.

| Step | Array | What happened |
|---|---|---|
| start | `20 30 35 50 75 160 45 245` | |
| take 20, move the last one | **`245`**` 30 35 50 75 160 45` | seven are left |
| swap | `30 `**`245`**` 35 50 75 160 45` | children 30 and 35: 30 goes up |
| swap | `30 50 35 `**`245`**` 75 160 45` | children 50 and 75: 50 goes up |
| stop | the same | place 3 has no children: 2 × 3 + 1 = 7, and there are only 7 entries, 0 to 6 |

**Cost**: two compares per row (which child is smaller, and is it smaller than the sinking one), so at most 38 for a million. And here the average is no comfort. The entry from the end comes from the lowest row, where the large ones are, and it nearly always goes back down there. A pop pays the full height, a push hardly any. So if you measure where a program with a heap spends its time, look at the pops first.

![A triangle that stands for a heap with a million entries. One thin path of 20 points runs from the top to the bottom row](./figures/path.svg)

*Figure 8: Push and pop move entries along one path. The other 999,980 stay where they are. A pop only looks at one neighbor per row.*

With one entry left, the entry that leaves and the last one are the same. With none, there's nothing to give back. Both cases belong in every test.

<a id="bh-09"></a>
## `BH-09` Cost Against Other Ways
<!-- Binary Heap |  | When a sorted list is faster, measured from 10 to a million entries -->
How much does the half order save? Here a program has n timers and does the same thing again and again: take the earliest out, and put a new one in. It does it in four ways, each with the tools of Python's own library.

```text
$ python3 bench_python.py
Apple M1 Max, Python 3.15.3, µs for one pop and one push, fastest of 15 rounds
entries            heap   sorted list     sort anew        search
       10          0.22          0.18          0.23          0.42
      100          0.36          0.34          0.88          2.86
    1,000          0.40          0.92          5.15         22.17
   10,000          0.48          5.18         43.18        193.48
  100,000          0.52         43.04        467.42       1887.53
1,000,000          0.66        336.22      10730.73      13459.53
middle round of a cell at most 1.3 times its fastest
```

![Four curves over the number of entries, on steps of ten in both directions. The heap stays nearly flat, the other three rise with the number of entries](./figures/time-by-size.svg)

*Figure 9: From a thousand entries to a million, the heap's time grows a little and that of the others a hundredfold or more. Both axes go in steps of ten. Measured by bench_python.py.*

- **The heap** does about log₂ n steps. From a thousand to a million entries that's twice as many, 10 and 20.
- **The sorted list** finds the place with a [binary search](../../algorithm-paradigms/binary-search/README.md), in 20 steps for a million. But then all entries behind it have to move over. This is Tibor's way. Moving 8 bytes is so cheap that **up to about a hundred entries** it's as fast as the heap. At a million it moves some megabytes for each timer.
- **Sorting anew**: Python's sort notices that the list is nearly in order and goes through it only once, but it does have to go through all of it.
- **Searching the pile** has to look at every entry.

So for a handful of entries take whatever is simplest. From some hundreds on, the heap wins, and its lead grows with every entry. How far the crossing point lies depends on the language: here the heap and the sorted list are both C code inside Python.

<a id="pq-10"></a>
## `PQ-10` Library Heaps
<!-- Priority Queues | In daily use | Which end is on top, and what happens with things that can't be compared -->
Almost nobody writes a heap by hand for work. But the libraries differ in three things that lead to wrong programs: which end is on top, what they do with equal ranks, and what they do with entries that can't be compared.

| | Python `heapq` | Java `PriorityQueue` | C++ `std::priority_queue` | Go `container/heap` |
|---|---|---|---|---|
| What it is | functions on a plain list | a class | a class around a `vector` | functions on a type that you write |
| On top | smallest | smallest | **largest** | what your `Less` puts first |
| The other end | `heappush_max` and others, since 3.14 | `Comparator.reverseOrder()` | `std::greater<T>` | turn `Less` around |
| Push, pop | `heappush(h, x)`, `heappop(h)` | `add(x)`, `poll()` | `push(x)`, `top()`, then `pop()` | `heap.Push(h, x)`, `heap.Pop(h)` |
| Pop when empty | `IndexError` | `poll()` gives `null` | **undefined**: ask `empty()` first | your code decides, usually a panic |
| Build in one go | `heapify(list)` | constructor with a collection | constructor with a range | `heap.Init(h)` |
| Change or remove inside | no | `remove(x)`, searches all entries | no | `heap.Fix(h, i)`, `heap.Remove(h, i)`, if you know i |
| Equal ranks | no promise | "broken arbitrarily" | no promise | no promise |

JavaScript has none in the language. Node.js has one for its own timers, but doesn't offer it to programs.

What three of them do when it gets difficult, on this Mac (Go wasn't run, its column comes from its source code):

```text
$ python3 libraries.py python
the list itself: [10, 20, 40, 30]
comes first: 10
pop when empty: IndexError: index out of range
same rank, no order: TypeError: '<' not supported between instances of 'dict' and 'dict'
and it is in the list all the same: 2 entries
with a NaN: [nan, 0.5, 1.0, 2.0, 3.0]
```

```text
$ python3 libraries.py java
printed whole: [10, 20, 40, 30]
comes first: 10
largest first: 40
poll when empty: null
no order: ClassCastException, at the first one already
with a - b as comparison: 2000000000
same rank: A C B
```

```text
$ python3 libraries.py cpp
priority_queue<int>, on top: 40
with std::greater, on top: 10
same rank: A B C
```

Read the lines one by one, because each stands for a real bug:

- **`the list itself` isn't sorted.** 40 lies before 30. Whoever prints a heap or loops over it gets the array, in Python and in Java. Only popping gives the order.
- **`same rank, no order`.** In Python one writes entries as pairs `(rank, thing)`. If two ranks are equal, Python compares the things. Here they are dictionaries (Python's tables of names and values, in curly brackets), and those have no order. The program runs for weeks, until two ranks are equal for the first time. And the last line of the pair is worse: the entry **is in the list all the same**, because `heappush` appends it first and compares afterwards.
- **`with a NaN`**: NaN, "not a number", is neither smaller nor larger than anything. One of them breaks the rule without an error. Here it even came out first.
- **`with a - b as comparison`** Java said that 2,000,000,000 comes before −2,000,000,000. Java keeps such a number in 32 bits, which end at 2,147,483,647. The difference, 4,000,000,000, doesn't fit and turns negative. Write `Integer.compare(a, b)`.
- **Java** refuses the first entry that has no order, not only the second. That's kinder.
- **`same rank`**: Java gave A, C, B, and C++ gave A, B, C. Neither promises anything. What you see today may change with the next version, or with the next entry.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)[[17]](#r17)[[27]](#r27)

<a id="pq-11"></a>
## `PQ-11` Equal Ranks
<!-- Priority Queues |  | Why three equal timers come out as A, C, B, and the number that puts it right -->
Three timers A, B and C are set for the same time, in this order. A lies on top, B and C below it. A leaves. The last one, C, goes to the top. Is B smaller than C? No, they're equal, so nothing moves. The order is A, **C**, B.

A queue that keeps equal entries in the order of their arrival is called **stable**. A heap isn't, and it can't see the difference: nothing in the array says who came first. So write it into the entry. Each push takes the next number from a counter, and the key becomes the pair **(time, number)**. Of two equal times the smaller number wins, and no two entries are equal any more.

```text
$ python3 step4.py
three with the same time, heap alone:  A C B
three with the same time, with number: A B C
...
```

The number solves the second problem of the last topic too. Python never gets as far as comparing the things, because the numbers always decide before that. Its manual recommends exactly this. The price is 8 bytes per entry and a second compare when the times are equal.

Is it needed? For "send these messages in order", yes. For time limits that all lead to "give up", no. Go's timers do it without.

Sources: [[1]](#r1)[[13]](#r13)

<a id="pq-12"></a>
## `PQ-12` Cancel & Change
<!-- Priority Queues |  | Two ways to reach an entry in the middle: a mark, or a table of places -->
The heap knows only its top. To take the red card out, or to change the blue one, a program must first find it. There are two ways, and nearly every real program uses one of them.

| | Mark it (**lazy**) | Know its place (**indexed**) |
|---|---|---|
| Cancel | put a mark on the entry, leave it where it is | look up its place, put the last entry there, let it sink **or climb** |
| Change | mark the old one, push a new one | write the new key, let it sink or climb |
| Needs | a mark, and a check at each pop | a place for each entry, corrected at **every** move |
| Cost of a cancel | almost nothing now, a pop later | up to log₂ n rows |
| Danger | dead entries fill the memory | somebody moves an entry and forgets the table |
| Used by | the timers of Go and of `asyncio` (Python's library for waiting for many things at once) | Node.js, Go's `heap.Fix` with an index in your entry |

- **When lazy is right**: if most entries are popped soon anyway, or if you clean up now and then. Python does that when more than 100 entries lie in the heap and more than half of them are dead. What happens without it is told in [Canceled Timers](#ce-24).
- **When indexed is right**: if keys change often, and if the heap must never hold more than what's alive.

**A change always moves.** After a change in place, the entry has to climb if its key got smaller, and to sink if it got larger. No library can notice the change by itself. That was Tibor's mistake.

Why "or climb" after a removal? The last entry comes from another branch. It can be smaller than the parent of the hole. In the heap `1 10 2 11 12 3 4`, remove the 11. The last one, 4, goes to place 3, under the 10, and has to climb.

Sources: [[4]](#r4)[[6]](#r6)[[13]](#r13)[[17]](#r17)

<a id="pq-13"></a>
## `PQ-13` The K Largest
<!-- Priority Queues |  | How to find the ten best of a million with a heap of ten places -->
A shop wants the ten largest orders of the day, out of a million. Sorting them all would answer that, and a million other questions that nobody asked. Think of a door with ten places behind it instead. Whoever wants to come in has to beat **the weakest of the ten**, nobody else.

So the ten best lie in a heap with the **smallest on top**. That sounds like the wrong way round, but the top is the one to beat:

1. The first ten go in.
2. Each new one is compared with the top. Not larger: forget it. One compare, done.
3. Larger: it takes the place of the top and sinks.

![Left, a heap of three with 75 on top, 160 and 245 below. The new value 45 is compared with 75 and turned away. Right, two heaps side by side with 50 and 75 on top, and 62.5 between them](./figures/streams.svg)

*Figure 10: Left, the three largest so far. Only the 75 has to be beaten. Right, the median, which the next topic explains.*

```text
$ python3 streams.py
10 largest of 1,000,000: the heap of 10 changed 116 times after the first ten
of 100,000, mean of 50 streams: 91 times
of 100,000 that only rise: 99,990 times
...
```

**Why so few changes?** In mixed order, the entry with number i is among the ten best so far with the chance 10 / i. Added up from 11 to a million, that's about 10 × ln(1,000,000 / 10) = 10 × 11.5 = 115. (ln is the natural logarithm.) The run gave 116. The memory is ten entries, however long the stream is, and you never need all of it at once.

**The bad case** is the third line: if the values only ever rise, each one gets in, and each one costs a sink. That's still only ten entries deep. In Python, `heapq.nlargest(10, stream)` does all this for you.

If you have the whole list in memory, a partial sort by [Quickselect](../../sorting-selection/quicksort-quickselect/README.md) is another way. The heap is for streams, and for a small k.

Sources: [[2]](#r2)

<a id="pq-14"></a>
## `PQ-14` Median With Two Heaps
<!-- Priority Queues |  | How the middle of a stream stays known when the values keep coming -->
The **median** is the value in the middle: half of the others are smaller, half are larger. A server wants to know it for its response times, all the time, while new ones arrive.

Take two heaps, back to back. The lower half of the values lies in one with its **largest** on top, the upper half in one with its **smallest** on top. Then the middle lies where the two tops meet.

A new value goes first through one heap and then into the other, so that the halves stay clean. If one side gets two larger than the other, its top moves over. That's four heap steps at most, so about log₂ n work for each value. The question itself costs nothing.

```text
$ python3 streams.py
...
after  20: median    20   low [20]  high []
after  50: median  35.0   low [20]  high [50]
after  35: median    35   low [20, 35]  high [50]
after 245: median  42.5   low [20, 35]  high [50, 245]
after  75: median    50   low [20, 35, 50]  high [75, 245]
after 160: median  62.5   low [20, 35, 50]  high [75, 160, 245]
after  45: median    50   low [20, 35, 45, 50]  high [75, 160, 245]
3,000 more: always the same as statistics.median
```

After 160, the tops are 50 and 75, and the median is (50 + 75) / 2 = 62.5. That's the right half of Figure 10.

**What it can't do**: forget. The median of the *last hour* needs old values to be removed from the middle of a heap, with one of the two ways of the last topics. And it stores all values. For a million response times a second one takes an estimate from buckets instead.

<a id="pq-15"></a>
## `PQ-15` Starvation
<!-- Priority Queues |  | When urgent jobs keep coming, the others wait without end -->
A priority queue does what it's told: the most urgent one first. If urgent ones never stop coming, the others never come. That's called **starvation**, and it isn't a bug in the heap. It's a bug in the key.

One worker can do 100 jobs a second. Urgent and normal jobs arrive at random, for ten minutes. This is a simulation: no public report of a failure with this cause was found.

```text
$ python3 starve.py
one worker, 100 jobs per second, 10 minutes
urgent + normal per s   order                     longest wait: urgent   normal    normal jobs done
    95 + 4             urgent always first                        0.8 s    38.4 s    2,373 of 2,407
    95 + 4             normal counts as 2 s later                 1.6 s     3.6 s    2,395 of 2,407
    95 + 4             order of arrival                           1.7 s     1.7 s    2,404 of 2,407
    99 + 10            urgent always first                        1.5 s   548.2 s      549 of 6,009
    99 + 10            normal counts as 2 s later                50.0 s    52.0 s    5,514 of 6,009
    99 + 10            order of arrival                          50.1 s    50.1 s    5,532 of 6,009
```

- **95 + 4 a second.** The worker is 99 % busy, and there's room for everyone. Still, with "urgent always first", one normal job waited for 38.4 s.
- **The cure is in the key.** Take the time of arrival as the key, and add 2 s for normal jobs. An urgent job then passes all normal ones that came up to 2 s before it, but no older ones. The longest wait of the normal jobs falls to 3.6 s, and the urgent ones pay with 1.6 s instead of 0.8 s. Plain order of arrival comes close to that in the worst moment. The 2 s only decide who goes first when jobs of both kinds wait. The key never changes while the job waits, so nothing in the heap has to move.
- **99 + 10 a second is too much.** 109 jobs come in and 100 go out, so the line grows by 9 a second, whatever the order is. With "urgent always first", only one normal job in eleven gets its turn, and the oldest of the others is still waiting at the end, after 548.2 s of 600. Now the cure makes urgent jobs wait 50 s as well. If those must stay fast, "urgent always first" is right, and the normal ones have to be refused with an honest answer. An order can only choose who waits.

A relative of this is [Priority Inversion](../../../low-level-design/concurrency-challenges/priority-inversion/README.md): an urgent job waits for something that a less urgent one holds.

<a id="pq-16"></a>
## `PQ-16` Choosing a Priority Queue
<!-- Priority Queues |  | Heap, sorted list, buckets or tree: which one for which job -->
The heap is the right answer most of the time. These are the cases in which it isn't:

| Your situation | Take | Why |
|---|---|---|
| Up to about a hundred entries | a sorted list, or anything simple | nothing to gain (Figure 9) |
| All entries come first, then all are taken out | sort once | sorting is faster than n pops |
| All waits have the same length | a plain first-in-first-out queue | a new one is always the latest, so it's in order by itself |
| Few different ranks, such as 0 to 7 | one queue per rank | push and pop without any compare, and stable |
| Mostly timers that get canceled | [a timing wheel](#bw-26) | set and cancel cost the same for any number |
| Also "the next after X", or "all before noon" | a balanced search tree | it keeps the full order |
| Everything else: the earliest first, any number | **a heap in an array** | small, fast, already in your library |

The third row is used more than people think. A server that gives each request 30 s doesn't need a heap for them, and Node.js makes use of that: it keeps **one list per length of wait**, and a small heap with one entry per list.

Often several parts of a program run at the same time (**threads**) and want to use the same heap. That needs a **lock**, which lets only one of them in at a time, because every pop changes the top. Neither Python's `heapq` nor Java's `PriorityQueue` has one. Their thread-safe relatives are `queue.PriorityQueue` and `PriorityBlockingQueue`.

Now you can use a heap. But why does a push climb only about one row? How can a heap be built from a million entries without sorting, in less than two million compares? And what did it take until Python, Go and Kafka had their canceled timers under control?

Sources: [[3]](#r3)[[17]](#r17)

# Level 3: Under the hood
The same heap, seen by somebody who has to run it: in bytes, in memory lines, and with millions of entries. New words: a **line** is the piece in which memory travels to the processor. The **caches** L1, L2 and L3 are small, fast memories on the chip, and **DRAM** is the large, slow one beside it. A **thread** is one of several runs through the same program at the same time, and a **lock** lets only one of them in.

## Reference machines
| Parameter | Value | Origin |
|---|---|---|
| The Mac of the measurements | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | measured |
| Its memory | lines of 128 bytes, L1 128 KB and L2 12 MB for the fast cores | read with `sysctl` |
| REF-M, a server core | 3.7 GHz, lines of 64 bytes, L2 1 MiB, L3 32 MiB | set |
| L3 hit on REF-M | about 50 cycles = 13.5 ns | typ |
| DRAM on REF-M | about 100 ns | typ |
| Entries of 16 bytes in one line | 4 on REF-M, 8 on the Mac | calc |

<a id="uh-17"></a>
## `UH-17` Timers in Slow Motion
<!-- Under the Rule | Rows and compares | One timer comes in, one fires, one is canceled, step by step -->
This is Zenobia's morning once more, as a program sees it. Green comes in, yellow fires, red is canceled. The tree and the array are the same thing, drawn twice.

![Slow motion of a tree with seven places and the array below it. 30 enters at place 7 and climbs to place 1. 20 leaves, 245 fills the top and sinks to place 3. 160 gets a cross, and is thrown away when it reaches the top](./figures/timers.svg)

*Figure 11: Nothing ever moves except along one line. The canceled 160 costs nothing at 26 ms, and is still there at 45 ms.*

| Time | What happens | Array afterwards |
|---|---|---|
| 0 ms | seven timers wait, 20 is next | `20 50 35 245 75 160 45` |
| 12 ms | push 30 to place 7 | `20 50 35 245 75 160 45 30` |
| | 30 < 245: swap places 7 and 3 | `20 50 35 30 75 160 45 245` |
| | 30 < 50: swap places 3 and 1. 20 is above: stop | `20 30 35 50 75 160 45 245` |
| 20 ms | pop 20, the last one goes to the top | `245 30 35 50 75 160 45` |
| | children 30, 35: swap places 0 and 1 | `30 245 35 50 75 160 45` |
| | children 50, 75: swap places 1 and 3. No children: stop | `30 50 35 245 75 160 45` |
| 26 ms | cancel 160: mark it, nothing moves | `30 50 35 245 75 160✕ 45` |
| 30 ms | pop 30, 45 goes to the top and sinks past 35 | `35 50 45 245 75 160✕` |
| 35, 45, 50 ms | three more fire | `75 245 160✕` |
| 75 ms | 75 fires. 160✕ comes to the top and is thrown away | `245` |

The canceled timer leaves at 75 ms, and not at 160. It goes as soon as nothing live lies before it. Step 4 of [Build Your Own](#by-31) runs this morning and prints it.

<a id="uh-18"></a>
## `UH-18` Climb Height
<!-- Under the Rule |  | Why a random new entry climbs about one row, however large the heap is -->
Half of all places lie in the lowest row, and that's where the late cards hang. A new card with an average time belongs there too, so it needn't climb far. Counted over 131,071 pushes, while a heap grows from nothing:

![Bars that fall quickly: about 39 % of the new entries climb no row, 29 % one, 16 % two, 8 % three, and so on](./figures/climb.svg)

*Figure 12: From the second bar on, each one is about half as high as the one before it. Counted by climb.py.*

```text
$ python3 climb.py
one more entry for a heap that was built in one go
entries    rows above   climbs on average   by formula
      7            3                1.12         1.14
  1,023           10                1.61         1.60
  1,500           10                1.16         1.13
 65,535           16                1.64         1.61

...
```

**The reason.** To get past an entry, the new one has to be smaller than everything in that entry's subtree. The larger the subtree, the less likely that is. At the top it's exact: n entries and the new one are n + 1 candidates, and each has the same chance to be the smallest, 1 / (n + 1). Further down the chance is a bit better than 1 / (s + 1) for a subtree of s entries, because the smallest ones of all have already gathered above it. Still, the subtree doubles with each row, so the chance falls to about half.

**By hand, for seven entries built in one go.** The new one starts at place 7. Above it lie place 3 (1 entry), place 1 (3 entries) and the top (7 entries).

- It gets to the top if it's the smallest of 8: 1/8 = 0.125.
- It gets past place 1 if it's the smallest of all, or else smaller than the 3 there: 0.125 + 0.875 × 1/4 = 0.344.
- It gets past place 3 in the same way: 0.344 + 0.656 × 1/2 = 0.672.

The mean number of rows is the sum, 0.125 + 0.344 + 0.672 = **1.14**. That's the first line of the output. For large heaps the formula gives between 1.0, when the lowest row is nearly full, and 1.6, when it has just begun. That 1.6 is the number that's often quoted. (Porter and Simon published on this question in 1975.) Over a heap that grows push by push, the mean here was 1.28.

**Where the mean misleads.**

- **All waits of the same length**: each new timer is later than all others and climbs 0 rows. That's the best case, and the most common one in servers.
- **Every new one is earlier than all others**: it climbs all the way each time. A stack of undo steps, ranked by "newest first", does that.
- **The pop has no such luck.** The entry from the end came from the lowest row and goes back there: 0.26 rows above it on average, out of 16.

Sources: [[25]](#r25)

<a id="uh-19"></a>
## `UH-19` Building in One Go
<!-- Under the Rule |  | Why a heap from a million mixed entries costs less than two million compares -->
Zenobia comes back from a holiday, and 31 cards lie on the table. She could hang them one by one. Instead she puts them into the holes as they come, and repairs the rack **from the bottom up**: first the small racks of three at the bottom, then those of seven, at last the whole. At each place the card sinks to where it belongs.

The bottom row is half of the rack, and there nobody can sink. The row above can sink by one, and only a single card can sink all the way.

![31 places in five rows. The 16 in the lowest row carry a 0, the 8 above them a 1, then 2, 3 and 4. The sums on the right add up to 26](./figures/build.svg)

*Figure 13: Many entries with little to do, and few with much. For 31 entries that's at most 26 swaps.*

**The sum.** For n entries, about n/4 can sink one row, n/8 two, n/16 three and so on:

n × (1/4 + 2/8 + 3/16 + 4/32 + ...)

Write 2/8 as 1/8 + 1/8, and 3/16 as 1/16 + 1/16 + 1/16, and collect the first of each: 1/4 + 1/8 + 1/16 + ... = 1/2. The second of each: 1/8 + 1/16 + ... = 1/4. The third: 1/8. Together 1/2 + 1/4 + 1/8 + ... = **1**. So there are at most n swaps, and with two compares each, at most 2n compares.

**One by one** it's the other way round: the crowded lowest row has the *longest* way up. If every entry is earlier than all before it, nearly half of a million entries climb 19 rows each.

```text
$ python3 step3.py
compares per item     in one go   one by one
    31 mixed              1.29         1.52
    31 latest first       1.68         3.16
 1,023 mixed              1.89         2.28
 1,023 latest first       1.98         8.01
65,535 mixed              1.88         2.29
65,535 latest first       2.00        14.00
```

In the last line, 14.00 is exactly the sum over all rows: (0 × 1 + 1 × 2 + 2 × 4 + ... + 15 × 32,768) / 65,535. Look at the mixed lines too: there both ways are linear, and one go saves about a fifth. The difference is a guarantee more than a speed-up, and a habit that costs nothing: `heapify(list)` instead of a loop with `heappush`.

Java's source credits this way of building to Robert Floyd, 1964. J. W. J. Williams had published his heapsort some months before.

Sources: [[2]](#r2)[[3]](#r3)[[22]](#r22)[[23]](#r23)

<a id="uh-20"></a>
## `UH-20` The Moving Hole
<!-- Under the Rule |  | What fast libraries change in the textbook's loop, and what each change is worth -->
Zenobia doesn't really swap two cards at each step. She keeps the sinking card in her hand, pushes the others up into the hole, and hangs hers at the end. Libraries do the same, and more:

1. **A hole instead of a swap.** One write per row and not two. Python, Java and Go's timers do this.
2. **To the bottom first.** The sinking entry nearly always goes all the way down, so don't ask at each row whether it may stop. Let the smaller child move up until the hole is in the lowest row, put the entry there, and let it climb the little bit that it's too deep. That's one compare per row instead of two. Python and the C++ library on this Mac do it. The comment in Python's source gives the numbers for 1,000 pops from 1,000 mixed entries: 14,996 compares became 8,680.
3. **No branch.** Which child is smaller can't be predicted, it's a coin toss. If the processor guesses wrong, it throws away the work of about a dozen cycles. Compiled code can calculate the index instead of jumping: `child += a[child + 1] < a[child]`.

What are they worth? One pop and one push with two children per entry, in ns. `swap` is the textbook's loop, `hole` is change 1, `jumps` is the same with a real branch for each child, and `bottom` is change 2. All but `jumps` choose the child without a branch:

```text
$ python3 arity.py
...
two children  swap     hole    jumps   bottom
      4096       46       40       73       40
   4194304      482      314      276      325
middle round of a cell at most 1.2 times its fastest
```

A gap of less than a third can come from the state of the computer and not from the heap, so only larger ones count here.

- **The hole** saves writes. With 4 million entries that's 314 ns against 482. **To the bottom first** gains nothing that counts: comparing two whole numbers costs almost nothing, so there's nothing to save.
- **4,096 entries**, everything in the L1 cache: the real branch (`jumps`) costs 73 ns against 40 ns without it. That's the price of the wrong guesses.
- **4 million entries**, 64 MB: here the version with the branch isn't slower any more. A likely reason, not proven here: a processor that guesses doesn't wait for the memory. It already loads the children of the child that it bet on, and is right half of the time. A calculated index has to wait for both children first.

The rule "branches are bad" is true for a heap that fits into the cache. Change number 2 is for expensive compares, such as those of strings or of Python objects. There its saved compares count. That wasn't measured here.

Sources: [[2]](#r2)[[3]](#r3)[[5]](#r5)[[13]](#r13)

<a id="me-21"></a>
## `ME-21` Entries as Bytes
<!-- Memory | Lines and rows | The seven timers byte by byte, and which children lie on the same memory line -->
Seven cards side by side, 16 bytes each: 8 for the time, 8 for the number of the timer. This is all that a heap is in memory:

```text
$ python3 lines.py
0000  14 00 00 00 00 00 00 00  01 00 00 00 00 00 00 00   place 0: time 20
0010  32 00 00 00 00 00 00 00  02 00 00 00 00 00 00 00   place 1: time 50
0020  23 00 00 00 00 00 00 00  03 00 00 00 00 00 00 00   place 2: time 35
0030  f5 00 00 00 00 00 00 00  04 00 00 00 00 00 00 00   place 3: time 245
0040  4b 00 00 00 00 00 00 00  05 00 00 00 00 00 00 00   place 4: time 75
0050  a0 00 00 00 00 00 00 00  06 00 00 00 00 00 00 00   place 5: time 160
0060  2d 00 00 00 00 00 00 00  07 00 00 00 00 00 00 00   place 6: time 45
...
```

The numbers are hexadecimal (each digit counts to 16) and begin with the smallest byte. So `f5` is 15 × 16 + 5 = 245. In the left column stands the distance from the start: place 3 begins at `0x30` = 48 = 3 × 16. No pointers, no lengths, no gaps.

**Why the key lies in the entry.** Go's heap held only pointers to its timers up to version 1.22. Nearly every compare then had to follow one, to any place in memory, just to read a time. Since 1.23 its entries are these 16 bytes:

```go
type timerWhen struct {
	timer *timer
	when  int64
}
```

**Lines.** Memory comes in lines of 64 bytes, or 128 on this Mac. To choose the smaller child, a pop needs all children of one entry. If they lie on the same line, that's one trip to the memory. But the top sits at place 0, and that shifts all families by one:

![Three rows of twelve entries, cut by black bars after every four. With two children, the pairs 3-4 and 7-8 are cut apart. With four children, every family is cut. With three empty places in front, no family is cut](./figures/lines.svg)

*Figure 14: Three empty places at the front, 48 bytes in all, and each family of four has a line for itself.*

```text
$ python3 lines.py
...
children   64-byte lines: array at 0   moved     128-byte lines: array at 0   moved
       2                        1.5     1.0                            1.2     1.0
       4                        2.0     1.0                            1.5     1.0
       8                        3.0     2.0                            2.0     1.0
```

The numbers are mean lines per family. `moved` means that the array starts d − 1 entries into a line, so that place 1 begins a new one. Few libraries bother: whoever takes a list or a `vector` gets whatever place the memory manager chose.

Sources: [[13]](#r13)

<a id="me-22"></a>
## `ME-22` Four Children
<!-- Memory |  | Half the rows for more compares, and from which size on that pays -->
What if four cards hung below each hole, and not two? The rack would have half as many rows. A card climbs in half the steps. But a sinking one has to look at four cards per row to find the earliest.

| Children per entry | Children of place i | Rows for 1,000,000 | Compares per pop, at most |
|---:|---|---:|---:|
| 2 | 2i + 1, 2i + 2 | 20 | 19 × 2 = 38 |
| 4 | 4i + 1 to 4i + 4 | 11 | 10 × 4 = 40 |
| 8 | 8i + 1 to 8i + 8 | 8 | 7 × 8 = 56 |

So four children cost almost the same number of compares and half the trips. If compares are what's expensive, nothing is gained. If the trips are, a lot is.

![Three curves over the number of entries, from a thousand to 16 million. In small heaps eight children are the slowest. At 16 million entries two are the slowest](./figures/arity.svg)

*Figure 15: While the heap fits into the L2 cache, more children don't help, and eight are the slowest. At 16 million entries, both four and eight beat two. Fastest of 21 short rounds in turns, measured by arity.py.*

With 16,777,216 entries, a pop and a push took 518 ns with two children, 339 with four and 348 with eight. With 4,096 entries it was 56, 69 and 86. Between two and four, no gap in the small heaps is large enough to count.

The program gives its own arrays the shift of the last topic: they start 7 entries into a line of 128 bytes, so that place 1 begins a new one. An array without it may be slower. `priority_queue` has no shift.

**By hand, on the server REF-M with 16,777,216 entries** (256 MiB). Its L3 cache holds 32 MiB = 2,097,152 entries, which are the upper 21 rows of two. A pop to the bottom passes three more rows, and each is a trip to DRAM: 3 × 100 = 300 ns. With four children, the L3 holds 11 full rows and a bit of the next. Two rows are left: 200 ns. The upper rows cost far less, about 13.5 ns each from L3. That's calculated, not measured.

**Who uses four**: Go's timers, at least since version 1.9. **Who uses two**: Python, Java, C++, Go's `container/heap`. Their compares are often calls of your function, and they don't know how large your entries are.

A study of 2014 by Larkin, Sen and Tarjan compared many kinds. For pushing 4 million random numbers and then popping them all, the simple heap with 4 children was the fastest, 8 needed 1.05 times as long, and 2 needed 1.59 times.

Sources: [[4]](#r4)[[10]](#r10)[[13]](#r13)[[21]](#r21)

<a id="ce-23"></a>
## `CE-23` Index Tables & Decrease-Key
<!-- Changing Entries | Marks and tables | How to change a key in the middle, and why route planners often don't -->
A route planner has found a crossing that's 12 minutes away. Then it finds a shorter way to it, 9 minutes. Its entry lies somewhere in the heap and has to move up. This operation, making the key of an entry smaller, is called **decrease-key**.

With a table `place[name] → index` it's easy: look up the index, write the new key, climb. What it costs is hidden in the word *every*: at each move of a pop or push, one more line has to be written, to a place that has nothing to do with the heap's own lines. For a pop of 20 rows that's up to 20 extra writes all over the memory.

The lazy way needs no table. Push the crossing a second time with 9, and when the 12 comes up later, see that the crossing is done, and forget it. The heap gets larger: up to one entry for each road instead of one for each crossing. But log₂ hardly notices. Ten times as many entries are 3.3 rows more.

Which is better depends on how often keys get smaller. On the road map of the whole USA, the study of 2014 counted **14 pushes for each decrease-key**, and a heap that never held more than 4,200 entries. There, the time for simple arrays with a table was:

| Heap | Time, best = 1 |
|---|---:|
| 4 children, in an array | 1.00 |
| 8 children, in an array | 1.07 |
| 2 children, in an array | 1.17 |
| Pairing heap | 1.68 |
| Fibonacci heap | 3.15 |

In some of the artificial tests of the same study the pairing heap wins. Look at your own ratio first.

**The most common mistake with a table** is to update it in one of the loops and not in the other. In [Build Your Own](#by-31), one single line writes into the heap, and it writes the table as well.

Sources: [[21]](#r21)

<a id="ce-24"></a>
## `CE-24` Canceled Timers
<!-- Changing Entries |  | A server with 50 open requests and 30,000 timers in its heap -->
Zenobia's list of canceled pots works because few are canceled. In a server it's the other way round: **nearly all timers are canceled**, since nearly all answers come in time.

Take the server of the reference table. 1,000 requests a second, each done after 50 ms. So 1,000 × 0.05 = 50 are open at any moment. Each one sets a timer of 30 s and cancels it 50 ms later. If the marked entries stay until they reach the top, each stays for 30 s: 1,000 × 30 = **30,000 entries, of which 50 are alive**.

![One curve rises in a straight line to 30,000 entries within 30 seconds and stays there. A second one lies flat at 102](./figures/canceled.svg)

*Figure 16: The heap isn't leaking without end. It holds what 30 seconds bring in, and that's 600 times what's needed. Computed by canceled.py.*

**A trap in this calculation**: without the heartbeat, a second timer that fires every second, the same program would stay at 51 entries. The oldest canceled timer is then always on top, and is thrown away at once. **One live timer in front of them** is enough to keep all of them in.

For 100,000 requests a second it's 3,000,000 entries, 48 MB for 16-byte entries. In a language with objects each entry also holds on to its object, and with it perhaps the request and its data.

**The cure: count and clean.** Count the marked ones. If they're more than half, copy the live ones into a new array and build the heap in one go. That's linear work, but it only happens after as many cancels as half the heap has entries. So each cancel pays for at most two entries looked at, one of them copied, and two compares to build the heap, whatever the size. In the run the heap never got above 102.

**Where the cure loses**: the one cancel that starts the cleaning waits for all of it. With 3 million entries that's a pause that users notice. Cleaning often keeps the heap, and so the pause, small.

Sources: [[6]](#r6)

<a id="ce-25"></a>
## `CE-25` Changed in Place
<!-- Changing Entries |  | The error that nobody reports: a timer that fires hours too late -->
Tibor wrote 10:40 on the blue card and left it under 10:50. In a program it's one line, and it looks harmless: `timer.time = 40`.

```text
$ python3 break_change.py
the rule breaks at place 3
yellow  wanted  20, comes at  20
brown   wanted  35, comes at  35
gray    wanted  45, comes at  45
orange  wanted  50, comes at  50
blue    wanted  40, comes at  50   10 LATE
violet  wanted  75, comes at  75
red     wanted 160, comes at 160
```

No exception, no wrong count, nothing in a log. The entry is hidden behind its parent, and usually comes out only after it. **It can be as late as the latest entry above it.** With seven cards that's ten minutes. In a large heap, some entries lie far in the future. Take 1,000 timers spread over a day, and change one of them, anywhere, to "in 5 seconds":

```text
$ python3 break_change.py many
2,000 trials: on time 5, half of them more than 4.5 h late, one in ten more than 10.3 h, the worst 18.0 h
exactly as late as the latest entry above it: 1,591 of 2,000, earlier: 409
```

About one in five gets out earlier, by luck: the heap shrinks until the changed entry is its last one, and then a pop carries it to the top.

Four things make this error hard to find:

- **It hits rarely.** If the changed entry is on top, or its parent is earlier, everything is right.
- **A change to a later time** breaks the rule too. Then the entry fires at its new time or comes up early, and hides the earlier ones below it.
- **It heals itself.** When the entry has come out, the heap is in order again. Whoever looks afterwards finds nothing.
- **The usual cause isn't a line like that one**, but an object that's shared: the heap compares by `job.priority`, and another part of the program sets `job.priority`.

What helps: put a **copy** of the key into the entry, one that nobody else can reach. Then change only through the heap. In tests, check the rule after every step: `heap[i] >= heap[(i - 1) // 2]` for all i from 1. That's linear, so it's too slow for real operation. Go's runtime has the same check behind a constant that's switched off.

Sources: [[13]](#r13)

<a id="bw-26"></a>
## `BW-26` Timing Wheels
<!-- Beyond the Heap | Other shapes | Setting and canceling timers at a cost that doesn't grow -->
Do you know the timer switch for a lamp? Around its dial stands a ring of small pins, each for a few minutes of the day. To switch the lamp on at six, push the pins from six on. The dial turns, and when a pin passes the mark, the lamp goes on. Nobody sorts anything, and nobody compares anything.

![A plug-in timer switch from the front and from the side. Around the 24-hour dial stands a ring of small black pins. A few stand out from the others](./figures/timer-switch.jpg)

*Figure 17: Each pin is a stretch of time with a place of its own. The dial turns past them, whether they're set or not. Photo: Pittigrilli, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Plug-in_timer_switch_model_DIEHL_timer-T.jpg). Scaled down.*

A **timing wheel** is this dial in an array: one slot per millisecond, and in each slot a list of timers. George Varghese and Tony Lauck described it in 1987.

![A ring with eight slots. The hand stands at 2, slot 3 holds a list of three timers. Text beside it explains the second wheel with slots of 8 ms](./figures/wheel.svg)

*Figure 18: To set a timer, calculate its slot and put it into the list there. To cancel it, take it out of its list. Neither depends on how many there are.*

What does it cost? **The exact order.** A wheel knows what's due in this millisecond, not what's first within it. And it has to deal with timers that lie beyond its last slot, for which there are coarser wheels.

Linux uses both kinds, for two kinds of timers:

- **Time limits** go into a wheel. Its source gives the reason: most of them are canceled before they fire, and if one does fire, something is wrong anyway, so a small delay doesn't matter. With 1,000 ticks a second, a timer up to 63 ms ahead has slots of 1 ms. One of 30 s lies in slots of 512 ms, so it can fire up to half a second late.
- **Exact alarms** go into a balanced search tree, ordered by time.

What programs use for their timers:

| Program | Structure | Canceling |
|---|---|---|
| Python `asyncio` | heap in an array, 2 children | mark, clean up above half |
| Go runtime | one heap per processor slot, 4 children | mark, clean up above a quarter |
| Node.js | a list per length of wait, and a heap of these lists | out of the list at once |
| libuv (the loop under Node.js) | heap with 2 children, linked by pointers | out of the heap at once |
| Kafka | wheels, and a heap of their filled slots | out of the list at once |
| Linux, time limits | wheels of 64 slots each | out of the list at once |
| Linux, exact alarms | red-black tree | out of the tree at once |

libuv's heap shows that the array isn't part of the idea. Its entries sit inside other objects with three pointers each, and so nothing ever has to be copied or allocated.

Sources: [[6]](#r6)[[13]](#r13)[[15]](#r15)[[16]](#r16)[[17]](#r17)[[18]](#r18)[[19]](#r19)[[20]](#r20)

<a id="bw-27"></a>
## `BW-27` Other Heaps
<!-- Beyond the Heap |  | Fibonacci, pairing and mergeable heaps, and when an array isn't enough -->
Two dyers' yards join. How do two racks become one? With arrays: hang all cards of both anew, in one go. That's linear, and it's the one thing that an array heap does badly. Other heaps consist of linked pieces and can be joined at one place.

| Heap | Push | Pop | Decrease-key | Join two | In practice |
|---|---|---|---|---|---|
| **Array, 2 children** | log n, about 1 row on average | log n | log n, with a table | n | the standard |
| **Array, 4 children** | log n, half the rows | log n | log n, with a table | n | large heaps, timers |
| **Binomial** | log n | log n | log n | log n | mostly in textbooks |
| **Fibonacci** | 1 | log n (*) | 1 (*) | 1 | slower in most measurements |
| **Pairing** | 1 | log n (*) | small, the exact cost is an open question | 1 | when joins or decrease-keys dominate |

(*) means on average over a long run of operations. A single one can cost much more. "1" means that the cost doesn't grow with n.

The Fibonacci heap of Fredman and Tarjan made Dijkstra's algorithm faster on paper. But each of its entries carries several pointers and is a memory trip of its own. The [road map](#ce-23) shows the price. The authors of that study write that the recent work on such heaps "does not seem to have yielded obvious practical benefits".

Sources: [[21]](#r21)[[26]](#r26)

<a id="rc-28"></a>
## `RC-28` Python's Event Loop, 2014
<!-- Real Cases | What really happened | 20,000 canceled timers behind a single live one -->
**What people saw.** On 20 September 2014, Joshua Moore-Oliva reported that a program with Python's new [event loop](../../../low-level-design/execution-models/event-loop/README.md), `asyncio`, used more and more memory. The example had never more than two live timers and two running tasks. Still, its memory grew "practically unbounded for an hour".

**What happened inside.** The loop kept its timers in a heap, an array handled by `heapq`. The function `wait_for(task, timeout)` set one and canceled it when the task was done. Canceling only marked the entry. It left the heap when it came to the top, and it couldn't come to the top while a live timer lay before it.

![A row of timers. The first is live and fires in 30 minutes, all others are canceled and would fire in an hour. An arrow says that the loop looks only at the first](./figures/asyncio.svg)

*Figure 19: The state that the report describes, with the numbers of the program below: one live timer is enough to hold all dead ones.*

**The cause** wasn't a wrong line, but an assumption. Guido van Rossum answered within an hour that this was indeed a problem, and that he had never expected so many events of which the majority is canceled. The reporter wrote that some of their programs had upwards of 50,000 to 100,000 scheduled events.

**What was changed.** Three ways lay on the table: search and remove at each cancel, a balanced tree, or count and clean. The third was built. The change went in on 25 September, five days after the report, and came out with Python 3.4.3. It's still there in 3.15:

```python
_MIN_SCHEDULED_TIMER_HANDLES = 100
_MIN_CANCELLED_TIMER_HANDLES_FRACTION = 0.5
```

The loop itself shows what this is worth. 20,000 waits with a time limit of an hour, one after the other, and one live timer in front of them. The second line switches the clean-up off by setting its first constant to a huge number:

```text
$ python3 asyncio_timers.py
Python 3.15.3
with the clean-up of 2014  at most    100 entries,  0.0 MB more at the end
clean-up switched off      at most 20,001 entries,  4.3 MB more at the end
```

**In the yard**: twenty thousand red cards hang in the rack, all on Zenobia's list, and none comes to the top because one pot that still cooks hangs above them.

Sources: [[6]](#r6)[[7]](#r7)[[8]](#r8)

<a id="rc-29"></a>
## `RC-29` Go's Timers, 2016 to 2024
<!-- Real Cases |  | A million connections, one heap, and the lock that all cores waited for -->
**What people saw.** In April 2016 a user of Go reported an HTTP server with more than a million open connections on 32 cores. Each connection had a time limit for reading and one for writing. More cores didn't make it faster. At the top of the profile stood `addtimer` and `deltimer`, the functions that set and cancel a timer.

**What happened inside.** The whole program had **one** heap of timers with **one** lock. Every request on every core had to go through it. A Go developer read the numbers and answered that the main problem was the lock: the climbing and sinking itself took only about 3 % of the time.

![Three pictures. Up to Go 1.9, four cores lead to one heap. From 1.10 to 1.13 there are 64 heaps. Since 1.14 each P of the scheduler has a heap of its own](./figures/go-timers.svg)

*Figure 20: The heap stayed, with four children. What changed was how many there are, and who looks at them.*

**What was changed**, in three steps:

| Version | Heaps | Canceling |
|---|---|---|
| 1.9 | one, with a lock and a goroutine of its own that sleeps until the next timer | out of the heap at once |
| 1.10 | 64, each with a lock and a goroutine | out of the heap at once |
| 1.14 (2020) | one per **P**, the place on which the scheduler runs goroutines. The scheduler checks it itself | mark, and clean up if more than a quarter is marked |
| 1.23 (2024) | the same, with the time inside the entry | the same |

(A **goroutine** is Go's light kind of thread.) The reporter tested the step to many heaps in January 2017, before its release, and wrote that it solved the problem for them. The notes for 1.14 promise "less lock contention and fewer context switches".

Why does 1.14 only mark? The heap now belongs to one P, and a timer is often stopped by a goroutine on another. That one may put a mark on the timer, but it doesn't have to dig in a foreign heap.

Version 1.23 also closed an old trap: a timer that the program had forgotten, but not stopped, used to stay in memory until it fired. Now it can be collected at once, in programs whose `go.mod` file says Go 1.23.0 or later. Older ones keep the old behavior, even with a newer Go.

**The lesson**: the heap was the obvious suspect, and it took 3 %. If a structure is shared, look at the lock first ([Lock Contention](../../../low-level-design/concurrency-challenges/lock-contention/README.md)).

**In the yard**: thirty-two dyers stand in line in front of one rack. The cure wasn't a better rack, but one for each of them.

Sources: [[9]](#r9)[[10]](#r10)[[11]](#r11)[[12]](#r12)[[13]](#r13)[[14]](#r14)

<a id="rc-30"></a>
## `RC-30` Kafka's Purgatory, 2015
<!-- Real Cases |  | Why a message system moved its waiting requests from a heap into wheels -->
**What people saw.** Kafka passes messages between programs. Many requests can't be answered at once: "tell me when there's something new", or "tell me when all copies are written". They wait in a place that the developers call the purgatory, often tens of thousands of them. Each has a time limit. Confluent, the company behind Kafka, described in October 2015 what went wrong with it: if the clean-up didn't keep up, the server could run out of memory. If it was set to clean up more often, it paid with a lot of processor time.

**What happened inside.** The time limits lay in a `DelayQueue`, which is a Java heap with a lock. Such a queue has no quick way to take something out of its middle, so a request that was done stayed in it. A separate thread, the "reaper", went through **everything** to find the finished ones whenever the number of requests passed a limit. But that number counted waiting requests too. With many truly waiting requests, it searched again and again and found little.

**What was changed.** The time limits moved into timing wheels: the first with 20 slots of 1 ms, the next with 20 slots of 20 ms, then 400 ms, and so on. A request knows its place in the list of its slot, so it's taken out as soon as it's done. A time limit of 30 s lies in the fourth wheel, whose slots are 20 × 20 × 20 = 8,000 ms wide, and moves to finer wheels as it comes closer.

And the heap? It's still there, for the question that wheels answer badly: when does the *next* slot that isn't empty come up? Kafka puts the **filled slots** into a `DelayQueue`, instead of the requests. There are at most 20 of these per wheel.

![Left, a heap in which most requests are done and still lie inside. Right, three wheels with slots of 1, 20 and 400 ms, each slot a list of requests, and a note that the heap holds only the filled slots](./figures/kafka.svg)

*Figure 21: What fills the heap changed: before, finished requests lay in it too, now it holds one entry per filled slot.*

**What it brought**, in Confluent's own test of this part alone, with little memory (200 MB) and time limits of 200 ms:

| | Heap, old | Wheels, new |
|---|---:|---:|
| Few requests run into the limit | full at about 40,000 a second | no limit seen in the test |
| Many run into the limit | full at about 25,000 a second | full at about 105,000 a second |

It's the maker's own measurement, and it had fake requests that did nothing. The code of version 4.1 still sets 1 ms and 20 slots.

**In the yard**: Tibor went through all cards again and again to look for canceled ones. Now there are boxes for "this minute" and "this hour", and Zenobia's rack holds one card per box.

Sources: [[15]](#r15)[[24]](#r24)

# Build your own
You need Python 3.9 or later and nothing else. Make a folder, and save each of the five programs in it (whole files lie in this page's folder [build](./build)) under the name that stands behind the `$ python3`: `step1.py`, `step2.py` and so on, in this order, since the later ones use the earlier ones. Open a terminal in that folder and type the command without the `$`.

<a id="by-31"></a>
## `BY-31` A Heap in Five Steps
<!-- Build Your Own | Type it yourself | From two loops to a timer queue that cancels, and a heap that knows its places -->
**Step 1: push and pop.** Two loops, and nothing else. A push climbs, a pop lets the last one sink.

```python
# A heap in a plain list: the earliest is always at place 0. Run: python3 step1.py
def push(heap, item):
    heap.append(item)                                      # the first free place
    i = len(heap) - 1
    while i > 0 and heap[i] < heap[(i - 1) // 2]:          # earlier than the one above?
        heap[i], heap[(i - 1) // 2] = heap[(i - 1) // 2], heap[i]
        i = (i - 1) // 2

def sink(heap, i):
    while True:
        child = 2 * i + 1                                  # the left one of the two below
        if child + 1 < len(heap) and heap[child + 1] < heap[child]:
            child += 1                                     # the right one is earlier
        if child >= len(heap) or not heap[child] < heap[i]:
            return
        heap[i], heap[child] = heap[child], heap[i]
        i = child

def pop(heap):
    first, last = heap[0], heap.pop()                      # an empty heap: IndexError
    if heap:
        heap[0] = last                                     # the last one fills the hole at the top
        sink(heap, 0)
    return first

if __name__ == "__main__":
    yard = [20, 50, 35, 245, 75, 160, 45]
    push(yard, 30)
    print("after push 30:", yard)
    print("pop gives", pop(yard), "  left:", yard)
    print("all the others:", [pop(yard) for _ in range(len(yard))])
```

```text
$ python3 step1.py
after push 30: [20, 30, 35, 50, 75, 160, 45, 245]
pop gives 20   left: [30, 50, 35, 245, 75, 160, 45]
all the others: [30, 35, 45, 50, 75, 160, 245]
```

Look at the middle line: 30 is at the front, and the rest isn't sorted. The last line pops one after the other, and there's the order.

**Step 2: two judges.** Is it right? One function checks the rule at every place. The other plays 300 rounds with random pushes and pops against something that's too simple to be wrong: a sorted list. One round in three uses only six different numbers, because equal keys are where heaps break.

```python
# Two judges: one checks the rule, the other compares with a sorted list. Run: python3 step2.py
import bisect, random
from step1 import push, pop

def broken_at(heap):
    """The first place whose item is earlier than the one above it, or None."""
    return next((i for i in range(1, len(heap)) if heap[i] < heap[(i - 1) // 2]), None)

def compare(rounds, steps, seed):
    """Random pushes and pops on a heap and on a sorted list. Both must give the same answers."""
    rng, longest = random.Random(seed), 0
    for _ in range(rounds):
        heap, line = [], []
        few = rng.choice([3, 50, 10**9])                   # with 3 different values, nearly all are equal
        for _ in range(steps):
            if line and rng.random() < 0.45:
                assert pop(heap) == line.pop(0)
            else:
                x = rng.randrange(-few, few)
                push(heap, x)
                bisect.insort(line, x)
            assert broken_at(heap) is None and len(heap) == len(line)
            longest = max(longest, len(heap))
        assert [pop(heap) for _ in line] == line           # and empty both at the end
    return longest

if __name__ == "__main__":
    print("300 rounds of 400 steps: the same answers. Longest heap:", compare(300, 400, seed=22))
    print("the rule in [20, 50, 35, 245, 75, 160, 45] breaks at:", broken_at([20, 50, 35, 245, 75, 160, 45]))
    print("the rule in [20, 50, 35, 40, 75, 160, 45] breaks at:", broken_at([20, 50, 35, 40, 75, 160, 45]))
```

```text
$ python3 step2.py
300 rounds of 400 steps: the same answers. Longest heap: 112
the rule in [20, 50, 35, 245, 75, 160, 45] breaks at: None
the rule in [20, 50, 35, 40, 75, 160, 45] breaks at: 3
```

It's this test that this page's heap has passed: 120,000 random steps, and after each one the rule was checked and each answer compared. The third line is Tibor's rack. It breaks at place 3, where 40 lies under 50.

**Step 3: build in one go.** Three lines, from the last parent back to the top. The rest of the [file](./build/step3.py) counts compares, with a kind of number that notes each time it's asked, and tries both ways.

```python
# A heap out of a finished pile, from the bottom up. Run: python3 step3.py
import random
from step1 import push, sink
from step2 import broken_at

def build(items):
    for i in range(len(items) // 2 - 1, -1, -1):           # the last one that has something below it, then backwards
        sink(items, i)
```

Its output stands in [Building in One Go](#uh-19): never more than 2 compares per item.

**Step 4: a timer queue.** Each entry gets a number, for the order of equal times. Canceling puts a mark into it. If more than half are marked, the live ones move into a new heap.

```python
# Timers: equal times in order of arrival, and canceling. Run: python3 step4.py
import itertools
from step1 import push, pop
from step3 import build

GONE = object()                                            # stands in an entry that no longer counts

class Timers:
    def __init__(self, clean=True):
        self.heap, self.number, self.gone, self.clean = [], itertools.count(), 0, clean

    def add(self, time, what):
        if time != time:                                   # NaN is neither earlier nor later than anything
            raise ValueError("a time that is not a number")
        entry = [time, next(self.number), what]            # the number decides between equal times
        push(self.heap, entry)
        return entry

    def cancel(self, entry):
        if entry[2] is GONE:                               # it has fired, or was canceled before
            return False
        entry[2], self.gone = GONE, self.gone + 1
        if self.clean and len(self.heap) > 100 and self.gone * 2 > len(self.heap):
            self.heap = [e for e in self.heap if e[2] is not GONE]
            build(self.heap)
            self.gone = 0
        return True

    def due(self, now):
        """The earliest live timer whose time has come, as (time, what), or None."""
        while self.heap and (self.heap[0][2] is GONE or self.heap[0][0] <= now):
            time, _, what = entry = pop(self.heap)
            if what is not GONE:
                entry[2] = GONE                            # a cancel that comes too late changes nothing
                return time, what
            self.gone -= 1
        return None
```

The last lines of the [file](./build/step4.py) try it out, with Zenobia's morning:

```text
$ python3 step4.py
three with the same time, heap alone:  A C B
three with the same time, with number: A B C
t =  20 ms  yellow fires, entries left: 7, of them canceled: 0
t =  26 ms  red is canceled: True
t =  30 ms  green fires, entries left: 6, of them canceled: 1
t =  35 ms  brown fires, entries left: 5, of them canceled: 1
t =  45 ms  gray fires, entries left: 4, of them canceled: 1
t =  50 ms  orange fires, entries left: 3, of them canceled: 1
t =  75 ms  violet fires, entries left: 2, of them canceled: 1
t = 245 ms  blue fires, entries left: 0, of them canceled: 0
canceling yellow now: False
```

Three details that cost others a night:

- `cancel` looks whether the timer has already fired, and says so with `False`. In a server, the answer and the time limit often come at the same moment.
- `due` marks a fired entry too. Otherwise a late cancel would be counted, and the counter of marked entries would be wrong for good.
- `add` refuses NaN. A single one would break the rule without a sound.

**Step 5: a heap that knows its places.** Now with any number of children, and with a table from name to place. Only `_put` writes into the heap, so the table can't be forgotten.

```python
# A heap that knows where everything lies: change and remove in the middle, any number of children. Run: python3 step5.py
import random

class IndexedHeap:
    def __init__(self, children=4):
        self.d, self.heap, self.place = children, [], {}   # heap: (time, name), place: name -> index

    def _put(self, i, entry):
        self.heap[i], self.place[entry[1]] = entry, i      # the only line that writes into the heap

    def _settle(self, i, entry):
        """Place i is a hole. Move it up or down until entry fits into it."""
        while i > 0 and entry[0] < self.heap[(i - 1) // self.d][0]:
            up = (i - 1) // self.d
            self._put(i, self.heap[up])
            i = up
        while self.d * i + 1 < len(self.heap):
            below = range(self.d * i + 1, min(self.d * i + self.d + 1, len(self.heap)))
            child = min(below, key=lambda c: self.heap[c][0])
            if not self.heap[child][0] < entry[0]:
                break
            self._put(i, self.heap[child])
            i = child
        self._put(i, entry)

    def set(self, name, time):
        """Add a name, or change its time."""
        if name not in self.place:
            self.heap.append(None)
            self.place[name] = len(self.heap) - 1
        self._settle(self.place[name], (time, name))

    def remove(self, name):
        i, last = self.place.pop(name), self.heap.pop()    # an unknown name: KeyError
        if last[1] != name:
            self._settle(i, last)                          # the last one can sink from here, or climb

    def pop(self):
        time, name = self.heap[0]
        self.remove(name)
        return time, name
```

The last lines of the [file](./build/step5.py) play it against a plain dictionary, with 2, 3, 4 and 8 children:

```text
$ python3 step5.py
2 children: 60,000 random steps agree with a plain dictionary
3 children: 60,000 random steps agree with a plain dictionary
4 children: 60,000 random steps agree with a plain dictionary
8 children: 60,000 random steps agree with a plain dictionary
blue moved to 40, red removed: (20, 'yellow') (35, 'brown') (40, 'blue') (45, 'gray') (50, 'orange') (75, 'violet')
```

`_settle` tries up and then down. At most one of the two does anything. After a removal nobody knows which one it will be.

<a id="by-32"></a>
## `BY-32` Break It
<!-- Build Your Own |  | Change a card in place, and see who finds it -->
Do what Tibor did, and change the time of an entry without moving it:

```python
# Tibor changes a card and leaves it hanging. Run: python3 break_change.py, then: python3 break_change.py many
import random, sys
from step1 import push, pop
from step2 import broken_at

def yard():
    heap = [[20, "yellow"], [50, "orange"], [35, "brown"], [245, "blue"], [75, "violet"], [160, "red"], [45, "gray"]]
    next(card for card in heap if card[1] == "blue")[0] = 40    # changed in place: no swap, no error
    print("the rule breaks at place", broken_at(heap))
    clock = 0
    while heap:
        time, name = pop(heap)
        clock = max(clock, time)                                # nobody can take a pot out in the past
        print(f"{name:7} wanted {time:3}, comes at {clock:3}" + (f"   {clock - time} LATE" if clock > time else ""))
```

Call `yard()` to see it. The second half of the [file](./build/break_change.py) does the same 2,000 times with a day full of timers: `python3 break_change.py many`.

You've seen its output in [Changed in Place](#ce-25): blue comes ten minutes late, and nobody complains. `broken_at` finds it before the first pop, at place 3.

Then try the cure. In step 5, the last lines make the same change with `yard.set("blue", 40)`, and blue comes out at 40, between brown and gray.

A second thing to break: take the clean-up out of the timer queue. `Timers(clean=False)` does it, and `canceled.py` runs the server of [Canceled Timers](#ce-24) both ways.

<a id="by-33"></a>
## `BY-33` Exercises
<!-- Build Your Own |  | Four tasks from two minutes to an evening, with answers that run -->
**1. Heap or not?** (2 minutes) Which of these lists follow the rule, and where do the others break it? `1 3 2 7 4 2 9`, `1 3 2 7 4 1 9`, `5 5 5 5`, `9 8 7`, the empty list, and `4`.

<details><summary>Answer</summary>

Only two of them break it. In the second list, the 1 at place 5 lies under the 2 at place 2. In `9 8 7`, already place 1 is wrong. Equal ones are fine, and so are zero or one entries. `broken_at` from step 2 says the same ([program](./build/answer1.py)):

```text
$ python3 answer1.py
[1, 3, 2, 7, 4, 2, 9] breaks at None
[1, 3, 2, 7, 4, 1, 9] breaks at 5
[5, 5, 5, 5] breaks at None
[9, 8, 7] breaks at 1
[] breaks at None
[4] breaks at None
```

</details>

**2. Replace the first.** (10 minutes) A timer that repeats is popped and pushed again at once. Write `replace(heap, item)`, which does both with a single sink, and test it against `pop` and `push`.

<details><summary>Answer</summary>

Write the new one over the top and let it sink. The heap keeps its size, and nothing has to climb. The two heaps may lie differently inside, but they give the same answers.

```python
def replace(heap, item):
    first = heap[0]                                        # an empty heap: IndexError
    heap[0] = item
    sink(heap, 0)
    return first
```

The [whole program](./build/answer2.py) tests it with random values:

```text
$ python3 answer2.py
20,000 times the same answer as pop and push. Left the same: True
```

Python calls this `heapreplace`. Its `heappushpop` does the two in the other order, push first: a new value that's smaller than all others comes straight back, and the heap stays as it was.

</details>

**3. All that are due.** (20 minutes) Find all entries up to x **without popping**, and without looking at the whole array. How many do you have to look at?

<details><summary>Answer</summary>

Start at the top. If an entry is larger than x, everything below it is too, so stop there. Otherwise take it, and look at both children. Each entry found leads to at most two more looks, so it's at most twice as many plus one, however large the heap is.

```python
def up_to(heap, x):
    found, looked, todo = [], 0, [0]
    while todo:
        i = todo.pop()
        if i < len(heap):
            looked += 1
            if heap[i] <= x:                               # if not, nothing below it can be
                found.append(heap[i])
                todo += [2 * i + 1, 2 * i + 2]
    return found, looked
```

The [whole program](./build/answer3.py) tests it with random values:

```text
$ python3 answer3.py
50 entries found, 101 of 100,000 looked at
```

</details>

**4. The median of the last 101.** (an evening) Now old values have to leave from the middle of a heap. Use step 5.

<details><summary>Answer</summary>

Two heaps with tables. The name of a value is its number in the stream, so the oldest one can be found and removed. The rest is balancing, as before.

```python
from step5 import IndexedHeap

class LastMedian:
    """The names are the numbers of the values. low holds -value, so that its largest is on top."""
    def __init__(self, size):
        self.size, self.count, self.low, self.high = size, 0, IndexedHeap(), IndexedHeap()

    def add(self, x):
        if self.count >= self.size:                        # the oldest one leaves, wherever it lies
            old = self.count - self.size
            (self.low if old in self.low.place else self.high).remove(old)
        if self.high.heap and x >= self.high.heap[0][0]:
            self.high.set(self.count, x)
        else:
            self.low.set(self.count, -x)
        self.count += 1
        while len(self.low.heap) > len(self.high.heap) + 1:
            x, name = self.low.pop()
            self.high.set(name, -x)
        while len(self.high.heap) > len(self.low.heap):
            x, name = self.high.pop()
            self.low.set(name, -x)
        low, high = -self.low.heap[0][0], self.high.heap[0][0] if self.high.heap else None
        return low if len(self.low.heap) > len(self.high.heap) else (low + high) / 2
```

The [whole program](./build/answer4.py) tests it with random values:

```text
$ python3 answer4.py
5,000 values, the median of the last 101 was always right: -11
```

</details>

The other programs of this page print its tables: `climb.py`, `streams.py`, `canceled.py`, `starve.py`, `lines.py`, `libraries.py`, `asyncio_timers.py`, `bench_python.py` and `arity.py`. The last one needs a C++ compiler, and `libraries.py` needs Java as well.

# Reference
Mistakes, formulas, words and sources, to look up later.

<a id="rf-34"></a>
## `RF-34` Common Mistakes
<!-- Reference | Look it up | What people get wrong about heaps, and why -->
| What people think | What's true |
|---|---|
| "A heap is sorted." | Only the first place is certain. Printing or looping over it gives the array, not the order. |
| "Building a heap costs n log n." | One by one in the worst order, yes. In one go it's at most 2n compares. |
| "In C++ I get the smallest." | You get the largest. Use `std::greater`. |
| "I'll just change the priority of the object." | The heap doesn't notice, and the entry comes out late or hides others. |
| "Canceled means gone." | With lazy deletion the entry stays in memory until it's on top or the queue is cleaned. |
| "Equal ranks come out in order." | Not without a number in the key. |
| "A heap finds any entry fast." | It finds one: the first. For all others it has to look through everything. |
| "Fibonacci heaps are the fastest, look at the table." | The table counts steps, not trips to the memory. On the USA road map they needed about three times as long. |
| "The heap is the bottleneck." | In Go it was the lock around it. |

<a id="rf-35"></a>
## `RF-35` Formulas
<!-- Reference |  | Places, rows, compares and memory at a glance -->
| Quantity | Formula | For 1,000,000 entries |
|---|---|---|
| Children of i, from 0, with d children | d·i + 1 to d·i + d | |
| Parent of i, from 0 | (i − 1) / d, rounded down | |
| Rows, 2 children | ⌊log₂ n⌋ + 1 | 20 |
| Compares of a push | at most ⌊log₂ n⌋, about 2.3 on average in mixed order | 19 |
| Compares of a pop | at most 2 × ⌊log₂ n⌋ | 38 |
| Swaps to build in one go | at most n − (number of ones in n written in binary) | 999,993 |
| Changes in a heap of the k best | about k × (1 + ln(n / k)), with the first k | k = 10: 125 |
| Entries held by lazy deletion | rate × time limit | 1,000/s × 30 s = 30,000 |
| Lateness after a change in place | up to the latest entry above it, minus the new time | |

⌊x⌋ means x rounded down.

<a id="rf-36"></a>
## `RF-36` Glossary
<!-- Reference |  | The words of this page in one line each -->
| Word | Meaning |
|---|---|
| **Binary heap** | A heap with two children per entry. |
| **d-ary heap** | A heap with d children per entry. |
| **Decrease-key** | Making the key of an entry smaller while it lies in the heap. |
| **Heap rule** | No entry is smaller than its parent (in a max-heap: no larger). |
| **Heapify** | Building a heap from an array in one go, from the bottom up. |
| **Lazy deletion** | Marking an entry, and removing it only when it comes to the top. |
| **Min-heap, max-heap** | The smallest or the largest lies on top. |
| **Priority queue** | What it does: give things in, take the most urgent one out. The heap is how. |
| **Sift-up, sift-down** | Climbing toward the top and sinking toward the bottom. Python's source calls them the other way round: its `_siftdown` moves an entry toward the top. |
| **Stable** | Equal keys come out in the order in which they came in. |
| **Starvation** | An entry never comes out because more urgent ones keep coming. |
| **Timing wheel** | An array with one list of timers for each stretch of time. |

The heap of this page has nothing to do with "the heap" from which programs get their memory. They only share the name.

<a id="rf-37"></a>
## `RF-37` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Python 3.15 documentation, "heapq" [link](https://docs.python.org/3.15/library/heapq.html) | `read` |
| <a id="r2"></a>2 | CPython 3.15.0, `Lib/heapq.py` [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Lib/heapq.py) | `read` |
| <a id="r3"></a>3 | OpenJDK 26, `java/util/PriorityQueue.java` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26+35/src/java.base/share/classes/java/util/PriorityQueue.java) | `read` |
| <a id="r4"></a>4 | Go 1.26, `container/heap/heap.go` [link](https://raw.githubusercontent.com/golang/go/go1.26.0/src/container/heap/heap.go) | `read` |
| <a id="r5"></a>5 | LLVM 21.1.0, libc++, `sift_down.h` [link](https://raw.githubusercontent.com/llvm/llvm-project/llvmorg-21.1.0/libcxx/include/__algorithm/sift_down.h) | `read` |
| <a id="r6"></a>6 | CPython 3.15.0, `Lib/asyncio/base_events.py` [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Lib/asyncio/base_events.py) | `read` |
| <a id="r7"></a>7 | Python tracker, issue 22448, "call_at/call_later with Timer cancellation can result in (practically) unbounded memory usage", 2014 [link](https://bugs.python.org/issue22448) | `read` |
| <a id="r8"></a>8 | Python 3.4 changelog, entry bpo-22448 [link](https://docs.python.org/3.4/whatsnew/changelog.html) | `read` |
| <a id="r9"></a>9 | Go issue 15133, "runtime: timer doesn't scale on multi-CPU systems with a lot of timers", 2016, with its discussion [link](https://github.com/golang/go/issues/15133) | `read` |
| <a id="r10"></a>10 | Go 1.9, `runtime/time.go` [link](https://raw.githubusercontent.com/golang/go/go1.9/src/runtime/time.go) | `read` |
| <a id="r11"></a>11 | Go 1.10, `runtime/time.go` [link](https://raw.githubusercontent.com/golang/go/go1.10/src/runtime/time.go) | `read` |
| <a id="r12"></a>12 | Go 1.14 release notes [link](https://raw.githubusercontent.com/golang/go/go1.14/doc/go1.14.html), and the clean-up in `runtime/proc.go` [link](https://raw.githubusercontent.com/golang/go/go1.14/src/runtime/proc.go) | `read` |
| <a id="r13"></a>13 | Go 1.26, `runtime/time.go` [link](https://raw.githubusercontent.com/golang/go/go1.26.0/src/runtime/time.go) | `read` |
| <a id="r14"></a>14 | Go 1.23 release notes [link](https://go.googlesource.com/website/+/821928b3a84aa6ec1bfe648cbfe1c27f556515a5/_content/doc/go1.23.md) | `read` |
| <a id="r15"></a>15 | Yasuhiro Matsuda, "Apache Kafka, Purgatory, and Hierarchical Timing Wheels", Confluent, 28 October 2015 [link](https://www.confluent.io/blog/apache-kafka-purgatory-hierarchical-timing-wheels/) | `read` |
| <a id="r16"></a>16 | Varghese, Lauck, "Hashed and Hierarchical Timing Wheels", SOSP 1987 [link](http://www.cs.columbia.edu/~nahum/w6998/papers/sosp87-timing-wheels.pdf) | `read` |
| <a id="r17"></a>17 | Node.js 26.0.0, `lib/internal/timers.js` and `priority_queue.js` [link](https://raw.githubusercontent.com/nodejs/node/v26.0.0/lib/internal/timers.js) | `read` |
| <a id="r18"></a>18 | libuv 1.52.0, `src/heap-inl.h` [link](https://raw.githubusercontent.com/libuv/libuv/v1.52.0/src/heap-inl.h) | `read` |
| <a id="r19"></a>19 | Linux 6.18, `kernel/time/timer.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/kernel/time/timer.c) | `read` |
| <a id="r20"></a>20 | Linux kernel documentation, "hrtimers" [link](https://docs.kernel.org/timers/hrtimers.html) | `read` |
| <a id="r21"></a>21 | Larkin, Sen, Tarjan, "A Back-to-Basics Empirical Study of Priority Queues", 2014, tables 2 and 3 [link](https://arxiv.org/abs/1403.0252) | `read` |
| <a id="r22"></a>22 | J. W. J. Williams, "Algorithm 232: Heapsort", Communications of the ACM, June 1964 | `lit` |
| <a id="r23"></a>23 | Robert W. Floyd, "Algorithm 245: Treesort 3", Communications of the ACM, December 1964 | `lit` |
| <a id="r24"></a>24 | Kafka 4.1.0, `SystemTimer.java` [link](https://raw.githubusercontent.com/apache/kafka/4.1.0/server-common/src/main/java/org/apache/kafka/server/util/timer/SystemTimer.java) | `read` |
| <a id="r25"></a>25 | Porter, Simon, "Random Insertion into a Priority Queue Structure", IEEE Transactions on Software Engineering, September 1975 | `lit` |
| <a id="r26"></a>26 | Fredman, Tarjan, "Fibonacci Heaps and Their Uses in Improved Network Optimization Algorithms", 1984 and 1987 | `lit` |
| <a id="r27"></a>27 | C++ working draft, "priority_queue" [link](https://eel.is/c++draft/priority.queue) | `read` |
