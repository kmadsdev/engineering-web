<!-- HP-04.44 | deep | L -->
# Dynamic Programming
`HP-04.44` [Data Structures & Algorithms](../../README.md) › Algorithms › Algorithm Paradigms · about 80 minutes

Some questions can only be answered by trying everything, and everything is far too much. Often, though, many different ways lead to the same situation, and then one thing helps: write down the best answer for the situation, and forget the ways. Databases plan their work like this, and good programs for books break their paragraphs into lines like this. After this page you can see whether a problem fits, say what belongs into the table, fill it and read the answer out of it, shrink it to one row, and find the mistake that gives wrong answers without any error message.

**Needs**: [Recursion](../recursion/README.md), from Level 2 on. **Leads to**: [Edit Distance](../../text-algorithms/edit-distance/README.md), [Removing Repeated Work](../../optimization/removing-repeated-work/README.md), [Space Reduction](../../optimization/space-reduction/README.md), [Query Planner & Statistics](../../../data-storage/query-performance/query-planner-statistics/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Eight in Change</a></td><td>Why taking the largest coin first can be wrong</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Strip on the Counter</a></td><td>How to answer thirty questions with one small thought, thirty times</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Reading Backwards</a></td><td>How the strip also says which coins to give, and Enno's lazy way of filling it</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">The Last Coin of 4</a></td><td>When the strip gives a wrong answer, although every number on it is right</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From the Strip to the Table</a></td><td>The same stall in a computer, its nine words, and where you met it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 27 minutes</td></tr>
    <!-- Problem Structure -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Problem Structure</h3>
    <h8>Does it fit?</h8></td>
    <td nowrap><code>PS-06</code></td><td><a href="#ps-06">Overlapping Subproblems</a></td><td>How the same question comes back again and again, and what a notebook saves</td></tr>
    <tr><td nowrap><code>PS-07</code></td><td><a href="#ps-07">Optimal Substructure</a></td><td>Why the best whole has to be made of best parts, and the smallest example where it isn't</td></tr>
    <tr><td nowrap><code>PS-08</code></td><td><a href="#ps-08">State Design</a></td><td>Three questions that find the state, and what one fact too few or too many costs</td></tr>
    <tr><td nowrap><code>PS-09</code></td><td><a href="#ps-09">Subproblem Graph</a></td><td>Why a table can be filled at all, and in which orders</td></tr>
    <!-- Tabulation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Tabulation</h3>
    <h8>Filling the table</h8></td>
    <td nowrap><code>TA-10</code></td><td><a href="#ta-10">Top-Down vs Bottom-Up</a></td><td>When Enno's notebook is better than Perla's strip, and where it breaks</td></tr>
    <tr><td nowrap><code>TA-11</code></td><td><a href="#ta-11">0/1 Knapsack</a></td><td>The table with two directions: which things may come along, and how much they weigh</td></tr>
    <tr><td nowrap><code>TA-12</code></td><td><a href="#ta-12">Reconstruction</a></td><td>From the best number to the choices behind it, and what to do about ties</td></tr>
    <tr><td nowrap><code>TA-13</code></td><td><a href="#ta-13">Pseudo-Polynomial Time</a></td><td>Why a limit of 10,000 is easy and one of 10 billion hopeless, with the same hundred things</td></tr>
    <!-- Classic Tables -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Classic Tables</h3>
    <h8>Four shapes of state</h8></td>
    <td nowrap><code>CD-14</code></td><td><a href="#cd-14">Two Words in a Grid</a></td><td>How many letters have to change to turn one word into another</td></tr>
    <tr><td nowrap><code>CD-15</code></td><td><a href="#cd-15">Longest Increasing Subsequence</a></td><td>From n² to n log n, with a row of best endings that isn't an answer itself</td></tr>
    <tr><td nowrap><code>CD-16</code></td><td><a href="#cd-16">Intervals & Trees</a></td><td>When the state is a stretch, or a branch, and the small ones come first</td></tr>
    <tr><td nowrap><code>CD-17</code></td><td><a href="#cd-17">Subsets as State</a></td><td>A tour through 20 places with five million cells in place of 10¹⁷ orders</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 30 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>One fill, with a clock</h8></td>
    <td nowrap><code>SM-18</code></td><td><a href="#sm-18">The Strip in Slow Motion</a></td><td>What is read and written at which moment, from 0 to 8 and back</td></tr>
    <!-- Memory & Speed -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Memory & Speed</h3>
    <h8>What a cell costs</h8></td>
    <td nowrap><code>ME-19</code></td><td><a href="#me-19">One Row in Place of a Hundred</a></td><td>Which rows may be thrown away, and the thing that went into the bag three times</td></tr>
    <tr><td nowrap><code>ME-20</code></td><td><a href="#me-20">The Way Back in Bits</a></td><td>How to read out the choices when the table has been thrown away</td></tr>
    <tr><td nowrap><code>ME-21</code></td><td><a href="#me-21">Time per Cell</a></td><td>Why the same table takes 0.1 or 0.8 ns per cell, and what a neighbor has to do with it</td></tr>
    <tr><td nowrap><code>ME-22</code></td><td><a href="#me-22">64 Cells at a Time</a></td><td>When a cell holds only yes or no, one instruction fills a whole stretch of the table</td></tr>
    <tr><td nowrap><code>ME-23</code></td><td><a href="#me-23">A Window over the Row</a></td><td>A limited number of each coin without trying each number of coins</td></tr>
    <!-- Limits -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Limits</h3>
    <h8>Where tables end</h8></td>
    <td nowrap><code>LI-24</code></td><td><a href="#li-24">State Space Explosion</a></td><td>Every further fact multiplies the table, and Bellman's two famous names</td></tr>
    <tr><td nowrap><code>LI-25</code></td><td><a href="#li-25">Incomplete Memo Keys</a></td><td>The cached answer that depended on something that isn't in the key</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three systems and their state</h8></td>
    <td nowrap><code>RC-26</code></td><td><a href="#rc-26">System R & PostgreSQL</a></td><td>How a database finds the order for its joins, and why PostgreSQL stops at 12 tables</td></tr>
    <tr><td nowrap><code>RC-27</code></td><td><a href="#rc-27">TeX and the Whole Paragraph</a></td><td>Why a line can be made worse to save the next one, with numbers from a book of 700 pages</td></tr>
    <tr><td nowrap><code>RC-28</code></td><td><a href="#rc-28">Ruby's Forgotten Round</a></td><td>A notebook made text search fast, and in version 3.3.0 it answered no where yes was right</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Six steps</h8></td>
    <td nowrap><code>BY-29</code></td><td><a href="#by-29">From Coins to the Bag</a></td><td>Ask, note, fill, walk back, pack, and shrink to one row</td></tr>
    <tr><td nowrap><code>BY-30</code></td><td><a href="#by-30">Forget a Fact</a></td><td>Cause the noon mistake yourself, and see how it hides</td></tr>
    <tr><td nowrap><code>BY-31</code></td><td><a href="#by-31">Exercises</a></td><td>Four tasks from easy to hard, with answers that have run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-32</code></td><td><a href="#rf-32">What People Get Wrong</a></td><td>Nine sentences that sound right and aren't</td></tr>
    <tr><td nowrap><code>RF-33</code></td><td><a href="#rf-33">DP State Catalog</a></td><td>Fifteen problems with their state, their last choice and their cost</td></tr>
    <tr><td nowrap><code>RF-34</code></td><td><a href="#rf-34">Glossary</a></td><td>Words that Level 1 doesn't explain, and five formulas</td></tr>
    <tr><td nowrap><code>RF-35</code></td><td><a href="#rf-35">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A market stall on a small island, and a question about coins. No computer needed.

<a id="id-01"></a>
## `ID-01` Eight in Change
<!-- The Idea | A scene | Why taking the largest coin first can be wrong -->
The island has three coins: 1, 4 and 6. Perla sells peaches at the market, and all day she gives change. She wants to give as few coins as possible, because every coin that she hands out has to be carried to the stall in the morning, and her pockets are heavy. Enno helps her on market days.

![A heap of ripe peaches, red and yellow, seen from close by](./figures/peaches.jpg)

*Figure 1: What Perla sells. The hard part of her day isn't the peaches, it's the change. Photo: Goldblattster, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Peaches_Market_1.JPG). Scaled down.*

A customer gets 8 back. Enno does what most of us would do: he takes the largest coin that fits. That's the 6. Now 2 are missing, so he adds a 1 and another 1. Three coins. Perla shakes her head and puts down a 4 and a 4. Two coins.

![Three pictures. A customer gets 8 back. Enno puts down 6, 1 and 1, which are three coins. Perla puts down 4 and 4, which are two](./figures/change.svg)

*Figure 2: The largest coin looks like the best start, and here it leads to a worse end.*

Enno's rule isn't stupid. With euro coins, or with American ones, it always gives the fewest coins. With 1, 4 and 6 it fails for 8, 9, 14, 15, 20, 21, 26 and 27, and it's right for every other amount up to 30. That's the nasty part: it's right often enough that nobody notices.

"Did you try all the ways?" asks Enno. There are ten ways to put down 8 with these coins one after the other. For 30 there are more than forty thousand. Nobody does that while a customer waits. "No", says Perla. "I looked it up."

<a id="id-02"></a>
## `ID-02` The Strip on the Counter
<!-- The Idea |  | How to answer thirty questions with one small thought, thirty times -->
On her counter lies a long strip of paper with the numbers from 0 to 30. Under each number stands how many coins it takes at best. She filled it on one quiet morning, from left to right, and she never had to think hard.

Under 0 she wrote 0: no money, no coins. Look over her shoulder when she comes to 8. She doesn't ask "how do I pay 8?" She asks a much smaller question: **which coin could be the last one I put down?**

- If the last coin is a **1**, then 7 lay there before it. Under 7 stands 2 already. That makes 3 coins.
- If it's a **4**, then 4 lay there before it. Under 4 stands 1. That makes 2 coins.
- If it's a **6**, then 2 lay there before it. Under 2 stands 2. That makes 3 coins.

There's no other last coin. So the best answer is 2, and she writes it under the 8. Three looks to the left, one number written, on to the 9.

![A strip of paper with the numbers from 0 to 12 and the fewest coins under each. Three arrows lead from 8 back to 7, 4 and 2. The one to 4 is the best](./figures/strip.svg)

*Figure 3: Perla fills the place under 8. Everything she needs stands to the left of it already. The arrow to 4 wins, because 1 coin and one more make 2.*

Notice what she did **not** do. She didn't think about how 7 is paid, or 4, or 2. That was settled when she filled those places. In how many ways one can get to 7 doesn't matter any more. Only the best number is left of it.

The whole strip from 1 to 30 took her 82 looks to the left. Trying out every way for the 30 alone would have been more than forty thousand.

<a id="id-03"></a>
## `ID-03` Reading Backwards
<!-- The Idea |  | How the strip also says which coins to give, and Enno's lazy way of filling it -->
A customer doesn't want to hear "two". They want the coins. So Perla writes a second number into each place: the last coin that won there. Under 8 stands "last coin 4".

![Three pictures of Perla. At 8 the strip says last coin 4. She puts down a 4 and goes to 4. There it says last coin 4 again. She puts it down and is at 0, done](./figures/back.svg)

*Figure 4: The strip is filled from left to right and read from right to left. Each place says which coin to give and where to look next.*

At 8 stands a 4, so she puts down a 4 and goes four places to the left. At 4 stands a 4, so she puts down another one and arrives at 0. Finished: 4 and 4.

**Enno's notebook.** Enno likes the idea, but not the quiet morning. He buys a notebook. When a customer gets 8 back, he starts from the 8 and asks backwards: "What's the best for 7? For 4? For 2?" If the answer stands in his notebook, he takes it. If not, he works it out in the same way, by asking again, and writes it down before he goes on. The first customer waits a little. The next one who gets 8 or less doesn't wait at all, because all of that is in the notebook by now.

Perla and Enno ask the same questions and get the same answers. She fills in everything beforehand, from the small to the large. He begins with the large one and fills in what he needs. Both save the same work: **no question is worked out twice**.

<a id="id-04"></a>
## `ID-04` The Last Coin of 4
<!-- The Idea |  | When the strip gives a wrong answer, although every number on it is right -->
It's noon. There's plenty of 1s and 6s in the till, but only one single 4. A customer gets 8 back. Perla looks at her strip, as always.

