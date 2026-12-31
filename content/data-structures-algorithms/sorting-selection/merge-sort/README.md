<!-- HP-04.35 | deep | M -->
# Merge Sort
`HP-04.35` [Data Structures & Algorithms](../../README.md) › Algorithms › Sorting & Selection · about 53 minutes

Two sorted piles become one if you only ever look at the two things on top. Merge sort builds a whole sort out of that. It sorts the lists of Python, Java and Rust, and it keeps equal things in the order in which they came. After this page you can do it with a shoebox of photos, build a version that merges in the same order as Python's, and say why one wrong sign, or a rule that nobody had proved, stayed hidden for years.

**Needs**: [Big O, Omega & Theta](../../asymptotic-analysis/big-o-omega-theta/README.md), [Recursion](../../algorithm-paradigms/recursion/README.md). **Leads to**: [Quicksort & Quickselect](../quicksort-quickselect/README.md), [External Sorting](../external-sorting/README.md), [K-Way Merge](../../coding-patterns/k-way-merge/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Two Boxes, One Album</a></td><td>How a thousand photos get in order without anybody searching</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Uncle's Shoebox</a></td><td>How to sort 800 loose photos if all you can do is join two piles</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Same Day, and Six Weeks at Sea</a></td><td>Two rules that seem small: what happens on a tie, and when to stop comparing</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Photos to Data</a></td><td>The same table inside a computer, its seven words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 11 minutes</td></tr>
    <!-- The Merge -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Merge</h3></td>
    <td nowrap><code>MS-05</code></td><td><a href="#ms-05">Why Merging Works</a></td><td>What's always true during a merge, and what each photo costs</td></tr>
    <tr><td nowrap><code>MS-06</code></td><td><a href="#ms-06">From the Bottom or from the Top</a></td><td>Two programs for the same merges: rounds over piles, or halves of halves</td></tr>
    <tr><td nowrap><code>MS-07</code></td><td><a href="#ms-07">Stability</a></td><td>One sign keeps equal photos in order, and what goes wrong without it</td></tr>
    <tr><td nowrap><code>MS-08</code></td><td><a href="#ms-08">Cost</a></td><td>How many comparisons, copies and bytes a million photos need</td></tr>
    <!-- Sorting Records -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Sorting Records</h3>
    <h8>Use</h8></td>
    <td nowrap><code>SR-09</code></td><td><a href="#sr-09">Sorting by Two Fields</a></td><td>Why a second click on a table keeps the first one's order</td></tr>
    <tr><td nowrap><code>SR-10</code></td><td><a href="#sr-10">The Sort Behind Your Call</a></td><td>Which library sorts keep equal records in order, and how they merge</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>One sort, step by step</h8></td>
    <td nowrap><code>SM-11</code></td><td><a href="#sm-11">Eight Photos in Slow Motion</a></td><td>All 17 comparisons of Luz's example, one after the other</td></tr>
    <tr><td nowrap><code>SM-12</code></td><td><a href="#sm-12">Bytes of a Merge</a></td><td>How two halves of one list are merged with a second table for one half</td></tr>
    <!-- Runs -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Runs</h3>
    <h8>Order that's already there</h8></td>
    <td nowrap><code>RN-13</code></td><td><a href="#rn-13">Finding Runs</a></td><td>How a sort finds the films in the shoebox, and what it does when there are none</td></tr>
    <tr><td nowrap><code>RN-14</code></td><td><a href="#rn-14">Galloping</a></td><td>When doubling the steps beats comparing one by one, and when it loses</td></tr>
    <tr><td nowrap><code>RN-15</code></td><td><a href="#rn-15">Which Two to Merge Next</a></td><td>Why the order of the merges matters, and the rule that Python uses since 3.11</td></tr>
    <tr><td nowrap><code>RN-16</code></td><td><a href="#rn-16">Five Orders of Input</a></td><td>What runs and galloping are worth in comparisons and in milliseconds</td></tr>
    <!-- Limits -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Limits</h3>
    <h8>The processor</h8></td>
    <td nowrap><code>LM-17</code></td><td><a href="#lm-17">Wrong Guesses</a></td><td>Why a random merge takes several times as long as an orderly one, and two ways out</td></tr>
    <tr><td nowrap><code>LM-18</code></td><td><a href="#lm-18">Linked Lists</a></td><td>Where merging needs no second table and stays fast</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What went wrong</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Timsort's Broken Promise</a></td><td>A rule that was wrong for 13 years, and a repair that failed twice</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Hadoop's Moving Values</a></td><td>Why a scheduler died with "Comparison method violates its general contract!"</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, no libraries</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">Merge Sort in Four Steps</a></td><td>From one merge to runs and powersort, about 120 lines</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Break It</a></td><td>One sign that all tests of the usual kind let through</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Count disagreements, save memory, sort a linked list</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 1 minute</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">Common Mistakes</a></td><td>What people get wrong about merge sort, and what's true</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Formulas & Glossary</a></td><td>The numbers and words of this page in one place</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A golden wedding, two boxes of photos and a shoebox. No computer needed.

<a id="id-01"></a>
## `ID-01` Two Boxes, One Album
<!-- The Idea | A scene | How a thousand photos get in order without anybody searching -->
It's 2010. In May the parents of Luz and Ferdinand have been married for fifty years, and the two want to give them an album. Both got a camera as children. Their mother had all the films developed and kept the prints in two boxes, one for Luz and one for Ferdinand: 450 photos and 550. On the back of each print stands the day. And because their mother was like that, each box is sorted, the oldest photo on top.

The album needs one row out of the two. Do they have to lay out a thousand photos and search?

![Luz and Ferdinand at a table. In front of Luz a pile with June 1, June 2 and June 5, in front of Ferdinand one with June 3, June 5 and June 6. Between them lies the empty album](./figures/table.svg)

*Figure 1: Two sorted piles and an empty album. The oldest photo of all must be one of the two on top, because everything else lies below an older one.*

They don't. They put the piles side by side and look **only at the two photos on top**. The older one goes into the album, and the next photo of its pile appears. Then they look again.

![Four pictures. June 1 against June 3: Luz's goes in. June 2 against June 3: Luz's again. June 5 against June 3: Ferdinand's goes in. June 5 against June 5: the same day, and Luz goes first](./figures/comic.svg)

*Figure 2: The first four looks, at photos from June 1975. Each look puts one photo into the album, and nobody ever turns back a page.*

A thousand photos, and at most 999 looks. When one pile is empty, the rest of the other goes in without a single look, because it's sorted already. Joining two sorted piles like this is called **merging**.

<a id="id-02"></a>
## `ID-02` The Uncle's Shoebox
<!-- The Idea |  | How to sort 800 loose photos if all you can do is join two piles -->
Then their uncle arrives with a shoebox: 800 loose photos. "Nothing is sorted," he says, "sorry." There aren't two sorted piles here. There's a heap.

"Yes, there are," says Luz. "**One photo alone is a sorted pile.**" To show it, she takes the first eight photos out of the album again, mixes them and lays them in a row: 5, 2, 9, 1, 5, 6, 3, 8. That's eight piles. Two neighbors at a time become one, and then again, and again.

![Eight single photos 5a, 2, 9, 1, 5b, 6, 3, 8 become four pairs, then two piles of four, then one pile of eight](./figures/rounds.svg)

*Figure 3: Three rounds, and each one halves the number of piles. The last round is the one from Figure 2. The two photos of June 5 are called 5a and 5b, and they're still in this order at the end.*

With 800 photos it's the same, only longer: 800 piles, then 400, 200, 100, 50, 25, 13, 7, 4, 2, 1. Ten rounds, and in each one a photo is picked up at most once. At 3 seconds for a look and a move that's 800 × 10 × 3 seconds, not quite 7 hours. If they searched the heap for the oldest photo, then for the next oldest, and so on, they'd need 799 + 798 + 797 + ..., together 319,600 looks. At one second each that's 89 hours.

Ferdinand picks up a handful from the shoebox. "Look, these are all from the same Easter, one after the other." The uncle has never sorted anything, but he took the prints out of their envelopes film by film. **Whole little films lie in there, each in the right order**: 25 films of 32 photos. Why take those apart?

![Above, 800 piles shrink in ten rounds to 1. Below, 25 films shrink in five rounds to 1](./figures/films.svg)

*Figure 4: Whoever begins with the films saves the first five rounds. Before that somebody has to go through the box once, to see where each film ends.*

Going through the box takes 799 looks, about a quarter of an hour. It saves more than three hours of carrying.

<a id="id-03"></a>
## `ID-03` The Same Day, and Six Weeks at Sea
<!-- The Idea |  | Two rules that seem small: what happens on a tie, and when to stop comparing -->
**On a tie, the left pile goes first. Always.** In the shoebox lies a christening: church, water, cake, dance, four photos with the same day on the back. They lie in the right order, because the uncle took them in that order. No date says so, only the place in the box does. If they land in two piles, and somebody takes the right pile on a tie, this happens:

![Church and water lie in the left pile, cake and dance in the right one, all from the same day. If the right pile goes first on a tie, the album shows cake, dance, church, water. If the left one does, the order stays](./figures/christening.svg)

*Figure 5: Both albums are sorted by day. Only one of them tells the story.*

A sort that keeps equal things in their old order is called **stable**. It costs nothing. It only needs somebody who remembers which pile lay on the left.

**When one pile keeps winning, stop comparing.** In the summer of 1987 Ferdinand was at sea for six weeks and took a photo every day: 42 of them. Luz took none that summer. So his pile wins, and wins, and wins. After the seventh time in a row they change their method: is the next photo older than Luz's? The 2nd from here? The 4th, the 8th, the 16th, the 32nd, the 64th? The 64th isn't. So the end lies between the 32nd and the 64th, and by halving the gap they find it. Then the whole stack moves at once.

![A long pile seen from the side, 42 of its photos taken at sea. Seven single looks, then marks at 1, 2, 4, 8, 16, 32 and 64 photos further on](./figures/sea.svg)

*Figure 6: 19 looks instead of 43. (One by one it's 42 looks that Ferdinand wins, and one that he loses.) Computed by gallop.py.*

This only pays if the stretch is long. If the piles take turns, the jumping costs more looks than it saves. That's why they wait for the seventh win.

<a id="id-04"></a>
## `ID-04` From Photos to Data
<!-- The Idea |  | The same table inside a computer, its seven words, and where you used it today -->
A computer sorts all day: messages by time, contacts by name, mails by sender. Python, Java and Rust often do it as Luz and Ferdinand did, above all with long lists of things that must keep their order. For short lists and for plain numbers they have other tricks. Sorting this way is called **merge sort**.

| At the table | In the computer | In one sentence |
|---|---|---|
| A photo with a day on its back | **Record** with a **key** | One thing in the list, and the part of it that decides about the order. |
| Looking at the two photos on top | **Comparison** | The question "which of these two comes first?" |
| Joining two sorted piles | **Merge** | One pass over two sorted lists that makes one out of them. |
| A film that lies in order | **Run** | A piece of the list that's sorted already. |
| On a tie, the left pile first | **Stable** | Records with equal keys keep the order that they had. |
| Six weeks at sea | **Galloping** | Finding the end of a long stretch by doubling the steps. |
| The album, a second place next to the two piles | **Extra memory** | Room that the program needs besides the list while two piles become one. |

- **Where the picture stops being true.** Ferdinand sees at a glance that a handful of photos belongs together. A program sees only two photos at a time, so finding the films costs it one look per photo. And you can push photos together on a table. A list in memory has no gaps, so a program has to put some of the photos somewhere else while it merges.
- **Where you've met it.** You sorted your mails by sender, and within each sender the newest was still on top. That was a stable sort. And in a browser each list that a page sorts for you has been sorted stably for years, in many of them with the very method on this page.

**In one breath**: Two sorted piles become one by looking only at the two things on top. One single thing is a sorted pile, so you can begin with nothing sorted and double the piles round after round. Pieces that are in order already save whole rounds. And if the left pile always goes first on a tie, equal things never get mixed up.

What does the merge look like as a program, what does it cost for a million photos, and which sort is behind the `sort` that you call?

# Level 2: How it works
The album becomes a photo app. A user has a million photos from phones, cameras and old hard disks, and the app has to show them by time.

A **list** is a row of numbered places in memory, and the number of a place is its **index**. The app doesn't move the pictures themselves. For each one it keeps a small record: 8 bytes for the time, and 8 bytes for the number of the picture (a **byte** holds one of 256 values). Sorting puts these records in order.

| Word | In plain words |
|---|---|
| **log₂(n)** | How often you can halve n until 1 is left. For 1,000,000 that's about 20. Piles that double need the same number of rounds |
| **O(n log n)** | The work grows like n times that number of rounds, see [Big O, Omega & Theta](../../asymptotic-analysis/big-o-omega-theta/README.md) |
| **Fast memory** | A small store inside the processor, the cache. What was used a moment ago is still there, and everything else takes much longer to fetch |
| **Linked list** | Records that lie anywhere in memory, and each one knows the place of the next |
| **Quicksort** | The other famous sort: it picks one record, the **pivot**, puts all smaller ones on one side and all larger ones on the other, and does the same with each side |

![Two sorted lists with a finger in each, and an album with three photos. The fingers stand on 5 and 5, and the question 5 <= 5 sends the left one into the album](./figures/fingers.svg)

*Figure 7: The two piles of the album page, in the middle of a merge. The program needs two fingers, i and j, and one question.*

1. The program puts finger **i** on the first record of the left list and **j** on the first of the right one.
2. It asks whether the left record may go first: `left <= right`.
3. Yes: it copies the left record to the end of the new list and moves i one place on. No: it copies the right one and moves j.
4. When one list is used up, it copies the rest of the other.

## Reference photo app
| Parameter | Value | Origin |
|---|---:|---|
| Records | 1,000,000 | set |
| One record: time and number | 16 bytes | set |
| The whole list | 16 MB | calc: 1,000,000 × 16 bytes |
| Extra memory for merging | 8 MB | calc: half of the list |
| Rounds, beginning with single records | 20 | calc: 2¹⁹ < 1,000,000 ≤ 2²⁰ |
| Comparisons at most | 18,951,425 | calc, [`MS-08`](#ms-08) |
| The same photos as imports | 40 pieces of 25,000, each in order | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="ms-05"></a>
## `MS-05` Why Merging Works
<!-- The Merge |  | What's always true during a merge, and what each photo costs -->
At every moment of the merge three sentences are true, and they're the whole proof that it works:

- **The album is sorted.** What goes in last is never older than what's in there already.
- **Everything that still waits is at least as young as the last record in the album.** Both lists are sorted, so the oldest waiting record is one of the two under the fingers, and that's the one that gets taken.
- **i records came from the left and j from the right**, so i + j are in the album, and the next one goes to place i + j. When i and j have reached the ends of their lists, every record is in, and by the first sentence they're in order.

Each comparison puts exactly one record into the album. So merging lists of a and b records costs **at most a + b − 1** comparisons, because the last record has nobody left to be compared with. It costs **at least the length of the shorter list**: if all of Luz's photos are older than Ferdinand's first, her pile is empty after as many looks as she has photos. Writing into a new list takes a + b copies. If the result has to end up in the old list, a second table for the shorter pile is enough, but its records are copied twice: at most a + b + the shorter of the two ([`SM-12`](#sm-12)).

Merging only ever walks forward, through both lists. That makes it the right tool for data that arrives one record after the other, from a disk or a network, or that doesn't fit into memory: the next record comes cheaply, and a jump to the middle isn't cheap. [External Sorting](../external-sorting/README.md) is about files, and [K-Way Merge](../../coding-patterns/k-way-merge/README.md) about many lists at once. With forty piles you wouldn't look at forty tops for each photo. A [heap](../../trees/heaps-priority-queues/README.md) keeps the smallest of many things at hand.

<a id="ms-06"></a>
## `MS-06` From the Bottom or from the Top
<!-- The Merge |  | Two programs for the same merges: rounds over piles, or halves of halves -->
Luz began at the bottom, with single photos. Textbooks mostly begin at the top: split the list in the middle, sort each half the same way, merge the two. A list of one record is sorted. That's a function which calls itself, see [Recursion](../../algorithm-paradigms/recursion/README.md).

The merge of two lists is `step1.merge`, a function of 10 lines that you write in [`BY-21`](#by-21).

```python
import step1

def sort(photos):
    if len(photos) < 2:
        return photos
    middle = (len(photos) + 1) // 2
    return step1.merge(sort(photos[:middle]), sort(photos[middle:]))
```

![A tree. Eight photos are split into 5 2 9 1 and 5 6 3 8, and these into pairs. Green numbers show the order of the merges: the left half is completely sorted before the right one begins](./figures/halves.svg)

*Figure 8: The same seven merges as in Figure 3. Only their order differs: the function finishes the left half (1, 2, 3) before it touches the right one (4, 5, 6).*

| | Halves, from the top | Rounds, from the bottom |
|---|---|---|
| Needs to know the length first | yes | no, a list can grow while it's sorted |
| Memory besides the records | 20 half-finished calls at the most for a million, kept on the [call stack](../../algorithm-paradigms/recursion/README.md) | the lengths of the piles |
| Neighbors in time | small piles are merged while they're still in the processor's fast memory | a round walks through the whole list |
| 800 photos, comparisons at most | 6,977 | 7,105 |
| Used by | many textbooks | the sorts of Python, Java and Linux, in a mixed form ([`RN-15`](#rn-15)) |

The 7,105 comes from the piles in Figure 4. When the number of piles is odd, one waits, so the ten rounds carry 7,904 photos and not 8,000 (rounds 6, 7 and 8 leave 32 out). Each of the 799 merges saves one comparison: 7,904 − 799 = 7,105.

<a id="ms-07"></a>
## `MS-07` Stability
<!-- The Merge |  | One sign keeps equal photos in order, and what goes wrong without it -->
The christening depends on one sign. `left <= right` lets the left record go first on a tie, `left < right` doesn't. Both programs sort correctly by day. Only the second one mixes up what's equal.

```text
$ python3 clicks.py
sign <=
  click 1   church, water, cake, dance, beach
  click 2   church, water, cake, dance, beach
  click 3   church, water, cake, dance, beach
sign <
  click 1   dance, cake, water, church, beach
  click 2   church, water, cake, dance, beach
  click 3   dance, cake, water, church, beach
```

With `<` the four photos of the christening turn around at every click. The list on the screen reshuffles itself, although nothing in it has changed. And a test won't tell you, unless it has equal keys in it **and** looks at more than the key. [`BY-22`](#by-22) shows that with 5,914 lists that all pass.

- **When it matters**: if records have a second meaning in their old order. That's a list which was sorted by something else before, or the order in which orders came in.
- **When it doesn't**: if equal keys can't be told apart. Two equal numbers are the same number.
- **If your sort isn't stable**: put the old place into the key, `(day, place)`. Then no two keys are equal any more, and every sort gives the stable order. It costs memory for the place, and a second comparison on each tie.

<a id="ms-08"></a>
## `MS-08` Cost
<!-- The Merge |  | How many comparisons, copies and bytes a million photos need -->
Each round touches every record at most once, and there are log₂(n) rounds, rounded up. That's all there is behind the n log n.

**By hand, for 8 photos.** In each of 3 rounds 8 photos go into a new pile, that's 24. Seven merges, and each saves at least one comparison: 24 − 7 = **17** at most. Luz's order 5, 2, 9, 1, 5, 6, 3, 8 needs all 17, so it's one of the hardest there are. For n records split in halves, with r rounds, the most is **n × r − 2ʳ + 1**:

```text
$ python3 count.py
n = 1 to 200: the hardest order needs exactly as many looks as the formula says
n = 1 to 8: none of all orders needs more
        n   at most   no sort can promise less
        8         17         16   6.2 % above
      200      1,345      1,246   7.9 % above
      800      6,977      6,568   6.2 % above
    1,000      8,977      8,530   5.2 % above
1,000,000 18,951,425 18,488,885   2.5 % above
1,000 photos in 200 random orders: 8,655 to 8,743, mean 8,707
```

The second column of numbers is the lower bound: no sort that works by comparing can promise to need fewer looks than that for every order. [Big O](../../asymptotic-analysis/big-o-omega-theta/README.md) proves it. Merge sort's worst case lies 2.5 % above it for a million records. In random order it needs a little less than its worst case, because one list usually ends early.

![Four curves over the length of the list. Random data, split in halves, rises by one comparison per photo with each doubling, just above the lower bound. With 1 % new photos it stays near 2, and in order at 1](./figures/comparisons.svg)

*Figure 9: Random data costs about 0.2 comparisons per photo more than the lower bound: at 65,536 photos 14.73 against 14.56. The two lower curves belong to a version that uses runs, [build/step4.py](build/step4.py). For it a list that's nearly in order costs about 2 per photo, however long it is. Computed by count.py graph.*

| For the photo app | From single records | From the 40 imports |
|---|---:|---:|
| Rounds that a record goes through | 20 | 5.40 on average |
| Copies per record at most, 1.5 per round | 30 | 8.1 |
| Bytes copied | 1,000,000 × 30 × 16 = 480 MB | 1,000,000 × 8.1 × 16 = 130 MB |
| Extra memory | 8 MB | 8 MB |

- **Where the 1.5 comes from.** With a table for the shorter pile, half of the records of an even merge are copied out, and then all are written back. With a second table as long as the whole list (16 MB) it's 1 copy per round: 320 MB.
- **Comparisons and copies both count.** For a record this short, the price of a comparison depends on whether the processor can guess its result: between 1 and 5 ns per photo, copy included ([`LM-17`](#lm-17)). If a comparison is expensive, a long text or a function of yours, the sort with the fewest comparisons wins, and merge sort needs very few.
- **The memory is the price.** Merging in the same list without a second table is possible in theory. Python's own document calls the known ways that take linear time "too difficult and slow for practical use" [[1]](#r1). C++ has a slower one ready for the case that it gets no memory ([`SR-10`](#sr-10)).

<a id="sr-09"></a>
## `SR-09` Sorting by Two Fields
<!-- Sorting Records | Use | Why a second click on a table keeps the first one's order -->
The app shows a table. You click on **name**, then on **day**. What you want is: by day, and within a day by name. With a stable sort you get that for free, because the second sort keeps the order of the first one wherever the days are equal.

```text
$ python3 fields.py
click on name                7 F beach  5 L cake  5 L church  7 L dance  5 F ship
then a click on day          5 L cake  5 L church  5 F ship  7 F beach  7 L dance
newest day first             7 F beach  7 L dance  5 L cake  5 L church  5 F ship
turned around by [::-1]      7 L dance  7 F beach  5 F ship  5 L church  5 L cake
```

- **The rule**: sort by the least important field first and by the most important one last.
- **The other way** is one sort with a key of two parts, `(day, name)`. It needs one pass instead of two, and it says what it means. Use it if you know all fields beforehand. Two sorts are for clicks that come one after the other.
- **The trap** stands in the last line. Whoever wants the newest day first and turns the finished list around also turns the names around. Python's `reverse=True` keeps equal records in their old order.

<a id="sr-10"></a>
## `SR-10` The Sort Behind Your Call
<!-- Sorting Records |  | Which library sorts keep equal records in order, and how they merge -->
You'll rarely write a sort for production. You'll choose one, and the first question is whether equal records keep their order.

| Call | Stable | What it does |
|---|---|---|
| Python 3.15 `sorted`, `list.sort` | yes | finds runs, merges in the order of powersort ([`RN-15`](#rn-15)) [[1]](#r1) |
| Java 26 `Arrays.sort` for objects | yes | Timsort, the merge sort with runs and galloping that was written for Python. Up to n/2 references of extra memory [[5]](#r5) |
| Java 26 `Arrays.sort` for `int` and other plain numbers | can't be seen | a quicksort with two pivots [[5]](#r5) |
| JavaScript `Array.prototype.sort` | yes, the standard demands it since 2019 | Chrome's engine uses Timsort, stable since version 70 [[7]](#r7)[[8]](#r8) |
| Rust 1.101 `sort` | yes | driftsort: runs, a stable quicksort for the disorder between them, and merges [[11]](#r11)[[12]](#r12) |
| Rust 1.101 `sort_unstable` | no | ipnsort, without extra memory for records [[11]](#r11) |
| Go 1.27 `slices.SortStableFunc` | yes | |
| Go 1.27 `slices.SortFunc` | not guaranteed [[10]](#r10) | |
| C++ `std::stable_sort` | yes | asks for a second table as long as the list. If it doesn't get one, it works on with more comparisons, O(n log² n) [[9]](#r9) |

| | Merge sort | [Quicksort](../quicksort-quickselect/README.md) |
|---|---|---|
| Equal keys keep their order | yes | not in the usual version |
| Extra memory | half of the list, none for a linked list | hardly any |
| Worst case | n log n, always | n², if nothing guards against it |
| Data in order, in runs or in pieces | much faster than on random data, if the version looks for runs | depends on the version |
| Best for | records, expensive comparisons, linked lists, streams | plain numbers in memory |

**When not to sort at all**: if you need only the ten newest photos, keep them in a [heap](../../trees/heaps-priority-queues/README.md). If the list is sorted and one photo comes, look up its place ([Binary Search](../../algorithm-paradigms/binary-search/README.md)) and put it in.

Now the details that decide in practice. What does memory look like in the middle of a merge? How does a library find the films in the shoebox, and which two piles does it join first? And how could the answer to that last question be wrong in Java for years?

# Level 3: Under the hood
The eight photos once more, slowly, and then the parts that make a library's merge sort fast: runs, galloping, the order of the merges, and the processor.

| Reference machine | Value |
|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns |
| Compiler and languages | Apple clang 21 with `-O2`, Python 3.15, Java 26 |
| Records in C | 16 bytes: time and number, 8 bytes each |

<a id="sm-11"></a>
## `SM-11` Eight Photos in Slow Motion
<!-- Slow Motion | One sort, step by step | All 17 comparisons of Luz's example, one after the other -->
The list is 5a, 2, 9, 1, 5b, 6, 3, 8. The letters aren't part of the key. They only show which of the two photos of June 5 stood first.

![Animation. Eight single photos become four pairs, then two piles of four, then the album fills up photo by photo while the two compared photos are circled](./figures/slow.svg)

*Figure 10: Watch look 14. It's the only one in which the sign decides: 5a against 5b.*

| Looks | Compared | Goes into the album | Waiting left | Waiting right |
|---|---|---|---|---|
| 1 to 4 | 5a-2, 9-1, 5b-6, 3-8 | four pairs: 2 5a, 1 9, 5b 6, 3 8 | | |
| 5 to 7 | 2-1, 2-9, 5a-9 | left pile: 1 2 5a 9 | | |
| 8 to 10 | 5b-3, 5b-8, 6-8 | right pile: 3 5b 6 8 | | |
| 11 | 1-3 | 1 | 2 5a 9 | 3 5b 6 8 |
| 12 | 2-3 | 2 | 5a 9 | 3 5b 6 8 |
| 13 | 5a-3 | 3 | 5a 9 | 5b 6 8 |
| 14 | 5a-5b | **5a**, the same day, so the left one | 9 | 5b 6 8 |
| 15 | 9-5b | 5b | 9 | 6 8 |
| 16 | 9-6 | 6 | 9 | 8 |
| 17 | 9-8 | 8 | 9 | |
| none | | 9, nobody is left to compare | | |

How long does that take? In the measurement of [`LM-17`](#lm-17) a merge of random records costs 5.00 ns per record. 3 rounds × 8 records × 5 ns are about 0.12 µs (**calc**), without starting up and without calling functions.

<a id="sm-12"></a>
## `SM-12` Bytes of a Merge
<!-- Slow Motion |  | How two halves of one list are merged with a second table for one half -->
In a real program the two piles aren't two lists. They lie next to each other in one list, and the result has to end up in the same place. Here are the two piles of the last merge as they lie in memory. The lowest byte of each number comes first, as on nearly every processor today: `40 0e 2f 0a` is the number 0x0a2f0e40, noon of June 1, 1975, counted in seconds since 1970.

```text
$ python3 bytes.py
place  seconds since 1970, 8 bytes  number, 8 bytes
  00   40 0e 2f 0a 00 00 00 00      0b 00 00 00 00 00 00 00   June 1, photo 11
  10   c0 5f 30 0a 00 00 00 00      0c 00 00 00 00 00 00 00   June 2, photo 12
  20   40 54 34 0a 00 00 00 00      0d 00 00 00 00 00 00 00   June 5, photo 13
  30   40 9a 39 0a 00 00 00 00      0e 00 00 00 00 00 00 00   June 9, photo 14
  40   40 b1 31 0a 00 00 00 00      15 00 00 00 00 00 00 00   June 3, photo 21
  50   40 54 34 0a 00 00 00 00      16 00 00 00 00 00 00 00   June 5, photo 22
  60   c0 a5 35 0a 00 00 00 00      17 00 00 00 00 00 00 00   June 6, photo 23
  70   c0 48 38 0a 00 00 00 00      18 00 00 00 00 00 00 00   June 8, photo 24

place         0  10  20  30  40  50  60  70
before        1   2   5   9   3   5   6   8
after 1       1   2   5   9   3   5   6   8
after 2       1   2   5   9   3   5   6   8
after 3       1   2   3   9   3   5   6   8
after 4       1   2   3   5   3   5   6   8
after 5       1   2   3   5   5   5   6   8
after 6       1   2   3   5   5   6   6   8
after 7       1   2   3   5   5   6   8   8
after 8       1   2   3   5   5   6   8   9
photos       11  12  21  13  22  23  24  14
```

The program copies the left pile into the second table and then fills the list from the front. Look at the rows **after 3** and **after 4**: place 30 still shows a 9, and then it's overwritten with 5. Nothing is lost, because the 9 waits in the second table. The 3 is there twice for a while, at 20 and at 40, and only the first one counts.

![Four states of the merge. In the second table 4, 2, 1 and 0 photos are left, and in the list exactly 4, 2, 1 and 0 places are free](./figures/inplace.svg)

*Figure 11: Why nothing that's still needed is ever overwritten: the free places in the list are exactly the photos that are waiting in the second table. Computed by bytes.py.*

- **Half is enough.** Only the shorter pile has to be copied out of the way. If the right one is shorter, it's copied, and the list is filled from the back. Python does both, with room for at most the shorter of the two, and first looks up which photos at the ends are in their place already [[1]](#r1).
- **If a comparison fails halfway**, with an error in your own function for example, the list has holes. Python copies the waiting records back before it passes the error on [[1]](#r1). Your list is then in some half-sorted order, but complete.

![A yellowed paper card with the word INVENTUR and columns of printed digits. Holes are punched in some of them](./figures/card.jpg)

*Figure 12: A record on paper: one card, whose digits are holes in fixed columns. A sort or a merge reads only the columns of its key. Photo: Maksym Kozlenko, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Punch_card_1.jpg). Scaled down.*

![A gray office machine with its covers off. On the right open gears and rollers, on the left four tall compartments, and wires on top](./figures/collator.jpg)

*Figure 13: A machine that merges. An IBM collator with a German name plate, without its covers, in the Computer History Museum. The gears and rollers are open to see. Photo: ArnoldReinhold, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:IBM_Kartemischer_%28collator%29_CHM.agr.jpg). Scaled down.*

Merging was a machine before it was a program. IBM introduced its Type 77 collator in 1937, for the records of the new Social Security. It read two decks of cards, compared the two cards in front, and dropped each into one of several compartments. Each of its feeds read 240 cards a minute [[14]](#r14). At that pace the 1,000 photos of the album take at least 550 ÷ 240 = 2.3 minutes, because Ferdinand's 550 all pass through one feed (**calc**).

<a id="rn-13"></a>
## `RN-13` Finding Runs
<!-- Runs | Order that's already there | How a sort finds the films in the shoebox, and what it does when there are none -->
Before it merges, Python's sort walks through the list once and cuts it into runs. It costs one comparison per record, and it finds two kinds:

- **Rising**: each record is at least as large as the one before.
- **Falling**: the piece is turned around in place, and is sorted. In [build/step3.py](build/step3.py) only a **strictly** falling piece counts, because turning around two equal records breaks stability. Python was that strict until version 3.12 [[4]](#r4). Since 3.13 it accepts equal neighbors too: it turns each group of equal records around by itself, so that the second turn puts it right again [[15]](#r15).

In random data a run is short. Among 100,000 random records the program found 41,205 pieces, about 2.4 records each. Merging pieces that short is a waste: for 65,536 random photos step 4 needs 15.08 comparisons per photo, and plain halves need 14.73. So a library makes them longer first:

- **A run shorter than the minimum** is filled up with the records behind it by insertion sort. The minimum lies between 32 and 64, and a list of fewer than 64 is sorted by insertion sort alone [[1]](#r1)[[2]](#r2). Why this pays is measured in [Insertion Sort Cutoff](../../asymptotic-analysis/big-o-omega-theta/README.md#cf-17).
- **The minimum fits the length.** Python 3.15 halves n until it's below 64, and lets the minimum vary by one so that the pieces come out even [[1]](#r1). For 1,000,000 records that's 1,000,000 ÷ 2¹⁴ = 61.04. So a random list becomes 16,384 pieces: 576 of 62 records and 15,808 of 61. Then exactly 14 even rounds follow instead of 20 (**calc**: 576 × 62 + 15,808 × 61 = 1,000,000).

<a id="rn-14"></a>
## `RN-14` Galloping
<!-- Runs |  | When doubling the steps beats comparing one by one, and when it loses -->
Ferdinand's six weeks at sea happen in data all the time: two devices were used one after the other, or a log file ends before the next one starts. Then one side of the merge wins hundreds of times in a row.

```text
$ python3 gallop.py
photos in a row   one by one   doubling only   7 single looks, then doubling
              0            1               1                    1
              1            2               2                    2
              2            3               4                    3
              3            4               4                    4
              4            5               6                    5
              5            6               6                    6
              6            7               6                    7
              7            8               6                    8
             10           11               8                   11
             20           21              10                   15
             42           43              12                   19
            100          101              14                   21
          1,000        1,001              20                   27

random data, looks per stretch: one by one 3.00, doubling only 3.27
doubling is worse for 31 % of the stretches and better for 3 %
```

- **What it costs**: a stretch of k records takes about 2 × log₂(k) comparisons instead of k. For 1,000 that's 20 instead of 1,001, or 27 with the seven single looks before it. The records then move as one block.
- **When it loses**: the middle column shows the pure form. For stretches of 2 and 4 records it costs more than looking one by one. In random data half of all stretches have length 1, where both ways cost the same, and a quarter have length 2. Each stretch is counted together with the look that ends it. So on average the pure form needs 3.27 looks per stretch instead of 3.00.
- **The compromise**: start after 7 wins in a row. That's the value in Python and in Java. From there the limit moves: it rises when galloping didn't pay, and falls while it does [[1]](#r1).

It's worth most with expensive comparisons, because it saves comparisons and not copies. For plain numbers a comparison is so cheap that the detour can cost more than it saves.

<a id="rn-15"></a>
## `RN-15` Which Two to Merge Next
<!-- Runs |  | Why the order of the merges matters, and the rule that Python uses since 3.11 -->
25 films of the same length can be merged in rounds. Real runs aren't that polite. Take a photo app with 900,000 old records and ten imports of 10,000 behind them. In rounds, the big pile gets carried in every one of the four rounds, each time for the sake of a few new photos. It would be cheaper to merge the small ones first and to carry the big one once.

**Which pairs are allowed?** Only neighbors. If somebody merged the first pile with the third, equal records of the second would end up on the wrong side.

**The rule (powersort).** Lay all pieces on a line. Draw the middle of the line, then the quarters, the eighths, and so on. Between the middles of two neighbors lies at least one of these lines, and the coarsest of them gives the **level** of the seam. Deep seams are closed first, level 1 comes last. That's how a perfectly balanced tree would do it, and nobody has to know the later pieces for it: the length of the whole list is enough.

![Six gray pieces of 5, 3, 3, 14, 2 and 2 photos on a line, with dots at their middles and dashed lines at the half, the quarters, the eighths and the sixteenths. The seams get the levels 3, 2, 1, 2 and 4](./figures/seams.svg)

*Figure 14: Six pieces, 29 photos. The middle of the line lies between the dots of the third and the fourth piece, so their seam has level 1 and is closed last.*

**One seam by hand.** The first piece has 5 photos and its middle at 2.5, the second has 3 and its middle at 6.5. On the line of 29 that's 0.086 and 0.224. No half (0.5) and no quarter (0.25) lies between them, but an eighth does: 0.125. So it's level 3. [build/step4.py](build/step4.py) keeps the open seams on a stack and closes all that are deeper than the new one:

```text
$ python3 step4.py
found   5   piles [5]   seams []
found   3   piles [5, 3]   seams [3]
joined  8   piles [8]   seams []
found   3   piles [8, 3]   seams [2]
joined 11   piles [11]   seams []
found  14   piles [11, 14]   seams [1]
found   2   piles [11, 14, 2]   seams [1, 2]
found   2   piles [11, 14, 2, 2]   seams [1, 2, 4]
joined  4   piles [11, 14, 4]   seams [1, 2]
joined 18   piles [11, 18]   seams [1]
joined 29   piles [29]   seams []
```

Merging six pieces this way carries 8 + 11 + 4 + 18 + 29 = 70 photos. In rounds it would be 29 + 25 + 29 = 83.

```text
$ python3 order.py
photos carried, per photo    in rounds   Python 3.10   since 3.11   best possible
25 films of 32                       4.88        4.88        4.72        4.72
40 imports of 25,000                 5.60        5.60        5.40        5.40
900,000 old, 10 x 10,000             3.96        1.36        1.35        1.34
10 x 10,000, 900,000 old             2.18        1.36        1.35        1.34
2 long, 1 short, repeated            5.74        5.26        5.17        5.17
300 lists of 40 random runs: the old rule carries 4 % more in the middle case,
it's better 61 times, and the new one is never more than 11.5 % above the best
```

- **The old rule** (Timsort's, until Python 3.10) compared the lengths of the last few piles instead [[3]](#r3). The new one came with version 3.11 [[4]](#r4).
- **The gain is small on average and has exceptions.** In 300 random cases the old rule carried 4 % more in the middle case, and in 61 of them it was the better one. The change was made for the bad cases, and for a proof: powersort is always close to the best possible order [[21]](#r21)[[22]](#r22). For the old rule, inputs are known on which it copies 1.5 times as much as a plain merge sort [[22]](#r22).
- **On random data nothing changes**, because all pieces are about equally long there.

<a id="rn-16"></a>
## `RN-16` Five Orders of Input
<!-- Runs |  | What runs and galloping are worth in comparisons and in milliseconds -->
Real lists are rarely random. They were sorted yesterday, and something came in since. So here are five orders, first with the comparisons counted:

```text
$ python3 count.py orders
100,000 photos, comparisons in thousands   pieces   step2   step4   Python 3.15
  random                                41,205    1,567   1,570    1,532
  in order                                   1      878     100      100
  backwards                                  8      815     253      100
  1 % new at the end                       418      884     208      121
  40 sorted pieces                          40    1,181     640      640
  no sort can promise less than                    1,517
```

- **In order**: one walk through the list, 99,999 comparisons, and done. From single records it takes 878,000.
- **Backwards**: step 4 needs 253,000, although the list only has to be turned around. The random days contain 7 pairs of equal neighbors. Each of them ends a strictly falling piece, so there are 8 pieces to merge. Python 3.15 lets equal neighbors through and needs one walk.
- **1 % new at the end**: the new photos are sorted among themselves and then merged into the old ones. Python needs even fewer comparisons, because it gallops over the long stretches between two new photos.
- **40 pieces**: about log₂(40) = 5.3 comparisons per record plus one for finding the pieces.
- **Random**: both are within 4 % of the lower bound in the last line. Python's insertion sort for the small pieces looks up each place by halving, which saves comparisons.

```text
$ python3 orders.py
ms for 50,000 photos, Python 3.15    step2   step4   sorted
random                                   139     178     9.32
in order                                  87       7     2.11
backwards                                 82       8     2.03
1 % new at the end                        86      16     2.25
40 sorted pieces                         110      52     4.62
```

![Bars for five orders and three sorts. Step 2 needs 80 to 140 ms for each order. Step 4 drops to a few ms where there's order. Python's own sort is the lowest everywhere](./figures/orders.svg)

*Figure 15: Wherever there's order, runs make the difference between the first two bars. On random data the gap between them is less than a third, a tie. Measured by orders.py on the reference machine.*

These times move with whatever else the computer does: a second run took up to 41 % longer. The tie on random data and the order of the three bars were the same.

The time between step 4 and `sorted` is the price of a program that Python has to interpret line by line, against one in compiled C. The shape is the same: on data in order both are much faster than on random data. `sorted` gains less from order here, 9.32 ms against 2.11. Its 2.11 ms include calling the key function 50,000 times, which no order can save.

<a id="lm-17"></a>
## `LM-17` Wrong Guesses
<!-- Limits | The processor | Why a random merge takes several times as long as an orderly one, and two ways out -->
A processor works on many instructions at once. When it reaches a question such as "left or right?", it doesn't wait for the answer. It guesses, goes on, and throws the work away if the guess was wrong. For Ferdinand's six weeks at sea the guess is right nearly every time. For two random piles it's a coin toss, and every second one is wrong.

This program merges 2 × 50,000 records in three ways. The first asks with a jump: `if (a <= b)` goes to one of two places. The second has no jump, because it computes the address of the winner. The third does the same from both ends at once, the smallest photo from the front and the largest from the back.

```text
$ python3 native.py guess.c
ns per photo, fastest of 400      with a jump   without   both ends
random pile each time                    5.00      3.79        1.93
left, right, left, right                 1.22      3.94        2.10
100 left, 100 right                      1.06      3.80        1.95
in the random row the pile changed after 49.9 % of the photos
one wrong guess costs about (5.00 - 1.06) / 0.5 = 7.9 ns
```

![Three groups of three bars. With a jump the random piles take 5 ns per photo and the orderly ones about 1. Without a jump it's nearly 4 in all three, and from both ends about 2 in all three](./figures/guess.svg)

*Figure 16: With a jump the time depends on the data. Without one it doesn't, but it's slower wherever the guess would have been right. Measured by guess.c on the reference machine.*

- **What a wrong guess costs.** Between random piles and long stretches only the guesses differ, and every second one is wrong. So one costs about 7.9 ns, some 19 cycles.
- **Why the version without a jump isn't faster than it is.** Nothing is guessed in it, so everything waits: the next address depends on this comparison, and this comparison on two loads from memory. It's a chain. The control is the third version. It does the same work in two chains that don't wait for each other, and it takes about half the time.
- **In the first row the two versions are close.** 5.00 against 3.79 ns is a gap of less than a third. On this machine, leaving out the jump alone isn't a clear win for one merge of these records. In a whole sort of a million plain numbers of 8 bytes, measured for [Quicksort & Quickselect](../quicksort-quickselect/README.md), it was one.
- **The compiler decides too.** Written plainly, clang 21 turned the first version into the second one by itself. The program needs two notes (`__asm__ volatile`, one in each branch) that keep it from doing so. The machine code shows it. This is the question in the loop of `with_jump`, from `cc -O2 -S`, once as in guess.c and once without the two notes:

```text
with the notes                written plainly
cmp   x17, x0                 cmp   x14, x16
b.le  LBB2_3                  csel  x13, x13, x15, le
```

`b.le` is a jump: "go there if it was less or equal". `csel` picks one of two addresses and jumps nowhere. Whoever compares two such loops has to look at the machine code first.

- **What libraries do.** Rust's driftsort merges without jumps, and merges small pieces from both ends [[12]](#r12). For real disorder it doesn't merge at all: it splits with a stable quicksort and only merges the runs that it found.

The third version has a condition: both lists must be equally long, or one end could run past its list. And with an inconsistent comparison (see [`RC-20`](#rc-20)) the two ends don't meet where they should, so a library has to check that afterwards.

<a id="lm-18"></a>
## `LM-18` Linked Lists
<!-- Limits |  | Where merging needs no second table and stays fast -->
In a [linked list](../../linear-structures/linked-lists/README.md) each record knows the place of the next one, and nobody can jump to the middle. Most sorts need exactly that. Merge sort doesn't: it only ever looks at the first record of two lists. And it needs no second table, because no record moves. Only the links change.

![Five photos at fixed places in memory. Above, links join 1, 3, 5 and 2, 4. Below, the links join 1, 2, 3, 4, 5, and the photos lie where they lay](./figures/links.svg)

*Figure 17: A merge of linked lists writes links and copies nothing. The rest of the longer list comes along with a single link.*

Linux sorts its lists this way, in `list_sort()`. The line that keeps equal records in order has a comment there: "if equal, take 'a' -- important for sort stability" [[13]](#r13). It doesn't go round by round either, because each round would walk through the whole list and push it out of the fast memory. It merges two lists of 2ᵏ records as soon as another 2ᵏ have arrived behind them. So the two lists of a merge are never more unequal than 2 to 1, which saves 0.2 × n comparisons, and everything stays in the fast memory as long as 3 × 2ᵏ records fit into it [[13]](#r13).

**When it isn't the best**: records of a linked list lie scattered in memory, and each step may have to wait for one. If you have the room, copy the addresses into an array, sort that, and link the records again.

**On several cores** (a **core** is a part of the processor that works on its own) the two halves of an array can be sorted at the same time. Java's `Arrays.parallelSort` does that, with extra memory up to the size of the array [[5]](#r5). If only whole merges run side by side, the last one still goes through all n records alone, the one before it through n/2, and so on: 2n steps one after the other instead of n × log₂(n). For a million records that's at best 20 ÷ 2 = 10 times as fast, however many cores there are (**calc**). To get further, a merge has to be cut in two: take the middle record of one list, look up its place in the other by halving, and merge both sides separately. [Multi-Threaded Merge Sort](../../../low-level-design/concurrency-problems/multi-threaded-merge-sort/README.md) is about that.

<a id="rc-19"></a>
## `RC-19` Timsort's Broken Promise
<!-- Real Cases | What went wrong | A rule that was wrong for 13 years, and a repair that failed twice -->
**What people saw.** In March 2013 somebody reported to the makers of Java that a sort had ended with `ArrayIndexOutOfBoundsException` [[16]](#r16). The report came with an analysis of the code and a program that triggers the error.

**What happened inside.** Timsort keeps the piles that wait for their merge on a stack. It promised itself: each pile is longer than the two above it together. If that holds, the lengths grow at least like 1, 2, 3, 5, 8, 13 from top to bottom, and a small stack is enough for any list. Java reserved its places by that sum. But the program only checked the promise at the top, and a merge there can break it one place deeper.

```text
$ python3 order.py stack
first version, a test is missing
  found 120   stack [120]
  found  80   stack [120, 80]
  found  25   stack [120, 80, 25]
  found  20   stack [120, 80, 25, 20]
  found  30   stack [120, 80, 45, 30]                120 <= 80 + 45
with the test
  found 120   stack [120]
  found  80   stack [120, 80]
  found  25   stack [120, 80, 25]
  found  20   stack [120, 80, 25, 20]
  found  30   stack [275]
first version, the runs of the paper of 2018: two breaks in a row
  found 109   stack [109]
  found  83   stack [109, 83]
  found  25   stack [109, 83, 25]
  found  16   stack [109, 83, 25, 16]
  found   8   stack [109, 83, 25, 16, 8]
  found   7   stack [109, 83, 25, 16, 8, 7]
  found  26   stack [109, 83, 56, 26]                109 <= 83 + 56
  found   2   stack [109, 83, 56, 26, 2]             109 <= 83 + 56
  found  27   stack [109, 83, 56, 28, 27]            109 <= 83 + 56, 83 <= 56 + 28
```

![Two stacks. Left 120, 80, 25, 20 from bottom to top, and each pile is longer than the next two together. Right 120, 80, 45, 30, where 120 is less than 80 plus 45](./figures/promise.svg)

*Figure 18: The fifth pile of 30 makes 25 and 20 merge into 45. The top is fine again. That the 120 below is now too short, nobody checks.*

**The cause** is one missing comparison. The list still gets sorted correctly. Only more piles can wait than there are places.

| When | What happened |
|---|---|
| 2002 | Timsort is written for Python, with this rule [[20]](#r20) |
| March 2013 | The first report to Java. It names two repairs: check one pile more, or make the stack larger. And it warns that for the second one it's "not easy to prove how much space would suffice" [[16]](#r16) |
| August 2013 | Java takes the second one and makes the stack larger [[16]](#r16)[[17]](#r17) |
| February 2015 | Stijn de Gouw and colleagues try to prove formally that the sort is correct, and find that the promise doesn't hold [[20]](#r20). They show that 40 places aren't enough either: a list of 67,108,864 records crashes Java [[17]](#r17) |
| February 2015 | Python checks one pile more, one day after its own report. Its stack was so large that no computer had enough memory for a list that breaks it [[19]](#r19). Java goes from 40 to 49 places [[6]](#r6)[[17]](#r17) |
| May 2018 | Another team, which wants to prove how long Timsort can take, finds a mistake in the reasoning behind the 49: the promise can be broken in two places in a row. That's the last example of the output above. The authors build a list that needs 50 [[18]](#r18)[[20]](#r20) |
| 2018 | Java 11 checks one pile more, too [[18]](#r18). Java 26 has both, the check and the 49 places [[6]](#r6) |

**The lesson** is what Python's Tim Peters wrote in 2015: without the intended promise, "it's difficult to figure out how much is enough" [[19]](#r19). Repair the rule and not the size of what overflows. And a test that only checks whether the list is sorted can't find this fault, because it is.

At the table: Luz had promised that the piles waiting beside her would never be more than the table can hold. She had only ever checked the last three.

<a id="rc-20"></a>
## `RC-20` Hadoop's Moving Values
<!-- Real Cases |  | Why a scheduler died with "Comparison method violates its general contract!" -->
**What people saw.** In March 2020 a crash of YARN was reported, the part of Hadoop that hands out the computers of a cluster to waiting jobs. A thread of its scheduler had ended, and the log called it critical [[24]](#r24):

```
Received RMFatalEvent of type CRITICAL_THREAD_CRASH, caused by a critical thread, Thread-6066574, that exited
unexpectedly: java.lang.IllegalArgumentException: Comparison method violates its general contract!
    at java.util.TimSort.mergeHi(TimSort.java:899)
    ...
    at ...capacity.policy.PriorityUtilizationQueueOrderingPolicy.getAssignmentIterator(...java:221)
```

**What happened inside.** The scheduler sorts its queues by how much of the cluster each one uses. While one thread sorted, another one handed out resources and changed these values.

```mermaid
sequenceDiagram
    participant S as Sorting thread
    participant Q as Queues
    participant C as Committing thread
    S->>Q: A uses 20 %, B uses 30 %
    Note over S: A before B
    C->>Q: A now uses 40 %
    S->>Q: A uses 40 %, C uses 35 %
    Note over S: C before A
    S->>Q: C uses 35 %, B uses 30 %
    Note over S: B before C, so B before A.<br/>But A was before B
```

*Figure 19: Each answer is true at its moment, and together they're impossible. The numbers are made up, the order of events is the one of the report.*

A sort relies on three rules: if A comes before B, then B doesn't come before A. If A comes before B and B before C, then A comes before C. And what's equal behaves equally towards all others. During a merge Timsort can run into a place that can't exist if the rules hold: the pile whose last photo must win is used up. Then Java's version gives up with this message. Sorting before Java 7 kept silent about it, and the notes of Java 7 say that the new one **may** throw the exception [[23]](#r23). May, not will:

```text
$ python3 native.py Contract.java
Java 26, 1,000 lists per row
live values   exception   fits neither the old nor the new values
    10 queues         0             602
    31 queues         0            1000
    32 queues        73             927
   100 queues       188             812
  1000 queues       684             316
sorted by a copy that was made before
    10 queues         0               0
    31 queues         0               0
    32 queues         0               0
   100 queues         0               0
  1000 queues         0               0
```

The program's dice are fixed, so each run prints the same numbers. Below 32 records Java only uses insertion sort, and it notices nothing. Above that, too, most of the shorter lists come back without a word, in an order that fits neither the values before nor those after. **So the exception is the lucky case.** A test with ten queues never sees it. It finds the fault only if it changes values during the sort and then checks the order of the result.

**What was changed.** The repair of December 2021 is in versions 3.4.0, 3.3.2, 3.2.4 and 2.10.2. YARN first copies how much each queue uses, and sorts by the copies [[24]](#r24)[[25]](#r25). In the lower half of the output the same thing helps.

**The first repair wasn't complete.** In April 2024 the same exception came back: "there are still 2 property that might change during sorting" [[26]](#r26). Version 3.4.0 still reads the priority of a queue and its access to node labels live [[25]](#r25), and 3.4.1 and 3.5.0 copy them as well [[26]](#r26)[[27]](#r27). A copy only helps if it holds **every** value that the comparison reads.

**What no copy helps against** is a comparison that's wrong by itself. The usual faults are `a - b` in a type that's too small for the result, a missing case for equal, and NaN, the "not a number" of floating point, which is neither smaller than, larger than nor equal to anything. Let the language build the comparison (`Comparator.comparing(...)`, a key in Python), and test it with all triples of a few dozen odd values.

At the table: somebody keeps changing the days on the backs of the photos while Luz and Ferdinand are merging.

# Build your own
A merge sort that merges in the same order as Python's, in four steps. You need Python 3.9 or later and an empty folder. All files go into it.

<a id="by-21"></a>
## `BY-21` Merge Sort in Four Steps
<!-- Build Your Own | Python, no libraries | From one merge to runs and powersort, about 120 lines -->
**Step 1, one merge.** A photo is a pair: the day, and what's on it. The program counts its looks, so that you can compare it with the page.

```python
"""Step 1: two sorted piles become one. A photo is (day, what is on it)."""
looks = 0

def may_go_first(left, right):
    global looks
    looks += 1
    return left[0] <= right[0]              # on the same day the left one goes first

def merge(left, right):
    album, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if may_go_first(left[i], right[j]):
            album.append(left[i])
            i += 1
        else:
            album.append(right[j])
            j += 1
    return album + left[i:] + right[j:]     # one of these two rests is empty

if __name__ == "__main__":
    luz = [(1, "Luz"), (2, "Luz"), (5, "Luz"), (9, "Luz")]
    ferdinand = [(3, "Ferdinand"), (5, "Ferdinand"), (6, "Ferdinand"), (8, "Ferdinand")]
    for day, who in merge(luz, ferdinand):
        print("June", day, who)
    print(looks, "looks")
```

```text
$ python3 step1.py
June 1 Luz
June 2 Luz
June 3 Ferdinand
June 5 Luz
June 5 Ferdinand
June 6 Ferdinand
June 8 Ferdinand
June 9 Luz
7 looks
```

That's Figure 2, with its seven looks. The two of June 5 come out as Luz, then Ferdinand.

**Step 2, the shoebox.** Every photo is a pile, and round after round two neighbors are merged.

```python
"""Step 2: one photo is a sorted pile. Merge two by two until one pile is left."""
import step1

EIGHT = [(5, "a"), (2, ""), (9, ""), (1, ""), (5, "b"), (6, ""), (3, ""), (8, "")]

def one_round(piles):
    joined = [step1.merge(piles[k], piles[k + 1]) for k in range(0, len(piles) - 1, 2)]
    return joined + piles[len(joined) * 2:]        # a last pile without a partner waits

def sort(photos):
    piles = [[photo] for photo in photos]
    while len(piles) > 1:
        piles = one_round(piles)
    return piles[0] if piles else []

def show(piles):
    return " | ".join(" ".join(f"{day}{name}" for day, name in pile) for pile in piles)

if __name__ == "__main__":
    piles = [[photo] for photo in EIGHT]
    print("start  ", show(piles))
    while len(piles) > 1:
        before = step1.looks
        piles = one_round(piles)
        print(f"{step1.looks - before} looks", show(piles))
    print(step1.looks, "looks in all")
```

```text
$ python3 step2.py
start   5a | 2 | 9 | 1 | 5b | 6 | 3 | 8
4 looks 2 5a | 1 9 | 5b 6 | 3 8
6 looks 1 2 5a 9 | 3 5b 6 8
7 looks 1 2 3 5a 5b 6 8 9
17 looks in all
```

**Step 3, the films.** Go through the box once and cut it into pieces that are in order. `shoebox()` builds the uncle's 800 photos: the film that he finished last lies on top, and because he used three cameras, the films overlap in time.

```python
"""Step 3: don't take apart what is in order already."""
import step1
import step2

def next_run(photos, start):
    """The sorted piece that begins at start, and the place behind it."""
    if start + 1 == len(photos):
        return photos[start:], start + 1
    rising = step1.may_go_first(photos[start], photos[start + 1])
    end = start + 2
    while end < len(photos) and step1.may_go_first(photos[end - 1], photos[end]) == rising:
        end += 1
    run = photos[start:end]
    return (run if rising else run[::-1]), end     # a falling piece is turned around

def find_runs(photos):
    runs, start = [], 0
    while start < len(photos):
        run, start = next_run(photos, start)
        runs.append(run)
    return runs

def sort(photos):
    piles = find_runs(photos)
    while len(piles) > 1:
        piles = step2.one_round(piles)
    return piles[0] if piles else []

def shoebox(films=25, length=32, cameras=3):
    """The film that was finished last lies on top. With several cameras the films overlap."""
    return [((films - f) * length + cameras * p, f"film {f + 1}") for f in range(films) for p in range(length)]

if __name__ == "__main__":
    print("eight photos:", step2.show(find_runs(step2.EIGHT)))
    box = shoebox()
    print(len(box), "photos lie in", len(find_runs(box)), "sorted pieces")
    for name, way in (("from single photos", step2.sort), ("from the pieces", sort)):
        step1.looks = 0
        way(box)
        print(f"{name:19} {step1.looks:5,} looks")
```

```text
$ python3 step3.py
eight photos: 2 5a | 1 9 | 5b 6 | 3 8
800 photos lie in 25 sorted pieces
from single photos  4,352 looks
from the pieces     3,151 looks
```

The looks don't fall by half, although five of ten rounds are saved. Inside a film each merge of the first rounds ends early, because the whole left pile is older than the right one. What falls by half is the carrying: 3,904 photos instead of 7,904.

**Step 4, Python's order.** Merge while you read, with a stack of piles and the level of each seam from [`RN-15`](#rn-15). A seam is the border between two neighboring pieces. The function `level` asks between which halves, quarters or eighths of the whole line the middles of the two pieces lie: `a << depth` is a × 2 to the power of `depth`, so with every step of the loop the line is cut twice as finely, until the two middles fall into different parts.

```python
"""Step 4: merge while you read, in the order that Python has used since version 3.11."""
import step1
import step3

def level(start, left, right, total):
    """How deep the seam between two neighbors lies in an ideal tree. The root is level 1."""
    a = 2 * start + left                    # twice the middle of the left piece
    b = a + left + right                    # twice the middle of the right piece
    depth = 1
    while (a << depth) // (2 * total) == (b << depth) // (2 * total):
        depth += 1
    return depth

def join(k, piles, seams, tell):
    """Merges piles[k] with its right neighbor."""
    piles[k:k + 2] = [step1.merge(piles[k], piles[k + 1])]
    seams.pop(k)
    tell("joined", len(piles[k]), [len(p) for p in piles], seams)

def sort(photos, tell=lambda *words: None):
    piles, seams, start, last = [], [], 0, 0        # seams[k] lies between piles[k] and piles[k + 1]
    while start < len(photos):
        run, end = step3.next_run(photos, start)
        if piles:
            new = level(start - last, last, len(run), len(photos))
            while seams and seams[-1] > new:        # deeper seams are closed first
                join(len(piles) - 2, piles, seams, tell)
            seams.append(new)
        piles.append(run)
        tell("found", len(run), [len(p) for p in piles], seams)
        start, last = end, len(run)
    while len(piles) > 1:                           # nothing left to find
        k = len(piles) - 2
        if k > 0 and len(piles[k - 1]) < len(piles[k + 1]):
            k -= 1                                  # the shorter neighbor of the middle one goes first
        join(k, piles, seams, tell)
    return piles[0] if piles else []

if __name__ == "__main__":
    lengths = [5, 3, 3, 14, 2, 2]                   # six pieces, each one begins with an older photo
    photos = [(100 - 10 * k + p, "") for k, n in enumerate(lengths) for p in range(n)]
    sort(photos, lambda what, n, piles, seams: print(f"{what:6} {n:2}   piles {piles}   seams {seams}"))
```

Its output stands in `RN-15`. At the end, when no new piece can come, it does what Python does too: of the last three piles, the middle one is joined with its shorter neighbor. What Python has on top of this: the minimum length of a run (so on random data it merges other pieces than step 4), galloping, and a second table for only the shorter pile.

**Is it right?** For a sort you can try everything that's small. The next program sorts every order of up to 7 different days, and every list of up to 6 photos from 3 days. Each photo carries its old place, so the test sees if two equal ones have changed sides.

The heart of [build/every_order.py](build/every_order.py) is the question whether the result is right. It doesn't use Python's own sort for it:

```python
def right_order(before, after):
    """Nothing lost, days never fall, and on the same day the old place rises."""
    return len(before) == len(after) and set(before) == set(after) and all(a < b for a, b in zip(after, after[1:]))
```

```text
$ python3 every_order.py
different days   step2  5,914 lists, 0 not sorted,   0 lost the old order of a day
different days   step3  5,914 lists, 0 not sorted,   0 lost the old order of a day
different days   step4  5,914 lists, 0 not sorted,   0 lost the old order of a day
3 days, repeated step2  1,093 lists, 0 not sorted,   0 lost the old order of a day
3 days, repeated step3  1,093 lists, 0 not sorted,   0 lost the old order of a day
3 days, repeated step4  1,093 lists, 0 not sorted,   0 lost the old order of a day
```

5,914 is 1 + 1 + 2 + 6 + 24 + 120 + 720 + 5,040, and 1,093 is 1 + 3 + 9 + 27 + 81 + 243 + 729.

The other programs of this page lie next to it: [count.py](count.py), [order.py](order.py), [gallop.py](gallop.py), [bytes.py](bytes.py), [fields.py](fields.py), [orders.py](orders.py), and [native.py](native.py), which builds [guess.c](guess.c) and [Contract.java](Contract.java).

<a id="by-22"></a>
## `BY-22` Break It
<!-- Build Your Own |  | One sign that all tests of the usual kind let through -->
Now replace `<=` by `<` in `may_go_first`. The word `broken` does it for you:

```text
$ python3 every_order.py broken
different days   step2  5,914 lists, 0 not sorted,   0 lost the old order of a day
different days   step3  5,914 lists, 0 not sorted,   0 lost the old order of a day
different days   step4  5,914 lists, 0 not sorted,   0 lost the old order of a day
3 days, repeated step2  1,093 lists, 0 not sorted, 1077 lost the old order of a day
3 days, repeated step3  1,093 lists, 0 not sorted, 1077 lost the old order of a day
3 days, repeated step4  1,093 lists, 0 not sorted, 1077 lost the old order of a day
```

Every list is still sorted. All 5,914 lists with different days pass. Of the lists with 3 days, 1,077 lose the old order, and that's every single one in which a day occurs twice: only 1 + 3 + 6 + 6 = 16 of the 1,093 have no repeated day.

Look at the numbers in the middle: **0 not sorted**. A test that compares the days with `sorted(days)` can't see this fault, however many lists it tries. That's why it's found by a user, who clicks on a column for the second time and sees the rows jump ([`MS-07`](#ms-07)). The program behind that output is [build/clicks.py](build/clicks.py).

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Count disagreements, save memory, sort a linked list -->
**1. (easy) May you?** Three neighboring piles A, B and C have 10, 90 and 10 photos. Somebody wants to merge A with C first, because both are small. What goes wrong?

<details><summary>Answer</summary>

Suppose each pile holds a photo of the same day: a in A, b in B, c in C. A and C become a pile with a and c in it. When this pile is merged with B, it stands either left of B or right of it. On the left, the result is a, c, b. On the right it's b, a, c. The right order, a, b, c, can't come out any more. So only neighbors may be merged: A with B, or B with C.

</details>

**2. (medium) How far apart are two rankings?** Luz and Ferdinand each rank five photos. Count the pairs that the two see the other way round, without comparing all pairs. A hint: when a photo from the right pile goes first, how many photos on the left does it jump over?

<details><summary>Answer</summary>

It jumps over all that are still waiting on the left. Adding that up costs one line in the merge, so the count takes O(n log n) instead of the n(n − 1)/2 steps for all pairs. The loop at the end compares it with counting all pairs, for all 1,093 small lists.

```python
"""How far do two rankings disagree? Counted during a merge. Run: python3 swaps.py"""
import itertools

def swaps(places):
    """Returns the sorted list and the number of pairs that stand the wrong way round."""
    if len(places) < 2:
        return places, 0
    half = len(places) // 2
    left, a = swaps(places[:half])
    right, b = swaps(places[half:])
    out, count, i, j = [], a + b, 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])            # it jumps over all that still wait on the left
            j += 1
            count += len(left) - i
    return out + left[i:] + right[j:], count

for n in range(7):                          # against counting all pairs
    for p in itertools.product(range(3), repeat=n):
        assert swaps(list(p))[1] == sum(a > b for a, b in itertools.combinations(p, 2))
print("Luz's favorites as Ferdinand ranks them: 2 1 5 3 4")
print(swaps([2, 1, 5, 3, 4])[1], "of 10 pairs stand the other way round")
```

```text
$ python3 swaps.py
Luz's favorites as Ferdinand ranks them: 2 1 5 3 4
3 of 10 pairs stand the other way round
```

The three pairs are (2, 1), (5, 3) and (5, 4). 

</details>

**3. (medium) Half the memory.** Write `merge_inside(a, start, middle, end)`. It merges two neighboring pieces of one list, and its second table has only as many places as the shorter piece.

<details><summary>Answer</summary>

If the left piece is shorter, copy it and fill from the front. If the right one is, copy that and fill from the back. On the way back the tie turns around: the right photo is the later one, so it's placed first.

```python
def merge_inside(a, start, middle, end):
    """a[start:middle] and a[middle:end] are sorted. Returns how many places the second table had."""
    if middle - start <= end - middle:      # the left one is shorter: fill from the front
        table, i, j, k = a[start:middle], 0, middle, start
        while i < len(table):
            if j == end or table[i][0] <= a[j][0]:
                a[k] = table[i]
                i += 1
            else:
                a[k] = a[j]
                j += 1
            k += 1
    else:                                   # the right one is shorter: fill from the back
        table, i, j, k = a[middle:end], middle - 1, end - middle - 1, end - 1
        while j >= 0:
            if i < start or a[i][0] <= table[j][0]:
                a[k] = table[j]
                j -= 1
            else:
                a[k] = a[i]
                i -= 1
            k -= 1
    return len(table)
```

[build/half.py](build/half.py) tries it with all pairs of piles of up to 5 photos from 3 days:

```text
$ python3 half.py
3136 pairs of piles merged in place, equal days in their old order
table of 1 place: [1, 2, 3, 5, 9]
```

</details>

**4. (hard) No memory at all.** Sort a linked list. Only links may change, and you may not count the list first.

<details><summary>Answer</summary>

Keep one waiting list for each power of two. A new photo is a list of 1. If a list of 1 is waiting already, the two become 2, if a list of 2 is waiting, they become 4, and so on, like carrying over when you add 1 to a binary number. The waiting list is always the older one, so it goes on the left.

```python
class Photo:
    def __init__(self, day, place, next=None):
        self.day, self.place, self.next = day, place, next

def merge(a, b):
    head = tail = Photo(None, None)         # stands in front of the result
    while a and b:
        if a.day <= b.day:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b                      # one link brings the whole rest
    return head.next

def sort(photo):
    waiting = []                            # waiting[k] is empty or a sorted list of 2**k photos
    while photo:
        pile, photo, pile.next = photo, photo.next, None
        k = 0
        while k < len(waiting) and waiting[k]:
            pile, waiting[k] = merge(waiting[k], pile), None        # the older list stands left
            k += 1
        if k == len(waiting):
            waiting.append(None)
        waiting[k] = pile
    result = None
    for pile in waiting:                    # from the youngest to the oldest
        if pile:
            result = merge(pile, result)
    return result
```

With two helpers that turn a row of days into a linked list and back ([build/links.py](build/links.py)):

```text
$ python3 links.py
1093 lists sorted, equal days in their old order
1 2 3 5 5 6 8 9
```

</details>

# Reference
The mistakes, formulas, words and sources of this page, to look something up.

<a id="rf-24"></a>
## `RF-24` Common Mistakes
<!-- Reference | Look it up | What people get wrong about merge sort, and what's true -->
| People say | What's true |
|---|---|
| "The tests pass, so the sort is stable" | Only a test with equal keys that also looks at the old places can tell. With `<` all 5,914 lists of different days passed |
| "Merge sort needs a second list of the same size" | Half is enough, because only the shorter pile has to be copied out of the way. A linked list needs none |
| "O(n log n) is always the same work" | For 100,000 records in order Python makes 99,999 comparisons, for random ones about 15 times as many |
| "If the comparison were wrong, Java would tell me" | It may. Below 32 records it never does |
| "Sort it, then turn it around for the newest first" | That turns equal records around too. Use `reverse=True` |
| "Without jumps it's always faster" | In the merge measured here it was a tie on random data, and on orderly data it took more than three times as long |
| "Python uses Timsort's old rule for merging" | Not since 3.11. The runs and the galloping are Timsort's, the order of the merges is powersort's |

<a id="rf-25"></a>
## `RF-25` Formulas & Glossary
<!-- Reference |  | The numbers and words of this page in one place -->
| Quantity | Formula | For 1,000,000 records |
|---|---|---|
| Rounds from single records | r = log₂(n), rounded up | 20 |
| Comparisons at most, split in halves | n × r − 2ʳ + 1 | 18,951,425 |
| No sort by comparing can promise less | log₂(n!), rounded up | 18,488,885 |
| Merging a and b records | at most a + b − 1 comparisons, at least the smaller of a and b | |
| Extra memory, 1.5 copies per record and round | the shorter pile, at most n/2 | 500,000 records |
| Extra memory, 1 copy per record and round | a second table of n | 1,000,000 records |
| Galloping over k records | about 2 × log₂(k), and 7 single looks before it | |

| Word | Meaning |
|---|---|
| **Run** | A piece of the list that's in order already |
| **Bottom-up, top-down** | In rounds from single records, or by halves of halves |
| **Natural merge sort** | One that begins with the runs of the input |
| **Timsort** | Merge sort with runs, a minimum length and galloping, written by Tim Peters for Python in 2002 |
| **Powersort** | A rule for which neighbors to merge next, by the level of their seam |
| **Seam, level** | The border between two runs, and how deep it lies in a balanced tree |
| **Stable** | Records with equal keys keep their old order |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | CPython 3.15.3, `Objects/listsort.txt` [link](https://raw.githubusercontent.com/python/cpython/v3.15.3/Objects/listsort.txt) | `read` |
| <a id="r2"></a>2 | CPython 3.15.3, `Objects/listobject.c`, `MAX_MINRUN` and `MIN_GALLOP` [link](https://raw.githubusercontent.com/python/cpython/v3.15.3/Objects/listobject.c) | `read` |
| <a id="r3"></a>3 | CPython 3.10.14, `Objects/listsort.txt`, the rule before powersort [link](https://raw.githubusercontent.com/python/cpython/v3.10.14/Objects/listsort.txt) | `read` |
| <a id="r4"></a>4 | CPython 3.11.0, `Objects/listsort.txt`, powersort [link](https://raw.githubusercontent.com/python/cpython/v3.11.0/Objects/listsort.txt) (3.12.0 says the same about falling runs) | `read` |
| <a id="r5"></a>5 | Java SE 26 API, class `java.util.Arrays` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/Arrays.html) | `read` |
| <a id="r6"></a>6 | OpenJDK 26, `TimSort.java` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26+35/src/java.base/share/classes/java/util/TimSort.java) | `read` |
| <a id="r7"></a>7 | V8, "Stable Array.prototype.sort", July 2, 2019 [link](https://v8.dev/features/stable-sort) | `read` |
| <a id="r8"></a>8 | V8, "Getting things sorted in V8", 2018 [link](https://v8.dev/blog/array-sort) | `read` |
| <a id="r9"></a>9 | cppreference, `std::stable_sort` [link](https://en.cppreference.com/w/cpp/algorithm/stable_sort) | `read` |
| <a id="r10"></a>10 | Go 1.27, package `slices` [link](https://pkg.go.dev/slices@go1.27.0) | `read` |
| <a id="r11"></a>11 | Rust 1.101.0, primitive type `slice`, `sort` and `sort_unstable` [link](https://doc.rust-lang.org/1.101.0/std/primitive.slice.html) | `read` |
| <a id="r12"></a>12 | Lukas Bergdoll, Orson Peters, "driftsort: an efficient, generic and robust stable sort implementation" [link](https://raw.githubusercontent.com/Voultapher/sort-research-rs/4b72cf290936971e46efbcaaf2b56e2564ab0f0a/writeup/driftsort_introduction/text.md) | `read` |
| <a id="r13"></a>13 | Linux 6.18, `lib/list_sort.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/lib/list_sort.c) | `read` |
| <a id="r14"></a>14 | Columbia University Computing History, "IBM Collators" [link](http://www.columbia.edu/cu/computinghistory/collator.html) | `read` |
| <a id="r15"></a>15 | CPython 3.13.0, `Objects/listsort.txt`, falling runs with equal records [link](https://raw.githubusercontent.com/python/cpython/v3.13.0/Objects/listsort.txt) | `read` |
| <a id="r16"></a>16 | JDK-8011944, "Sort fails with ArrayIndexOutOfBoundsException", March 20, 2013 [link](https://bugs.openjdk.org/browse/JDK-8011944) | `read` |
| <a id="r17"></a>17 | JDK-8072909, "TimSort fails with ArrayIndexOutOfBoundsException on worst case long arrays", February 6, 2015 [link](https://bugs.openjdk.org/browse/JDK-8072909) | `read` |
| <a id="r18"></a>18 | JDK-8203864, "Execution error in Java's Timsort", May 27, 2018 [link](https://bugs.openjdk.org/browse/JDK-8203864) | `read` |
| <a id="r19"></a>19 | CPython issue 67703 (bpo-23515), "Bad logic in timsort's merge_collapse", February 24, 2015 [link](https://github.com/python/cpython/issues/67703) | `read` |
| <a id="r20"></a>20 | Auger, Jugé, Nicaud, Pivoteau, "On the Worst-Case Complexity of TimSort", arXiv 1805.08612 [link](https://arxiv.org/abs/1805.08612) | `read` |
| <a id="r21"></a>21 | CPython issue 78742 (bpo-34561), "Replace list sorting merge_collapse()?", from September 1, 2018 [link](https://github.com/python/cpython/issues/78742) | `read` |
| <a id="r22"></a>22 | Munro, Wild, "Nearly-Optimal Mergesorts: Fast, Practical Sorting Methods That Optimally Adapt to Existing Runs", arXiv 1805.04154 [link](https://arxiv.org/abs/1805.04154) | `read` |
| <a id="r23"></a>23 | Oracle, "Java SE 7 and JDK 7 Compatibility", RFE 6804124 [link](https://www.oracle.com/java/technologies/compatibility.html) | `read` |
| <a id="r24"></a>24 | Apache Hadoop, YARN-10178, "Global Scheduler async thread crash caused by 'Comparison method violates its general contract'", March 3, 2020, resolved December 21, 2021 [link](https://issues.apache.org/jira/browse/YARN-10178) | `read` |
| <a id="r25"></a>25 | Apache Hadoop 3.4.0, `PriorityUtilizationQueueOrderingPolicy.java` [link](https://raw.githubusercontent.com/apache/hadoop/rel/release-3.4.0/hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server/hadoop-yarn-server-resourcemanager/src/main/java/org/apache/hadoop/yarn/server/resourcemanager/scheduler/capacity/policy/PriorityUtilizationQueueOrderingPolicy.java) | `read` |
| <a id="r26"></a>26 | Apache Hadoop, YARN-11684, "PriorityQueueComparator violates general contract", April 12, 2024 [link](https://issues.apache.org/jira/browse/YARN-11684) | `read` |
| <a id="r27"></a>27 | Apache Hadoop 3.4.1, the same file [link](https://raw.githubusercontent.com/apache/hadoop/rel/release-3.4.1/hadoop-yarn-project/hadoop-yarn/hadoop-yarn-server/hadoop-yarn-server-resourcemanager/src/main/java/org/apache/hadoop/yarn/server/resourcemanager/scheduler/capacity/policy/PriorityUtilizationQueueOrderingPolicy.java) | `read` |
