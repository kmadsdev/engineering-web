<!-- HP-04.36 | deep | L -->
# Quicksort & Quickselect
`HP-04.36` [Data Structures & Algorithms](../../README.md) › Algorithms › Sorting & Selection · about 71 minutes

Quicksort puts a million things in order by guessing: it picks one of them, sends the smaller ones left and the larger ones right, and does the same with both sides. Its sister quickselect finds the median or the ten largest without sorting the rest. The sort functions of C++, Rust and Go are built around it. After this page you can explain the idea at dinner, say which input makes it thousands of times slower and what libraries do about it, read a partition down to its machine instructions, and build a sort of your own that no input can slow down.

**Needs**: [Big O, Omega & Theta](../../asymptotic-analysis/big-o-omega-theta/README.md), [Recursion](../../algorithm-paradigms/recursion/README.md). **Leads to**: [Merge Sort](../merge-sort/README.md), [Heapsort](../heapsort/README.md), [Top-K Elements](../../coding-patterns/top-k-elements/README.md), [Randomized Algorithms](../../algorithm-paradigms/randomized-algorithms/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">The First in Line</a></td><td>How 400 children get in order of height without anybody measuring them</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Helpers, One Field</a></td><td>How the children sort themselves without a second field to stand on</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Monday, Shortest First</a></td><td>Why the same rule fails when the line is already in order, and what a hat does about it</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Medals and the Ten Tallest</a></td><td>What to do with many equal ones, and how to find ten without sorting 400</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Children to Numbers</a></td><td>The same field inside a computer, its nine words, and where you've met it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 21 minutes</td></tr>
    <!-- Partitioning -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Partitioning</h3>
    <h8>One round, one part</h8></td>
    <td nowrap><code>PT-06</code></td><td><a href="#pt-06">Partition</a></td><td>The dozen lines in which the whole work happens</td></tr>
    <tr><td nowrap><code>PT-07</code></td><td><a href="#pt-07">One Hand or Two</a></td><td>Hoare and Lomuto side by side: a third of the exchanges, and two easy mistakes</td></tr>
    <tr><td nowrap><code>PT-08</code></td><td><a href="#pt-08">The Whole Sort</a></td><td>How two calls after each split put everything in order, on the eight</td></tr>
    <tr><td nowrap><code>PT-09</code></td><td><a href="#pt-09">Three Groups</a></td><td>How equal values are finished in one round instead of one by one</td></tr>
    <!-- Cost -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cost</h3>
    <h8>How many comparisons</h8></td>
    <td nowrap><code>CS-10</code></td><td><a href="#cs-10">Good & Bad Splits</a></td><td>Why a split of 1 to 9 is still fine, and a split of 0 to 100 isn't</td></tr>
    <tr><td nowrap><code>CS-11</code></td><td><a href="#cs-11">Choosing the Pivot</a></td><td>Five rules against five kinds of input, counted</td></tr>
    <tr><td nowrap><code>CS-12</code></td><td><a href="#cs-12">Stack Depth</a></td><td>How one rule keeps a million values at 20 open calls</td></tr>
    <!-- Selection -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Selection</h3>
    <h8>One place instead of all</h8></td>
    <td nowrap><code>SE-13</code></td><td><a href="#se-13">Quickselect</a></td><td>The median, or the ten largest, for about the price of three looks at each value</td></tr>
    <!-- Use -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Use</h3>
    <h8>Which function to call</h8></td>
    <td nowrap><code>US-14</code></td><td><a href="#us-14">Library Sorts</a></td><td>What the sort functions of six languages really are, and what they promise</td></tr>
    <tr><td nowrap><code>US-15</code></td><td><a href="#us-15">Equal Values Change Places</a></td><td>Why the same row appears on page 2 and page 3 of a list, and one word that prevents it</td></tr>
    <tr><td nowrap><code>US-16</code></td><td><a href="#us-16">Choosing a Sort</a></td><td>Quicksort, merge sort, heapsort, a heap or quickselect: one table</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 30 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>The eight, look by look</h8></td>
    <td nowrap><code>SM-17</code></td><td><a href="#sm-17">Partition in Slow Motion</a></td><td>What the two helpers do in 36 nanoseconds, and how the median is found in 60</td></tr>
    <!-- Comparisons -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Comparisons</h3>
    <h8>Every pair once at most</h8></td>
    <td nowrap><code>CM-18</code></td><td><a href="#cm-18">Average & Worst Count</a></td><td>Where 2(n + 1)H − 4n comes from, checked on all orders of eight</td></tr>
    <!-- Branches -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Branches</h3>
    <h8>What a comparison really costs</h8></td>
    <td nowrap><code>BR-19</code></td><td><a href="#br-19">Wrong Guesses</a></td><td>Why a mixed list takes five times as long as one in order, with the same number of looks</td></tr>
    <tr><td nowrap><code>BR-20</code></td><td><a href="#br-20">Block Partition</a></td><td>Eight answers written down as a list of places, and the exchanges afterwards</td></tr>
    <tr><td nowrap><code>BR-21</code></td><td><a href="#br-21">Partition Without a Jump</a></td><td>Eight machine instructions for each key, and no guess that depends on the key</td></tr>
    <tr><td nowrap><code>BR-22</code></td><td><a href="#br-22">Against Merge Sort</a></td><td>What quicksort wins although it compares more, and what's left on many cores</td></tr>
    <!-- Insurance -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Insurance</h3>
    <h8>When somebody wants it slow</h8></td>
    <td nowrap><code>IN-23</code></td><td><a href="#in-23">Killer Inputs</a></td><td>How a program finds the list that ruins the middle of three</td></tr>
    <tr><td nowrap><code>IN-24</code></td><td><a href="#in-24">Introsort</a></td><td>Count the levels, and change to heapsort when there are too many</td></tr>
    <tr><td nowrap><code>IN-25</code></td><td><a href="#in-25">Inside Real Libraries</a></td><td>Pivot, small parts and emergency exit in six sorts, read from their source code</td></tr>
    <tr><td nowrap><code>IN-26</code></td><td><a href="#in-26">Guaranteed Selection</a></td><td>Groups of five for a promise, and how few comparisons are possible on average</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>From 1962 to 2023</h8></td>
    <td nowrap><code>RC-27</code></td><td><a href="#rc-27">Hoare's Table, 1962</a></td><td>Why a sort without a second array could do what merge sort couldn't</td></tr>
    <tr><td nowrap><code>RC-28</code></td><td><a href="#rc-28">Bell Labs, Summer 1991</a></td><td>A sort that should have taken minutes and would have run for weeks</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">Google Changes std::sort, 2022</a></td><td>Thousands of tests that depended on the order of equal values</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">Rust's Selection, 2022 to 2023</a></td><td>A manual that promised O(n), and a function that was quadratic</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one field to insurance</h8></td>
    <td nowrap><code>BY-31</code></td><td><a href="#by-31">Five Steps</a></td><td>About 160 lines of Python, and each step runs</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Break It</a></td><td>McIlroy's opponent against each of your sorts</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Exercises</a></td><td>Four tasks with complete answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-34</code></td><td><a href="#rf-34">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-35</code></td><td><a href="#rf-35">Formulas & Glossary</a></td><td>The sums of this page and its words</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Sports day at a school with 400 children, and a photographer who wants them in order of height. No computer needed.

<a id="id-01"></a>
## `ID-01` The First in Line
<!-- The Idea | A scene | How 400 children get in order of height without anybody measuring them -->
It's Friday, sports day. For the photo all 400 children have to stand in one line, the shortest on the left, the tallest on the right. Mr. Vandermeer, the sports teacher, has no ruler and no list. How does he do it?

![A black-and-white photo of about fifty children in one long row on a sidewalk, tall and short ones side by side](./figures/children-in-line.jpg)

*Figure 1: Children in a line, tall and short ones mixed. These wait outside a cinema in Brisbane in 1945. Photo: held by the John Oxley Library, State Library of Queensland, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:StateLibQld_2_166231_School_children_lined_up_on_the_footpath_outside_a_cinema_in_Brisbane,_1945.jpg).*

**The slow way**: compare each child with each other child. That's 79,800 looks, and 22 hours at one look a second.

**His way** starts with whoever stands first in line. Today that's Milos. "Whoever is shorter than Milos, to the left. Everybody else, to the right." Each child needs one look.

![Above, a teacher, Milos and a mixed row of children. Below, the shorter children stand left of Milos and the others right of him](./figures/milos.svg)

*Figure 2: One look for each child, and two things are done. Milos has his place for good, and nobody from the left will ever have to be compared with anybody from the right.*

One round has done this:

- **Milos is finished.** Whatever happens now, his place won't change.
- **The problem has split in two.** The two sides have nothing to do with each other any more. In each, whoever stands first becomes the next measure, and so on in ever smaller groups.
- **A side with one child is in order.** So is a side with nobody. There the work ends.

After 17 or 18 rounds, on some days a few more or less, everybody stands right. In all that's about 3,700 looks instead of 79,800: an hour instead of 22, if one person made them all. The groups can work at the same time, so on the field it takes minutes.

<a id="id-02"></a>
## `ID-02` Two Helpers, One Field
<!-- The Idea |  | How the children sort themselves without a second field to stand on -->
"To the left" sounds as if there had to be an empty field next door. There doesn't: two helpers do it on the spot. Here are eight of the children, with their heights in centimeters.

Milos, 146, is the measure and stands first. One helper starts behind him and walks right, until they find somebody who doesn't belong on the left. The other starts at the end and walks left, until they find somebody who doesn't belong on the right. Those two change places. Then the helpers walk on, until they meet.

![Eight children with their heights in four rows. 148 and 144 change places, then 149 and 142, and at the end Milos and 142](./figures/exchanges.svg)

*Figure 3: Three exchanges, and the row is split. 143, 141 and 147 never moved, because they already stood on the right side.*

Where the helpers have met, the shorter ones end. Milos changes places with the last of them, and stands where he belongs.

We had luck with Milos: he's about in the middle. What if the measure isn't?

<a id="id-03"></a>
## `ID-03` Monday, Shortest First
<!-- The Idea |  | Why the same rule fails when the line is already in order, and what a hat does about it -->
The pictures are blurred. So on Monday all 400 come out again. They line up as they stood at the end on Friday: in order. Mr. Vandermeer doesn't notice, and again takes the first in line as the measure. Today that's Pia, the shortest of all.

![A comic in three pictures. On Monday Pia stands first. In round 1 nobody goes left of her and 399 children go right. In round 2 Theo is the measure, again nobody goes left, and 398 go right](./figures/monday.svg)

*Figure 4: The line is already right, and that's the worst that can happen to this rule. Each round takes as many looks as before, and finishes one child.*

Nobody is shorter than Pia, so nobody goes left. 399 looks, and one child has a place. The next measure is Theo, the second shortest: 398 looks for one child. And so on, for 399 rounds and 79,800 looks. **The clever way has become the slow way.** It's only fast if the measure leaves children on both sides.

When Mr. Vandermeer points at whoever stands in the middle instead, the children put Pia there. Whatever rule he announces, they can line up so that it goes wrong.

So he fetches a hat.

![A comic in three pictures. 400 slips are in a hat. The teacher draws place 263. 262 children go left and 137 go right](./figures/hat.svg)

*Figure 5: The line is the same as on Monday. But the measure is drawn, and nobody can put Pia in the right place before the draw.*

For each group he draws a number, and the child at that place is the measure. Some draws are poor, some are good, but it no longer matters how the children stand. On average it's about 3,700 looks again.

<a id="id-04"></a>
## `ID-04` Medals and the Ten Tallest
<!-- The Idea |  | What to do with many equal ones, and how to find ten without sorting 400 -->
**Many equal ones.** In the afternoon they line up by the number of medals they won. 220 children have none, 100 have one, 50 have two, 20 have three and 10 have four. A child without a medal is the measure. "Fewer medals, to the left. Everybody else, to the right!" Nobody has fewer than none. So all 399 go right, also the 219 who have as many as the measure. That's Pia's Monday again, and no hat helps: whoever is drawn from those 220 has the same number.

The cure is a **third group**: **whoever has as many as the measure stays with it, in the middle.** The whole middle is finished at once.

![Above, one bar: nobody left, 399 on the right. Below, three groups: the 220 with no medal are done after one round, then the 100 with one medal](./figures/medals.svg)

*Figure 6: With two groups a round finishes one child. With three groups it finishes all who are equal, and there are only five different numbers.*