![Three pictures. The strip says 4 and 4. Perla opens the till and finds only one coin of 4. Enno and Perla look at the strip and don't know what to do](./figures/lastfour.svg)

*Figure 5: The strip was right in the morning and is wrong at noon, and it doesn't show it.*

The strip says 4 and 4. That can't be done. What went wrong? She made a mistake in no place. But when the strip sends her from 8 to 4, it says "4 takes one coin, a 4", and it doesn't know that she has just given the only 4 away. The place under 4 has **forgotten something that matters**.

The cure is a strip that doesn't forget. At noon the situation isn't just "how much is missing", it's "how much is missing, **and is the 4 still there**". So Perla needs two strips: one for the time when the 4 is gone, and one for the time when it's there.

![Two strips from 0 to 12. The upper one is for the till without a 4, the lower one for the till with one 4. At 8 the lower one says 3. Arrows lead from its 8 to the 7 and the 2 on the same strip, and to the 4 on the strip without a 4](./figures/cure.svg)

*Figure 6: Whoever uses the 4 changes to the upper strip, and there 4 costs four coins of 1. So 8 now takes 3 coins: 6, 1 and 1.*

For 8 the last coin could be the 4. Then 4 lay there before it, on the strip **without** a 4, and that takes four 1s. Five coins in all. With a 6 or a 1 at the end it's three. So the best for 8 is now 6, 1, 1. That's Enno's answer from the morning, and this time it's right.

That's the real art in this subject. The looking and the writing are easy. Hard is to say what belongs to the situation: everything that still matters for the rest, and nothing more. Something too little, and the answers are wrong. Something too much, and the strips fill the whole market.

<a id="id-05"></a>
## `ID-05` From the Strip to the Table
<!-- The Idea |  | The same stall in a computer, its nine words, and where you met it today -->
A computer has the same trouble. It could try all ways, and it's fast, but the number of ways grows faster than any computer. So it keeps a strip in its memory: a row of numbered places, each with one number.

![Two rows of nine numbered places. The row best holds 0 1 2 3 1 2 1 2 2, the row last holds the last coin of each amount. Arrows lead from 8 to 4 and from 4 to 0, each for a coin of 4](./figures/memory.svg)

*Figure 7: Perla's strip as a computer keeps it. Two rows of numbers: how many coins, and which one was the last.*

This way of working is called **dynamic programming**. The name says little. Its inventor said that this was on purpose, and Level 3 tells the story.

| At the stall | In the computer | In one sentence |
|---|---|---|
| "8 are missing, and the 4 is still there" | **State** | The situation: everything that still matters for the rest, and nothing else. |
| Which coin could be the last? | **Choice** | One of the few things that can be done in a state. |
| The strip | **Table** | One place for each state, with its best answer. |
| Under 0 stands 0 | **Base case** | The states whose answer is known without a question. |
| Look at 7, 4 and 2, take the best, add one | **Transition** | The rule that makes one answer out of a few earlier ones. |
| Perla's quiet morning | **Bottom-up** | Fill in all places, from the small ones to the large ones. |
| Enno, who begins with the 8 | **Top-down** | Begin with the large question and ask for what's missing. |
| Enno's notebook | **Memo** | The place where top-down keeps its answers. |
| From 8 to 4 to 0 | **Reconstruction** | Walk back through the table and collect the choices. |

- **Where the picture stops being true.** Perla has 31 places on her strip, and a computer easily fills a hundred million. Her strip belongs to one island: new coins mean a new strip. And her places are whole numbers in a row. In a computer a state can be anything that can be written down, such as "these five tables of a database are joined, and the result is sorted by date".
- **Where you've met it.** A spelling checker that suggests the nearest word has to find the smallest number of letters to change, and that's a table. Books whose lines are evenly filled were often broken into lines by such a program. And many databases use it to decide in which order to put your data together.

**In one breath**: Don't try all ways. Ask only what the last step could be, take the best answer for what came before it, add one step and write the result down. That works if everything that still matters stands in the question, and if it doesn't, the table gives wrong answers with a straight face.

How does one find the right question for a new problem, and how large does the table get?

# Level 2: How it works
The questions grow. Perla's strip had 31 places, from 0 to 30. Enno also packs a bag for the boat to the mainland: at first 4 things and 7 kg, and later 100 things with a limit of 10,000, which makes a table of a million places. The words of this level:

- A **function** gets values and gives one back. A **call** is one use of it. A function that calls itself is **recursive**. All calls that still wait for an answer lie on the **call stack**, a part of the memory with limited room.
- A **list** holds values in numbered places, beginning with 0. A **dict** finds a value by a name or a number, as Enno's notebook does.
- A **cell** is one place of a table.
- **O(n)** means that the work grows at most in step with n, and O(n²) with its square. [Big O, Omega & Theta](../../asymptotic-analysis/big-o-omega-theta/README.md) explains the sign. **log n** is how often n can be halved: 20 times for a million.
- A **bit** is a 0 or a 1, a **byte** is 8 bits, and a whole number takes 4 or 8 bytes here. A **nanosecond** (ns) is a billionth of a second.

```mermaid
flowchart LR
    A["Question<br/>pay 8 with<br/>the fewest coins"] --> B["State<br/>the amount"]
    B --> C["Transition<br/>which coin<br/>was the last?"]
    C --> D["Order<br/>small amounts<br/>first"]
    D --> E["Table<br/>one cell for<br/>each state"]
    E --> F["Answer<br/>one cell of<br/>the table"]
    E -.->|"walk back"| G["Choices<br/>4 and 4"]
```

*Figure 8: The way from a question to its answer. The thinking is in the second and third box. The rest is nearly always the same.*

One question goes through it like this:

1. **State.** Write down in one sentence what a cell means: "`best[a]` is the smallest number of coins that make exactly `a`." If that sentence is vague, the program will be wrong.
2. **Transition.** List the last choices, and for each the earlier cell that it leans on: `best[a] = 1 + min(best[a - 1], best[a - 4], best[a - 6])`.
3. **Base case.** Which cells are known? `best[0] = 0`.
4. **Order.** Fill the cells so that everything a cell reads is there already.
5. **Answer.** Say where it stands. Here it's one cell, `best[8]`. Sometimes it's the best of a whole row.
6. **Way back.** If the choices are wanted and not only the number, walk from the answer back to a base case.

## Reference problems
| Parameter | Value | Origin |
|---|---|---|
| Coins | 1, 4 and 6 | set |
| Amount in the example, length of the strip | 8, and 0 to 30 | set |
| Calls for 30, without and with a notebook | 139,576 and 83 | calc |
| Small bag | 4 things, 7 kg | set |
| Large bag | 100 things, limit 10,000 | set |
| Its table | 1,000,000 cells, 8 MB with 8 bytes each | calc |
| One cell of the large bag in C, in one row | 0.558 ns | measured, see [ME-21](#me-21) |
| One cell of the strip in Python | 182 ns | measured, see [ME-21](#me-21) |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="ps-06"></a>
## `PS-06` Overlapping Subproblems
<!-- Problem Structure | Does it fit? | How the same question comes back again and again, and what a notebook saves -->
Without strip and notebook, the rule "try each last coin" is a program of three lines, step 1 of [BY-29](#by-29). It's right, and it's slow, because it forgets everything it has worked out.

For 8 it asks for 7, 4 and 2. The 7 asks for 6, 3 and 1. The 6 asks for 2 again. Soon the same small questions come by hundreds of times. [Recursion](../recursion/README.md) draws this tree for another example. Here are the numbers for ours, counted by [count.py](count.py):

```text
$ python3 count.py calls
   8:                         31 calls, with a notebook   17
  20:                      3,053 calls, with a notebook   53
  30:                    139,576 calls, with a notebook   83
  40:                  6,380,892 calls, with a notebook  113
  50:                291,709,627 calls, with a notebook  143
 100:     58,250,188,870,393,301 calls, with a notebook  293
each step to a larger amount: 1.466 times as many
```

![A graph with a logarithmic axis. Without a notebook the calls rise to 292 million for the amount 50. With a notebook they stay at 143](./figures/calls.svg)

*Figure 9: The vertical axis is logarithmic: each line up is ten times as many. Without a notebook every larger amount takes about 1.47 times as many calls. With one it takes 3 more. Computed by count.py.*

**By hand** (**calc**): with a notebook each amount from 0 to 30 is worked out once, and that makes 30 calls for the coin 1, 27 for the coin 4 (it fits from 4 on) and 25 for the coin 6. Add the first call from outside: 30 + 27 + 25 + 1 = 83. The 82 looks of Perla are the same sum without the first call.

- **When it helps**: when the parts overlap. There are only 31 different questions behind 139,576 calls.
- **When it doesn't**: when every part comes up once. A program that sorts a list by cutting it into halves never sees the same half twice, so a notebook would only cost memory. That's the plain kind of dividing, without a table.

<a id="ps-07"></a>
## `PS-07` Optimal Substructure
<!-- Problem Structure |  | Why the best whole has to be made of best parts, and the smallest example where it isn't -->
There's a second condition, and it's easy to overlook. Perla forgot the ways to 7 and kept only the best number. That's allowed only if a best way to 8 never needs a bad way to 7. The name for it is **optimal substructure**: the best whole is made of best parts.

For coins one can prove it in two sentences. Take a best heap for 8 and remove its last coin, a 4. If the rest weren't a best heap for 4, we could swap it for a better one, put the 4 back, and have a better heap for 8, which can't be. The proof works because the 4 doesn't care which coins lie below it.

**One that doesn't fit.** The island has three villages, Harbor, Mill and Chapel, with a road between each two. Enno wants the longest stroll from Harbor to Chapel that enters no village twice. That's Harbor, Mill, Chapel: two roads. Its first part leads from Harbor to Mill, and takes one road. But the longest stroll from Harbor to Mill has two: Harbor, Chapel, Mill. The best whole is **not** made of best parts. If we put the best part in, we'd pass Chapel before we get there.

![Three villages in a triangle, twice. Left, the longest stroll from Harbor to Chapel goes over Mill. Right, the longest stroll from Harbor to Mill goes over Chapel. The two don't fit together](./figures/triangle.svg)

*Figure 10: The smallest map on which best parts don't make a best whole. The part from Harbor to Mill uses up a village that the rest still needs.*

[count.py](count.py) tries every map, from the smallest on, for the shortest way and for the longest:

```text
$ python3 count.py parts
shortest: 1098 maps with 2 to 5 places, and every part of a best way is a best way
longest: map 10 breaks the rule, 3 places with roads {0: [1, 2], 1: [0, 2], 2: [0, 1]}
  best way (0, 2, 1), its part (0, 2), but better is (0, 1, 2)
```

The shortest way passes on all of them. That's why [Shortest Paths](../../graph-algorithms/shortest-paths/README.md) can be built from shorter ones. The longest stroll fails on the first map that has a triangle.

**It isn't the problem that fits, it's the state.** "Where am I?" was too little. With "where am I, and which villages have I been to?" the longest stroll fits again, because now the rest of the way depends only on the state. The price is a much larger table: with 20 villages there are about a million sets of villages. [BY-31](#by-31) has the program. It's the same cure as Perla's second strip.

**And Enno's rule?** Always taking what looks best now, without ever going back, is called **greedy**. It's right only if the choice that looks best is part of a best whole, and with coins that depends on the coins. Must one try every amount without end to find out? No. It has been proved that if the largest-first rule fails at all, it fails somewhere below the sum of the two largest coins [[4]](#r4). For the island that's 6 + 4 = 10, so it's enough to try the amounts up to 9. For four sets of coins:

```text
$ python3 count.py greedy
island             first wrong at 8: 3 coins instead of 2
euro cents         always right
US cents           always right
old British pence  first wrong at 48: 3 coins instead of 2
island, wrong up to 30: 8 9 14 15 20 21 26 27
```

The row "old British pence" is a true story. Britain once had coins worth 30, 24, 12 and 6 pence. To pay 48 pence, the largest-first rule takes three of them, 30, 12 and 6. Two coins of 24 would do. The piece of 30, the half crown, was withdrawn in 1970 [[18]](#r18). [Greedy Algorithms](../greedy-algorithms/README.md) are the subject for such rules.

<a id="ps-08"></a>
## `PS-08` State Design
<!-- Problem Structure |  | Three questions that find the state, and what one fact too few or too many costs -->
What belongs into the state? Ask yourself this: two people have come to the same state by different ways. Can one of them now do something, or reach something, that the other can't? If so, a fact is missing.

| Problem | First idea for the state | What it forgets | Enough |
|---|---|---|---|
| Coins without limit | the amount | nothing | the amount |
| Coins, but only one 4 | the amount | whether the 4 is gone | amount, 4s left |
| Pack a bag, each thing once | the kilos | which things were used already | how many things have been decided, kilos |
| Longest stroll | the village | where one has been | village, set of villages |
| Buying and selling with a day's rest after each sale | the day | whether I hold something, whether I rest | day, one of three modes |

Look at the bag. One might fear that its state needs the whole list of used things, as the stroll does. It doesn't, because of a trick that turns up everywhere: **decide the things in a fixed order**. If I've decided the first two, the question "which are used?" isn't needed for the rest: the third thing hasn't been touched, in every one of the ways. The set shrinks to a counter.

Three questions find most states:

1. **How far am I?** An amount, a place in a word, the number of things that are decided.
2. **What's left of what is limited?** Kilos, coins, seats, tries.
3. **What does the last choice forbid for the next one?** "I bought yesterday." "The last letter was an a."

Then check the size. The number of cells is the product of all parts of the state, so each new part multiplies. A yes or no doubles the table. An amount up to 1,000 makes it a thousand times as large. If a part can be computed from the others, leave it out. On a tour, the number of villages that are done isn't a part of its own, because the set of villages says it already.

<a id="ps-09"></a>
## `PS-09` Subproblem Graph
<!-- Problem Structure |  | Why a table can be filled at all, and in which orders -->
Draw each state as a dot and each look as an arrow. For the strip that's a row of dots with arrows of length 1, 4 and 6.

![Nine dots from 0 to 8 in a row. Arrows lead from each amount to the ones it can become with one more coin of 1, 4 or 6. The way 0, 4, 8 is marked](./figures/dag.svg)

*Figure 11: The strip as a graph. An arrow goes from what has to be known first to what leans on it. The marked way from 0 to 8 has two arrows, and that's the answer.*

Every arrow leads to a larger amount, so nobody can walk in a circle. A graph whose arrows never lead round in a circle is a [directed acyclic graph](../../graphs/directed-acyclic-graphs/README.md). The dots of a graph can be put in a row in which each one comes after everything it needs, and that works exactly when there's no circle. **That's the reason why a table can be filled.** Three things follow:

- **Any such order will do.** From left to right is one of them. For the bag it can be row by row or column by column.
- **The cost** is the number of dots plus the number of arrows. For 30 that's 31 dots and 82 arrows.
- **A circle is a bug in the state.** A coin of 0 would lead from 8 to 8, and the recursive program would never come back. That's why `pay` in [BY-29](#by-29) refuses coins below 1. If the problem really has circles, as a road map does, no fill order exists, and other methods are needed.

The question can also be turned round: "the fewest coins" is the shortest way through this graph, "how many ways" counts its ways, and "is it possible" asks whether there's any.

<a id="ta-10"></a>
## `TA-10` Top-Down vs Bottom-Up
<!-- Tabulation | Filling the table | When Enno's notebook is better than Perla's strip, and where it breaks -->
Both fill the same table. The difference is who decides the order. The programs are steps 2 and 3 of [BY-29](#by-29).

| | Top-down with a memo | Bottom-up |
|---|---|---|
| Order | comes by itself from the calls | you have to know it |
| Which cells | only those that are reached | all |
| Time per cell in Python, amount 300 | 384 ns | 182 ns |
| Depth | each open question waits on the call stack | none |
| Memory | every answer stays | old rows can be thrown away, see [ME-19](#me-19) |
| Good for | many states of which few are reached, states that aren't numbers | dense tables, large tables, speed |

**The depth is the usual accident.** To answer 5,000, Enno first asks for 4,999, then 4,998, and all those questions stay open. Python allows about a thousand open calls, and then it stops the program with an error, the `RecursionError`:

```text
$ python3 step2.py deep
5000 with a notebook: RecursionError
```

The strip answers the same question without any trouble, because no call waits for another. A notebook doesn't help against depth: on the way down there's nothing in it yet. [Recursion](../recursion/README.md) has the limits of each language.

**"Only those that are reached"** can be a lot or nothing. With a coin of 1 every smaller amount is reached. With coins of 400 and 600 and an amount of 10,000 only the multiples of 200 come up, 50 or so of 10,000 cells. There the notebook wins without any thought.

<a id="ta-11"></a>
## `TA-11` 0/1 Knapsack
<!-- Tabulation |  | The table with two directions: which things may come along, and how much they weigh -->
On Saturday Enno takes the boat to the mainland and sells a few things there. His bag may weigh 7 kg. Each thing is there once.

| Thing | Weight | Fetches | Per kilo |
|---|---:|---:|---:|
| Soap | 1 kg | 2 | 2.0 |
| Honey | 2 kg | 5 | 2.5 |
| Cheese | 5 kg | 9 | 1.8 |
| Oil | 6 kg | 10 | 1.7 |

His old rule fails here too, in both forms. The dearest first: oil and soap, 12. The most per kilo first: honey and soap, and then neither cheese nor oil fits, 7. The best bag is honey and cheese, 14.

**The state** is "the first i things are decided, and c kilos are allowed". **The choice** for a thing is: leave it or take it. Leave it, and the answer is the one above. Take it, and it's the one above, further left by its weight, plus what it fetches. The name **0/1** says that each thing comes along 0 times or once.

```text
$ python3 step5.py
kilos        0  1  2  3  4  5  6  7
nothing      0  0  0  0  0  0  0  0
+ soap       0  2  2  2  2  2  2  2
+ honey      0  2  5  7  7  7  7  7
+ cheese     0  2  5  7  7  9 11 14
+ oil        0  2  5  7  7  9 11 14
worth 14 with cheese and honey
```

![The table of the bag with five rows and eight columns. In the row of cheese, the cell for 7 kilos reads the cell above, 7, and the cell above for 2 kilos, 5. The way back is marked: from 14 up past oil, to cheese, to honey, to the start](./figures/bag.svg)

*Figure 12: Every cell reads two cells of the row above. The blue frames are the way back: where the number changes from one row to the next, the thing came along.*

**One cell by hand.** Row cheese, 7 kg. Leave the cheese: above stands 7, that's soap and honey. Take it: 5 kg are gone, 2 are left, above 2 stands 5, that's the honey, and 5 + 9 = 14. The larger one is 14.

The table has (4 + 1) · (7 + 1) = 40 cells, while there are 2⁴ = 16 possible bags. For four things the table is a detour. For 100 things there are 2¹⁰⁰ bags, a number with 31 digits, and the table of the large bag still has only a million cells.

<a id="ta-12"></a>
## `TA-12` Reconstruction
<!-- Tabulation |  | From the best number to the choices behind it, and what to do about ties -->
Mostly people want to know what to pack, and not that it's worth 14. There are two ways to get the choices out.

- **Compare.** Begin at the last cell. If it holds the same number as the cell above, the thing wasn't needed: go up. If not, it came along: write it down, go up and to the left by its weight. For our bag: oil 14 and 14, so no oil. Cheese 14 and 7, so cheese, and 2 kg are left. Honey 5 and 2, so honey, and 0 are left. That needs the whole table and no other memory.
- **Write down the choice** while filling, as the strip does with its last coin. It's faster to follow and works for every kind of transition. It costs a second table, but a small one, since a choice is often only a bit or two.

```text
$ python3 step4.py
amount     0  1  2  3  4  5  6  7  8  9 10 11 12
coins      0  1  2  3  1  2  1  2  2  3  2  3  2
last coin  -  1  1  1  4  1  6  1  4  1  4  1  6
8 with coins (1, 4, 6): [4, 4]
27 with coins (1, 4, 6): [1, 4, 4, 6, 6, 6]
8 with coins (4, 6): [4, 4]
7 with coins (4, 6): None
```

Three things to keep in mind:

- **Ties.** If the island had a coin of 2 as well, 8 could be 4 and 4 or 6 and 2, both two coins. The table keeps one of them, and which one depends on `<` or `<=` in the comparison and on the order of the choices. If two programs have to agree, that's part of the rule. If all best answers are wanted, keep all choices that tie.
- **"Impossible" is an answer.** With coins of 4 and 6 nobody can pay 7. The cell needs a value that says so, and it must not be a number that could win a comparison. `None`, Python's word for "nothing here", or infinity is safe. A 0 or a −1 isn't.
- **Test the way, not only the number.** A program can print the right 14 and the wrong things. [checks.py](checks.py) therefore adds up each answer: is it allowed, and does it make exactly that value?

<a id="ta-13"></a>
## `TA-13` Pseudo-Polynomial Time
<!-- Tabulation |  | Why a limit of 10,000 is easy and one of 10 billion hopeless, with the same hundred things -->
The table of the bag has one row for each thing and one column for each kilo. If Enno weighs in grams in place of kilos, the same four things need a thousand times as many columns.

With 100 things, a limit of 10,000 makes a million cells, and one of 10,000,000,000 makes 10¹². At that size even a single row takes 80 GB.

![A graph with two logarithmic axes. The cells rise in a straight line from 10 thousand for a limit of 100 to a million million for a limit of 10 billion. The large bag with a million cells is marked](./figures/size.svg)

*Figure 13: Always the same 100 things. Each further digit of the limit makes the table ten times as large. Both axes are logarithmic. Computed by count.py.*

**The size of a table is the size of the numbers, not of their digits.** One digit more is hardly any more to type, and ten times the work. The time n · W looks harmless, like n² or n³. Such times are called **polynomial**, and they usually count as bearable. But they're meant in the length of the input, in how much there is to type, as [Big O](../../asymptotic-analysis/big-o-omega-theta/README.md) measures it, and W is a value and not a length. The name for this trap is **pseudo-polynomial**.

What to do about large numbers:

- **Make them coarser.** Kilos in place of grams, rounded so that the bag can't get too heavy. The answer is then only nearly the best.
- **Turn the table round.** If the values are small, ask "what's the lightest bag that fetches v?" The columns are then values and not kilos. For our bag that's 27 columns, for the values 0 to 26, in place of 8.
- **Divide by a common factor.** If all weights are multiples of 50, count in fifties.
- **Take another method** when there are few things and huge numbers. With 30 things one can split them into two halves of 15 and combine their 32,768 bags each.

<a id="cd-14"></a>
## `CD-14` Two Words in a Grid
<!-- Classic Tables | Four shapes of state | How many letters have to change to turn one word into another -->
Enno has typed "perla" and meant "pearl". How many letters does he have to add, drop or change? The state is a pair: how many letters of the first word are done, and how many of the second. So the table is a grid with one word at its side and one above.

```text
$ python3 classics.py words
     -  p  e  a  r  l
-  0  1  2  3  4  5
p  1  0  1  2  3  4
e  2  1  0  1  2  3
r  3  2  1  1  1  2
l  4  3  2  2  2  1
a  5  4  3  2  3  2
keep p; keep e; add a; keep r; keep l; drop a
```

![The grid of perla and pearl with 6 by 6 cells. The way from the upper left to the lower right is marked: three steps slanting, one to the right, one down](./figures/words.svg)

*Figure 14: Slanting steps keep or change a letter, a step to the right adds one, a step down drops one. The marked way has two that cost something.*

Each cell reads three neighbors, as Perla looks at three places:

- from the **upper left**: the two last letters are matched. That costs nothing if they're the same and 1 if not.
- from **above**: the letter of the first word is dropped, 1 more.
- from the **left**: the letter of the second word is added, 1 more.

Two words of 1,000 letters make a million cells. The program is exercise 3 in [BY-31](#by-31). The rule was published by Wagner and Fischer in 1974 [[19]](#r19), and [Edit Distance](../../text-algorithms/edit-distance/README.md) is a subject of its own. With other prices for the steps, the same grid compares genes.

<a id="cd-15"></a>
## `CD-15` Longest Increasing Subsequence
<!-- Classic Tables |  | From n² to n log n, with a row of best endings that isn't an answer itself -->
Perla has written down the price of peaches for eight days: 5, 2, 8, 6, 3, 6, 9, 1. What's the longest row of days, in order, on which the price rose each time?

**First table.** The state is the day on which the row ends. For each day look at all earlier days with a smaller price, take the longest row and add one. For n days that's about n² / 2 looks. Note the state: "the longest row up to day 5" would be no use, because it doesn't say which price the next one has to beat.

**A better question.** Of two rows with the same length, the one with the smaller last price is never worse: whatever can follow the other can follow this one. So it's enough to know, for each **length**, the smallest last price. These prices are always sorted, so the place for a new one can be found with [Binary Search](../binary-search/README.md), which halves the list with each look and needs log n steps.

```text
$ python3 classics.py rising
price 5: best endings [5]
price 2: best endings [2]
price 8: best endings [2, 8]
price 6: best endings [2, 6]
price 3: best endings [2, 3]
price 6: best endings [2, 3, 6]
price 9: best endings [2, 3, 6, 9]
price 1: best endings [1, 3, 6, 9]
one longest row: [2, 3, 6, 9]
```

Every price either makes the list longer or replaces one number. The length of the list is the answer, 4. But look at the last list: **1, 3, 6, 9 isn't a row of days.** The 1 came last. The list holds the best endings of four different rows. Whoever wants the row itself keeps for each day which one came before it. `rising` in [classics.py](classics.py) does that and finds 2, 3, 6, 9.

With a million prices the first way takes about 500 billion looks, and the second one a million searches of at most 20 steps each. Fredman showed in 1975 that a method which only compares prices can't do with much fewer than n log n comparisons [[20]](#r20).

<a id="cd-16"></a>
## `CD-16` Intervals & Trees
<!-- Classic Tables |  | When the state is a stretch, or a branch, and the small ones come first -->
Not every table is filled from left to right. Two other shapes come up all the time.

**A stretch.** Three tables of numbers, called matrices, are to be multiplied, with 10 × 100, 100 × 5 and 5 × 50 places. To multiply two of them, each row of the first meets each column of the second: they're multiplied number by number and added up. So a table of a × b and one of b × c take a · b · c multiplications. Which two are multiplied first doesn't change the result. It changes the price: (1 2) first costs 10 · 100 · 5 + 10 · 5 · 50 = 7,500. (2 3) first costs 100 · 5 · 50 + 10 · 100 · 50 = 75,000, ten times as much.

The state is a stretch "from table i to table j". Its last multiplication splits it somewhere, so try each place: best of the left part, plus best of the right part, plus the last product. **Short stretches come first**, then longer ones. There are about n² / 2 stretches with up to n places to split, so about n³ / 6 looks.

```text
$ python3 classics.py brackets
7500 multiplications with ((1 2) 3)
```

**A branch.** Six stalls stand along a street that forks, and two neighboring stalls may not both sell peaches. Seen from the first stall, the root, the street is a tree. The stalls with nothing behind them are its leaves. What's the most that can be earned? The state is a stall, together with everything behind it, and one bit: does this stall sell peaches? If it does, its neighbors behind it don't. If it doesn't, each of them may choose its better answer.

```python
def stalls(tree, worth, root):              # best sum without two neighbors: (with this one, without it)
    take, leave = worth[root], 0
    for child in tree.get(root, []):
        child_take, child_leave = stalls(tree, worth, child)
        take, leave = take + child_leave, leave + max(child_take, child_leave)
    return take, leave
```

![Six stalls as a tree with what each would earn. The Quay with 9 is the root. Behind it stand the Well with 6 and the Mill with 4, behind the Well the Church with 5 and the Gate with 4, behind the Mill the Bridge with 7. Quay, Church, Gate and Bridge are marked](./figures/stalls.svg)

*Figure 15: What each stall would earn with peaches. The marked ones make 25, and no two of them are neighbors.*

```text
$ python3 classics.py stalls
with the root 25, without it 16
```

By hand for the Well: with peaches 6, and nothing from the two behind it. Without, 5 + 4 = 9. For the Quay: with peaches 9, plus the Well and the Mill without, 9 + 9 + 7 = 25.

The leaves come first and the root last, and that's just what recursion does by itself. No question comes up twice, since every stall has one place in the tree. So no notebook is needed. There are n stalls and 2n cells, while there are up to 2ⁿ ways to choose.

<a id="cd-17"></a>
## `CD-17` Subsets as State
<!-- Classic Tables |  | A tour through 20 places with five million cells in place of 10¹⁷ orders -->
Sometimes the past can't be shrunk to a counter. Perla has a van and wants to visit each village once and come home, on the shortest tour. What matters for the rest is where she is and **which** villages are done, but not in which order. That's a set. Held and Karp published this table in 1962 [[15]](#r15). Bellman had the same idea, in a paper of 1961, and gave 17 cities as the most it could solve [[21]](#r21).

A set of up to 64 things fits into one number, with one bit for each thing, as [Bit Manipulation](../../math-bits/bit-manipulation/README.md) shows. Taking a village out of the set makes the number smaller. So if the sets are filled in the order of their numbers, everything a cell needs is there.

```text
$ python3 classics.py tour
27 minutes: 0 4 1 2 3 0
```

![A map of five villages with the minutes between them. The best tour goes from home, 0, to 4, 1, 2, 3 and back](./figures/villages.svg)

*Figure 16: The five villages. The best tour takes 3 + 10 + 3 + 9 + 2 = 27 minutes. Going to the nearest one each time takes 2 + 5 + 10 + 3 + 11 = 31.*

The same tour can be driven the other way round: 0, 3, 2, 1, 4, 0. The rule "always to the nearest village" begins like that, with village 3, only 2 minutes away. Its mistake is the next step: from 3 the nearest is 4, and that sends it to village 2 last, 11 minutes from home.

```text
$ python3 count.py tour
places     orders to try      cells of the table
     5                24                      32
    10          3.63e+05                   2,304
    15          8.72e+10                 114,688
    20          1.22e+17               4,980,736
    25           6.2e+23             201,326,592
```

![A graph in powers of ten. The orders rise from 24 for 5 places to 6 times 10 to the 23rd for 25 places. The cells of the table rise from 32 to 201 million](./figures/tour.svg)

*Figure 17: The vertical axis counts powers of ten, so 6 is a million. Both curves rise without end. The table only moves the point at which it hurts, from about 12 places to about 25. Computed by count.py.*

**By hand** (**calc**): home is fixed, so 19 villages are left for a tour with 20 places. A cell is a set and the village in it where Perla stands now. Each of the 19 villages lies in half of all 2¹⁹ sets: 19 · 2¹⁸ = 4,980,736 cells. With 8 bytes each that's 40 MB. Five places more make it 40 times as many cells.

This table is still **exponential**: each further place makes it more than twice as large. It's worth it because the orders are so much worse, 1 · 2 · 3 and so on up to 19. The next time you see it, the villages will be the tables of a database.

You can now set up a table and fill it. How does it behave in a real machine: what may be overwritten, how fast can a cell get, and who uses this every day?

# Level 3: Under the hood
Perla's strip and Enno's bag on a real machine: when each cell is written, what may be overwritten, and what limits the speed. Then the limits of the method, and three systems that live on it.

Everything is measured on an Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns. C is compiled by Apple's clang with `-O3`. Each time is the smallest of many short runs that take turns. The programs are [speed.py](speed.py) and [speed.c](speed.c).

<a id="sm-18"></a>
## `SM-18` The Strip in Slow Motion
<!-- Slow Motion | One fill, with a clock | What is read and written at which moment, from 0 to 8 and back -->
The first eight places of Perla's quiet morning take a computer a few microseconds, in Python. Here they are, one by one, with the time at which each was finished. The program is the one with the last coin, step 4 of [BY-29](#by-29). (The first 0.58 µs go into checking the input and making the two lists.)

![An animation of the strip. Place by place from 1 to 8 is filled. Each step marks the places that are read and shows the number and the last coin. Then the way back jumps from 8 to 4 to 0](./figures/slow.svg)

*Figure 18: Eight cells and sixteen looks to the left. From 6 on each cell looks at three earlier ones. Times measured by speed.py.*

| Finished after | Place | Reads | Writes | Last coin |
|---:|---:|---|---:|---:|
| 0.67 µs | 1 | 0 → 0 coins | 1 | 1 |
| 0.77 µs | 2 | 1 → 1 | 2 | 1 |
| 0.85 µs | 3 | 2 → 2 | 3 | 1 |
| 1.03 µs | 4 | 3 → 3, **0 → 0** | 1 | 4 |
| 1.19 µs | 5 | **4 → 1**, 1 → 1 | 2 | 1 |
| 1.40 µs | 6 | 5 → 2, 2 → 2, **0 → 0** | 1 | 6 |
| 1.60 µs | 7 | **6 → 1**, 3 → 3, 1 → 1 | 2 | 1 |
| 1.83 µs | 8 | 7 → 2, **4 → 1**, 2 → 2 | 2 | 4 |
| 0.10 µs more | way back | last coin of 8, then of 4 | 4, 4 | |

Place 5 can be reached from 4 or from 1 with the same number of coins, 1. The first one wins, because the program replaces a best choice only if the new one is better. That's the tie from [TA-12](#ta-12) at work.

Enno's way through the same eight cells begins at the other end. He opens 8, then 7, 6, 5, 4, 3, 2, 1 and 0, all of them waiting. Then the answers come back in the order 0, 1, 2, up to 8. **The cells are finished in the same order in both ways.** Top-down only pays for finding it, with one call for each look: about twice the time per cell here.

<a id="me-19"></a>
## `ME-19` One Row in Place of a Hundred
<!-- Memory & Speed | What a cell costs | Which rows may be thrown away, and the thing that went into the bag three times -->
In the table of the bag each row reads only the row directly above it. So nobody needs the older ones. The large bag shrinks from 8 MB to one row of 80 KB, a hundredth.

Look at the table as it lies in memory, with 4 bytes per number, the lowest byte first:

```text
$ python3 payload.py
160 bytes for 40 cells
  0 nothing 00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000
 32 soap    00000000 02000000 02000000 02000000 02000000 02000000 02000000 02000000
 64 honey   00000000 02000000 05000000 07000000 07000000 07000000 07000000 07000000
 96 cheese  00000000 02000000 05000000 07000000 07000000 09000000 0b000000 0e000000
128 oil     00000000 02000000 05000000 07000000 07000000 09000000 0b000000 0e000000
cheese at 7 kg: byte 124 reads byte 92 and byte 72
```

`0e000000` is 14. The cell at byte 124 reads two places, 32 and 52 bytes in front of it. If there's only **one** row, both of them lie in that row: the cell itself with its old value, and the one five places to the left.

And there's the trap. The place to the left must still hold the value from **before** this thing. So the row has to be overwritten **from the right to the left**: then everything to the left is still old.

![An animation with two rows. Above, the row is overwritten from the right: at 4 kilos the place for 2 kilos is still old, so the honey counts once. Below, it's overwritten from the left: the place for 2 kilos already has the honey in it, and it's counted a second time](./figures/row.svg)

*Figure 19: One row, the same rule, two directions. From the left, the honey is put into a bag that already has honey in it.*

| Step for the honey (2 kg, 5) | From the right | From the left |
|---|---|---|
| Before | 0 2 2 2 2 2 2 2 | 0 2 2 2 2 2 2 2 |
| First cell | 7 kg reads 5 kg: 2 + 5 = 7 | 2 kg reads 0 kg: 0 + 5 = 5 |
| At 4 kg | reads 2 kg, still 2: 7 | reads 2 kg, already 5: **10** |
| At the end | 0 2 5 7 7 7 7 7 | 0 2 5 7 10 12 15 17 |

Nothing crashes, and the number looks fine. The program of step 6 has a word for each direction. This is the wrong one:

```text
$ python3 step6.py up
kilos        0  1  2  3  4  5  6  7
+ soap       0  2  4  6  8 10 12 14
+ honey      0  2  5  7 10 12 15 17
+ cheese     0  2  5  7 10 12 15 17
+ oil        0  2  5  7 10 12 15 17
the table of step 5 says 14 and this row says 17
```

17 is honey three times and soap once, 7 kg. [checks.py](checks.py) runs both directions over every bag with up to six things of 0 to 3 kg and worth 1 to 3, with a limit of 6 kg:

```text
$ python3 checks.py
coins: 1,664 questions, all coin sets out of 1 to 7, amounts 0 to 12
tills: 3,159 questions, 0 to 2 of each coin from 1 to 5
bags: 18,564 with 0 to 6 things, the loop upwards is wrong for 16,934 of them
words: 132,496 pairs of up to 5 letters out of a, b, c
rows: 19,531 rows of up to 6 prices from 1 to 5, the list of endings is no answer for 3,639 of them
chains: 1,089, trees: 6,384, tours: 400 at random, strolls: 4,306, sums: 462
```

- **The wrong direction is the right program for another question.** If the shop has as many honeys as you like, the loop from the left gives exactly the best bag. The coins are such a case, and that's why the strip runs from left to right.
- **Why tests miss it**: a bag with one thing that fits only once gives the same answer in both directions. A test needs a light, valuable thing and room for two of it.
- **Two rows, an old and a new one,** cost twice the memory of one and don't have the trap: what's read is never overwritten. They have another advantage, which comes in [ME-21](#me-21).
- **What's lost is the way back.** The row knows that the best is 14, and nothing about cheese.

<a id="me-20"></a>
## `ME-20` The Way Back in Bits
<!-- Memory & Speed |  | How to read out the choices when the table has been thrown away -->
Enno wants the list for his bag, and the rows are gone. But the way back never needed the numbers. It needs one answer for each cell: did the thing come along here? That's one bit.

```text
$ python3 tricks.py bits
kilos   7 6 5 4 3 2 1 0
soap    1 1 1 1 1 1 1 0
honey   1 1 1 1 1 1 0 0
cheese  1 1 1 0 0 0 0 0
oil     0 0 0 0 0 0 0 0
worth 14 with cheese and honey
```

Read it from below. Oil at 7 kg: 0, not in the bag. Cheese at 7: 1, so it's in, and 2 kg are left. Honey at 2: 1, in, and 0 are left. Soap at 0: 0.

| For the large bag | Memory | Gives the choices |
|---|---:|---|
| Whole table, 8 bytes per cell | 8 MB | yes |
| One row | 80 KB | no |
| One row and a bit for each cell | 80 KB + 125 KB | yes |

**By hand** (**calc**): 100 things · 10,000 places = 1,000,000 bits = 125,000 bytes.

For two words a cell has three possible choices, so it takes 2 bits. Two genes of a million letters each would need 2 · 10¹² bits, 250 GB, for the way back. If that's too much, there's Hirschberg's idea from 1975 [[16]](#r16), made for two words: keep only rows, and find the point where the best way crosses the middle, by filling the upper half from above and the lower half from below. Then do the same for each half. That computes about twice as many cells, 1 + 1/2 + 1/4 and so on, and needs only a few rows. For the two genes that's some megabytes.

<a id="me-21"></a>
## `ME-21` Time per Cell
<!-- Memory & Speed |  | Why the same table takes 0.1 or 0.8 ns per cell, and what a neighbor has to do with it -->
All these tables do nearly the same for a cell: read two or three numbers, compare, write one. Yet their times are far apart.

```text
$ python3 speed.py
bag: whole table                   0.821 ns per cell     0.821 ms in all
bag: one row, from the right       0.558 ns per cell     0.558 ms in all
bag: one row, compiler told        0.136 ns per cell     0.136 ms in all
bag: two rows                      0.109 ns per cell     0.109 ms in all
bag: two rows, cell by cell        0.672 ns per cell     0.672 ms in all
coins 1, 4, 6                      4.433 ns per cell     4.433 ms in all
coins 1000, 4000, 6000             0.873 ns per cell     0.873 ms in all
words: row by row                  1.255 ns per cell     1.255 ms in all
words: diagonals                   0.243 ns per cell     0.243 ms in all
words: diagonals, cell by cell     1.050 ns per cell     1.050 ms in all
sums: a byte per cell              0.436 ns per cell     0.436 ms in all
sums: a bit per cell               0.014 ns per cell     0.014 ms in all
Python 3.15.3, amount 300
coins in Python: strip                     182 ns per cell
coins in Python: notebook, a dict          384 ns per cell
coins in Python: notebook, lru_cache       444 ns per cell
```

![Bars with the time per cell. Bag in one row and cell by cell in two rows take about 0.6 ns, two rows with four at a time about 0.1. Coins 1, 4, 6 take more than 4 ns, coins 1000, 4000, 6000 about 1](./figures/speed.svg)

*Figure 20: The same amount of arithmetic, and about forty times between the fastest and the slowest bar. What decides is which cells have to wait. Measured by speed.py.*

**Four cells at once.** A processor can add and compare several numbers in one instruction. That's [SIMD](../../../hardware-silicon/cpu-execution/simd-instructions/README.md), and a compiler uses it by itself if it can be sure that the cells don't lean on each other. With an old and a new row it's sure: 0.109 ns per cell. The control run is the same loop with this switched off: 0.672 ns.

**Why one row is slower.** Here the loop reads and writes the same row. The compiler does build a fast version, but puts a check in front of it: if the places that are read and those that are written overlap, take the slow way. In one row they nearly always overlap. The run "compiler told" is the control: there the program promises that the order is harmless, which is true from the right to the left. That makes 0.136 ns, about the same as two rows. The promise is dangerous, since nobody checks it. Two rows need no promise.

**Waiting for the neighbor.** On the strip each place reads the one just before it, because of the coin 1. The processor can't start a cell before the last one is finished, and that takes 4.433 ns, about 11 cycles. The control has coins of 1000, 4000 and 6000 and the same loop: 0.873 ns. Nothing but the distance has changed.

**Two words: turn the grid.** Each cell reads its left neighbor, so a row can't be done at once. But the cells on a slanting line, from the lower left to the upper right, don't read each other. They read the two lines before.

![Two grids with arrows. On the left the cells of a row wait for each other. On the right the cells on one slanting line are filled at the same time, and lean on the two lines before](./figures/waves.svg)

*Figure 21: The same cells and the same arrows. Only the order is another one, and suddenly there's a whole line of cells that can be done together. The look to the upper left is left out here. It reaches two lines back.*

By rows it's 1.255 ns per cell, by slanting lines 0.243. The control, by slanting lines but cell by cell, takes 1.050. So the gain comes from the several cells at once, and the order only makes that possible. Slanting lines aren't the only arrangement, and not the fastest one. Farrar's "striped" order of the cells for comparing genes was 2 to 8 times as fast as other programs with SIMD, by his own measurement in 2007 [[17]](#r17).

**In Python** a cell takes about 182 ns, about forty times as long as the strip in C. The notebook costs twice as much as the strip. For a million cells that's still less than a second.

<a id="me-22"></a>
## `ME-22` 64 Cells at a Time
<!-- Memory & Speed |  | When a cell holds only yes or no, one instruction fills a whole stretch of the table -->
Sometimes Enno only asks: can I fill the bag to exactly 7 kg? Then a cell needs a single bit, and the row becomes one long number. Bit 7 says whether 7 can be made.

Adding a thing of 5 kg means: whatever could be made before can still be made, and also everything 5 higher. Move all bits 5 places to the left and lay them over the old ones. That's one shift and one OR:

```python
can |= can << kilos
```

```text
$ python3 tricks.py sums
start    000000000000001
+ 1 kg   000000000000011
+ 2 kg   000000000001111
+ 5 kg   000000111101111
+ 6 kg   111101111101111
```

Read it from the right: place 0 is the empty bag. With 1 and 2 kg all of 0 to 3 can be made. The 5 kg add 5 to 8, and 4 stays a hole. Bit 7 is there after the third thing.

A processor moves 64 bits with one instruction, so the large table takes 0.014 ns per cell, and a byte for each cell 0.436. A million cells are done in 0.014 ms. Python's whole numbers can be as long as you like, so the line above works there as it stands, for a row of any length.

In Python the direction trap is gone as well: `can << kilos` makes a new number from the old row before anything is overwritten. In C it's still there. The row is a list of numbers with 64 bits each that is moved in place, so `sums_bits` in [speed.c](speed.c) has to begin with the highest one. What's lost: a bit says "possible", not "how many" and not "how much it fetches".

<a id="me-23"></a>
## `ME-23` A Window over the Row
<!-- Memory & Speed |  | A limited number of each coin without trying each number of coins -->
At noon the till had one 4. In general it has some number of each coin, let's say up to 100 of each. The plain way tries for every amount: none of this coin, one, two, up to 100. That's a hundred looks per cell. There's a way that takes about one.

Follow one coin, the 4. The amount 40 can only come from 40, 36, 32 and so on. All amounts with the same remainder form a chain of their own, and on this chain the cell looks at **a window of the last 101 places**, and wants the smallest number in it. The next cell on the chain wants the same window, moved on by one. So most of the work is done twice.

Two thoughts make it cheap:

- **Make the candidates comparable.** From place j on the chain to place p it takes p − j more coins. So compare the values `row[j] − j`. They don't change when the window moves.
- **Throw away hopeless ones.** If a new candidate is at least as good as an older one, the older one never wins again: it's worse and it leaves the window earlier. What's left is a list whose values rise. The best stands in front.

`limited` in [tricks.py](tricks.py) does it with a double-ended queue, in 20 lines. `limited_slow` is the plain way:

```text
$ python3 tricks.py window
  100 of each coin: 1,000 takes 200 coins, looks   247,753 and  3,201
  200 of each coin: 1,000 takes 167 coins, looks   385,903 and  3,401
 1000 of each coin: 1,000 takes 167 coins, looks   711,253 and  3,500
```

Each place enters the list once and leaves it at most once, so the work no longer depends on the number of coins. That's the kind of sum that [Amortized Analysis](../../asymptotic-analysis/amortized-analysis/README.md) explains. With 100 of each coin the amount of 1,000 takes 200 coins, because there aren't enough 6s. With plenty it's 167.

**When it pays.** Only if there are many pieces of each kind. With one or two of each, the plain loop is shorter and just as fast.

This is one of several ways to make the transition cheaper. They all ask the same question: does the best choice of the next cell have something to do with the best choice of this one?

<a id="li-24"></a>
## `LI-24` State Space Explosion
<!-- Limits | Where tables end | Every further fact multiplies the table, and Bellman's two famous names -->
Every fact in the state multiplies the table. Suppose each fact can have 100 values:

| Facts in the state | Cells | With 8 bytes each |
|---:|---:|---:|
| 1 | 100 | 800 bytes |
| 2 | 10,000 | 80 KB |
| 3 | 1,000,000 | 8 MB |
| 4 | 100,000,000 | 800 MB |
| 6 | 1,000,000,000,000 | 8 TB |

A robot arm with six joints is at the bottom of this table, and there every joint has a speed as well. Richard Bellman, who gave the method its name, also gave this trouble one: the **curse of dimensionality** [[23]](#r23).

**About the first name.** Bellman told the story in his autobiography, which Dreyfus reprints [[1]](#r1). In the autumn of 1950 he worked at RAND, an institute paid by the US Air Force, on decisions in many steps. The Secretary of Defense was a man named Wilson, who "had a pathological fear and hatred of the word, research". So Bellman looked for a name that would hide the mathematics. "Programming" meant planning, "dynamic" sounded good and could hardly be used in a bad sense, and "it was something not even a Congressman could object to".

The dates don't quite fit. Charles Wilson took office on January 28, 1953 [[3]](#r3), and Bellman's paper "On the Theory of Dynamic Programming" had appeared in August 1952 [[2]](#r2). There's also a second answer. Harold Kushner told the story in 2004 with an assistant secretary of the Air Force in place of Wilson, and with him the dates would be no trouble. But when Kushner asked Bellman himself, the answer was another one: he wanted to upstage Dantzig's **linear programming** by adding "dynamic". Kushner thought that both reasons may be true [[22]](#r22). So the name hides the mathematics by Bellman's own account, and why he really chose it stays open.

What helps against the curse, in the order in which to try it:

1. **Leave facts out** that follow from others, or that don't change the rest ([PS-08](#ps-08)).
2. **Visit only what's reached.** A memo in a dict holds the states that come up, not all that could.
3. **Make steps coarser**: 10 values in place of 100 for each of six facts are a million cells. The answer is then only near the best one, and how near has to be tested.
4. **Keep only the most promising states** in each step, a few thousand, say. That's **beam search**. It's fast and gives no guarantee: the best way may begin with a state that looked bad. Enno's rule is a beam of one, and it missed 4 and 4.
5. **Replace the table by a formula or a trained network** that estimates the value of a state. That's how machines learned to play Go, where no table could hold the positions. Such an estimate can be wrong anywhere.

The first two keep the exact answer. The other three give it up.

<a id="li-25"></a>
## `LI-25` Incomplete Memo Keys
<!-- Limits |  | The cached answer that depended on something that isn't in the key -->
A memo gives back an answer because the question looks the same. If the answer also depended on something that the question doesn't mention, it's the answer to another question. That's the single 4 again, and it's hard to find, because nothing in the program looks wrong.

[BY-30](#by-30) lets you cause it. What comes out there is worth knowing beforehand: with the 1 tried first, 8 of 31 amounts are wrong. With the 6 tried first, **none** is, although the key is just as incomplete. Whether the fault shows depends on the order in which questions arrive. So a small test passes, a refactoring that swaps two lines "breaks" it, and the search begins in the wrong place.

Python has a memo ready, `functools.lru_cache`. It uses the arguments as the key, and three things aren't in there:

```python
# Three things that a notebook in Python forgets. python3 keys.py
from functools import lru_cache

@lru_cache(maxsize=None)
def label(amount, what):
    return f"{amount} {what}"
print("1. equal is not the same: ", label(1, "kg"), "|", label(1.0, "kg"), "|", label(True, "kg"))

coins = [1, 4]
@lru_cache(maxsize=None)
def fewest(amount):
    return 0 if amount == 0 else 1 + min(fewest(amount - c) for c in coins if c <= amount)
before = fewest(6)
coins.append(6)                             # a new coin is minted, and the notebook doesn't know
print("2. a value from outside:  ", before, "|", fewest(6), "|", end=" ")
fewest.cache_clear()
print(fewest(6))

@lru_cache(maxsize=None)
def shares(amount):
    return [amount // 2, amount - amount // 2]
shares(8).append(99)                        # the caller writes into the notebook
print("3. a list that is shared: ", shares(8))
```

```text
$ python3 keys.py
1. equal is not the same:  1 kg | 1 kg | 1 kg
2. a value from outside:   3 | 3 | 1
3. a list that is shared:  [4, 4, 99]
```

1. **Equal isn't the same.** `1`, `1.0` and `True` are equal in Python, so here they share an entry. The manual says that they "usually" do. With a single argument CPython keeps the whole number 1 apart, and 1.0 and `True` still share. Don't rely on either: `typed=True` separates them [[14]](#r14).
2. **Values from outside.** `coins` isn't an argument. After the 6 was minted, the memo still says 3 for the amount of 6, in place of 1. Pass everything as an argument that changes the answer, or clear the cache when it changes.
3. **A list that everybody shares.** The memo gives out the list itself, not a copy. One caller writes into it, and all later ones get it. Return something that can't be changed, such as a tuple.

A check against all three: **run the same questions with the memo switched off and compare**, in different orders. That's why the tests on this page always have a plain program beside the table.

A cache of a web server is the same thing on a larger scale. Its key has to hold the language, the currency and the user if the page depends on them.

<a id="rc-26"></a>
## `RC-26` System R & PostgreSQL
<!-- Real Cases | Three systems and their state | How a database finds the order for its joins, and why PostgreSQL stops at 12 tables -->
**What people wanted.** In the 1970s IBM built System R, one of the first databases that understood SQL. A question said what to find, and no longer how. To answer one that needs data from several tables, the machine has to put them together two at a time. That's a **join**. The result is the same in every order, and the time isn't: one order goes through a few hundred rows, another one through millions.

**What happens inside.** For n tables there are n! orders to add one after the other. Selinger and her colleagues wrote in 1979 that most of this is wasted: once some tables are joined, how the next one is added doesn't depend on the order in which the first ones came together [[5]](#r5). So the state is a **set of tables**, as on Perla's tour. The program finds the best way for each table alone, then for each pair, then for each three.

**The fact that was nearly forgotten.** The set isn't enough. One way may be a bit dearer and deliver its rows already **sorted**, and that can save a whole sort later. If the table kept only the cheapest way, that one would be lost. So they added a fact to the state: the "interesting order" of the rows. They need at most 2ⁿ cells times the number of interesting orders, and reported that joins of 8 tables were optimized in a few seconds.

**Today.** PostgreSQL still fills such a table, with one difference: System R added one table at a time to a group, and PostgreSQL also joins two groups. A cell tries every pair of smaller groups that make it up. The comment in its source calls it "the dynamic-programming algorithm we must employ", with as many levels as there are tables [[7]](#r7), and its manual names System R as the origin [[8]](#r8). Three settings protect it from the exponential table, with these defaults in version 19 [[6]](#r6):

| Setting | Default | What it does |
|---|---:|---|
| `geqo_threshold` | 12 | From 12 tables on, a random search (a genetic algorithm) takes over, without a guarantee for the best order. |
| `join_collapse_limit` | 8 | Tables written with `JOIN ... ON` are planned together in groups of at most 8. |
| `from_collapse_limit` | 8 | The same for subqueries. |

How fast does it grow? [plan.py](plan.py) starts a PostgreSQL of its own with small tables, switches the random search off and asks only for the plan. In a **chain** each table is linked to the next. In a **star** all are linked to the one in the middle.

```text
$ python3 plan.py
17.10 12 8 8
tables  chain: groups  pairs       ms  star: groups   pairs        ms
     2              3      1     0.02             3       1      0.07
     4             10     10     0.05            11      12      0.11
     6             21     35     0.11            37      80      0.25
     8             36     84     0.21           135     448      0.82
    10             55    165     0.35           521    2304      3.69
    12             78    286     0.56          2059   11264     19.11
    13             91    364     0.69          4108   24576     48.91
star against chain, 13 tables: 68 times as many pairs, 70 times as long
both shapes, from 8 tables on: 1.6 to 2.5 us for a pair, 5.8 to 11.9 us for a group
star with 13 tables, with the settings as they come: 12.55 ms
the same written with JOIN ... ON:                   1.06 ms
```

![Dots for the planning time from 2 to 13 tables. For a chain it stays below 1 ms. For a star it rises to about 50 ms at 13 tables](./figures/planning.svg)

*Figure 22: Not the number of tables decides, but in how many ways the groups that hang together can be made of two smaller ones. For a chain of 13 tables it's 364 pairs, for a star 24,576. The vertical axis is logarithmic. Measured by plan.py.*

**By hand** (**calc**): in a chain a group is a stretch, and 13 tables have 13 · 14 / 2 = 91 stretches. In a star, any choice of the 12 outer tables hangs together with the middle one: 2¹² = 4,096, plus the 12 outer ones alone, makes 4,108. The pairs explain the time better than the groups: a group of the middle and k outer tables can be split in k ways, and over all groups that's 12 · 2¹¹ = 24,576. The two lines below the table are the test. From 8 tables on, a pair takes 1.6 to 2.5 µs in both shapes. A group takes 5.8 to 11.9 µs, and it gets dearer with every table.

**What to take from it.** The last two lines of the output show how much the settings and the writing decide. With commas and 13 tables the random search takes over, with `JOIN ... ON` the limit of 8 cuts the question into pieces. Both are quicker to plan, and both may miss the best order. A long report that runs for minutes is worth a second of planning: for that session one can raise `join_collapse_limit` and `geqo_threshold`. For a short query that runs a thousand times a second it isn't.

In the language of the stall: System R wrote under each heap of tables the cheapest way to get there, and a second number for the way that leaves the rows sorted.

<a id="rc-27"></a>
## `RC-27` TeX and the Whole Paragraph
<!-- Real Cases |  | Why a line can be made worse to save the next one, with numbers from a book of 700 pages -->
**What people saw.** For centuries a typesetter filled one line after the other in a small tray, the composing stick. When the line was nearly full, they decided where it ends, and evened out the spaces. Most programs did the same: take as many words as fit, then go on. Sometimes this leaves a line with ugly wide gaps, although the line before could have helped.

![A composing stick, a metal tray, with three lines of metal letters in Thai script](./figures/composing-stick.jpg)

*Figure 23: The device from before computers. Look at the blank pieces between the words and at the ends: the space in a line was put in by hand, line by line. Thai type in the Bangkok National Museum. Photo: Paul\_012, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Thai_movable_type_on_composing_stick,_Bangkok_National_Museum.jpg). Scaled down.*

**What happens inside.** Donald Knuth and Michael Plass gave every line a price: the more its spaces have to be stretched or squeezed, the dearer. They look for the breaks with the lowest sum over the **whole** paragraph [[9]](#r9). The state is a place where a line may end. For what follows, it hardly matters how the lines above were broken. **Hardly**: a very tight line above a loose one looks bad, and so do two hyphens in a row, and both cost extra. So the state also says in which of four classes the last line falls, from tight to very loose. That's Perla's second strip again.

The sentence below is the one from their paper. [wrap.py](wrap.py) breaks it for 40 letters in a line, first greedily, then as a whole. Its price is simpler than theirs: the empty places at the end of each line, squared, and no extra cost for neighbors. So the place alone is enough. The last line costs nothing.

```text
$ python3 wrap.py
line by line: 66
  |In olden times when wishing still helped| 0 empty
  |one, there lived a king whose daughters | 1 empty
  |were all beautiful; and the youngest was| 0 empty
  |so beautiful that the sun itself, which | 1 empty
  |has seen so much, was astonished        | 8 empty
  |whenever it shone in her face.          | 10 empty
as a whole: 30
  |In olden times when wishing still helped| 0 empty
  |one, there lived a king whose daughters | 1 empty
  |were all beautiful; and the youngest    | 4 empty
  |was so beautiful that the sun itself,   | 3 empty
  |which has seen so much, was astonished  | 2 empty
  |whenever it shone in her face.          | 10 empty
```

![The same paragraph twice. On the left, line 5 has 8 empty places. On the right, no line but the last has more than 4](./figures/paragraph.svg)

*Figure 24: On the right, the third line gives up a word that would have fit. That costs 16 there, 9 and 4 in the next two lines, and saves the 64 of the fifth. Computed by wrap.py.*

The squares are what makes it work. Both versions have 10 empty places in the first five lines. Only the square says that 8 in one line are worse than 4, 3 and 2 in three.

**The numbers of a real book.** The first large book that TeX set with it was the second volume of Knuth's own *The Art of Computer Programming*, 700 pages with 5,526 paragraphs and 21,057 lines. The main loop ran 274,102 times, about 50 times per paragraph, and 64,003 breaks were worth keeping, about 12 per paragraph [[9]](#r9). The trick behind these small numbers is a short list of "active" breaks: a break that lies too far back for the line that is being filled can't be its beginning any more and is dropped. So the time grows with the length of the paragraph and with the words in a line, and not with the square of the paragraph.

**What was changed, and what wasn't.** TeX still does it. Browsers filled line after line for decades. The CSS setting `text-wrap: pretty` lets them do better: in 2025 the Safari team announced that theirs evaluates the whole paragraph, while Chrome's adjusts only the last four lines [[10]](#r10).

In the language of the stall: the greedy tray takes the 6 because it fits. The paragraph as a whole gives 4 and 4.

<a id="rc-28"></a>
## `RC-28` Ruby's Forgotten Round
<!-- Real Cases |  | A notebook made text search fast, and in version 3.3.0 it answered no where yes was right -->
**What people wanted.** Programs search text with patterns, called **regular expressions**. Some patterns make the search try exponentially many ways, and attackers use that: one short text keeps a server busy for minutes. Ruby 3.2 got a cure that you know by now. The result depends only on the place in the pattern and the place in the text, so write down each pair that has failed, and never try it again [[13]](#r13).

**What people saw.** In December 2023, right after the release of Ruby 3.3.0, a developer reported four patterns that matched in Ruby 3.1.4 and no longer in 3.3.0 [[11]](#r11). The report's title names version 3.2 as well, and it notes for one of the four that it still worked in 3.2.2. That one is `/a(b+?c*){4,5}z/`: an `a`, then **four or five rounds** of "at least one `b`, then any number of `c`", then a `z`. For the text `abbbccbbbccbcbcz` the right answer is yes. They also found out that a pattern with a part for which Ruby switches the notebook off gives the right answer again.

**The cause.** With "four or five rounds" the place in the pattern and in the text aren't enough. The number of the round belongs to the state as well, and Ruby knew that: it's part of the place in its notebook. But the counter itself was wrong. It's raised when a round is finished. If the notebook then said "failed here before", the search went back, and **nobody took the counter back down**. From then on it was too high, and the next questions were looked up under the wrong round. The repair is dated December 29, 2023, and its center is one line [[12]](#r12):

```diff
         MATCH_CACHE_DEBUG_HIT;\
+        if (*pbegin == OP_REPEAT_INC) stkp->u.repeat.count--;\
         if (cache_opcode->lookaround_nesting == 0) goto fail;\
```

![Two columns with three steps each. On the left the counter goes from 5 back to 4, and the next round is looked up as round 5 at place 10, which is in the notebook. On the right the counter stays at 5, and the next round is looked up as round 6 at place 10, which nobody has written down](./figures/counter.svg)

*Figure 25: The first moment at which the two versions part, in the model below. From here on the faulty one looks up its questions under the wrong round.*

[regexmemo.py](regexmemo.py) is a small model of it for this one pattern, not Ruby's code. It has the notebook in three versions: right, with the counter that isn't taken back, and with a key that has no round in it at all.

```text
$ python3 regexmemo.py
Python's re: True
right      : match True   notebook used 10 times, count at the end 0
stale count: match False  notebook used  7 times, count at the end 7
no count   : match False  notebook used 11 times, count at the end 0
wrong for 8,191 texts: {'right': 0, 'stale count': 789, 'no count': 1573}
```

The model says no to the reported text, as Ruby 3.3.0 did, and at the end its counter stands at 7 in place of 0. Of all 8,191 texts with up to twelve `b` and `c` between `a` and `z`, the version with the stale counter gets 789 wrong. Python's own `re` is the judge. All errors are of a quiet kind: a "no" without any message.

**What was changed.** The repair went into the branch for 3.3. For the 3.2 branch the report says that the change couldn't be merged cleanly, and asks for a separate patch. What became of that isn't in the report. The new line isn't in the source of 3.2.9 [[24]](#r24), and whether that version was repaired in another way isn't known here.

**What to take from it.** The state had been thought through, and the fault was in keeping it up to date on the way that is rarely taken. The reporter found it with a script that generates patterns. Compare the fast version with the plain one on thousands of small random questions: that finds what a list of thought-out tests doesn't.

In the language of the stall: Perla had two strips, one with and one without the 4. But when a customer changed their mind, she forgot to put the 4 back into the till.

# Build your own
You build Perla's strip and Enno's bag in six short steps. All you need is Python 3.9 or later. Put the files into one folder, since each step uses the ones before it.

<a id="by-29"></a>
## `BY-29` From Coins to the Bag
<!-- Build Your Own | Six steps | Ask, note, fill, walk back, pack, and shrink to one row -->
**Step 1: ask for the last coin.** The whole rule in three lines. `CANNOT` is infinity: it loses every comparison, so an impossible amount never wins.

```python
# How few coins make one amount? Ask for every coin that could be the last one. python3 step1.py
COINS = (1, 4, 6)
CANNOT = float("inf")                   # "infinity": this amount can't be paid

def fewest(amount):
    if amount == 0:
        return 0
    return min((1 + fewest(amount - last) for last in COINS if last <= amount), default=CANNOT)

if __name__ == "__main__":
    for amount in (4, 7, 8, 12):
        print(f"{amount:3} needs {fewest(amount)} coins")
```

```text
$ python3 step1.py
  4 needs 1 coins
  7 needs 2 coins
  8 needs 2 coins
 12 needs 2 coins
```

**Step 2: Enno's notebook.** `plain` is step 1 with a counter for the calls. `noted` looks into the notebook first, and writes into it at the end.

```python
# The same questions with Enno's notebook: ask once, write it down. python3 step2.py, or python3 step2.py deep
import sys
from step1 import COINS, CANNOT

def plain(amount):                      # returns (coins, calls)
    best, calls = (0 if amount == 0 else CANNOT), 1
    for last in COINS:
        if last <= amount:
            coins, more = plain(amount - last)
            best, calls = min(best, coins + 1), calls + more
    return best, calls

def noted(amount, notebook):            # the same with a notebook: {amount: coins}
    if amount in notebook:
        return notebook[amount], 1
    best, calls = (0 if amount == 0 else CANNOT), 1
    for last in COINS:
        if last <= amount:
            coins, more = noted(amount - last, notebook)
            best, calls = min(best, coins + 1), calls + more
    notebook[amount] = best
    return best, calls

if __name__ == "__main__":
    if sys.argv[1:] == ["deep"]:
        try:
            noted(5000, {})
        except RecursionError as error:
            print("5000 with a notebook:", type(error).__name__)
    else:
        print("amount  coins  calls without  calls with  lines in the notebook")
        for amount in (4, 8, 12, 20, 30):
            notebook = {}
            coins, few = noted(amount, notebook)
            assert plain(amount)[0] == coins
            print(f"{amount:6}  {coins:5}  {plain(amount)[1]:13,}  {few:10}  {len(notebook):21}")
```

```text
$ python3 step2.py
amount  coins  calls without  calls with  lines in the notebook
     4      1              6           6                      5
     8      2             31          17                      9
    12      2            143          29                     13
    20      4          3,053          53                     21
    30      5        139,576          83                     31
```

The last line is worth a second look: 31 lines in the notebook take the place of 139,576 calls.

**Step 3: Perla's strip.** No function calls itself any more. The loop goes through the amounts in an order in which everything is known already.

```python
# Perla's strip: fill it from left to right, no function calls itself. python3 step3.py
from step1 import COINS, CANNOT

def strip(amount, coins=COINS):
    best = [0] + [CANNOT] * amount
    for a in range(1, amount + 1):
        for last in coins:
            if last <= a and best[a - last] + 1 < best[a]:
                best[a] = best[a - last] + 1
    return best

if __name__ == "__main__":
    print("amount", *(f"{a:2}" for a in range(13)))
    print("coins ", *(f"{b:2}" for b in strip(12)))
    print("5,000 needs", strip(5000)[5000], "coins")
```

```text
$ python3 step3.py
amount  0  1  2  3  4  5  6  7  8  9 10 11 12
coins   0  1  2  3  1  2  1  2  2  3  2  3  2
5,000 needs 834 coins
```

**Step 4: the way back.** A second list keeps the last coin. New is also what the program refuses: a negative amount, and coins below 1. A coin of 0 would make `pay` run in a circle forever.

```python
# The strip with a second row, "which coin was the last", and the way back. python3 step4.py
def fill(amount, coins):
    if amount < 0 or any(c < 1 for c in coins):
        raise ValueError("an amount from 0 on, and coins from 1 on")
    best, last = [0] + [None] * amount, [None] * (amount + 1)
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a and best[a - coin] is not None:
                if best[a] is None or best[a - coin] + 1 < best[a]:
                    best[a], last[a] = best[a - coin] + 1, coin
    return best, last

def pay(amount, coins):                 # a list of coins, or None if it can't be paid
    best, last = fill(amount, coins)
    if best[amount] is None:
        return None
    given = []
    while amount > 0:
        given.append(last[amount])
        amount -= last[amount]
    return given

if __name__ == "__main__":
    best, last = fill(12, (1, 4, 6))
    print("amount   ", *(f"{a:2}" for a in range(13)))
    print("coins    ", *(f"{b:2}" for b in best))
    print("last coin", *(f"{x or '-':>2}" for x in last))
    for amount, coins in ((8, (1, 4, 6)), (27, (1, 4, 6)), (8, (4, 6)), (7, (4, 6))):
        print(f"{amount} with coins {coins}: {pay(amount, coins)}")
```

The output stands in [TA-12](#ta-12).

**Step 5: the bag.** Now the table has two directions, and the way back compares each row with the one above.

```python
# Enno's bag: each thing is there once. A table, and the way back through it. python3 step5.py
THINGS = [("soap", 1, 2), ("honey", 2, 5), ("cheese", 5, 9), ("oil", 6, 10)]    # name, kilos, worth

def fill(things, limit):
    if limit < 0 or any(kilos < 0 for _, kilos, _ in things):
        raise ValueError("no negative weights")
    table = [[0] * (limit + 1)]                         # row 0: no thing may come along
    for _, kilos, worth in things:
        above, row = table[-1], []
        for c in range(limit + 1):
            leave = above[c]
            take = above[c - kilos] + worth if kilos <= c else 0
            row.append(max(leave, take))
        table.append(row)
    return table

def packed(things, table):                              # the names, read backwards
    c, names = len(table[0]) - 1, []
    for i in range(len(things), 0, -1):
        if table[i][c] != table[i - 1][c]:              # the number changed: this thing came along
            names.append(things[i - 1][0])
            c -= things[i - 1][1]
    return names

if __name__ == "__main__":
    table = fill(THINGS, 7)
    print("kilos      ", *(f"{c:2}" for c in range(8)))
    for name, row in zip(["nothing"] + ["+ " + t[0] for t in THINGS], table):
        print(f"{name:11}", *(f"{x:2}" for x in row))
    print("worth", table[-1][-1], "with", " and ".join(packed(THINGS, table)))
```

The output stands in [TA-11](#ta-11).

**Step 6: one row.** `reversed` is the whole difference between "each thing once" and "as many as you like".

```python
# One row instead of a table. python3 step6.py, and python3 step6.py up for the wrong direction
import sys
from step5 import THINGS, fill

def one_row(things, limit, up=False, show=False):
    if limit < 0 or any(kilos < 0 for _, kilos, _ in things):
        raise ValueError("no negative weights")
    row = [0] * (limit + 1)
    for name, kilos, worth in things:
        places = range(kilos, limit + 1)                # the places where the thing fits
        for c in places if up else reversed(places):
            row[c] = max(row[c], row[c - kilos] + worth)
        if show:
            print(f"+ {name:9}", *(f"{x:2}" for x in row))
    return row

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["up"]):
        sys.exit("python3 step6.py, or python3 step6.py up")
    up = sys.argv[1:] == ["up"]
    print("kilos      ", *(f"{c:2}" for c in range(8)))
    row = one_row(THINGS, 7, up, show=True)
    print("the table of step 5 says", fill(THINGS, 7)[-1][-1], "and this row says", row[-1])
```

New is also a check, as in step 5: a negative weight is refused. Its output has the same rows as the table of step 5. `python3 step6.py up` runs in the wrong direction, see [ME-19](#me-19).

<a id="by-30"></a>
## `BY-30` Forget a Fact
<!-- Build Your Own |  | Cause the noon mistake yourself, and see how it hides -->
Only one coin of 4 is left. The program asks correctly, with the amount and the number of 4s. With `forget` it writes the answer under the amount alone.

```python
# Break it: only one coin of 4 is left in the till, and the notebook forgets to write that down. python3 forgot.py
CANNOT = float("inf")

def fewest(amount, fours, coins, notebook, forget):
    if amount == 0:
        return 0
    question = amount if forget else (amount, fours)    # what the answer is written under
    if question not in notebook:
        best = CANNOT
        for last in coins:
            if last <= amount and (last != 4 or fours > 0):
                best = min(best, 1 + fewest(amount - last, fours - (last == 4), coins, notebook, forget))
        notebook[question] = best
    return notebook[question]

if __name__ == "__main__":
    print("amount  right  forgot, tries 1 first  forgot, tries 6 first")
    wrong = [0, 0]
    for amount in range(31):
        right = fewest(amount, 1, (1, 4, 6), {}, False)
        small, large = (fewest(amount, 1, coins, {}, True) for coins in ((1, 4, 6), (6, 4, 1)))
        wrong = [wrong[0] + (small != right), wrong[1] + (large != right)]
        if amount in (4, 7, 8, 12, 14, 16):
            print(f"{amount:6}  {right:5}  {small:21}  {large:21}")
    print("wrong among 0 to 30:", *wrong)
```

```text
$ python3 forgot.py
amount  right  forgot, tries 1 first  forgot, tries 6 first
     4      1                      1                      1
     7      2                      2                      2
     8      3                      2                      3
    12      2                      2                      2
    14      4                      3                      4
    16      3                      3                      3
wrong among 0 to 30: 8 0
```

For 8 the forgetful notebook says 2. Trying the 1 first, it has gone down to 4, 3, 2, 1 and 0 while the 4 was still in the till, and has noted "4 takes one coin". Later it gives the 4 away, asks for 4 again, and gets the old answer.

In the last column the 6 is tried first, and all 31 answers are right. **The key is just as wrong.** The questions only happen to come in an order in which it doesn't matter. Change the coins or the order, and it may matter again.

Measure it, too: `python3 speed.py` in the folder of this page prints the time per cell. It compiles a small program in C, so a compiler has to be there: on a Mac it comes with `xcode-select --install`, on Linux with the package `gcc` or `clang`.

<a id="by-31"></a>
## `BY-31` Exercises
<!-- Build Your Own |  | Four tasks from easy to hard, with answers that have run -->
**1. How many ways?** In how many ways can 8 be paid with 1, 4 and 6? Count once so that 4, 1, 1, 1, 1 and 1, 4, 1, 1, 1 are the same, and once so that they're different.

<details><summary>Answer</summary>

Put a sum in place of the minimum, and begin with one way for 0. What's counted depends on the order of the loops. Coin outside: all 1s are decided before the first 4 comes, so every heap is counted once. Amount outside: each amount asks for the last coin, so every order is counted.

If the 4 is in the list twice, a minimum looks at the same place twice, and that changes nothing. A sum adds that place twice, as if there were two kinds of 4. And a coin of 0 would add a cell to itself. Both give a wrong number in silence, so `check` refuses them.

```python
# In how many ways can 8 be paid? The order of the two loops decides what is counted. python3 ex1.py
def check(amount, coins):
    if amount < 0 or any(c < 1 for c in coins) or len(set(coins)) < len(coins):
        raise ValueError("an amount from 0 on, and coins from 1 on, each named once")

def heaps(amount, coins):               # 4 + 1 + 1 + 1 + 1 and 1 + 4 + 1 + 1 + 1 are the same
    check(amount, coins)
    ways = [1] + [0] * amount
    for coin in coins:                  # coin by coin, as with the bag
        for a in range(coin, amount + 1):
            ways[a] += ways[a - coin]
    return ways[amount]

def rows(amount, coins):                # here they are different
    check(amount, coins)
    ways = [1] + [0] * amount
    for a in range(1, amount + 1):      # amount by amount, as on the strip
        for coin in coins:
            if coin <= a:
                ways[a] += ways[a - coin]
    return ways[amount]

if __name__ == "__main__":
    print("8 as a heap of coins:", heaps(8, (1, 4, 6)), "ways")
    print("8 as a row of coins: ", rows(8, (1, 4, 6)), "ways")
```

```text
$ python3 ex1.py
8 as a heap of coins: 4 ways
8 as a row of coins:  10 ways
```

The four heaps are eight 1s, one 4 with four 1s, two 4s, and one 6 with two 1s.
</details>

**2. A till with a limited number of each coin.** Write `pay(amount, till)` that returns the coins, for a till such as `{1: 10, 4: 1, 6: 10}`.

<details><summary>Answer</summary>

Decide the kinds of coin in a fixed order, as with the bag. The state is: the first i kinds are decided, and the amount. The choice is how many of this kind. The way back asks the same question again for each kind.

```python
# The till has a number of each coin. State: how many kinds are allowed, and the amount. python3 ex2.py
CANNOT = float("inf")

def pay(amount, till):                  # till: {coin: how many are there}
    if amount < 0 or any(coin < 1 or many < 0 for coin, many in till.items()):
        raise ValueError("an amount from 0 on, and coins from 1 on")
    table = [[0] + [CANNOT] * amount]
    kinds = sorted(till)
    for coin in kinds:
        above, row = table[-1], []
        for a in range(amount + 1):
            most = min(till[coin], a // coin)
            row.append(min(above[a - n * coin] + n for n in range(most + 1)))
        table.append(row)
    if table[-1][amount] == CANNOT:
        return None
    given = []
    for i in range(len(kinds), 0, -1):  # the way back: how many of this kind?
        n = next(n for n in range(till[kinds[i - 1]] + 1)
                 if n * kinds[i - 1] <= amount and table[i - 1][amount - n * kinds[i - 1]] + n == table[i][amount])
        given += [kinds[i - 1]] * n
        amount -= n * kinds[i - 1]
    return given

if __name__ == "__main__":
    print("many fours:   ", pay(8, {1: 10, 4: 10, 6: 10}))
    print("one four:     ", pay(8, {1: 10, 4: 1, 6: 10}))
    print("and one 1:    ", pay(8, {1: 1, 4: 1, 6: 10}))
```

```text
$ python3 ex2.py
many fours:    [4, 4]
one four:      [6, 1, 1]
and one 1:     None
```

With one 4 it's 6, 1, 1, as in the scene. With a single 1 as well, 8 can't be paid any more.
</details>

**3. Two words in two rows.** How far apart are two words? Keep only two rows of the grid.

<details><summary>Answer</summary>

A cell reads the row above and its left neighbor in its own row. So an old and a new row are enough.

```python
# How far apart are two words? Two rows instead of the whole grid. python3 ex3.py
def distance(a, b):
    above = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        row = [i]
        for j, y in enumerate(b, 1):
            row.append(min(above[j] + 1, row[j - 1] + 1, above[j - 1] + (x != y)))
        above = row
    return above[-1]

if __name__ == "__main__":
    for a, b in (("perla", "pearl"), ("peach", "peaches"), ("", "coin"), ("same", "same")):
        print(f"{a!r} and {b!r}: {distance(a, b)}")
```

```text
$ python3 ex3.py
'perla' and 'pearl': 2
'peach' and 'peaches': 2
'' and 'coin': 4
'same' and 'same': 0
```

An empty word is a good test: the distance is then the length of the other one.
</details>

**4. The longest stroll.** Repair the problem that didn't fit in [PS-07](#ps-07): find the longest stroll between two villages that enters none twice.

<details><summary>Answer</summary>

Where I am isn't enough, so the set of villages that I've been to goes into the state. A `frozenset` is a set that can't be changed, and only such a thing can be a key.

```python
# The longest stroll that enters no village twice. State: where I am, and where I've been. python3 ex4.py
from functools import lru_cache

def stroll(roads, start, end):          # roads: {village: villages next to it}; returns the villages, or None
    @lru_cache(maxsize=None)
    def longest(here, been):
        if here == end:
            return (end,)
        ways = [longest(there, been | {there}) for there in roads[here] if there not in been]
        ways = [way for way in ways if way]
        return (here,) + max(ways, key=len) if ways else None
    return longest(start, frozenset([start]))

if __name__ == "__main__":
    triangle = {"Harbor": ["Mill", "Chapel"], "Mill": ["Harbor", "Chapel"], "Chapel": ["Harbor", "Mill"]}
    print("Harbor to Chapel:", stroll(triangle, "Harbor", "Chapel"))
    print("Harbor to Mill:  ", stroll(triangle, "Harbor", "Mill"))
```

```text
$ python3 ex4.py
Harbor to Chapel: ('Harbor', 'Mill', 'Chapel')
Harbor to Mill:   ('Harbor', 'Chapel', 'Mill')
```

With n villages there are up to n · 2ⁿ states. For 20 that's about 20 million, so this program ends somewhere there. No method is known that's fast for every large map.
</details>

The other programs of this page print the tables of Level 2 and 3: [count.py](count.py), [classics.py](classics.py), [tricks.py](tricks.py), [payload.py](payload.py), [keys.py](keys.py), [wrap.py](wrap.py), [regexmemo.py](regexmemo.py), [checks.py](checks.py), [speed.py](speed.py) and [plan.py](plan.py).

# Reference
To look things up.

<a id="rf-32"></a>
## `RF-32` What People Get Wrong
<!-- Reference | To look things up | Nine sentences that sound right and aren't -->
| People say | In fact |
|---|---|
| "Dynamic programming means filling a table." | The table is the last step. The work is the state and the transition. A recursive function with a memo is the same thing. |
| "Taking the best next step is dynamic programming." | That's a greedy rule. It never compares, and gives 6, 1, 1 for 8. |
| "It works for every problem that asks for a best." | Only if best parts make the best whole. The longest stroll fails on a triangle. With more in the state it can fit again. |
| "A memo makes every recursion fast." | Only if the same questions come back. And it doesn't help against depth. |
| "Bottom-up is always better." | It's faster per cell. If only a few of the possible states come up, top-down does far less. |
| "The direction of the loop is a matter of taste." | In one row it decides whether a thing can be taken once or without limit. |
| "n · W is polynomial." | In the value of W, not in its digits. One digit more makes ten times the table. |
| "One row saves memory, so it's faster." | It read and wrote the same row, and took five times as long per cell as two rows here, because the compiler was careful. |
| "The tests pass, so the key is complete." | A forgotten fact can stay invisible for one order of the questions and show up in another. |

<a id="rf-33"></a>
## `RF-33` DP State Catalog
<!-- Reference |  | Fifteen problems with their state, their last choice and their cost -->
n is the number of things or letters, m the length of a second word, W a limit, k the number of kinds.

| Problem | State | Last choice | Time | Memory without the way back |
|---|---|---|---|---|
| Fewest coins | amount | last coin | k · W | W |
| Number of ways to pay | coin, amount | one more of this coin or not | k · W | W |
| Coins from a till | coin, amount | how many of this coin | k · W with a window | W |
| Bag, each thing once | thing, limit | take or leave | n · W | W |
| Bag, any number of each | limit | which thing was last | n · W | W |
| Can this sum be made? | thing, sum | take or leave | n · W / 64 | W / 64 |
| Distance of two words | place in each word | keep or change, add, drop | n · m | the shorter word |
| Longest common part of two texts, gaps allowed | place in each text | same letter, or skip one | n · m | the shorter text |
| Longest rising row | length of the row | which list to extend | n log n | n |
| Breaking lines | place of a break, and the class of the last line if neighbors matter | where the last line begins | n · words per line | n |
| Order of brackets | stretch from i to j | where to split | n³ | n² |
| Stalls on a tree | stall, take or leave | each child: take or leave | n | depth of the tree |
| Shortest tour | set, last village | the village before | n² · 2ⁿ | n · 2ⁿ |
| Order of joins | set of tables, sort order | which two sets were joined last | up to 3ⁿ | 2ⁿ · orders |
| Most likely path through hidden states (Viterbi) | time, hidden state | the state before | time · states² | states |

<a id="rf-34"></a>
## `RF-34` Glossary
<!-- Reference |  | Words that Level 1 doesn't explain, and five formulas -->
| Word | Meaning |
|---|---|
| **Overlapping subproblems** | The same smaller question comes up in many places. |
| **Optimal substructure** | The best whole is made of best parts. |
| **Memoization** | Keeping the answer of a function under its question, and giving it back next time. |
| **Tabulation** | Another word for bottom-up. |
| **Recurrence** | The transition as a formula: `best[a] = 1 + min(...)`. |
| **0/1 knapsack** | The bag in which each thing is there once. |
| **Pseudo-polynomial** | Polynomial in the value of a number, exponential in its digits. |
| **Greedy** | Always take what looks best now, and never go back. |
| **Beam search** | Keep only the most promising states of each step. Fast, without a guarantee. |
| **SIMD** | One instruction that works on several numbers at once. |

**Five formulas**: cells = product of the sizes of all parts of the state. Time = cells · choices per cell. Calls with a memo = 1 + number of looks. Tour: (n − 1) · 2ⁿ⁻² cells. Groups of joined tables: n(n + 1) / 2 in a chain, 2ⁿ⁻¹ + n − 1 in a star.

<a id="rf-35"></a>
## `RF-35` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Dreyfus, "Richard Bellman on the Birth of Dynamic Programming", Operations Research 50(1), 2002, with excerpts from Bellman's *Eye of the Hurricane*, 1984 [link](https://web.cs.miami.edu/home/odelia/teaching/csc317_fall19/syllabus/dy_birth.pdf) | `read` |
| <a id="r2"></a>2 | Bellman, "On the Theory of Dynamic Programming", PNAS 38(8), August 1952, the record at Crossref [link](https://doi.org/10.1073/pnas.38.8.716) | `seen` |
| <a id="r3"></a>3 | Wikipedia, "Charles Erwin Wilson", for his time in office [link](https://en.wikipedia.org/wiki/Charles_Erwin_Wilson) | `read` |
| <a id="r4"></a>4 | Kozen, Zaks, "Optimal bounds for the change-making problem", Theoretical Computer Science, 1994, the abstract [link](https://www.sciencedirect.com/science/article/pii/0304397594901341) | `read` |
| <a id="r5"></a>5 | Selinger and others, "Access Path Selection in a Relational Database Management System", SIGMOD 1979 [link](https://people.eecs.berkeley.edu/~brewer/cs262/3-selinger79.pdf) | `read` |
| <a id="r6"></a>6 | PostgreSQL 19 documentation, "Query Planning" [link](https://www.postgresql.org/docs/current/runtime-config-query.html) | `read` |
| <a id="r7"></a>7 | PostgreSQL 17.2 source, `allpaths.c`, `make_rel_from_joinlist` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_2/src/backend/optimizer/path/allpaths.c) | `read` |
| <a id="r8"></a>8 | PostgreSQL 19 documentation, "Query Handling as a Complex Optimization Problem" [link](https://www.postgresql.org/docs/current/geqo-intro.html) | `read` |
| <a id="r9"></a>9 | Knuth, Plass, "Breaking Paragraphs into Lines", Software: Practice and Experience 11, 1981 [link](https://gwern.net/doc/design/typography/tex/1981-knuth.pdf) | `read` |
| <a id="r10"></a>10 | WebKit, "Better typography with text-wrap pretty", 2025 [link](https://webkit.org/blog/16547/better-typography-with-text-wrap-pretty/) | `read` |
| <a id="r11"></a>11 | Ruby, Bug #20098, "Wrong regexp match in ruby 3.2 and 3.3", December 2023 [link](https://bugs.ruby-lang.org/issues/20098) | `read` |
| <a id="r12"></a>12 | Ruby, commit bb59696, "set counter value for {n,m} repetition correctly", December 29, 2023 [link](https://github.com/ruby/ruby/commit/bb59696614083660241ef272f222628cbfa95844.patch) | `read` |
| <a id="r13"></a>13 | Ruby, Feature #19104, "Introduce the cache-based optimization for Regexp matching" [link](https://bugs.ruby-lang.org/issues/19104) | `read` |
| <a id="r14"></a>14 | Python 3.15 documentation, `functools` [link](https://docs.python.org/3/library/functools.html) | `read` |
| <a id="r15"></a>15 | Held, Karp, "A Dynamic Programming Approach to Sequencing Problems", Journal of SIAM 10(1), 1962 [link](https://doi.org/10.1137/0110015) | `lit` |
| <a id="r16"></a>16 | Hirschberg, "A linear space algorithm for computing maximal common subsequences", CACM 18(6), 1975, the record at Crossref [link](https://doi.org/10.1145/360825.360861) | `seen` |
| <a id="r17"></a>17 | Farrar, "Striped Smith-Waterman speeds database searches six times over other SIMD implementations", Bioinformatics 23(2), 2007, the abstract at Europe PMC [link](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1093/bioinformatics/btl582&resultType=core&format=json) | `read` |
| <a id="r18"></a>18 | Wikipedia, "Half crown (British coin)" [link](https://en.wikipedia.org/wiki/Half_crown_(British_coin)) | `read` |
| <a id="r19"></a>19 | Wagner, Fischer, "The String-to-String Correction Problem", Journal of the ACM 21(1), 1974, the record at Crossref [link](https://doi.org/10.1145/321796.321811) | `seen` |
| <a id="r20"></a>20 | Fredman, "On computing the length of longest increasing subsequences", Discrete Mathematics 11(1), 1975, the record at Crossref [link](https://doi.org/10.1016/0012-365X(75)90103-X) | `seen` |
| <a id="r21"></a>21 | Bellman, "Dynamic programming treatment of the traveling salesman problem", RAND paper P-2237, 1961, the abstract [link](https://www.rand.org/pubs/papers/P2237.html) | `read` |
| <a id="r22"></a>22 | Kushner, speech for the Richard E. Bellman Control Heritage Award, American Automatic Control Council, 2004 [link](https://web.archive.org/web/20141019015133/http://a2c2.org/awards/richard-e-bellman-control-heritage-award/2004-00-00t000000/harold-j-kushner) | `read` |
| <a id="r23"></a>23 | Encyclopedia of Mathematics, "Curse of dimension", on where the term comes from [link](https://encyclopediaofmath.org/wiki/Curse_of_dimension) | `read` |
| <a id="r24"></a>24 | Ruby 3.2.9 source, `regexec.c` [link](https://raw.githubusercontent.com/ruby/ruby/v3_2_9/regexec.c) | `read` |