**Only the ten tallest.** Ms. Adeyemi coaches basketball. She wants the ten tallest children, in any order. Nobody has to sort the line for that. She draws a measure and sends everybody left or right. Say 149 stand on the right. The ten tallest are among them, and the 250 on the left can go home.

![Three bars. After round 1 the right 149 children remain, after round 2 the right 59, after round 3 the right 16](./figures/tallest.svg)

*Figure 7: An example. Each round goes on in one side only, so the work shrinks quickly. The numbers depend on the draw.*

That takes about 860 looks on average. Sorting everybody takes about 3,700.

<a id="id-05"></a>
## `ID-05` From Children to Numbers
<!-- The Idea |  | The same field inside a computer, its nine words, and where you've met it -->
A computer has the same job all day: prices from low to high, songs by name, messages by date. Its field is a row of numbered places in **memory**, the part of a computer that holds what it's working on. Doing it as Mr. Vandermeer did is called **quicksort**, since 1961.

![Above, the eight children with Milos first and a helper at each end. Below, eight numbered boxes from 0 to 7 with their heights. The box of Milos is marked as the pivot, and two arrows mark the hands](./figures/array.svg)

*Figure 8: A child's height is a value, and its place on the field is a place in memory. The two helpers become two place numbers that the program moves, its "hands".*

| On the field | In the computer | In plain words |
|---|---|---|
| The row of places | **Array** | Numbered places in memory, side by side |
| A look at the measure | **Comparison** | "Is this one smaller than that one?" |
| Milos, the measure | **Pivot** | The one that all others are compared with |
| One round in one group | **Partition** | Smaller ones left, larger ones right, the pivot between them |
| Changing places on the same field | **In place** | Without a second array |
| Monday, with Pia in front | **Worst case** | The input that takes longest |
| The number from the hat | **Random pivot** | A pivot that nobody can predict |
| The group in the middle | **Three-way partition** | Equal ones are collected and done at once |
| The ten tallest | **Quickselect** | Going on in one side only |

- **Where the picture stops being true.** On the field all groups work at the same time. A simple program does one part after the other. And for a teacher every look costs the same. A **processor**, the part that calculates, starts on the next step before it knows the answer to "left or right?". So it guesses. If the guess was wrong, that work is thrown away, and that costs far more than the look.
- **Where you've met it.** The ready-made sort functions of C++, Rust and Go are relatives of quicksort. And if a shop has ever shown you the same article on page 2 and on page 3, equal values that changed places may have been the reason.

**In one breath**: Pick one as the measure, and send the smaller ones left and the larger ones right: then the measure has its final place, and the rest is split in two. Do the same with both sides, or with only one if you just want the ten tallest. It's fast unless the measure is always the smallest or the largest, so let chance pick it, and keep equal ones together in the middle.

How does a program do this in an array, how many comparisons does it take, and which of the sort functions in your language should you call?

# Level 2: How it works
The line gets longer: a sports association has a million results, and a program puts them in order. For a program the children are numbers, and we take the last digit of each height: 146, 143, 148 and so on become 6, 3, 8, 1, 9, 2, 7, 4.

A few words first. **n** is the number of values. **log₂ n** says how often n can be halved until 1 is left: 9 times for 400 (rounded up), 20 times for a million. **O(n log n)** and **O(n²)** say how the work grows, and [Big O](../../asymptotic-analysis/big-o-omega-theta/README.md) explains them. A function that calls itself is **recursive**. Each call that isn't finished yet takes some room on the **stack**, and [Recursion](../../algorithm-paradigms/recursion/README.md) shows what happens when that's full.

```mermaid
flowchart LR
    A["A part of the array,<br/>places lo to hi"] --> B{"Two values<br/>or more?"}
    B -->|no| C["It's in order"]
    B -->|yes| D["Choose a pivot"]
    D --> E["Partition:<br/>smaller left,<br/>larger right"]
    E --> F["Left part"]
    E --> G["Right part"]
    F --> A
    G --> A
```

*Figure 9: The whole algorithm. All the work is in the box "Partition", and all the risk is in the box "Choose a pivot".*

1. The program starts with the whole array, places 0 to n − 1.
2. It chooses a pivot and partitions. The pivot now has its final place, m.
3. It does the same with places lo to m − 1, and with places m + 1 to hi.
4. A part with one value, or with none, is in order. When all parts are, the array is.

## Reference lists
| Name | Value | Origin |
|---|---|---|
| The eight | 6, 3, 8, 1, 9, 2, 7, 4, the last digits of Figure 3 | set |
| The school | 400 different values in mixed order | set |
| The medals | 400 values: 220 × 0, 100 × 1, 50 × 2, 20 × 3, 10 × 4 | set |
| The million | 1,000,000 different values in mixed order. In Level 3 each has 8 bytes, 8 MB in all | set |
| Comparisons, average | 2(n + 1)(1 + 1/2 + ... + 1/n) − 4n: 3,669 for the school, 24.8 million for the million | calc |
| Comparisons, worst case | n(n − 1)/2: 79,800 for the school, 500 billion for the million | calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Mixed means that each order is equally likely.

<a id="pt-06"></a>
## `PT-06` Partition
<!-- Partitioning | One round, one part | The dozen lines in which the whole work happens -->
One round on the field is one call of `partition`. The simplest form walks along the row once, with one hand, and keeps a **border**: everything between the pivot and the border is smaller than the pivot.

```python
def one_hand(a, lo, hi):
    """The same promise as split(): a[lo] moves to its final place, and that place is returned."""
    pivot, border = a[lo], lo             # a[lo + 1] to a[border] are smaller than the pivot
    for i in range(lo + 1, hi + 1):
        if a[i] < pivot:
            border += 1
            a[border], a[i] = a[i], a[border]
    a[lo], a[border] = a[border], a[lo]
    return border
```

Whenever the hand meets a smaller value, the border moves one place to the right, and the smaller value is exchanged into the place that's now inside. At the end the pivot changes places with the last smaller one. With the eight:

| i | a[i] | Smaller than 6? | The array afterwards | Border |
|---:|---:|---|---|---:|
| | | | 6 3 8 1 9 2 7 4 | 0 |
| 1 | 3 | yes | 6 **3** 8 1 9 2 7 4 | 1 |
| 2 | 8 | no | 6 3 8 1 9 2 7 4 | 1 |
| 3 | 1 | yes | 6 3 **1** 8 9 2 7 4 | 2 |
| 4 | 9 | no | 6 3 1 8 9 2 7 4 | 2 |
| 5 | 2 | yes | 6 3 1 **2** 9 8 7 4 | 3 |
| 6 | 7 | no | 6 3 1 2 9 8 7 4 | 3 |
| 7 | 4 | yes | 6 3 1 2 **4** 8 7 9 | 4 |
| end | | the pivot goes to the border | 4 3 1 2 **6** 8 7 9 | 4 |

- **The cost is n − 1 comparisons**, 7 for the eight, wherever the pivot ends up.
- **The promise** is all that the rest of the algorithm relies on: the pivot is at place m, nothing before it is larger, nothing behind it is smaller. The order inside the two sides is anything. Here 4 now stands before 3.
- **The invariant**, a sentence that's true before and after each step: places lo + 1 to border hold smaller values, places border + 1 to i − 1 hold values that aren't smaller. Read the loop with this sentence, and you can check each line.

This form is named after Nico Lomuto. The two helpers of Figure 3 are the older form, by Tony Hoare, who invented quicksort.

<a id="pt-07"></a>
## `PT-07` One Hand or Two
<!-- Partitioning |  | Hoare and Lomuto side by side: a third of the exchanges, and two easy mistakes -->
Both forms keep the same promise. They differ in what they do with what they haven't looked at yet.

![Three bars. Hoare: pivot, not larger, not looked at, not smaller, with arrows from both ends. Lomuto: pivot, smaller, not smaller, not looked at. Three groups: smaller, equal, not looked at, larger](./figures/regions.svg)

*Figure 10: The array in the middle of a partition. Two hands close in on the gray part from both sides. One hand pushes the orange part ahead of it, and that costs exchanges.*

| | One hand (Lomuto) | Two hands (Hoare) |
|---|---|---|
| Comparisons | n − 1 | n − 1 to n + 1 |
| Exchanges for n mixed values | about n/2 | about n/6 |
| Array in order, first value as pivot | O(n²) | O(n²) |
| All values equal | O(n²): nobody is smaller, all go right | O(n log n): both hands stop at each equal value, so the split is even |
| Lines of code | fewer | more, and the borders are easy to get wrong |
| Also works | on a list that can only be read forward | needs to walk backward |

**Why a third of the exchanges?** With one hand each smaller value costs an exchange, and on average half of the values are smaller: n/2. With two hands an exchange puts two values right at once, and only those on the wrong side move. If a share q of the values is smaller than the pivot, the left part has q × n places, and a share 1 − q of them holds a value that's too large. That's q(1 − q) × n exchanges: 0.25 n for a pivot in the middle, 0.09 n for one at a tenth, none for one at the edge. And on average? A mixed list makes every q equally likely. Take four of them, evenly spread: 1/8, 3/8, 5/8 and 7/8 give 0.11, 0.23, 0.23 and 0.11 exchanges for each value, on average 0.17. With more and more of them it settles at 1/6. Counted by `hands.py`:

```text
$ python3 hands.py
Hoare's own form, 21,844 lists of 1 to 7 values    right  wrong  never ends
pivot a[lo],  sort lo..j   and j+1..hi                  21,844      0           0
pivot a[mid], sort lo..j   and j+1..hi                  21,844      0           0
pivot a[hi],  sort lo..j   and j+1..hi                  10,840      0      11,004
pivot a[lo],  sort lo..j-1 and j+1..hi                   9,984 11,860           0
one hand   0.485 exchanges per value in a split of 10,000 mixed ones, mean of 300
two hands  0.164 exchanges per value in a split of 10,000 mixed ones, mean of 300
```

**Two easy mistakes.** Hoare's own form doesn't put the pivot in its final place. It only returns a border j: nothing up to j is larger than the pivot, nothing behind j is smaller. The first four lines try every list of up to seven values from 0 to 3:

- **The last value as pivot** never ends for half of the lists. If the last one is the largest, the border is the whole part, and the next call gets the same part again. With the first or the middle value that can't happen.
- **Leaving out place j** because "the pivot is there" sorts more than half of the lists wrongly. In this form the pivot can be anywhere.

So take one form whole, with its own calls. The sort functions of this page put the pivot in its place and then leave it out.

<a id="pt-08"></a>
## `PT-08` The Whole Sort
<!-- Partitioning |  | How two calls after each split put everything in order, on the eight -->
After a partition the two sides are independent. So quicksort is a partition and two calls of itself. With two hands, the eight go like this:

```mermaid
flowchart TB
    A["6 3 8 1 9 2 7 4"] --> B["2 3 4 1"]
    A --> P(("6"))
    A --> C["9 7 8"]
    B --> D["1"]
    B --> Q(("2"))
    B --> E["4 3"]
    C --> F["8 7"]
    C --> R(("9"))
    E --> G["3"]
    E --> S(("4"))
    F --> H["7"]
    F --> T(("8"))
```

*Figure 11: Each circle is a pivot in its final place. Read the ends and circles from left to right, and you have the sorted list: 1 2 3 4 6 7 8 9.*

- **Nothing has to be put together afterwards.** When the last part is done, the array is in order. Merge sort works the other way round: it splits without looking, and does its work when it joins the sorted halves.
- **The levels.** On each level of the tree every value is compared at most once with a pivot, apart from the one or two extra looks where the hands meet. So the work is about n for each level, and the number of levels decides everything. With even splits there are about log₂ n of them.
- **The program** is step 2 of [Build your own](#by-31): `split` with two hands, and `quicksort` with its two calls.

<a id="pt-09"></a>
## `PT-09` Three Groups
<!-- Partitioning |  | How equal values are finished in one round instead of one by one -->
The medals have 400 values and only five different ones. That's normal in real data: a status, a country, a date, a price in whole dollars. With one hand and two groups it's Pia's Monday. Three groups finish all equal ones together.

```python
def split3(a, lo, hi, pivot):
    """Returns l and r: smaller ones before l, equal ones from l to r, larger ones behind r."""
    l, i, r = lo, lo, hi
    while i <= r:                         # a[i] to a[r] haven't been looked at yet
        if a[i] < pivot:
            a[l], a[i] = a[i], a[l]
            l, i = l + 1, i + 1
        elif pivot < a[i]:
            a[i], a[r] = a[r], a[i]       # who comes from r is new: i stays
            r -= 1
        else:
            i += 1
    return l, r
```

Now there are two borders and a hand between them. Smaller: exchange to the front. Larger: exchange to the end, and look at the value that came from there. Equal: leave it and go on. The calls afterwards leave out everything from `l` to `r`. With d different values, no value sees more than d rounds. Edsger Dijkstra made this the **Dutch national flag** problem: red, white and blue in one pass.

- **What it costs**: up to two comparisons for each value instead of one. If all values are different, that's money for nothing. Step 3 counts 5,301 comparisons for the school against 4,005 with two hands.
- **What it saves**: for the medals 1,260 against 3,150. Two hands aren't slow there either, because they split equal values evenly. The disaster belongs to one hand: 400 equal values cost it 79,800 comparisons ([exercise 2](#by-33)).
- **What libraries do**: two groups in the normal case, and a separate round for equal values once they notice some ([`IN-25`](#in-25)).

Sources: [[1]](#r1)

<a id="cs-10"></a>
## `CS-10` Good & Bad Splits
<!-- Cost | How many comparisons | Why a split of 1 to 9 is still fine, and a split of 0 to 100 isn't -->
The pivot decides how fast the parts shrink. Take the two ends first.

| n | Best: always in the middle | Average, mixed order | Worst: always at the edge |
|---:|---:|---:|---:|
| 8 | 13 | 17 | 28 |
| 400 | 2,698 | 3,669 | 79,800 |
| 1,000,000 | 17,951,445 | 24,785,482 | 499,999,500,000 |

(**calc**, `python3 counts.py average`, with n − 1 comparisons for each split.)

- **By hand, for eight.** Best: 7 comparisons, then parts of 3 and 4. Three values take 2, and four take 3 + 1 = 4 (parts of 1 and 2). 7 + 2 + 4 = 13. Worst: 7 + 6 + 5 + 4 + 3 + 2 + 1 = 28.
- **Average is close to best.** For a million it's 38 % more, not twice as much. Nobody has to find the middle.
- **Even a poor split is enough, if it's always a share.** Suppose the pivot always leaves a tenth on one side and nine tenths on the other. Then the larger part shrinks to 0.9, 0.81, 0.73 of its size. How often does a million fit times 0.9 until 1 is left? ln(1,000,000) / ln(1/0.9) = 13.8 / 0.105 = 131 times, with ln, the natural logarithm. So 131 levels instead of 20, and most values are done long before. That's still O(n log n).
- **A split at the edge isn't a share.** It takes away 1 value, not 10 %. Then there are n levels: for a million 500 billion comparisons. Even at half a nanosecond for each that's 250 seconds, over four minutes, instead of less than a tenth of a second ([`BR-19`](#br-19) measures both).

The formula for the average, and where it comes from, is in [`CM-18`](#cm-18).

<a id="cs-11"></a>
## `CS-11` Choosing the Pivot
<!-- Cost |  | Five rules against five kinds of input, counted -->
The perfect pivot is the median, the value in the middle. But finding it costs more than it saves. So all practical rules look at a few values and hope.

| Rule | What it looks at |
|---|---|
| First | the first value of the part, like Mr. Vandermeer on Friday |
| Middle place | the value at the middle place. That isn't the middle value |
| Random | the value at a random place: the hat |
| Middle of three | the first, the middle and the last value, and of those the one in the middle |
| Ninther | three times the middle of three, and of those the middle one: nine values |

![A table in colors. The first value as pivot costs 171 times n log n for lists in order and backwards. The middle place costs 85 times for up, then down. The middle of three costs 43 times for backwards. Random and ninther stay between 0.9 and 1.4 everywhere](./figures/inputs.svg)

*Figure 12: Comparisons for 4,096 values with two hands. 1 would be n log₂ n = 49,152. First, middle place and middle of three each have an ordinary input that breaks them. The ninther survives these five. Counted by counts.py, for mixed values the mean of 10 lists.*

- **First** fails on what's most common of all: data that's already in order. 171 × 49,152 is 8.4 million, half of n².
- **Middle place** is perfect for lists in order and fails for one that goes up and then down, because the largest value is in the middle. Such a list comes about when one sorted list is appended to another in reverse.
- **Middle of three** fails here for a list that runs backwards. The first round is perfect. But it puts the pivot out of the way with an exchange, and that leaves the small and large values in an order in which the next middle of three is a poor one, and so on. 43 × 49,152 is 2.1 million, n²/8. Another program that exchanges in another way survives this list and fails on a different one.
- **Random** and **ninther** pass all five. That doesn't make them equal: a list can be built that breaks the ninther ([`IN-23`](#in-23)), and none can be built beforehand that breaks the random rule.
- **For mixed values the rules hardly differ.** Looking at three values makes the splits better and costs up to three comparisons for each split. In small parts that eats up what it saves. That's why libraries look at more values only in larger parts.

Sources: [[2]](#r2)

<a id="cs-12"></a>
## `CS-12` Stack Depth
<!-- Cost |  | How one rule keeps a million values at 20 open calls -->
Quicksort needs no second array. But it isn't free of extra memory: while one side is being sorted, the program has to remember the other one. Each open call is one such note on the stack.

With a bad pivot the calls lie inside each other as deep as the array is long. With 10,000 values Python stops with a `RecursionError`, and a C program can crash. The cure is one rule: **a call for the smaller side, and the larger side in a loop of the same call.** The smaller side has at most half of the values, so each call inside another one deals with half as many at most. After log₂ n calls there's nothing left. For a million that's 20, whatever the pivots do.

![Four rows of dots on two axes that grow by factors. Largest first with the left side first rises to 4,096. The other three stay below 25](./figures/depth.svg)

*Figure 13: The same bad pivots, with 4,096 open calls and with 2. "Largest first" is a list in which each part begins with its largest value, so that everything goes left. Counted by counts.py. Both axes grow by factors.*

Look at the right edge, 4,096 values. If the largest always comes first, the left side holds everything. "Left side first" opens a call for it each time, 4,096 in all. "Smaller side first" opens one for the empty right side, which returns at once. In a mixed list the rule needs 9 open calls instead of 21.

**What it doesn't cure**: the time. The rule saves the stack, and the bad pivots still cost n²/2 comparisons.

Sources: [[3]](#r3)

<a id="se-13"></a>
## `SE-13` Quickselect
<!-- Selection | One place instead of all | The median, or the ten largest, for about the price of three looks at each value -->
"What's the median response time?" "Which are the ten largest orders?" Both ask for one place of the sorted list, not for all of them. Ms. Adeyemi's way is called quickselect, and Hoare published it together with quicksort in 1961, as `Find`.

```python
def select(a, k, tell=None):
    """Afterwards a[k] holds what a sorted list would have there. Nothing before it is larger."""
    if not 0 <= k < len(a):
        raise IndexError(f"place {k} of a list with {len(a)}")
    lo, hi = 0, len(a) - 1
    while lo < hi:
        pivot = a[random.randint(lo, hi)]
        l, r = split3(a, lo, hi, pivot)
        if tell:
            tell(pivot, l, r, a)
        if k < l:
            hi = l - 1
        elif k > r:
            lo = r + 1
        else:
            break
    return a[k]
```

Partition, then look where the pivot group landed. If the place k that you want lies left of it, go on in the left part. If it's to the right, go on there. If it's inside, you're done. There's no second call, so there's no stack either.

**Afterwards `a[k]` is right, and more than that**: nothing before it is larger, nothing behind it is smaller. So `select(a, 390)` for the school doesn't only find one child. It puts the ten tallest into the last ten places, in any order.

**Why it's cheap.** If the pivot were always in the middle, the work would be n + n/2 + n/4 + ... = 2n. With random pivots it's a little more, and it depends on the place (**calc**, one comparison for each value and split):

| Wanted | The school, 400 | The million |
|---|---:|---:|
| The smallest or the largest | 1.97 n | 2.00 n |
| At one hundredth | 2.03 n | 2.11 n |
| At one tenth | 2.55 n | 2.65 n |
| The median | 3.28 n | 3.39 n |
| For comparison: sorting everything | 9.2 n | 24.8 n |

- **Sorting grows with log n, selecting doesn't.** That's why the gap is 3 times for the school's median and 7 times for the median of a million.
- **It has the same Monday.** With the smallest value as pivot each time it needs n²/2 comparisons for one answer. [`RC-30`](#rc-30) is about a library whose manual said otherwise.
- **It changes your array.** If others still need the old order, work on a copy.

Sources: [[4]](#r4)

<a id="us-14"></a>
## `US-14` Library Sorts
<!-- Use | Which function to call | What the sort functions of six languages really are, and what they promise -->
You'll rarely write a quicksort for real work. What you need to know is which promise each function makes. **Stable** means that equal values keep the order they came in.

| Call | Stable? | What's inside | |
|---|---|---|---|
| C++ `std::sort` | no | quicksort with heapsort behind it | [[5]](#r5) |
| C++ `std::nth_element` | no | quickselect | [[5]](#r5)[[6]](#r6) |
| Rust `sort_unstable`, `select_nth_unstable` | no | quicksort and quickselect, each with a safe way behind it | [[7]](#r7) |
| Go `slices.Sort` | no, and `SortStableFunc` is | quicksort with heapsort behind it | [[8]](#r8) |
| Java `Arrays.sort` for `int[]`, `long[]`, `float[]`, `double[]` | not visible: two equal numbers look the same | quicksort with two pivots, and heapsort behind it | [[9]](#r9) |
| NumPy `sort`, `partition` | no, `kind="stable"` is | the default is called `quicksort`, and is one with heapsort behind it. `partition` is quickselect | [[10]](#r10) |
| Python `sorted`, `list.sort` | yes | not a quicksort: it merges sorted stretches | [[11]](#r11) |
| JavaScript `Array.prototype.sort` | yes, the standard demands it | up to the engine. V8, the engine of Chrome and Node.js, had an unstable quicksort until version 7.0 in 2018 | [[12]](#r12)[[13]](#r13) |

- **Ask for what you need.** For the ten largest of a list, `nth_element` or `select_nth_unstable` and then a sort of those ten beats sorting everything.
- **Off by one**: `std::nth_element(begin, begin + 9, end)` puts the tenth smallest at place 9. `std::partial_sort(begin, begin + 10, end)` sorts the first ten. `begin` and `end` say where the list starts and ends. What's written between them is a place in the first call and a count in the second, and nobody warns you if you mix them up.

<a id="us-15"></a>
## `US-15` Equal Values Change Places
<!-- Use |  | Why the same row appears on page 2 and page 3 of a list, and one word that prevents it -->
An exchange over a long distance jumps over everything between. If an equal value stands there, the two have changed their order. So quicksort isn't stable, and neither is a heap, which moves values over long distances too. This has a consequence that people search for hours.

The school puts the medal list on its website, ten children on a page, most medals first. The list lies in a **database**, a program that keeps tables and answers questions about them. A question is called a **query**, and one line of a table a **row**. Each page is a query of its own: `ORDER BY medals DESC LIMIT 10 OFFSET 10` means "most medals first, skip ten rows, give me the next ten". Here is what PostgreSQL, a widely used database, really answers. The numbers are the children's numbers in the table, `id`. Only 10 children have four medals and 20 have three, so on pages 2 and 3 everybody has the same number:

```text
$ python3 pages.py
PostgreSQL 17.10

ORDER BY medals DESC LIMIT 10 OFFSET 0, 10, 20 and so on: 400 rows on 40 pages
  page 2: 220 73 221 49 28 152 23 87 5 88
  page 3: 221 23 220 224 87 88 28 266 32 152
  on both: 23 28 87 88 152 220 221
  children shown more than once: 58, never shown: 86

ORDER BY medals DESC, id LIMIT 10 OFFSET 0, 10, 20 and so on: 400 rows on 40 pages
  page 2: 5 23 28 32 49 73 85 87 88 131
  page 3: 152 220 221 223 224 266 310 349 362 393
  on both: nobody
  children shown more than once: 0, never shown: 0
...
```

**Seven children are on both pages. In all, 58 appear more than once, and 86 never appear.** No row changed, and no other program was running. Three things come together:

1. **All of them have three medals.** For the query, every order among them is right.
2. **Each page is sorted anew**, and only as far as needed. For page 2 the database keeps only the best 20 rows while it reads, in a [heap](../../trees/heaps-priority-queues/README.md), a structure that always has the worst of them at hand to throw out. For page 3 it's the best 30. For the last pages it sorts everything with quicksort. So pages 2 and 3 never met a quicksort, and still disagree. `pages.py` prints both plans.
3. **Different ways leave equal rows in different orders.** The manual says it plainly: without a unique order you get "an unpredictable subset of the query's rows" [[14]](#r14).

**The cure is one word**: `ORDER BY medals DESC, id`. Now no two rows are equal, and there's only one right order. The second block shows it: nobody twice, nobody missing.

- **A stable sort wouldn't help here.** It keeps the order in which the rows come in, and a table promises none.
- **What this cure doesn't help against**: rows that are added or deleted while somebody reads. Then page 3 shifts even with a unique order. [Pagination](../../../apis-backend/contract-design/pagination/README.md) has the way without `OFFSET`.

Sources: [[14]](#r14)

<a id="us-16"></a>
## `US-16` Choosing a Sort
<!-- Use |  | Quicksort, merge sort, heapsort, a heap or quickselect: one table -->
| | Quicksort | [Merge sort](../merge-sort/README.md) | [Heapsort](../heapsort/README.md) |
|---|---|---|---|
| Comparisons for the million, mixed | 24.8 million | at most 18.95 million | about 2 n log₂ n: up to 40 million |
| Worst case | O(n²) without insurance | O(n log n) | O(n log n) |
| Extra memory for values | none | a second array, usually | none |
| Stable | no | yes | no |
| Reads memory | from one end to the other | from one end to the other | in jumps |

- **Numbers in memory, nothing else to keep**: the unstable sort of your language. That's quicksort's home.
- **Records whose order among equals matters**, or a comparison that's slow, such as one of long texts: a stable sort. It's a merge sort in most libraries, and needs fewer comparisons.
- **More data than memory**: a merge sort that works with files. Quicksort needs its whole array at hand.
- **The median or the k largest of an array that you may change**: quickselect.
- **The k largest of a stream that never ends**, or from data that you mustn't change: [a heap of k places](../../trees/heaps-priority-queues/README.md).
- **Values that arrive all the time and must stay in order**: no sort at all, but a [search tree](../../trees/binary-search-trees/README.md).

Where does the formula with the sum come from? Why does a look at a mixed list cost a processor several times as much as a look at a sorted one? And if quicksort compares more than merge sort, what does it win?

# Level 3: Under the hood
One partition in nanoseconds, the sum behind 24.8 million, the guess that costs more than the comparison, and the insurance that every serious library has.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | measured |
| The million | 1,000,000 different random numbers of 8 bytes, 8 MB. They fit into the L2 cache of 12 MB | set |
| Programs | C, clang 21 with `-O2`. All four partitions sit in the same sort: random pivot, insertion sort for parts of up to 16 | set |
| Each time | the shortest of 9 or 25 rounds in which the variants take turns. A gap of less than a third counts as a tie | set |
| One look at mixed keys | 4 ns, rounded from the 4.22 ns for two hands in [`BR-19`](#br-19) | measured |

A **key** is the value that's compared. A **jump** is an instruction that makes the processor go on at another place in the program, for example back to the start of a loop.

<a id="sm-17"></a>
## `SM-17` Partition in Slow Motion
<!-- Slow Motion | The eight, look by look | What the two helpers do in 36 nanoseconds, and how the median is found in 60 -->
The two helpers of Friday are now two numbers in the processor: the places that will be read next. Here is Figure 3 again, at the speed of the machine.

![Slow motion in seven steps. The left hand stops at 8 and the right hand at 4, they change places. Then 9 and 2. Then the hands have passed each other, and the pivot 6 changes places with 2](./figures/slow.svg)

*Figure 14: Nine looks, three exchanges. The times are the number of looks times 4 ns, computed by counts.py.*

| Time | Looks | What happens | The array |
|---:|---:|---|---|
| 0 ns | 0 | The pivot is 6. The left hand starts at place 1, the right hand at place 7 | 6 3 8 1 9 2 7 4 |
| 12 ns | 3 | Left passes 3 and stops at 8. Right stops at 4 at once. Exchange | 6 3 **4** 1 9 2 7 **8** |
| 28 ns | 7 | Left passes 1 and stops at 9. Right passes 7 and stops at 2. Exchange | 6 3 4 1 **2** **9** 7 8 |
| 36 ns | 9 | Left stops at 9, right at 2: they have passed each other. The pivot goes to the right hand's place | **2** 3 4 1 **6** 9 7 8 |

Two of the nine looks are at values that had been looked at before: 9 and 2, where the hands cross. However long the array is, there are never more than two such looks.

**Then the median.** With eight values the fourth smallest is the lower one of the two in the middle, place 3 counted from 0. The pivot landed on place 4, so the answer is on its left, and the right side is never touched again:

```text
$ python3 counts.py slow
...
the fourth smallest, with two hands:
   36 ns after  9 looks, places 0 to 7 split, place 4 is final: 2 3 4 1 6 9 7 8
   56 ns after 14 looks, places 0 to 3 split, place 1 is final: 1 2 4 3 6 9 7 8
   60 ns after 15 looks, places 2 to 3 split, place 3 is final: 1 2 3 4 6 9 7 8
```

The first split took nine looks, the second five, the third one: 15 to find this value. Sorting all eight takes 22.4 on average with two hands.

- **What the 4 ns hide.** They are an average over a million mixed keys. A single look takes less than a nanosecond if the processor guessed its answer, and about 7 ns more if it didn't. In a part of only eight values nobody can say in advance which it will be.

<a id="cm-18"></a>
## `CM-18` Average & Worst Count
<!-- Comparisons | Every pair once at most | Where 2(n + 1)H − 4n comes from, checked on all orders of eight -->
Mr. Vandermeer needs about 3,700 looks for 400 children. Where does that come from? Ask about one pair of children: **do these two ever get compared?**

Two values are only compared if one of them is the pivot while both are still in the same part. Take 3 and 7 of the eight. As long as the pivots are smaller than 3 or larger than 7, both stay together. The first pivot from 3, 4, 6 and 7 decides. If it's 3 or 7, they are compared, and never again. If it's 4 or 6, they part forever. With mixed order each of the four is equally likely to be first, so the chance is 2/4.

In general, two values that are d places apart in the sorted list have d + 1 values from one to the other, and the chance is **2/(d + 1)**. Neighbors are always compared: 2/2. The smallest and the largest of a million nearly never.

**For the eight, by hand** (**calc**): there are 7 pairs with d = 1, 6 with d = 2, and so on.

7 × 2/2 + 6 × 2/3 + 5 × 2/4 + 4 × 2/5 + 3 × 2/6 + 2 × 2/7 + 1 × 2/8 = 7 + 4 + 2.5 + 1.6 + 1 + 0.57 + 0.25 = **16.92**

Added up for any n this gives 2(n + 1)H − 4n, with H = 1 + 1/2 + ... + 1/n. For large n it's about 2n ln n, or 1.39 n log₂ n. It's the same sum as the average depth in a [search tree](../../trees/binary-search-trees/README.md) that was filled in mixed order, for the same reason: there the first key of a part stands above all others of it, here it's compared with them.

The program goes through all orders of up to eight values:

```text
$ python3 counts.py average
   n   all orders, one hand    formula   two hands
   2              1.000          1.000       1.500
   3              2.667          2.667       4.000
   4              4.833          4.833       7.000
   5              7.400          7.400      10.400
   6             10.300         10.300      14.133
   7             13.486         13.486      18.152
   8             16.921         16.921      22.421
...
```

One hand hits the formula exactly, because it makes n − 1 comparisons for each split. Two hands make up to two more, and in small parts these add up: 22.4 instead of 16.9 for eight. For 4,096 values it's 1.21 n log₂ n, where the formula alone says 56,502 / 49,152 = 1.15.

**How rare is the worst case?** The same program tries all 8! = 40,320 orders with each rule, and keeps the worst:

```text
$ python3 counts.py worst
n = 8, all 40,320 orders, one hand
measure          least  mean  most  orders with the most  one of them
first               13  16.9    28                   128  0 1 2 3 4 5 6 7
middle place        13  16.9    28                   128  0 1 2 7 3 4 5 6
middle of three     21  24.7    29                   320  1 0 3 6 4 2 7 5
```

- **One in 315 orders is a worst case** for the first value as pivot: 128 = 2⁷ of them. Each round has two ways to go wrong, the smallest or the largest first, and the last value has no choice. For 400 values it's 2³⁹⁹ out of 400!, a chance so small that it never happens by accident. **By accident isn't how it comes about.** Data that's in order isn't a random order.
- **The middle place has just as many.** They only look less natural: `0 1 2 7 3 4 5 6`.
- **The middle of three has more bad orders at this size**, 320, and even a higher average: it pays up to three comparisons to choose among eight values. It's worth it for larger parts only.

Sources: [[15]](#r15)

<a id="br-19"></a>
## `BR-19` Wrong Guesses
<!-- Branches | What a comparison really costs | Why a mixed list takes five times as long as one in order, with the same number of looks -->
For Mr. Vandermeer every look costs the same. For a processor the answer matters. It works on many instructions at once, and at a jump it doesn't know yet which ones come next. So it **guesses** from what happened before, and goes on. If the guess was right, the jump was nearly free. If not, everything begun since then is thrown away. Engineers call this [branch prediction](../../../hardware-silicon/cpu-execution/branch-prediction/README.md).

"Is this key smaller than the pivot?" is the worst question that you can ask such a machine. A good pivot lies in the middle, so the answer is a coin toss: half of the guesses are wrong. This program splits the million with pivots of different quality:

```text
$ python3 bench.py share
clock 2.45 GHz
ns per key
smaller than the measure    one hand   two hands   one, no jump   blocks of 64
                    1 %          0.48        0.54           0.63           0.65
                    5 %          0.75        0.88           0.63           0.67
                   10 %          1.11        1.27           0.63           0.69
                   20 %          1.84        2.04           0.63           0.74
                   30 %          2.59        2.82           0.64           0.76
                   40 %          3.37        3.69           0.65           0.78
                   50 %          3.94        4.22           0.67           0.79
                   60 %          3.49        3.60           0.67           0.78
                   70 %          2.70        2.73           0.67           0.75
                   80 %          1.94        1.97           0.66           0.71
                   90 %          1.22        1.22           0.66           0.66
                   95 %          0.88        0.86           0.65           0.63
                   99 %          0.59        0.55           0.61           0.57
at 10 %: (two hands - blocks) / 0.1 wrong guesses per key = 5.7 ns, 14 cycles
at 50 %: (two hands - blocks) / 0.5 wrong guesses per key = 6.9 ns, 17 cycles
at 90 %: (two hands - blocks) / 0.1 wrong guesses per key = 5.6 ns, 14 cycles
```

![Four curves over the share of smaller keys. One hand and two hands rise from half a nanosecond at 1 percent to about 4 at 50 percent and fall again. The two variants without a jump stay flat below 1](./figures/share.svg)

*Figure 15: The same number of looks at every point. What changes is how well the answer can be guessed. Measured with splits.c on the M1 Max.*

- **Read the two ends.** If 1 % of the keys are smaller, "not smaller" is nearly always right, and a look costs about half a nanosecond. At 50 % it costs 4.22.
- **Is it really the guess?** At 50 % there are also the most exchanges. The last column is the control: it makes the same exchanges, but asks its questions without a jump ([`BR-20`](#br-20)). It stays below 1 ns. So the difference belongs to the wrong guesses: about 6.9 ns for each, or 17 cycles.
- **Here's the irony**: the best pivot gives the most wrong guesses. A pivot at 10 % is guessed right nine times out of ten.

**For a whole sort** (**calc**): with random pivots the share of the smaller side is anything from 0 to 1 with equal chance, and the guess is wrong for the smaller of the two shares. The average of that is 1/4. So of 24.8 million comparisons about 6.2 million are guessed wrong. At 7 ns that's 43 ms. The measurement:

```text
$ python3 bench.py sort
clock 2.45 GHz
1,000,000 numbers, ms   mixed  in order
one hand                 66.5      14.3
two hands                67.7      13.8
one hand, no jump        24.2      22.6
blocks                   37.1      16.0
merge sort               85.1       9.6
merge sort, no jump      56.0      23.6
qsort of macOS          114.1       3.3
```

![Bars for a million numbers, mixed and in order. One hand and two hands take about 67 and 14 milliseconds, the one without a jump about 24 and 22, blocks about 37 and 16. Merge sort takes about 85 and 10, and without a jump about 56 and 24](./figures/sorts.svg)

*Figure 16: The first two bars fall to a fifth when the million is in order already. The number of comparisons is about the same, only the answers can be guessed. Measured with splits.c.*

Mixed takes about 53 ms longer than in order, and 43 of them are explained by the sum. The rest isn't: the sum leaves out insertion sort, which has wrong guesses of its own, and the exchanges.

**The last row isn't a fair race.** `qsort` calls a function for each comparison. It's here for its 3 ms: it notices that the list is in order. The two rows of merge sort are for [`BR-22`](#br-22).

<a id="br-20"></a>
## `BR-20` Block Partition
<!-- Branches |  | Eight answers written down as a list of places, and the exchanges afterwards -->
How do you avoid a guess? By asking for **a number instead of a direction**. The answer to `x < p` is 1 or 0, and a number can be added without a jump. That's a trick of its own, and [Bit Manipulation](../../math-bits/bit-manipulation/README.md) has more of them.

Stefan Edelkamp and Armin Weiß published this form in 2016 as BlockQuicksort [[16]](#r16). The left helper no longer stops at the first tall child. They walk past a whole block and write down **the places** of all who have to go right. The right helper does the same. Then they work off the two lists in pairs.

```c
static inline int wrong_left(const key *l, key p, unsigned char *offset) {
    int found = 0;
    for (int i = 0; i < B; i++) {
        offset[found] = i;                     // write it down in any case,
        found += !(l[i] < p);                  // and keep it only if the key has to go right
    }
    return found;
}
```

`offset[found] = i` is written every time, and overwritten by the next one if the key was on the right side. The only jump left is the end of the loop, and that's guessed well: it goes back 63 times out of 64.

**The real bytes**, with blocks of eight so that they fit on a line. The pivot is 9, and the right block is read from the end:

```text
$ python3 bench.py block
measure 9
left  block   4 12  7 15  1 10  3  8   offsets 01 03 05
right block  14  5 16  6 11 17  2 13   offsets 01 03 06
exchanges: 3
afterwards  8 4 5 7 6 1 2 3 [9] 13 10 17 11 15 16 12 14
```

![Two blocks of eight keys. In the left one 12, 15 and 10 are marked, with the offsets 1, 3, 5 below. In the right one 2, 6 and 5 are marked, with the offsets 1, 3, 6](./figures/blocks.svg)

*Figure 17: Sixteen comparisons become two short lists, and the lists become three exchanges. The right block counts its places from the end.*

- **Read the first line.** 12 is at place 1, 15 at 3, 10 at 5: all three are larger than 9. One byte is enough for each, since a block has 64 places.
- **The exchanges** are 12 with 5, 15 with 6, and 10 with 2.
- **If one list is longer**, the rest of it waits, and only the other hand reads a new block.
- **The price**: each key is written down, needed or not. For a list in order this costs a little more than the version with jumps, 16.0 against 13.8 ms, which is a tie by the rule of this page.

The authors measured over 80 % more numbers per second than with the sort of the GCC compiler, on their computers, for random numbers [[16]](#r16). LLVM's `std::sort` uses the idea with blocks of 64 and one bit for each key instead of a list of places. It does so for plain numbers with the ordinary `<` or `>`. With your own comparison function it takes a partition with jumps [[6]](#r6).

Sources: [[6]](#r6)[[16]](#r16)

<a id="br-21"></a>
## `BR-21` Partition Without a Jump
<!-- Branches |  | Eight machine instructions for each key, and no guess that depends on the key -->
One hand can do it too, and it's even simpler. **Always exchange. Then move the border by 1 or by 0.**

```c
static __attribute__((noinline)) long one_hand_no_jump(key *a, long n) {
    key p = a[0];
    long b = 0;
    for (long i = 1; i < n; i++) {
        key x = a[i];
        a[i] = a[b + 1];                       // always exchange, needed or not
        a[b + 1] = x;
        b += x < p;                            // 1 or 0: the border moves, or it doesn't
    }
    swap(&a[0], &a[b]);
    return b;
}
```

Why is that right? Behind the border stands the first key that isn't smaller. The exchange brings `x` there. If `x` is smaller than the pivot, the border moves past it, and all is well. If not, the border stays, and a not smaller key has changed places with another one, which doesn't matter. On the field that would be silly: every child changes places every time. For a processor the two extra moves are cheap, because they can be planned.

What the compiler makes of both, for the processor of the M1:

```text
$ python3 bench.py code
one_hand, for each key:
   1  add   x10, x10, #0x1
   2  cmp   x1, x10
   3  b.eq  -> line 15
   4  ldr   x11, [x0, x10, lsl #3]
   5  cmp   x11, x9
   6  b.ge  -> line 1
   7  add   x8, x8, #0x1
   8  ldr   x12, [x0, x8, lsl #3]
   9  str   x11, [x0, x8, lsl #3]
  10  str   x12, [x0, x10, lsl #3]
  11  b     -> line 1
one_hand_no_jump, for each key:
   1  ldr   x13, [x12]
   2  ldr   x14, [x10, x8, lsl #3]
   3  str   x14, [x12], #0x8
   4  str   x13, [x10, x8, lsl #3]
   5  cmp   x13, x9
   6  cinc  x8, x8, lt
   7  subs  x11, x11, #0x1
   8  b.ne  -> line 1
```

(Compiled for this print without copying the loop body several times, which the compiler does otherwise.)

- **One hand**: line 6, `b.ge`, is the jump that has to be guessed. It's wrong for half of the keys if the pivot is good.
- **Without a jump**: `cmp` compares, and `cinc` adds 1 if the result was "less than", `lt`. The only jump is line 8, the end of the loop.
- **The result**: 24.2 ms for the mixed million instead of 66.5. For a list in order it's the slowest of the four partitions, because it saves guesses that would have been right.
- **All equal is still O(n²).** Nothing about the missing jump changes that. Whoever uses this form has to catch equal values.

Rust uses this idea for values of up to 96 bytes. Its version moves each value once instead of exchanging, by holding one of them outside the array [[7]](#r7).

**And many keys at once.** Processors have instructions that compare 2, 8 or 16 keys together and push the smaller ones to one side. Google's `vqsort` builds a quicksort from them. Its authors report up to 20 times the speed of the sorts in standard libraries, for plain numbers [[17]](#r17). It works for numbers and pairs of them, not for a comparison function that you write yourself.

Sources: [[7]](#r7)[[17]](#r17)

<a id="br-22"></a>
## `BR-22` Against Merge Sort
<!-- Branches |  | What quicksort wins although it compares more, and what's left on many cores -->
Mr. Vandermeer has a colleague who does it the other way round: small groups are put in order first, and then two groups at a time file into one line. That's [merge sort](../merge-sort/README.md). For the million it makes about 19 million comparisons at most, quicksort 24.8 million on average. And yet, in the same frame, in the output of [`BR-19`](#br-19) and in Figure 16:

- **With jumps it's a tie** by the rule of this page: 85.1 ms for merge sort against 66.5 for one hand. Fewer comparisons don't help merge sort, because about half of its guesses are wrong too.
- **Without jumps quicksort wins clearly**: 24.2 against 56.0 ms. In a partition the next key is always the one next door, so the processor can fetch it, and the ones after it, before this answer is known. In a merge the next key comes from the left or from the right, and only this answer says from which. Each step has to wait for the one before.
- **The control** is the list in order. Both merge sorts take the same steps there, and only the jump differs. Without it: 23.6 ms. With it: 9.6, because it guesses "left", is right every time, and doesn't wait.
- **And the room**: merge sort needed 4 MB more, for a copy of one half.
- **When merge sort wins**: when equal values have to keep their order, when a comparison is slow, so that about 6 million fewer of them count, or when the data comes in sorted stretches.

**On many cores.** On the field all groups work at the same time. A program can do that too: after each split another core takes one side. But the first split still is one core's work, n comparisons, and then n/2, n/4 and so on: about 2n one after the other. All the work is about n log₂ n = 20n, so even with endless cores and perfect splits it's only 10 times faster for the million (**calc**). Parallel sorts therefore share out the splitting as well.

<a id="in-23"></a>
## `IN-23` Killer Inputs
<!-- Insurance | When somebody wants it slow | How a program finds the list that ruins the middle of three -->
The children who put Pia in the middle did it by hand. Doug McIlroy wrote a program for it in 1999 [[18]](#r18). It needs to know nothing about the sort. It only has to be the one who answers the comparisons.

**The trick: decide as late as possible.** At the start no value has a number. All are open. When the sort asks about two open ones, one of them has to get a number now, and it gets the smallest that's left. The opponent picks the one that was asked about last, because that's probably the pivot. So the pivot becomes the smallest of all that are still open, and the split is as bad as possible. All answers fit together, so at the end there's an ordinary list that causes the same questions again.

```text
$ python3 counts.py killer
invented against the middle of three: 80,601 questions for 400 values
the list: 0 335 357 2 203 134 4 268 222 6 205 312 ... 264 199 378 201
  the same list again, middle of three    80,601
  the same list again, with insurance     18,895
  the same list again, random pivot        5,731
```

![400 dots. Two dense rising lines at the bottom, several thinner ones above them, and scattered dots at the top](./figures/killer.svg)

*Figure 18: The list that ruins this middle of three, place by place. Written out it looks arbitrary. Drawn, it shows how it was built: rising runs of small values, just where this rule looks, and the large ones scattered above. Made by opponent.py.*

- **80,601 comparisons for 400 values**: as many as on Pia's Monday. The list is fixed now. It can be put in a file and sent to a server that sorts with this program.
- **The insurance** of [`IN-24`](#in-24) limits the damage. It doesn't undo it.
- **Against a random pivot a fixed list is harmless**, because the next draw is another one: last line. But the opponent itself still wins if it can answer while the sort runs: 81,207 questions in [`BY-32`](#by-32). That needs a comparison function in the hands of the attacker, not only a list.
- **When does it matter?** Whenever strangers choose what's sorted. A server that sorts a list from a request can be kept busy with a small file: 100,000 values that need n²/2 comparisons take 2.5 seconds of one core at half a nanosecond each, instead of a hundredth of a second. With a comparison function or long texts it's many times that.

The same opponent, in C++, against the functions that are installed on this Mac:

```text
$ python3 libs.py
compiler: clang 21, libc++ 210106
questions for n values   n = 4,096   n = 8,192   factor
qsort (macOS)               144065      314839      2.2
std::sort                   143686      314366      2.2
std::nth_element, middle   3152900    12597252      4.0
std::partial_sort, all       48210      104841      2.2
std::stable_sort             28545       57217      2.0
```

Read the last column. Twice the values, 2.0 to 2.2 times the questions: that's n log n, and these four are safe. **`std::nth_element` takes 4 times as many: it's quadratic**, in this version. The C++ standard only asks for linear time on average [[28]](#r28). If strangers choose your data, `std::partial_sort` is the safe one: it works with a heap.

Sources: [[18]](#r18)[[19]](#r19)

<a id="in-24"></a>
## `IN-24` Introsort
<!-- Insurance |  | Count the levels, and change to heapsort when there are too many -->
You can't prevent every bad pivot. But you can notice them. With good splits the parts are done after about log₂ n levels, with mixed ones after about twice as many. Whoever is much deeper has had bad luck, or an enemy.

David Musser made this a rule in 1997 and called it introspective sorting, **introsort** [[20]](#r20): start as quicksort, count the levels, and **after 2 log₂ n of them hand the part to heapsort**. Heapsort is slower on ordinary data, 2 to 5 times in his measurements, but no input makes it quadratic. The worst case is then bounded: at most 2 log₂ n levels with about n comparisons each, plus one heapsort.

![Three rows of dots on an axis that grows by factors. The middle of three alone rises to 1.3 million for 1,600 values. With insurance it stays at 98 thousand, heapsort at once at 29 thousand](./figures/insurance.svg)

*Figure 19: The killer list for each length, three times. The insured one first plays along for 2 log₂ n levels, and then stops. Counted by counts.py.*

- **The insurance doesn't make bad inputs good.** For 1,600 values it takes 97,761 comparisons, 3.3 times as many as heapsort alone. It makes a disaster into an annoyance.
- **It costs nearly nothing** on ordinary data: one number that's counted down.
- **Together with an insertion sort for small parts** ([Big O](../../asymptotic-analysis/big-o-omega-theta/README.md) measures where that pays), it's the frame of nearly every library sort. Step 4 of [Build your own](#by-31) is one.

Sources: [[20]](#r20)

<a id="in-25"></a>
## `IN-25` Inside Real Libraries
<!-- Insurance |  | Pivot, small parts and emergency exit in six sorts, read from their source code -->
All of them are the same animal: a quicksort that chooses its pivot with some care, leaves small parts to another sort, and has an emergency exit. The numbers are from the source code of the named version.

| | Pivot | Small parts | Emergency exit | |
|---|---|---|---|---|
| GCC 15.1, `std::sort` | middle of three | up to 16: insertion sort | after 2 log₂ n levels: heapsort | [[5]](#r5) |
| LLVM 21.1, `std::sort` | middle of three, ninther from about 128 on | insertion sort | after 2 log₂ n levels: heapsort | [[6]](#r6) |
| Go 1.25, `slices.Sort` | middle of three, ninther for larger parts | up to 12: insertion sort | after about log₂ n **bad** splits: heapsort | [[8]](#r8) |
| Rust 1.90, `sort_unstable` | middle of three, repeated so that it looks at about √n values | a special small sort | after 2 log₂ n levels: heapsort | [[7]](#r7)[[21]](#r21) |
| Java 26, numbers | two pivots, chosen from five values | below 44: insertion sort | after 64 levels: heapsort | [[9]](#r9) |
| PostgreSQL 17, in memory | ninther above 40 | below 7: insertion sort | none in this file | [[3]](#r3) |

- **What makes a split bad?** Go counts only those that leave less than an eighth on one side. That's from **pdqsort**, the pattern-defeating quicksort by Orson Peters [[22]](#r22). A deep but fair recursion isn't punished. And after a bad split it exchanges a few values, so that a pattern like that of Figure 18 is broken up.
- **What about equal values?** pdqsort remembers the pivot that stands just left of the part. If the new pivot isn't larger than that one, it must be equal to it, and is the smallest value here. Then one round collects all that are equal. For d different values the whole sort then takes about n log₂ d comparisons [[21]](#r21).
- **What about lists in order?** Several of them check first. Rust and Go need only about n comparisons for a list that's in order.
- **Two pivots** split into three parts in one pass. Java has sorted `int`, `long`, `float` and `double` that way since version 7. In long arrays today's version first looks for sorted stretches and merges them. Arrays of objects go to a merge sort, because their equal ones can be told apart.
- **The last row is no accusation.** PostgreSQL's sort comes from the function of [`RC-28`](#rc-28) and first checks whether the input is in order. But this file has no counter and no heapsort.

Rust replaced pdqsort in version 1.81, in September 2024 [[23]](#r23). The new one is called ipnsort. It kept the frame, and got the partition without jumps of [`BR-21`](#br-21) and the pivot from √n values [[21]](#r21).

Sources: [[3]](#r3)[[5]](#r5)[[6]](#r6)[[7]](#r7)[[8]](#r8)[[9]](#r9)[[21]](#r21)[[22]](#r22)[[23]](#r23)

<a id="in-26"></a>
## `IN-26` Guaranteed Selection
<!-- Insurance |  | Groups of five for a promise, and how few comparisons are possible on average -->
For sorting, heapsort is the way out. For selection it isn't good enough: it takes n log n, and quickselect promised about n. In 1973 five authors, four of whom later won the Turing Award, showed that a promise is possible: **median of medians** [[24]](#r24).

1. Cut the values into groups of five and sort each group.
2. Take the middle one of each group. That's n/5 values.
3. Find the median of these n/5 by the same method. It's the pivot.

**Why is that pivot never bad?** Half of the groups have a middle that isn't larger than the pivot. In each of those, three of the five aren't larger either. That's 3/5 of half of the values: **3/10 are surely on one side**, and by the same reasoning 3/10 on the other. So at most 7/10 remain. The two smaller tasks have n/5 and 7n/10 values, together 9/10 of n. The sum n + 0.9n + 0.81n + ... is 10n, so the whole work is a fixed multiple of n, for every input.

```text
$ python3 ex3.py
questions for the middle one        n = 400        800      1,600      3,200
step 5, against the opponent         61,301    241,400    962,800  3,845,600
groups of five, the same              3,105      6,379     13,010     27,796
step 5, mixed values                  1,805      3,672      8,989     14,314
groups of five, mixed values          3,233      7,037     14,565     29,866
```

- **Against the opponent** the first row grows four times when n doubles, the second about 2.1 times.
- **On ordinary data the promise costs 1.6 to 2.1 times as much**, last row against the third. Hardly anybody starts with it. Libraries keep it as the emergency exit, like heapsort in introsort. Rust does so since 2023 ([`RC-30`](#rc-30)).
- **The other direction: fewer comparisons on average.** Floyd and Rivest showed in 1975 that n + min(k, n − k) comparisons and a small rest are enough to find the k-th smallest [[25]](#r25). For the median that's about 1.5 n instead of 3.4 n.

Sources: [[24]](#r24)[[25]](#r25)

<a id="rc-27"></a>
## `RC-27` Hoare's Table, 1962
<!-- Real Cases | From 1962 to 2023 | Why a sort without a second array could do what merge sort couldn't -->
**What people saw.** Tony Hoare's paper on quicksort compares it with merge sort on a National-Elliott 405 [[26]](#r26). The items had six words each, one of them the key:

| Items | Merge sort | Quicksort |
|---:|---:|---:|
| 500 | 2 min 8 s | 1 min 21 s |
| 1,000 | 4 min 48 s | 3 min 8 s |
| 1,500 | 8 min 15 s, computed | 5 min 6 s |
| 2,000 | 11 min 0 s, computed | 6 min 47 s |

![A steel desk with a panel full of switches and lamps that says National-Elliott 405, a brown chair in front of it, and two typing and tape machines beside it, in a museum](./figures/elliott-405.jpg)

*Figure 20: The control desk of a National-Elliott 405, the kind of computer that the table was measured on. Photo: Maksym Kozlenko, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:National_Elliott_405.jpg). Scaled down.*

**What happened inside.** The machine had a fast store of 512 words and a magnetic disk of 16,384. The paper says of the two marked times that they were computed by a formula, because the 405 couldn't hold so much.

**The cause is one division** (**calc**). Merge sort needs room for two copies: 16,384 / (2 × 6) = 1,365 items at most. So 1,500 don't fit. Quicksort works in place: 16,384 / 6 = 2,730 items.

**Does it grow like n log n?** From 500 to 2,000 items n log₂ n grows by (2,000 × 10.97) / (500 × 8.97) = 4.9 times. The time grew from 81 to 407 seconds, 5.0 times. The formula of [`CM-18`](#cm-18) fits a machine from 1962.

**In the language of the field**: one group needed a second field and the school didn't have one. The other only changed places.

The table is quoted here from an article that reproduces it, since the paper itself couldn't be opened.

Sources: [[26]](#r26)[[27]](#r27)

<a id="rc-28"></a>
## `RC-28` Bell Labs, Summer 1991
<!-- Real Cases |  | A sort that should have taken minutes and would have run for weeks -->
**What people saw.** Allan Wilks and Rick Becker of Bell Labs had a program that called `qsort`, the sort function of C. It should have taken a few minutes. It ran for hours, and they stopped it. Their colleagues Jon Bentley and Doug McIlroy write that "it would have gone on for weeks" [[2]](#r2).

**What happened inside.** The array went up and then down again: 1, 2, 3 ... n, n ... 3, 2, 1, like the pipes of an organ. For such an array of 2n numbers this `qsort` needed n² comparisons.

![Forty-eight bars that rise to the middle and fall again. The two at the middle, the largest, are marked](./figures/organ.svg)

*Figure 21: The organ pipes. Whoever takes the value at the middle place gets the largest one, and after it's gone, the largest one again.*

**The cause**: the way in which the old function chose its pivot didn't suit this order. The paper doesn't spell out its rule. The middle place would fit exactly (**calc**): Figure 12 has 85.2 × 49,152 = 4.19 million for 4,096 values that go up and then down, and that's 2,048² = 4.19 million, n² for 2n values. The function was nearly twenty years old, had come with Unix, and others were modeled on it.

**What they found when they looked around**: another popular version, written at Berkeley in 1983, became quadratic for arrays with only a few different values, such as random zeros and ones. Among a dozen Unix libraries there was no `qsort` that couldn't easily be made quadratic.

**What was changed.** They wrote a new one. It takes the middle place for small parts, the middle of three for medium ones and the ninther for large ones, collects equal values in the middle, and leaves small parts to insertion sort. They measured 1.094 n log₂ n − 0.74 n comparisons on random data. (**calc**) For a million that's 21.1 million, against 24.8 for a random pivot.

**It still wasn't insured.** Eight years later McIlroy published the opponent of [`IN-23`](#in-23). Its program notes for 4,096 values: 1,645,585 comparisons for this very sort, 151,580 for introsort and 48,233 for heapsort [[19]](#r19).

**In the language of the field**: the teacher had a fixed rule for the measure, and one day the line stood so that the rule was wrong each time.

Sources: [[2]](#r2)[[19]](#r19)

<a id="rc-29"></a>
## `RC-29` Google Changes std::sort, 2022
<!-- Real Cases |  | Thousands of tests that depended on the order of equal values -->
**What people saw.** Google wanted a faster `std::sort` in LLVM's C++ library. Danila Kutenin tells what stood in the way: tests that failed as soon as equal elements came out in another order [[28]](#r28). In the end they counted "a couple of thousands of tests" that depended on it.

**What happened inside.** `std::sort` never promised an order among equal elements. But the old one always gave the same order for the same input, and people had built on it without knowing: tests that compared a whole output with a stored copy, and code that took the first of several equal ones. That's the medal list of [`US-15`](#us-15), in thousands of programs.

**How they found them.** They shuffled the array at random before each call of `std::sort`, in debug builds. Whoever only relied on the promise doesn't notice that. Whoever relied on more fails sooner or later. They gave this mode to LLVM, too.

| What people had relied on | What it needed |
|---|---|
| A test that compares the whole output with a stored copy | A new copy, or a test that asks for less |
| A result that must be the same each time | `std::stable_sort`, and a comment that says why |
| Sorting everything, then keeping the first n | `std::partial_sort`: not a fault, but wasted work that came to light on the way |

In a couple of places the old sort had to stay for a while, so that teams could move over. Kutenin warns of the reason: two services that compare checksums of sorted data, one old and one new, would suddenly disagree.

**What was changed.** It took around a year to repair all the places. The library itself had a fault as well: until version 14 its `std::sort` had no emergency exit and was quadratic for bad inputs. It got one, the introsort of [`IN-24`](#in-24). Then came the partition with blocks, and Kutenin reports 20 to 30 % improvement on random data.

**The lesson** has a name, Hyrum's law: with enough users, somebody depends on everything that your program does, whatever you promised. If an order isn't promised, shuffle it in the tests.

**In the language of the field**: Ana always stood left of Ben, though both had three medals. Nobody had said so, and somebody had counted on it.

Sources: [[28]](#r28)

<a id="rc-30"></a>
## `RC-30` Rust's Selection, 2022 to 2023
<!-- Real Cases |  | A manual that promised O(n), and a function that was quadratic -->
**What people saw.** Rust's `select_nth_unstable` is its quickselect. The manual said "O(n) worst-case". On September 29, 2022 a user opened an issue: that's not true [[29]](#r29). They had a list of about 128,000 values for which the function took around 1,000 times as long as for a random one.

**What happened inside.** The function chose its pivot from a fixed number of values. Whoever knows which ones it looks at can put small values there. Each split then finishes only a few.

**The cause** was a missing emergency exit. The issue names it: a pivot from a constant number of values can't promise linear time. The sort function of the same library had its heapsort. The selection didn't.

**What was changed**, in steps:

| When | Change | Worst case |
|---|---|---|
| September 29, 2022 | the issue is opened | O(n²), and the manual says O(n) |
| by January 31, 2023 | heapsort as the exit, like in the sort | O(n log n) |
| by February 20, 2023 | the manual is weakened to that | O(n log n), and the manual agrees |
| May 26, 2023 | **median of medians** as the exit, with ninthers [[30]](#r30) | O(n) |

The first draft of the last change had a more elaborate selection as its exit. On a killer list of 2¹⁹ values that one was about three times as fast as heapsort. For the simpler exit that was merged, the discussion gives no such number. The manual of version 1.90 says O(n) again, and names the reason [[7]](#r7).

**In the language of the field**: Ms. Adeyemi had promised to find her ten tallest quickly, whatever the line looked like. She could only keep that promise after she had learned to choose her measure with more care when it went badly.

Sources: [[7]](#r7)[[29]](#r29)[[30]](#r30)

# Build your own
A sort and a selection that no input can slow down, in five steps. Then an opponent who tries.

<a id="by-31"></a>
## `BY-31` Five Steps
<!-- Build Your Own | From one field to insurance | About 160 lines of Python, and each step runs -->
Put all files into one folder. Python 3.9 or newer is enough.

**Step 1: with a second field.** The shortest quicksort that works. It writes new lists, and it's the rule of Friday word for word.

```python
# Eight children in order of height, with a second field. python3 step1.py
heights = [146, 143, 148, 141, 149, 142, 147, 144]


def line_up(children):
    if len(children) < 2:                 # nobody or one child: already in order
        return children
    first, others = children[0], children[1:]
    shorter = [c for c in others if c < first]
    not_shorter = [c for c in others if not c < first]
    print(shorter, first, not_shorter)
    return line_up(shorter) + [first] + line_up(not_shorter)


if __name__ == "__main__":
    print(line_up(heights))
```

```text
$ python3 step1.py
[143, 141, 142, 144] 146 [148, 149, 147]
[141, 142] 143 [144]
[] 141 [142]
[147] 148 [149]
[141, 142, 143, 144, 146, 147, 148, 149]
```

Each line of the output is one group with its measure. With four pivots and three single children, everybody is placed.

**Step 2: on one field.** The two helpers of Figure 3.

```python
# The same on one field: children only change places. python3 step2.py
from step1 import heights


def split(a, lo, hi, tell=None):
    """a[lo] moves to its final place. Nothing larger is left of it, nothing smaller right."""
    pivot, i, j = a[lo], lo, hi + 1
    while True:
        i += 1
        while i < hi and a[i] < pivot:    # the left helper looks for one who has to go right
            i += 1
        j -= 1
        while pivot < a[j]:               # the right helper looks for one who has to go left
            j -= 1
        if i >= j:                        # they have met
            break
        a[i], a[j] = a[j], a[i]
        if tell:
            tell(a, i, j)
    a[lo], a[j] = a[j], a[lo]
    if tell:
        tell(a, lo, j)
    return j


def quicksort(a, lo=0, hi=None):
    hi = len(a) - 1 if hi is None else hi
    if lo < hi:
        m = split(a, lo, hi)
        quicksort(a, lo, m - 1)
        quicksort(a, m + 1, hi)


if __name__ == "__main__":
    field = heights[:]
    print("start    ", field)
    place = split(field, 0, 7, lambda a, i, j: print(f"{i} and {j}  ", a))
    print("146 stands at place", place, "for good")
    quicksort(field)
    print("sorted   ", field)
```

```text
$ python3 step2.py
start     [146, 143, 148, 141, 149, 142, 147, 144]
2 and 7   [146, 143, 144, 141, 149, 142, 147, 148]
4 and 5   [146, 143, 144, 141, 142, 149, 147, 148]
0 and 4   [142, 143, 144, 141, 146, 149, 147, 148]
146 stands at place 4 for good
sorted    [141, 142, 143, 144, 146, 147, 148, 149]
```

New: `split` returns a place, and the calls leave it out. The test `i < hi` keeps the left hand inside the part. The right hand needs none, because the pivot at `lo` stops it.

**Step 3: three groups and the hat.** The file begins with `import random` and `split3`, the code of [`PT-09`](#pt-09). Then:

```python
def quicksort3(a, lo=0, hi=None):
    hi = len(a) - 1 if hi is None else hi
    if lo < hi:
        l, r = split3(a, lo, hi, a[random.randint(lo, hi)])
        quicksort3(a, lo, l - 1)
        quicksort3(a, r + 1, hi)


class Counted:
    """A value that counts how often two of them are compared."""
    looks = 0

    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        Counted.looks += 1
        return self.value < other.value


def looks(sort, values):
    a = [Counted(v) for v in values]
    Counted.looks = 0
    sort(a)
    assert [c.value for c in a] == sorted(values)
    return Counted.looks


if __name__ == "__main__":
    from step2 import quicksort
    random.seed(36)
    mixed = random.sample(range(400), 400)
    medals = [0] * 220 + [1] * 100 + [2] * 50 + [3] * 20 + [4] * 10
    random.shuffle(medals)
    print("400 children         step 2   step 3")
    for name, line in (("mixed", mixed), ("Monday, in order", range(400)), ("medals, 0 to 4", medals)):
        print(f"{name:18} {looks(quicksort, line):8,} {looks(quicksort3, line):8,}")
```

```text
$ python3 step3.py
400 children         step 2   step 3
mixed                 4,005    5,301
Monday, in order     80,597    5,866
medals, 0 to 4        3,150    1,260
```

New: the pivot is drawn, so Monday costs about as much as Friday. `Counted` counts the looks without touching the sort. Three groups cost more for mixed values and less for the medals.

**Step 4: insurance.** A counter, a heapsort behind it, an insertion sort for small parts, and the call for the smaller side only. 

```python
# With insurance: no input makes it slow, and the stack stays small. python3 step4.py
import random
from step3 import split3, looks


def heapsort(a, lo, hi):
    """The slow but safe one: about 2 n log2 n comparisons at most, whatever the input."""
    def sink(i, n):
        while 2 * i + 1 < n:
            c = 2 * i + 1
            if c + 1 < n and a[lo + c] < a[lo + c + 1]:
                c += 1
            if not a[lo + i] < a[lo + c]:
                return
            a[lo + i], a[lo + c] = a[lo + c], a[lo + i]
            i = c
    n = hi - lo + 1
    for i in range(n // 2 - 1, -1, -1):
        sink(i, n)
    for end in range(n - 1, 0, -1):
        a[lo], a[lo + end] = a[lo + end], a[lo]
        sink(0, end)


def insertion(a, lo, hi):
    for i in range(lo + 1, hi + 1):
        x = a[i]
        while i > lo and x < a[i - 1]:
            a[i] = a[i - 1]
            i -= 1
        a[i] = x


def introsort(a, lo=0, hi=None, limit=None):
    hi = len(a) - 1 if hi is None else hi
    limit = 2 * (hi - lo + 1).bit_length() if limit is None else limit
    while hi - lo >= 16:
        if limit == 0:                    # too many bad splits: stop guessing
            return heapsort(a, lo, hi)
        limit -= 1
        l, r = split3(a, lo, hi, a[random.randint(lo, hi)])
        if l - lo < hi - r:               # a call for the smaller side,
            introsort(a, lo, l - 1, limit)
            lo = r + 1                    # and the larger one in this same loop
        else:
            introsort(a, r + 1, hi, limit)
            hi = l - 1
    insertion(a, lo, hi)


if __name__ == "__main__":
    random.seed(36)
    print("400 in mixed order:", looks(introsort, random.sample(range(400), 400)), "comparisons")
    print("400 in order:      ", looks(introsort, range(400)))
```

```text
$ python3 step4.py
400 in mixed order: 5118 comparisons
400 in order:       5295
```

New: `limit` allows two levels for each halving. If they're used up, this part goes to heapsort. The `while` replaces the second call, so there are never more than about log₂ n open calls.

**Step 5: only one place.** The file has three parts. First these lines:

```python
import random
from step3 import split3, Counted
from step1 import heights
```

Then `select`, the code of [`SE-13`](#se-13). Then the end:

```python
if __name__ == "__main__":
    random.seed(4)
    a = heights[:]
    print("fourth of eight:", select(a, 3, lambda p, l, r, a: print(p, "at", l, a)))
    team = [Counted(v) for v in random.sample(range(1, 401), 400)]
    Counted.looks = 0
    select(team, 390)
    print("ten tallest of 400:", sorted(c.value for c in team[390:]))
    print(Counted.looks, "comparisons")
```


```text
$ python3 step5.py
141 at 0 [141, 148, 143, 149, 142, 147, 144, 146]
149 at 7 [141, 148, 143, 142, 147, 144, 146, 149]
148 at 6 [141, 143, 142, 147, 144, 146, 148, 149]
144 at 3 [141, 143, 142, 144, 146, 147, 148, 149]
fourth of eight: 144
ten tallest of 400: [391, 392, 393, 394, 395, 396, 397, 398, 399, 400]
1517 comparisons
```

The first two pivots, 141 and 149, were bad luck, and it still ended after four rounds. The 1,517 comparisons for the ten tallest are more than the 860 of Level 1. An eye sees "shorter, equal or taller" in one look, `split3` may need two questions, and each draw is different.

**Does it always work?** [check.py](build/check.py) tries every list of up to seven places with the values 0 to 3, so that equal values stand in every possible position. That's where partitions break.

```text
$ python3 check.py
21,845 lists sorted and split, 145,636 places selected: all right
```

<a id="by-32"></a>
## `BY-32` Break It
<!-- Build Your Own |  | McIlroy's opponent against each of your sorts -->
This is the program of [`IN-23`](#in-23). Your sorts only ever use `<`, so the opponent can sit behind that sign. Here is its core. The rest of [opponent.py](build/opponent.py) puts `less` behind the sign `<`, hands n open values to each of six sorts, and prints the questions.

```python
class Opponent:
    """Every value is open ("gas") until a comparison forces it, and then it gets the smallest number left."""

    def __init__(self, n):
        self.value = [None] * n
        self.fixed = self.questions = 0
        self.suspect = None               # the open one that was asked about last: likely the pivot

    def less(self, x, y):
        self.questions += 1
        v = self.value
        if v[x] is None and v[y] is None:
            z = x if x == self.suspect else y
            v[z] = self.fixed
            self.fixed += 1
        if v[x] is None:
            self.suspect = x
            return False                  # an open value counts as larger than all fixed ones
        if v[y] is None:
            self.suspect = y
            return True
        return v[x] < v[y]
```

```text
$ python3 opponent.py
questions for 400 values:
first one           80,597
random one          81,207
middle of three     80,601
with insurance      18,646
heapsort             5,352
Python's sorted        399
```

Three of the six are ruined: about n²/2 questions, whatever rule they use for the pivot. The random one too, because the opponent answers after the draw. The insured one gets away with 18,646. Python's own `sorted` needs 399: the opponent was made against quicksort, and its answers happen to be a list in order for a merge sort.

With 1,000 values, `python3 opponent.py 1000`, step 2 doesn't only get slow. Its calls lie 1,000 deep, and Python gives up with a `RecursionError`. That's why step 4 has both: the counter for the time, and the smaller side first for the stack.

<a id="by-33"></a>
## `BY-33` Exercises
<!-- Build Your Own |  | Four tasks with complete answers -->
**1. The ten tallest, in order.** Use steps 3 and 5 to return the largest `count` values, tallest first, without sorting the rest. What should happen for 0, or for more values than there are?

<details><summary>Answer</summary>

Select the place where the last ones begin. Then only they are left to sort.

```python
def largest(a, count):
    """The largest ones, tallest first. The order inside a changes."""
    count = min(max(count, 0), len(a))
    if count == 0:
        return []
    select(a, len(a) - count)             # now they stand at the end, in any order
    end = a[len(a) - count:]
    quicksort3(end)
    return end[::-1]
```

```text
$ python3 ex1.py
[400, 399, 398, 397, 396, 395, 394, 393, 392, 391] 556 comparisons
[] [3, 2, 1] []
```

The draw was luckier than in step 5: 556 comparisons, including the sort of the ten. The whole program is [ex1.py](build/ex1.py).

</details>

**2. All equal.** Sort 400 equal values with one hand, two hands and three groups. Guess the three counts before you run it.

<details><summary>Answer</summary>

The sort with one hand is `one_hand` of [`PT-06`](#pt-06) and two calls, in [ex2.py](build/ex2.py).

```text
$ python3 ex2.py
one hand       79,800
two hands       2,916
three groups      800
```

One hand: nobody is smaller, so each round finishes one value: 400 × 399 / 2. Two hands: both stop at every value, change equal ones for nothing, and meet in the middle. Three groups: one round, with two questions for each value.

</details>

**3. No opponent.** Build median of medians, and let the opponent of [`BY-32`](#by-32) attack it. How do the questions grow when n doubles?

<details><summary>Answer</summary>

The output stands in [`IN-26`](#in-26): about 2.1 times against the opponent, where step 5 grows four times.

```python
def select5(a, k, lo=0, hi=None):
    """Median of medians: the pivot is the middle one of the middles of groups of five."""
    hi = len(a) - 1 if hi is None else hi
    while hi - lo >= 5:
        groups = 0
        for start in range(lo, hi - 3, 5):
            insertion(a, start, start + 4)
            a[lo + groups], a[start + 2] = a[start + 2], a[lo + groups]      # the middles go to the front
            groups += 1
        middle = lo + (groups - 1) // 2
        select5(a, middle, lo, lo + groups - 1)
        l, r = split3(a, lo, hi, a[middle])
        if l <= k <= r:
            return a[k]
        lo, hi = (lo, l - 1) if k < l else (r + 1, hi)
    insertion(a, lo, hi)
    return a[k]

```

The whole program, with its test of all short lists and the table, is [ex3.py](build/ex3.py).

The five values of a group are sorted on the spot. Their middle goes to the front of the part, so that all middles stand together, and the function calls itself for them.

</details>

**4. Stable after all.** Make the sort of step 4 keep the order of equal values, without changing it.

<details><summary>Answer</summary>

Give each value its place at the start as a second key. Then no two are equal, and there's only one right order. That's `ORDER BY medals DESC, id` once more.

```python
class ByMedals:
    def __init__(self, child, place):
        self.child, self.place = child, place

    def __lt__(self, other):
        return self.child[1] < other.child[1]


class ByMedalsAndPlace(ByMedals):
    def __lt__(self, other):
        return (self.child[1], self.place) < (other.child[1], other.place)
```

```text
$ python3 ex4.py
ByMedals          first places: [1, 3, 5, 40, 8, 10, 12, 15]  equal ones in order: False
ByMedalsAndPlace  first places: [1, 3, 5, 8, 10, 12, 15, 17]  equal ones in order: True
```

It costs a number for each value. A merge sort gets it for free. The whole program is [ex4.py](build/ex4.py).

</details>

**The other programs of this page**: `python3 counts.py` with `school`, `inputs`, `average`, `worst`, `depth`, `select`, `killer`, `insurance` or `slow` prints the counts, `python3 hands.py` the two mistakes. `python3 bench.py` with `test`, `share`, `sort`, `block` or `code` builds `splits.c`, and `python3 libs.py` attacks the C++ library. These two need a Mac with its developer tools. `python3 pages.py` needs PostgreSQL.

# Reference
What people get wrong, the formulas, the words and the sources.

<a id="rf-34"></a>
## `RF-34` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that sound right -->
| People say | In fact |
|---|---|
| "Quicksort is O(n log n)" | On average. The worst case is O(n²), and for the first value as pivot it's a list that's already in order |
| "The worst case is so rare that it doesn't matter" | Among all orders, yes. But real data is often in order, nearly in order, or chosen by somebody |
| "The middle of three fixes it" | It fixes lists in order. A program finds a list that ruins it, and with the two hands of this page a list that runs backwards is enough: 43 n log₂ n comparisons for 4,096 values |
| "A random pivot can't be beaten" | Not by a list made beforehand. By somebody who answers the comparisons, it can |
| "Many equal values make it easier" | Only with three groups, or with hands that stop at equal values. One hand needs 79,800 comparisons for 400 equal values |
| "It needs no extra memory" | No second array. But the open calls take room: log₂ n of them with the smaller side first, up to n without |
| "Fewer comparisons, faster sort" | On the M1 Max a mixed million took about five times as long as one in order, with about the same number of comparisons. The wrong guesses make the difference |
| "To find the median you have to sort" | Quickselect needs about 3.4 n comparisons, sorting a million 24.8 n |
| "`ORDER BY` gives the same order each time" | Only if no two rows are equal in the columns that it names |

<a id="rf-35"></a>
## `RF-35` Formulas & Glossary
<!-- Reference |  | The sums of this page and its words -->
| What | Formula | For a million |
|---|---|---:|
| Comparisons, average | 2(n + 1)H − 4n, with H = 1 + 1/2 + ... + 1/n | 24,785,482 |
| Comparisons, worst case | n(n − 1)/2 | 499,999,500,000 |
| Exchanges in one split, mixed | n/6 with two hands, n/2 with one | 167,000 and 500,000 |
| Median by quickselect, average | about 3.39 n | 3.4 million |
| Open calls, smaller side first | at most log₂ n | 20 |
| Levels before introsort gives up | 2 log₂ n | 40 |
| Chance that two values d places apart are compared | 2/(d + 1) | |

The nine words of Level 1 stand in [`ID-05`](#id-05). These came later:

| Word | Meaning |
|---|---|
| **Block partition** | A partition that writes down the places of misplaced keys for a whole block and exchanges them afterwards |
| **Hoare, Lomuto** | Partition with two hands from both ends, or with one hand from the front |
| **Introsort** | Quicksort that counts its levels and changes to heapsort when there are too many |
| **Median of medians** | A pivot from the middles of groups of five, with a promise for every input |
| **Ninther** | The middle one of three middles of three |
| **pdqsort** | A quicksort that counts bad splits, breaks up patterns and collects equal values |
| **Stable** | Equal values keep the order they came in |

<a id="rf-36"></a>
## `RF-36` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Dijkstra, "A Discipline of Programming", Prentice Hall 1976, chapter "The Problem of the Dutch National Flag" | `lit` |
| <a id="r2"></a>2 | Bentley, McIlroy, "Engineering a Sort Function", Software: Practice and Experience 23(11), 1993 [link](https://cs.fit.edu/~pkc/classes/writing/samples/bentley93engineering.pdf) | `read` |
| <a id="r3"></a>3 | PostgreSQL 17.2, `sort_template.h` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_2/src/include/lib/sort_template.h) | `read` |
| <a id="r4"></a>4 | Hoare, "Algorithm 63: Partition", "Algorithm 64: Quicksort", "Algorithm 65: Find", Communications of the ACM 4(7), 1961 | `lit` |
| <a id="r5"></a>5 | GCC 15.1, libstdc++, `stl_algo.h` [link](https://raw.githubusercontent.com/gcc-mirror/gcc/releases/gcc-15.1.0/libstdc++-v3/include/bits/stl_algo.h) | `read` |
| <a id="r6"></a>6 | LLVM 21.1.0, libc++, `sort.h` [link](https://raw.githubusercontent.com/llvm/llvm-project/llvmorg-21.1.0/libcxx/include/__algorithm/sort.h) and `nth_element.h` [link](https://raw.githubusercontent.com/llvm/llvm-project/llvmorg-21.1.0/libcxx/include/__algorithm/nth_element.h) | `read` |
| <a id="r7"></a>7 | Rust 1.90.0, `quicksort.rs` [link](https://raw.githubusercontent.com/rust-lang/rust/1.90.0/library/core/src/slice/sort/unstable/quicksort.rs), `mod.rs` [link](https://raw.githubusercontent.com/rust-lang/rust/1.90.0/library/core/src/slice/sort/unstable/mod.rs) and the manual of slices [link](https://doc.rust-lang.org/1.90.0/std/primitive.slice.html) | `read` |
| <a id="r8"></a>8 | Go 1.25, `zsortordered.go` [link](https://raw.githubusercontent.com/golang/go/go1.25.0/src/slices/zsortordered.go) and `sort.go` [link](https://raw.githubusercontent.com/golang/go/go1.25.0/src/slices/sort.go) | `read` |
| <a id="r9"></a>9 | JDK 26, `DualPivotQuicksort.java` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26%2B35/src/java.base/share/classes/java/util/DualPivotQuicksort.java) | `read` |
| <a id="r10"></a>10 | NumPy 2.3 manual, `numpy.sort` [link](https://numpy.org/doc/2.3/reference/generated/numpy.sort.html) and `numpy.partition` [link](https://numpy.org/doc/2.3/reference/generated/numpy.partition.html) | `read` |
| <a id="r11"></a>11 | Python 3.14, "Sorting Techniques" [link](https://docs.python.org/3.14/howto/sorting.html) | `read` |
| <a id="r12"></a>12 | ECMAScript 2024 Language Specification, 23.1.3.30 [link](https://tc39.es/ecma262/2024/) | `read` |
| <a id="r13"></a>13 | V8, "Getting things sorted in V8", 2018 [link](https://v8.dev/blog/array-sort) | `read` |
| <a id="r14"></a>14 | PostgreSQL 17 manual, 7.6 "LIMIT and OFFSET" [link](https://www.postgresql.org/docs/17/queries-limit.html) | `read` |
| <a id="r15"></a>15 | Knuth, "The Art of Computer Programming", volume 3, "Sorting and Searching", 2nd edition, 1998, 5.2.2 and 5.3.3 | `lit` |
| <a id="r16"></a>16 | Edelkamp, Weiß, "BlockQuicksort: How Branch Mispredictions don't affect Quicksort", 2016 [link](https://arxiv.org/pdf/1604.06697) | `read` |
| <a id="r17"></a>17 | Wassenberg and others, "Vectorized and performance-portable Quicksort", 2022 [link](https://arxiv.org/abs/2205.05982) | `read` |
| <a id="r18"></a>18 | McIlroy, "A Killer Adversary for Quicksort", Software: Practice and Experience 29(4), 1999 [link](http://www.cs.dartmouth.edu/~doug/mdmspe.pdf) | `read` |
| <a id="r19"></a>19 | OpenBSD, `antiqsort.c`, McIlroy's program with counts for four sorts [link](https://raw.githubusercontent.com/openbsd/src/c6238d555598004b4dd9a7b5bae513f71b0019ae/regress/lib/libc/qsort/antiqsort.c) | `read` |
| <a id="r20"></a>20 | Musser, "Introspective Sorting and Selection Algorithms", Software: Practice and Experience 27(8), 1997, the author's copy [link](https://www.cs.rpi.edu/~musser/gp/introsort.ps) | `read` |
| <a id="r21"></a>21 | Bergdoll, Peters, "ipnsort: an efficient, generic and robust unstable sort implementation" [link](https://raw.githubusercontent.com/Voultapher/sort-research-rs/4b72cf290936971e46efbcaaf2b56e2564ab0f0a/writeup/ipnsort_introduction/text.md) | `read` |
| <a id="r22"></a>22 | Peters, "Pattern-defeating Quicksort", 2021 [link](https://arxiv.org/pdf/2106.05123) | `read` |
| <a id="r23"></a>23 | Rust Blog, "Announcing Rust 1.81.0", September 5, 2024 [link](https://blog.rust-lang.org/2024/09/05/Rust-1.81.0/) | `read` |
| <a id="r24"></a>24 | Blum, Floyd, Pratt, Rivest, Tarjan, "Time Bounds for Selection", Journal of Computer and System Sciences 7, 1973 [link](https://people.csail.mit.edu/rivest/pubs/BFPRT73.pdf) | `read` |
| <a id="r25"></a>25 | Floyd, Rivest, "Expected time bounds for selection", Communications of the ACM 18(3), 1975, abstract [link](https://api.crossref.org/works/10.1145/360680.360691) | `read` |
| <a id="r26"></a>26 | Hoare, "Quicksort", The Computer Journal 5(1), 1962 | `lit` |
| <a id="r27"></a>27 | "Quicksort", subnormal numbers, February 5, 2011, with the table and the machine's data from Hoare's paper [link](https://subnormalnumbers.blogspot.com/2011/02/quicksort.html) | `read` |
| <a id="r28"></a>28 | Kutenin, "Changing std::sort at Google's Scale and Beyond", April 20, 2022 [link](https://danlark.org/2022/04/20/changing-stdsort-at-googles-scale-and-beyond/) | `read` |
| <a id="r29"></a>29 | Rust issue 102451, "select_nth_unstable has quadratic worst-case time complexity; docs claim it should be linear", September 29, 2022 [link](https://github.com/rust-lang/rust/issues/102451) | `read` |
| <a id="r30"></a>30 | Rust pull request 107522, "Add Median of Medians fallback to introselect", merged May 26, 2023 [link](https://github.com/rust-lang/rust/pull/107522) | `read` |
