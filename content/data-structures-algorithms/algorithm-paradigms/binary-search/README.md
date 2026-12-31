<!-- HP-04.42 | deep | M -->
# Binary Search
`HP-04.42` [Data Structures & Algorithms](../../README.md) › Algorithms › Algorithm Paradigms · about 63 minutes

Binary search finds one thing among a million with 20 looks, because every look throws away half of what's left. Dictionaries, databases, version control and capacity planning use it. After this page you can do it by hand with two fingers, write it without the faults that hide in it for years, search for an answer where there isn't even a list, and say when looking at everything one by one is faster.

**Needs**: [Arrays & Dynamic Arrays](../../linear-structures/arrays-dynamic-arrays/README.md). **Leads to**: [Binary Search Trees](../../trees/binary-search-trees/README.md), [Loop Invariants](../../working-method/loop-invariants/README.md), [B-Tree Indexes](../../../data-storage/index-types/b-tree-indexes/README.md), [Git Bisect](../../../engineering-craft/debugging/git-bisect/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Who Took the Cake?</a></td><td>How nine looks find one picture among 480</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Fingers & a Promise</a></td><td>Why Quim ends one picture too early, and then looks at the same one forever</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Repaired Rose</a></td><td>What happens when the cake goes away and comes back</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Pictures to Positions</a></td><td>The same search in a computer, its nine words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- The Search -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Search</h3>
    <h8>From a value to a question</h8></td>
    <td nowrap><code>SE-05</code></td><td><a href="#se-05">A Yes/No Strip</a></td><td>Why nothing has to be "sorted", as long as the answer changes once</td></tr>
    <tr><td nowrap><code>SE-06</code></td><td><a href="#se-06">The Search Loop</a></td><td>Seven lines that are right for every length, and why they always end</td></tr>
    <tr><td nowrap><code>SE-07</code></td><td><a href="#se-07">Counting the Looks</a></td><td>Why 20 looks are enough for a million, and when it's 21</td></tr>
    <!-- Variants -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Variants</h3>
    <h8>Four questions</h8></td>
    <td nowrap><code>VA-08</code></td><td><a href="#va-08">First, Last, Contained, Insert</a></td><td>Is it there, which is the first, which the last, where would it go</td></tr>
    <tr><td nowrap><code>VA-09</code></td><td><a href="#va-09">Library Functions</a></td><td>What Python, Java, C, C++, Go and JavaScript return when nothing is found</td></tr>
    <tr><td nowrap><code>VA-10</code></td><td><a href="#va-10">Search over Answers</a></td><td>The smallest van that's enough, without any list</td></tr>
    <tr><td nowrap><code>VA-11</code></td><td><a href="#va-11">When to Sort First</a></td><td>Walk, sort or hash table, with the number of questions that decides it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 28 minutes</td></tr>
    <!-- The Loop -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Loop</h3>
    <h8>Where it goes wrong</h8></td>
    <td nowrap><code>LO-12</code></td><td><a href="#lo-12">One Search in Slow Motion</a></td><td>What lo and hi do for 23, which is there, and for 24, which isn't</td></tr>
    <tr><td nowrap><code>LO-13</code></td><td><a href="#lo-13">Midpoint Overflow</a></td><td>Why the middle of two large numbers came out negative</td></tr>
    <tr><td nowrap><code>LO-14</code></td><td><a href="#lo-14">Endless Loops & Loop Forms</a></td><td>Two elements left, and the one step that changes nothing</td></tr>
    <tr><td nowrap><code>LO-15</code></td><td><a href="#lo-15">Sorted by Another Rule</a></td><td>Why a search misses values that are in the list</td></tr>
    <tr><td nowrap><code>LO-16</code></td><td><a href="#lo-16">More Than One Change</a></td><td>What the search still promises when the cake comes back</td></tr>
    <!-- On the Processor -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>On the Processor</h3>
    <h8>Cheap and expensive looks</h8></td>
    <td nowrap><code>PR-17</code></td><td><a href="#pr-17">Cost per Look</a></td><td>Which of the 25 looks cost the most, and why the last ones are cheap again</td></tr>
    <tr><td nowrap><code>PR-18</code></td><td><a href="#pr-18">Branch Mispredictions & Branchless Search</a></td><td>Why the same loop is several times faster on a question that it knows</td></tr>
    <tr><td nowrap><code>PR-19</code></td><td><a href="#pr-19">Eytzinger Layout</a></td><td>The same keys in the order in which they're looked at</td></tr>
    <tr><td nowrap><code>PR-20</code></td><td><a href="#pr-20">Walk, Search or Hash Table</a></td><td>All five searches from 4 keys to 32 million, on one Mac</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Java</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">The JDK's Search (2006)</a></td><td>Nine years in one of the most used libraries, and even the cure had a fault</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">TripAdvisor's Index (2014)</a></td><td>Fifty million rows on one plan, none on the other</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">Go's Bisect Tool & Flaky Tests (2024)</a></td><td>A search that pointed at a perfectly innocent loop</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 4 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Seven lines and their proof</h8></td>
    <td nowrap><code>BY-24</code></td><td><a href="#by-24">Build & Break</a></td><td>One function, four uses, a test that would have caught Quim</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>From paper to a strip without an end</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Glossary</a></td><td>The words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A bakery, a missing cake and 480 pictures. No computer needed.

<a id="id-01"></a>
## `ID-01` Who Took the Cake?
<!-- The Idea | A scene | How nine looks find one picture among 480 -->
At 22:00 Ludmila locks her bakery. The birthday cake stands in the shop window. When she comes back at 6:00, it's gone.

![A round cake seen from above, covered with pink and yellow cream roses, with a small sign that says Happy Birthday](./figures/cake.jpg)

*Figure 1: A cake with cream roses. Ludmila's stood in the window like this one, and in the second night one of its roses will need a repair. Photo: Tim-desser, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Birthday_Cake_Bloomsburg,_Pennsylvania.jpg). Scaled down.*

A camera in the shop takes one picture a minute. Picture 1 is from 22:01, picture 480 from 6:00. They hang on one long strip. Ludmila wants the **first picture without the cake**, because on that one she'll see who took it.

Her apprentice Quim starts with picture 1. The cake is there. Picture 2: there. Picture 3: there. With two seconds per picture he'd need almost ten minutes to reach the right one, and he'd get tired and miss it.

Ludmila takes the picture in the middle, number 240, from 2:00 in the morning. The cake is there. So it was also there on all the pictures before, and nobody has to look at the first half any more. **One look, and 240 pictures are done.** Next she takes the middle of the rest, number 360, from 4:00. Gone. So the later ones are of no interest either.

![Ludmila and Quim stand before a long strip of pictures. The left half, 22:00 to 2:00, is crossed out. Ludmila points at the middle and says that the cake is still there](./figures/strip.svg)

*Figure 2: One picture from the middle answers for half of the strip. Each box stands for 20 pictures.*

She goes on like this, always with the middle of what's left:

![Ten bars, one below the other. The first covers all 480 pictures, each next one is about half as long, and the last one is a single picture, number 287](./figures/halving.svg)

*Figure 3: Every look cuts the bar in half. After nine looks one picture is left: number 287, from 2:47. Computed by build/step1.py.*

Picture 287 shows the delivery driver, who's carrying the cake to a birthday. It was the right cake and the wrong day.

Nine looks instead of 287. And here's the astonishing part: if the camera had taken **twice** as many pictures, Ludmila would have needed one more look, and Quim twice the time.

<a id="id-02"></a>
## `ID-02` Two Fingers & a Promise
<!-- The Idea |  | Why Quim ends one picture too early, and then looks at the same one forever -->
Quim wants to do it too. "Middle, half, middle, half", how hard can it be? He puts his left finger at the start of the strip and his right finger at the end, and moves one of them after every look.

- **First try.** On picture 287 the cake is gone. "I've already seen this one," says Quim, "so my right finger goes next to it, on 286." His fingers meet on 286, and he calls out: "Here it is!" But on picture 286 the cake is still there. He had the right picture under his finger and threw it away.
- **Second try.** Now he leaves his finger on the picture that he looked at. "And I stop when both fingers are on the same picture." Soon his left finger is on 286 and his right finger on 287. The middle between them? There's nothing between them. He takes 286. The cake is there, so his left finger goes to 286. That's where it was. He takes the middle again: 286.

![Two pictures. In the first Quim has both fingers on picture 286, where the cake still stands, and says: Here it is. In the second his fingers are on 286 and 287, and he looks at 286 again and again](./figures/quim.svg)

*Figure 4: Two rules that sound right. The first one ends on the wrong picture, the second one never ends.*

"What does your left finger **mean**?" asks Ludmila. Quim doesn't know. For her that's the whole secret. Her fingers keep a promise:

- **Under my left finger the cake is there.**
- **Under my right finger the cake is gone.**

Before the first look that's already true: she saw the cake herself at 22:00, and at 6:00 it was gone. Each look puts one finger on the picture that she has just seen: the left one if the cake is there, the right one if it's gone. So the promise stays true. When the fingers touch, there's nothing left between them. On the left the cake is there, on the right it's gone. The right finger is on the picture.

![Seven pictures in a row, 284 to 290. The left finger is on 286 with the cake, the right finger on 287 without it. Nothing lies between them](./figures/fingers.svg)

*Figure 5: The fingers touch, and both halves of the promise are true. So the first picture without the cake is under the right finger.*

<a id="id-03"></a>
## `ID-03` The Repaired Rose
<!-- The Idea |  | What happens when the cake goes away and comes back -->
A week later another cake is gone in the morning. Ludmila takes the strip, and picture 240 from 2:00 shows an empty window. So she looks at the earlier half. After nine looks she has the first picture without the cake: number 230, from 1:50. It shows Quim, with the cake in one hand and a bag of cream in the other.

"I only repaired a rose!" says Quim. "At ten past two it was back in the window."

He's right. The cake was away for 20 pictures, came back, and disappeared for good at 4:20. Ludmila's first look fell into those 20 pictures, by chance. The empty window told her: "Everything that matters is before this." That's only true if a cake that's gone stays gone.

![The strip of the second night. The cake is there until 1:49, gone from 1:50 to 2:09, there again, and gone for good from 4:20. The first look at 2:00 falls into the short gap, and the arrow leads to the wrong half](./figures/rose.svg)

*Figure 6: The answer changes three times instead of once. One look at the wrong moment throws away the half with the picture that she wants.*

Her fingers did keep their promise. At 1:49 the cake was there, at 1:50 it was gone. She found **a** moment at which the cake left the window, only not the one she was after.

Now she knows more: at 2:10 the cake was back. So she puts her left finger on 2:10, her right one on 6:00, and starts again.

![The same strip. Everything before 2:10 is gray. The left finger is on 2:10 with the cake, the right finger on 6:00 without it, and between them the answer changes only once, at 4:20](./figures/rose-again.svg)

*Figure 7: With the left finger behind the repair there's only one change left between the fingers, and the promise leads to the right picture.*

After seven looks she has picture 380, from 4:20. It's the delivery driver, and this time it's a christening. That works because after 2:10 the cake left only once. If she couldn't be sure of that, only one way would be sure: go back from 6:00, picture by picture, until the cake is there.

<a id="id-04"></a>
## `ID-04` From Pictures to Positions
<!-- The Idea |  | The same search in a computer, its nine words, and where you used it today -->
A computer has the same problem with a million names, prices or minutes. If they stand in order, it can do what Ludmila does. The question is then "does this name come before the one that I'm looking for, or not?", and the answer changes exactly once along the list. This way of searching is called **binary search**, because each answer is one of two.

![Eight names in order, Ana to Hugo. Below each stands the answer to the question whether it's Eva or a later name: four times no, four times yes. The left finger is on Dan, the right finger is on Eva](./figures/names.svg)

*Figure 8: A list of names is a strip as well. The question "is this Eva, or a later name?" changes its answer once.*

| In the bakery | In the computer | In plain words |
|---|---|---|
| The strip | **Sorted list** | Many things in a row, in order. |
| The number of a picture | **Position** | Where something stands in the row. |
| "Is the cake gone?" | **Yes/no question** | It has to be **no, no, no, yes, yes, yes** along the row, with one change. |
| One picture that she looks at | **Look** | Asking the question at one position. It's what the search costs. |
| The left and the right finger | **Low end** and **high end** | A position with the answer no, and one with the answer yes. |
| The picture between the fingers | **Middle** | Where the next look goes. |
| "There on the left, gone on the right" | **Invariant** | A promise that's true before and after every step. |
| 286, 286, 286 ... | **Endless loop** | A program that repeats a step which changes nothing. |

- **Where the picture stops being true.** For your eye one picture is as quick as another. For a computer it isn't: some pictures lie on the table in front of it, others in the cellar, and Level 3 measures the way there. And the computer doesn't always have a strip. It can also search among possible answers, such as "which is the smallest van that's enough?", and work out yes or no at the moment when it asks.
- **Where you've met it.** You opened a paper dictionary in the middle and turned back. You guessed a number between 1 and 100 and heard "higher" or "lower". And when an app jumps to a date in years of photos, it can do it this way.

**In one breath**: Look at the middle, and the answer tells you which half you can forget. Keep one finger on a place where it's surely "not yet" and one where it's surely "already", and move them until they touch. That needs only a few looks for a million things, but it works only if the answer changes once along the row.

How do you write this down so that it's right for every list, also for an empty one, and how many looks does it need?

# Level 2: How it works
The bakery is a chain now, and its cameras have been running for years. One shop's strip has **a million pictures**, almost two years of minutes (1,000,000 / 1,440 minutes a day = 694 days). Quim's way takes up to 23 days for it, with two seconds per picture and no sleep. Ludmila's takes 40 seconds.

The words of this level: programs call the left finger **`lo`** (low), the right finger **`hi`** (high) and the place of the next look **`mid`** (middle). A **list** holds values in a row, and in a program its positions start at **0**. In a list `a` with `n` values, `a[0]` is the first and `a[n - 1]` the last. A **function** is a piece of program with a name that gives an answer back. In Python `lambda i: a[i] >= x` is a tiny function without a name: it takes a position `i` and answers whether the value there is at least x. A **walk** means looking at one value after the other from the start.

A million values don't fit on a page, so a short list does the work here. The shop's door notes every minute in which it opens. On one evening it noted ten, counted from 22:00: 2, 5, 8, 12, 16, 23, 38, 56, 72 and 91.

![Ludmila asks the search for minute 23. The search asks the question about position 4. The question reads the value 16 from the list and answers no. In the end the search tells Ludmila: position 5](./figures/parts.svg)

*Figure 9: The parts. The search never sees the values. It only asks yes or no at a position.*

1. Somebody asks: "Did the door open at minute 23?"
2. The **question** for one position becomes: "is the value here at least 23?"
3. The **search** asks this question at a few positions and returns the first yes.
4. One last look compares: is the value at that position really 23?

## Reference shop

| Parameter | Value | Origin |
|---|---|---|
| Strip of the first night | 480 pictures, one a minute, picture 1 at 22:01 | set |
| Cake gone, first night | from picture 287 (2:47) on | set |
| Second night | gone from 230 to 249, and from 380 on | set |
| List of the door | 2, 5, 8, 12, 16, 23, 38, 56, 72, 91 | set |
| List with equal values | 2, 5, 8, 8, 8, 12 | set |
| Looks at most for a list of `n` values | 20 for a million, 30 for a billion | calc |
| Time for one look at a picture | 2 seconds | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="se-05"></a>
## `SE-05` A Yes/No Strip
<!-- The Search | From a value to a question | Why nothing has to be "sorted", as long as the answer changes once -->
Ludmila never compared two pictures with each other. She asked each picture the same question, and the answers along the strip were: there, there, there, gone, gone, gone. That's all that binary search needs.

A sorted list turns into such a strip as soon as you ask about one value. The door opened at the minutes 2, 5, 8, 12, 16, 23, 38, 56, 72 and 91. Ask each of them "are you at least 23?":

![Ten boxes with the minutes 2 to 91. Below them five times no and five times yes. The first yes is at position 5, with the value 23. On both sides stands an imaginary fence, no at position minus 1, and yes at position 10](./figures/yesno.svg)

*Figure 10: The question makes a strip with one change out of the list. The two fences outside are never looked at. They give the fingers a place to start.*

- **The question is called a predicate**: a function that answers yes or no (true or false) for a position. If its answer changes at most once, from no to yes, it's **monotone**.
- **The fences.** In the bakery both fingers started on something known. A list doesn't have that, because perhaps all its values are too small, or all are large enough. So the left finger starts **before** the list, at -1, where we declare "no". The right finger starts **behind** it, at `n`, where we declare "yes". Nobody ever reads a value there.
- **What comes out** is always a position from 0 to `n`. The answer `n` means: no value is large enough. An empty list answers 0 without a single look, because the fingers touch from the start.

So "sorted" is only the most common way to get one change. The list may even be a little out of order: for the question "at least 23?" it's enough that all smaller values stand before all others. Other strips aren't lists at all, such as the versions of a program (the test passes, passes, fails, fails) or the sizes of a van (too small, too small, enough, enough).

<a id="se-06"></a>
## `SE-06` The Search Loop
<!-- The Search |  | Seven lines that are right for every length, and why they always end -->
Here's Ludmila's method as a program. The whole page uses this one function.

```python
# The smallest thing that works: two fingers and a promise.

def first_yes(lo, hi, yes):
    """The first position with the answer yes. Promise: lo is a no, hi is a yes."""
    while hi - lo > 1:                 # as long as something lies between the fingers
        mid = (lo + hi) // 2
        if yes(mid):
            hi = mid                   # still a yes under the right finger
        else:
            lo = mid                   # still a no under the left finger
    return hi                          # the fingers touch


if __name__ == "__main__":
    def gone(picture):                 # Ludmila's strip: the cake is missing from picture 287 on
        answer = picture >= 287
        print(f"picture {picture:3}  {'gone' if answer else 'there'}")
        return answer

    print("first picture without the cake:", first_yes(0, 480, gone))
```

```text
$ python3 step1.py
picture 240  there
picture 360  gone
picture 300  gone
picture 270  there
picture 285  there
picture 292  gone
picture 288  gone
picture 286  there
picture 287  gone
first picture without the cake: 287
```

These are the nine looks of the scene. Three facts make the function right:

1. **The promise holds before the first look.** That's the duty of whoever calls the function: `lo` must be a no, `hi` must be a yes, and `lo` must be smaller than `hi`.
2. **Every look keeps it.** If `mid` is a yes, it goes under `hi`, the finger that stands for yes. If it's a no, it goes under `lo`. No `+ 1` and no `- 1`, because each finger stays on a position that was really asked.
3. **It ends.** The loop only runs while `hi - lo` is at least 2. Then `(lo + hi) // 2` lies truly between them (`//` divides and drops the rest), so one finger moves with every look. Rounding up would work as well.

At the end the fingers touch, and the promise says it all: no at `lo`, yes at `hi = lo + 1`. So `hi` is the first yes.

Such a promise that a loop keeps from start to end is called an **invariant**. When you read somebody else's binary search, don't follow the numbers. Ask what each finger promises, and test each line against it.

<a id="se-07"></a>
## `SE-07` Counting the Looks
<!-- The Search |  | Why 20 looks are enough for a million, and when it's 21 -->
How many looks are 20? Turn the question round: how much can one finish with 20 looks? With no look one possible answer is left. Each look before that doubles it: 1, 2, 4, 8, and after 20 doublings 1,048,576. That's more than a million, so 20 looks are enough.

In the bakery, `hi - lo` is the number of possible answers: 480. Halving gives 240, 120, 60, 30, 15, and then it's no longer even. From 15 you go on with 7 or 8. So the number of looks isn't always the same:

- **At most** it's the number of halvings rounded **up**: ⌈log₂ 480⌉ = 9, since 2⁸ = 256 is too little and 2⁹ = 512 is enough. (log₂ of a number says how many doublings lead to it. ⌈ ⌉ rounds up, ⌊ ⌋ rounds down.)
- **At least** it's rounded **down**: ⌊log₂ 480⌋ = 8, if the smaller half is left again and again.

A list of `n` values has one more possible answer than values, because "none is large enough" is an answer too. So it takes at most ⌈log₂(n + 1)⌉ looks, which is the same as ⌊log₂ n⌋ + 1.

```text
$ python3 looks.py
480 pictures: 32 of them need 8 looks, 448 need 9, mean 8.93
            n   walk, mean      looks at most
           10            6      4
          100           50      7
        1,000          500     10
    1,000,000      500,000     20
    1,048,575      524,288     20
    1,048,576      524,288     21
1,000,000,000  500,000,000     30
1,000 values, each searched once: 9.98 looks on average, 8.99 with a stop at the first equal value
```

Look at the two rows in the middle: 1,048,575 values need 20 looks, and one value more needs 21. That's the place where a table with one of the two roundings in it is wrong by one. A billion needs 30. The program also counted all answers for every number of possible answers up to 1,024, and the two formulas were right each time.

![Two curves over the length of the list, from 1 to a billion. The walk shoots up at once. The looks of the halving climb in small steps to 30](./figures/looks.svg)

*Figure 11: Ten times as many values cost three or four more looks. For the walk they cost ten times as many. Both axes are logarithmic: each mark is a multiple of the one before. Computed by looks.py.*

Engineers write this as **O(log n)**, against **O(n)** for the walk. O(n) says: twice the length, twice the work. O(log n) says: twice the length, one step more.

<a id="va-08"></a>
## `VA-08` First, Last, Contained, Insert
<!-- Variants | Four questions | Is it there, which is the first, which the last, where would it go -->
The door opened three times in minute 8. The list says 2, 5, 8, 8, 8, 12. "Where's the 8?" now has several right answers, so say which one you want. All of them come from the same function with two questions: `>= x` and `> x`.

![The list 2, 5, 8, 8, 8, 12 with positions 0 to 5. An arrow named lower points at position 2, the first 8. An arrow named upper points at position 5, behind the last 8](./figures/bounds.svg)

*Figure 12: Two borders answer all four questions. Between them lie the equal values.*

```python
# A sorted list is a strip too. Four questions, one function.
from step1 import first_yes

def lower(a, x):                       # first position with a value of at least x
    return first_yes(-1, len(a), lambda i: a[i] >= x)

def upper(a, x):                       # first position with a value above x
    return first_yes(-1, len(a), lambda i: a[i] > x)

def contains(a, x):
    i = lower(a, x)
    return i < len(a) and a[i] == x    # first ask whether there is a position at all

def first(a, x):
    return lower(a, x) if contains(a, x) else None

def last(a, x):
    return upper(a, x) - 1 if contains(a, x) else None

def count(a, x):
    return upper(a, x) - lower(a, x)


if __name__ == "__main__":
    doors = [2, 5, 8, 8, 8, 12]
    print("list", doors)
    print("  x  contains  first  last  count  insert at")
    for x in (8, 9, 1, 99):
        print(f"{x:3}  {contains(doors, x)!s:8}  {first(doors, x)!s:5}  {last(doors, x)!s:4}  "
              f"{count(doors, x):5}  {lower(doors, x):9}")
```

```text
$ python3 step2.py
list [2, 5, 8, 8, 8, 12]
  x  contains  first  last  count  insert at
  8  True      2      4         3          2
  9  False     None   None      0          5
  1  False     None   None      0          0
 99  False     None   None      0          6
```

- **`lower`** is the first position with a value of at least x. **`upper`** is the first with a value above x. Other names for them are `bisect_left` and `bisect_right` in Python, `lower_bound` and `upper_bound` in C++.
- **Contained** needs one look more, and a check before it: for x = 99 `lower` returns 6, and `a[6]` doesn't exist. Without `i < len(a)` a Python program stops with an error, and a C program reads whatever happens to lie in memory behind the list.
- **Last** is `upper - 1`. That's safer than a second loop written the other way round.
- **Count** is `upper - lower`, without walking over the equal values. The same subtraction answers "how many openings between minute 5 and minute 30?": `lower(a, 31) - lower(a, 5)` for whole minutes.
- **Insert at**: at `lower` the new value goes before its equals, at `upper` behind them. The second keeps the order in which equal ones arrived. Finding the place takes 20 looks in a million values, but making room there moves half a million of them on average.

Many textbooks return as soon as `a[mid] == x`. For 1,000 different values that takes 8.99 looks on average instead of 9.98, so it saves one. It needs two comparisons per step, and with equal values it returns any of them.

**Tested against a walk.** Every variant on this page was compared with a plain walk. For Python that's the program `step3.py`: it builds all sorted lists of length 0 to 8 from the values 2, 4, 6 ... 16, also with equal values, asks for every x from 1 to 17, and stops with an error at the first difference. That covers each value, each gap and both ends:

```text
$ python3 step3.py
12,870 lists, 218,790 questions, no difference
```

<a id="va-09"></a>
## `VA-09` Library Functions
<!-- Variants |  | What Python, Java, C, C++, Go and JavaScript return when nothing is found -->
In your own program you'll mostly call a function that exists. Each language says "not found" in another way, and they're easy to mix up. (C answers with a **pointer**: the address in memory at which the value lies. `NULL` is the address that means "nowhere".) Here's what they really return for the door's list, for 23 (there), 24 (not there), 1 (before the first) and 99 (behind the last):

```text
$ python3 libs.py
list [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
Python bisect_left    {23: 5, 24: 6, 1: 0, 99: 10}
Java Arrays.binarySearch  {23: 5, 24: -7, 1: -1, 99: -11}
8 in [2, 5, 8, 8, 8, 12]: Java 2
C bsearch  {23: address of a[5], 24: NULL, 1: NULL, 99: NULL}
8 in [2, 5, 8, 8, 8, 12]: C on this Mac 3
C++ std::lower_bound  {23: 5, 24: 6, 1: 0, 99: 10}
JavaScript indexOf / findIndex (both walk)   {23: 5 / 5, 24: -1 / 6, 1: -1 / 0, 99: -1 / -1}
8 in [2, 5, 8, 8, 8, 12]: Python left 2 right 5
```

| Call | Found | Not found | Equal values |
|---|---|---|---|
| Python `bisect_left(a, x)` | the position | the position where it would go. **You have to compare yourself** | the first. `bisect_right` gives the place behind the last |
| Java `Arrays.binarySearch(a, x)` | the position | `-(place) - 1`, always negative | any of them, "no guarantee which one" |
| C `bsearch(&x, a, n, size, cmp)` | a pointer to the value | `NULL`. The place where it would go is lost | any of them |
| C++ `std::lower_bound(a, a + n, x)` | a pointer to the first value ≥ x | the same: where it would go, `a + n` behind the last. **Compare yourself** | the first |
| Go `sort.Search(n, yes)` (from its manual, not run here) | the first position with a yes | `n`, not -1 | the first, if you ask `>= x` |
| JavaScript `a.indexOf(x)` | the position | `-1` | the first. It **walks**, there's no binary search for arrays in the language |

- **Why Java subtracts one more.** 24 would go to position 6, so Java returns -7. Without the extra 1, a value that belongs at position 0 would return -0, which is 0, and that means "found at 0". To get the place back: `-r - 1`, here 7 - 1 = 6.
- **Wrong tests that look right.** In Java `r > 0` misses a value at position 0, and `r != -1` takes -7 for a hit. Only `r >= 0` means found. In Python, `if bisect_left(a, x):` says nothing about whether x is there.
- **Equal values in Java and C.** Java found the 8 at position 2 and C the one at position 3. Neither is promised: with another length it can be another one. If you need the first, write `lower` yourself.
- **C's `cmp`** is a function that you write. It gets the addresses of two values and returns a number below 0 if the first comes first, 0 if they're equal, above 0 otherwise. The popular short form `return a - b;` is wrong for large values of different signs: 2,000,000,000 minus -2,000,000,000 is 4,000,000,000, and that doesn't fit into an `int`. Usually -294,967,296 comes out, so the larger one counts as the smaller. `(a > b) - (a < b)` is safe.
- **Python's `key=`** (since 3.10) is a function that takes out of each entry what's compared, such as the minute of an opening. It's applied to the entries of the list, but not to the x that you pass.

- **Go's `sort.Search`** is the function of this page. It gets no list at all, only a length and a yes/no question.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[18]](#r18)

<a id="va-10"></a>
## `VA-10` Search over Answers
<!-- Variants |  | The smallest van that's enough, without any list -->
Ludmila delivers twelve orders a day, always in the order of the streets, and the driver may make at most four trips. **What's the smallest van that's enough?** There's no list to search in. But there's a strip: a van for 20 kg is too small, one for 21 kg is too small, and from some size on every van is enough. A larger van never needs more trips. One change, so it can be halved.

![Steps that go down from left to right: the number of trips against the size of the van, 9 trips at 20 kg, 1 trip at 130 kg. The line for four trips is crossed at 35 kg. Seven dots mark the vans that were asked](./figures/van.svg)

*Figure 13: Nobody computes the whole staircase. Seven dots are enough to find the first van that makes it in four trips. Computed by build/step4.py.*

```python
# No list at all: search among the possible answers.
from step1 import first_yes

orders = [12, 7, 15, 9, 20, 6, 11, 8, 14, 10, 5, 13]    # kg, in the order of the streets
asked = []

def trips(van):                        # load until the next order doesn't fit
    n, load = 1, 0
    for kg in orders:
        if load + kg > van:
            n, load = n + 1, 0
        load += kg
    return n

def enough(van):
    asked.append(van)
    return trips(van) <= 4

if __name__ == "__main__":
    lo, hi = max(orders) - 1, sum(orders)      # 19 kg can't carry the 20, 130 kg carries all at once
    best = first_yes(lo, hi, enough)
    print("asked", *asked)
    print(f"smallest van: {best} kg, {trips(best)} trips. With {best - 1} kg: {trips(best - 1)} trips")
    assert best == next(v for v in range(lo + 1, hi + 1) if trips(v) <= 4)       # the walk agrees

    n = 2_000_000
    root = first_yes(0, n, lambda r: r * r > n) - 1
    print(f"whole square root of {n:,}: {root:,}, because {root}² = {root**2:,} and {root + 1}² = {(root + 1)**2:,}")
```

```text
$ python3 step4.py
asked 74 46 32 39 35 33 34
smallest van: 35 kg, 4 trips. With 34 kg: 5 trips
whole square root of 2,000,000: 1,414, because 1414² = 1,999,396 and 1415² = 2,002,225
```

- **The fingers start on something known.** A van for 19 kg can't carry the order of 20 kg, so it's a sure no. A van for 130 kg takes everything at once, so it's a sure yes. Between them are 111 possible answers, hence 7 looks at most.
- **The question may be expensive.** Here each look loads the whole van in the head, 12 orders. In real work a look can be an hour of load test or a build of the whole program. Then 7 instead of 111 decides whether it's done at all.
- **Look for the strip in the task.** "The smallest ... that's enough" and "the largest ... that still fits" nearly always hide one: the smallest number of servers, the largest batch that still fits into memory, the lowest price at which nobody loses money.
- **Prove the one change, don't hope for it.** Trips never increase with the size of the van if the driver loads in a fixed order until the next order doesn't fit. A load test, however, isn't a clean yes or no: the same number of servers passes at noon and fails at five past. Repeat such a look before you move a finger.

The last line of the output does the same with whole numbers: the largest r with r² ≤ 2,000,000 is a square root without any square root.

<a id="va-11"></a>
## `VA-11` When to Sort First
<!-- Variants |  | Walk, sort or hash table, with the number of questions that decides it -->
Binary search is cheap for each question and expensive before the first one, because somebody has to sort. If you look for one thing once, walk. And if you only want to know whether x is there, a third way needs no order at all: a **hash table** calculates from the value the place where it must lie, and looks there. Python's `set` is one. Here are all three on a Mac with an M1 Max, whose details stand at the start of Level 3:

```text
$ python3 pybench.py
Python 3.15.3, ns for one question, fastest of 7 rounds, one half of the values is in the list
     keys   x in list    bisect  x in set
        4          66       103        45
        8          95       115        45
       16         158       127        45
       32         272       140        45
       64         497       152        45
      128         950       164        45
    1,000       6,966       206        53
   10,000      73,047       276        56
1,000,000   7,050,364       533        58
1,000,000 unsorted numbers: sorting 199 ms, building a set 55 ms, one whole walk 9.9 ms
sorting is paid back after 20 whole walks, the set after 6
memory: list 8 MB, set 34 MB, without the numbers themselves
```

![Three curves over the length of the list, for Python. The walk starts lowest but one and rises steeply. It crosses the binary search between 8 and 16 keys. The set stays flat below both](./figures/python.svg)

*Figure 14: In Python the walk loses its lead between 8 and 16 values. The set is below both, at every length measured here. Both axes are logarithmic. Measured by pybench.py.*

The walk over a million values takes 9.9 ms, sorting them takes 199 ms. So sorting pays from about 20 questions on, if each of them had to walk over the whole list. A set pays after 6.

What you ask, and how often the list changes, decides more than any measurement:

- **What only the sorted list can do**: the next larger value, all values from 5 to 30, how many there are, the smallest and the largest. A [hash table](../../hash-based-structures/hash-maps-sets/README.md) has thrown the order away.
- **Memory.** The sorted list is the values and nothing else. For a million numbers the list takes 8 MB and the set 34 MB.
- **When it loses.** Each insertion into a sorted list moves everything behind it. If values come and go all day, use a [search tree](../../trees/binary-search-trees/README.md): each value knows a smaller and a larger one, and a new one is hung on without moving the others. Databases use a wide form of it that asks several hundred ways at each step, the [B-tree](../../../data-storage/index-types/b-tree-indexes/README.md).

You can now use binary search and write it. But why did a version in Java's own library break after nine years, why does the same loop take several times as long on one question as on another, and what does the processor do during a single look?

# Level 3: Under the hood
The same few lines, seen by the processor. Here are the faults that stay hidden for years, the cost of each single look, and three cases in which halving went wrong for others.

The measurements of this level ran on one computer:

| Parameter | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max, 64 GB, Apple clang with `-O2` | set |
| Clock | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | measured |
| Memory | cache line (the smallest piece that memory hands over) 128 bytes = 16 keys, L1 cache for data (the fast memory in the core) 128 KiB, L2 cache (shared by some cores) 12 MiB, page 16 KiB | read from the system |
| Keys | 8 bytes each, sorted, with gaps. One half of the questions asks for a key that's there | set |
| Runs | 131,072 random questions, fastest of 9 rounds in three passes, in which the variants take turns. Each question waits for the answer before it | set |

Take the ratios from here, not the nanoseconds: with a faster clock all times in the caches shrink. Other programs were running on the same Mac, so compare numbers only within one table, and take a gap of less than a third for a tie.

<a id="lo-12"></a>
## `LO-12` One Search in Slow Motion
<!-- The Loop | Where it goes wrong | What lo and hi do for 23, which is there, and for 24, which isn't -->
The door's list again: 2, 5, 8, 12, 16, 23, 38, 56, 72, 91. The fingers start on the fences, -1 and 10. These are Ludmila's moves, with ten values instead of 480 pictures.

![Animation. The list with a fence on each side. lo starts at -1, hi at 10. The looks go to position 4 with 16, to position 7 with 56 and to position 5 with 23. At the end lo is on 4 and hi on 5](./figures/slow23.svg)

*Figure 15: Searching for 23. Three looks, then the fingers touch, and hi is on it.*

The third look saw a 23, and the loop didn't say "found". It only noted a yes. A separate comparison at the end tells a hit from a miss, and that's why the same loop can also search for a value that isn't there:

![Animation. The same list, searching for 24. The looks go to positions 4, 7, 5 and 6. At the end lo is on 5 with 23 and hi on 6 with 38](./figures/slow24.svg)

*Figure 16: Searching for 24. The third look at 23 is now a no, so a fourth one is needed. hi ends on 38, the place where 24 would go.*

| Search | Look | lo, hi before | mid | Value | Large enough? | lo, hi after | Still possible |
|---:|---:|---|---:|---:|---|---|---:|
| 23 | 1 | -1, 10 | 4 | 16 | no | 4, 10 | 6 |
| 23 | 2 | 4, 10 | 7 | 56 | yes | 4, 7 | 3 |
| 23 | 3 | 4, 7 | 5 | 23 | yes | 4, 5 | 1 |
| 24 | 1 | -1, 10 | 4 | 16 | no | 4, 10 | 6 |
| 24 | 2 | 4, 10 | 7 | 56 | yes | 4, 7 | 3 |
| 24 | 3 | 4, 7 | 5 | 23 | no | 5, 7 | 2 |
| 24 | 4 | 5, 7 | 6 | 38 | yes | 5, 6 | 1 |

Eleven answers are possible (0 to 10), so 3 or 4 looks: ⌊log₂ 11⌋ and ⌈log₂ 11⌉. On the Mac, in C, the whole film takes a few billionths of a second:

```text
$ python3 film.py
23: 3 looks, position 5, 2.9 ns, 1.0 ns per look
24: 4 looks, position 6, 3.3 ns, 0.8 ns per look
```

That's the best case: ten values in the nearest memory, and the same question a million times in a row. What a look costs with new questions and large lists comes further down.

<a id="lo-13"></a>
## `LO-13` Midpoint Overflow
<!-- The Loop |  | Why the middle of two large numbers came out negative -->
Take the number of the left finger, add the number of the right one, halve. On paper that can't go wrong. In a computer an `int` has 32 bits, and the largest number in it is 2,147,483,647. One more, and the number jumps to the other end, to -2,147,483,648.

![A line with all numbers that fit into 32 bits. low and high lie at about plus 1.1 billion. Their sum leaves the line on the right and comes in again on the left. Half of it is a negative middle](./figures/wrap.svg)

*Figure 17: Both fingers are on valid positions, only their sum doesn't fit. Computed with the values of the sixth look below.*

Here's the loop as it stood in Java's library until 2006, with a real array of 1,100,000,000 bytes. All bytes are 0, only the last one is 1, and the program looks for the 1:

```text
$ python3 overflow.py
(low + high) / 2
look 1  low 0  high 1099999999  mid 549999999
look 2  low 550000000  high 1099999999  mid 824999999
look 3  low 825000000  high 1099999999  mid 962499999
look 4  low 962500000  high 1099999999  mid 1031249999
look 5  low 1031250000  high 1099999999  mid 1065624999
look 6  low 1065625000  high 1099999999  mid -1064671148
java.lang.ArrayIndexOutOfBoundsException: Index -1064671148 out of bounds for length 1100000000
(low + high) >>> 1, the same up to look 5
look 6  low 1065625000  high 1099999999  mid 1082812499
look 7  low 1082812500  high 1099999999  mid 1091406249
found at 1099999999

low          00111111 10000100 00100101 10101000   1,065,625,000
high         01000001 10010000 10101010 11111111   1,099,999,999
sum          10000001 00010100 11010000 10100111   2,165,624,999 without a sign, -2,129,342,297 as an int
sum / 2      11000000 10001010 01101000 01010100  -1,064,671,148
sum >>> 1    01000000 10001010 01101000 01010011   1,082,812,499
```

Five looks go well, because `low` is still small. Before the sixth, `low` is 1,065,625,000, and the sum needs the 32nd bit. In a number with a sign that bit means "minus". The last two rows show the same 32 bits halved in two ways: `/ 2` keeps the sign, `>>> 1` moves all bits one place to the right and puts a 0 in front. The number is positive again and right.

- **From which length?** With two positions below n the largest sum is 2(n - 1). It fits as long as n ≤ 2³⁰ = 1,073,741,824. An array has to be longer than that, and the search has to reach its far end. On all shorter arrays the faulty loop is right, and no test will tell. (Bloch's post says "2³⁰ or greater". With exactly 2³⁰ elements the largest sum is 2³¹ - 2, which still fits.)
- **The cures.** `lo + (hi - lo) / 2` never makes a sum that's larger than `hi`. The division has to drop the rest: `/` does that for whole numbers in Java and C, in Python it's `//`, in JavaScript `Math.floor`. `(lo + hi) >>> 1` works in Java. In C use `size_t` for positions, which has 64 bits on today's computers. But it has no -1: `hi = mid - 1` at position 0 becomes a huge number. Take the half-open form with it, the second one in the next topic. In C an overflow of `int` isn't even a wrong number: the standard doesn't define what happens.
- **Who's safe?** Python's numbers grow as they need to. Its fast version of `bisect` is written in C, and there a comment next to the middle explains why the sum is computed without a sign. JavaScript calculates with decimals: the sum fits, but `(4 + 5) / 2` is 4.5, and `a[4.5]` is `undefined`. It needs `Math.floor`.

Sources: [[4]](#r4)[[5]](#r5)[[6]](#r6)

<a id="lo-14"></a>
## `LO-14` Endless Loops & Loop Forms
<!-- The Loop |  | Two elements left, and the one step that changes nothing -->
Quim's second try looked at picture 286 forever. Programs do the same, and nearly always when two elements are left: the middle of 286 and 287 is 286, and if the rule says "left finger to the middle", nothing has moved.

You'll meet three right forms of the loop in books and libraries. Each has its own promise, and its lines belong together:

| Form | Start | Goes on while | On yes | On no | Answer | What the fingers promise |
|---|---|---|---|---|---|---|
| **Two fingers** (this page) | -1, n | `hi - lo > 1` | `hi = mid` | `lo = mid` | `hi` | lo is a no, hi is a yes |
| **Half-open** (Python's `bisect`) | 0, n | `lo < hi` | `hi = mid` | `lo = mid + 1` | `lo` | all before lo are no, hi and all behind it are yes |
| **Closed** | 0, n - 1 | `lo <= hi` | `hi = mid - 1` | `lo = mid + 1` | `lo` | all before lo are no, all behind hi are yes |

Java's library starts like the closed form and has a third branch: if `a[mid]` equals x, it returns at once. That's why it gives any of the equal values. Without this branch the closed form gives the first.

The faults come from mixing. The program tries the three forms, a fourth that looks for the last no, and three mixtures, on every strip of length 0 to 8:

```text
$ python3 forms.py
45 strips                      right  wrong  endless
two fingers                         45      0        0
half-open                           45      0        0
closed                              45      0        0
last no, rounded up                 45      0        0
last no, rounded down               18      2       25
closed start, half-open steps       37      8        0
half-open start, closed yes         31     14        0
```

- **"Last no"** moves `lo = mid` and stops at `lo == hi`. Then the middle must be rounded **up**, `(lo + hi + 1) // 2`. LevelDB's search for the last key below the target has exactly this `+ 1`. [[10]](#r10) Rounded down it hangs as soon as the last two are left and the lower one is a no. (Two of its answers are wrong instead: there `mid` is -1, and Python reads position -1 as the last value of the list.)
- **`hi = n - 1` with half-open steps** never returns `n`. So it's wrong in the 8 strips without any yes, one for each length from 1 to 8. A test in which the value always exists misses that.
- **`hi = mid - 1` in the half-open form** is Quim's first try: it throws away a yes that may have been the first.

**Decimals never touch.** Between two decimal numbers there's always another one, but not in a computer: near 1,414 the neighbors are 2.3 · 10⁻¹³ apart. Whoever halves until the gap is below 10⁻¹⁵ waits forever:

```text
$ python3 rootfloat.py
until the gap is below 1e-15: 10,000 steps and not finished, gap 2.27e-13
until nothing lies between:   63 steps, 1414.2135623730949 and 1414.213562373095
```

The rule of the two fingers works here too: stop when nothing lies between them any more, that is, when the computed middle equals one of the two. Or do a fixed number of steps.

<a id="lo-15"></a>
## `LO-15` Sorted by Another Rule
<!-- The Loop |  | Why a search misses values that are in the list -->
A list can be perfectly sorted and still be wrong for your question. What counts is that the **same rule** sorted it and searches it. The most common case fits into one line of JavaScript: `sort()` without a rule of its own turns the values into text first, and in a text "12" comes before "2", because 1 comes before 2.

![Above, the list sorted as numbers, where the question at least 8 changes once. Below, the list sorted as text: 12, 16, 2, 23, 38, 5, 56, 72, 8, 91, where the answer changes four times. The search ends on 12](./figures/order.svg)

*Figure 18: The same ten values. In the lower order the answer changes four times. The search ends on 12, where the first yes stands, and 12 isn't the 8 that it was asked for.*

```text
$ python3 order.py
JavaScript's sort() without a rule: [12, 16, 2, 23, 38, 5, 56, 72, 8, 91]
the walk that finds the fault:  16 stands before 2, position 1
searched as numbers, found:     [12, 16, 23, 38, 56, 72, 91]
searched as numbers, missed:    [2, 5, 8]
sorted as in a dictionary:      ['apple pie', 'éclair', 'eggnog', 'fudge', 'muffin', 'scone', 'tart', 'Zopf']
the walk that finds the fault:  'éclair' stands before 'eggnog', position 1
searched by character codes, missed: ['éclair', 'eggnog', 'fudge', 'Zopf']
```

Seven values of ten are found. That's what makes this fault expensive: it isn't a crash, and a test with 91 passes. Which ones are missed even depends on the form of the loop, because each form looks at other places. Letters do the same. In a dictionary "éclair" stands under e. By its number in the character table it stands behind z, and "Zopf" with its capital letter stands before everything in lower case. Three more are missed besides "éclair" itself, because the search met "éclair" on its way and turned off in the wrong direction, or because they stand at the wrong end themselves.

- **Where it happens**: a list sorted by the database and searched in the program, text numbers ("10" < "9"), upper and lower case, a file sorted on another computer, a comparison that was changed later while the sorted data stayed.
- **What helps**: one function that makes the sort key, used for sorting **and** for searching. In JavaScript `sort((a, b) => a - b)` for numbers.
- **How to find it**: one walk that compares each value with its neighbor, `a[i] <= a[i + 1]`, by the rule of the search. In the output it names the place at once: 16 before 2, "éclair" before "eggnog". It costs n - 1 comparisons, so do it when the data is loaded, not before every search.

Sources: [[7]](#r7)

<a id="lo-16"></a>
## `LO-16` More Than One Change
<!-- The Loop |  | What the search still promises when the cake comes back -->
In the second night the cake was away twice. Here are Ludmila's looks, and then the same night with the repair at every possible time:

```text
$ python3 break_it.py
looks 240 120 180 210 225 232 228 230 229
the search says 230 | gone for good since 380
a repair of 20 pictures, at each of 359 places: 39 wrong answers, 11%
a look every 20 pictures from the end, then halving: 19 wrong answers
```

- **What still holds.** lo is a no and hi is a yes, whatever lies between. So the search always ends on a real change from no to yes. It just doesn't say which one. `git bisect` has the same limit: it finds a commit where the test turned bad, not surely the one that broke it for good.
- **Why it's so treacherous.** Only 39 of 359 repairs lead to the wrong picture, those that hide the look at 240 or the one at 360. The other 320 times the result is right, and nobody notices that the method wasn't allowed.
- **A cure, with its price.** Ludmila was lucky that Quim could tell her about 2:10. Without him she needs a rule: walk from the end in steps of 20 pictures until the cake is there, then halve inside the last step. That's at most 24 + 5 looks. It fails in 19 cases, exactly where the cake was back for less than 20 pictures before it went for good. Without knowing how long a stretch lasts at least, only walking back from the end picture by picture is sure, here about 100 looks.

**A look can also lie.** A test that fails now and then, although nothing was changed, is called [**flaky**](../../../engineering-craft/test-strategy/flaky-tests/README.md). Say 5 % of all looks give the wrong answer. One wrong answer is enough, because the right place is then thrown away. In a list of 1,023 values ten looks all have to be right: 0.95¹⁰ = 60 %.

```text
$ python3 flaky.py
                     right   wrong  stopped   right by formula
one run per look     60.4%  39.6%    0.0%   59.9%
two runs, must agree 35.9%   1.0%   63.1%   35.8%
majority of three    93.0%   7.0%    0.0%   93.0%
```

Asking twice and stopping at a disagreement doesn't make the search succeed more often. It **detects** the lie: only one search in a hundred still points at something innocent. To get through, take the majority of three. A look is then wrong in 0.7 % of all cases (3 · 0.05² · 0.95 + 0.05³), and ten looks are right in 93 %. Both cures assume that the runs don't influence each other. If the test fails for a whole hour because a server is down, three runs in a row agree and are all wrong.

<a id="pr-17"></a>
## `PR-17` Cost per Look
<!-- On the Processor | Cheap and expensive looks | Which of the 25 looks cost the most, and why the last ones are cheap again -->
For Ludmila every picture takes two seconds. For the processor the value either lies close by, in a cache, or far away in the main memory. We stopped the search in 32 million keys after 1, 2, 3 ... looks and measured how the time grows:

![A curve of the time since the start against the number of looks. It's flat up to look 11, rises steeply between look 12 and look 21, and then stays almost level](./figures/perlook.svg)

*Figure 19: The first looks are cheap, the ones in the middle are expensive, the last four are cheap again. From run to run single dots scatter by some dozen ns. Measured by bench.c, 32,000,000 keys, 256 MB.*

```text
$ python3 bench.py
...
looks  1 to  7 together   27.3 ns
looks  8 to 11 together   32.0 ns
looks 12 to 16 together  175.1 ns
looks 17 to 20 together  614.2 ns
looks 21 to 24 together  105.3 ns
```

The counting below is certain, and the sizes of the caches come from the system. That the caches bend the curve is the likely reason: no control run here switched them off.

- **The first looks always go to the same places.** Every search starts in the same middle. The second look has 2 possible places, the third 4. The first ten looks together have 1,023, and with 128 bytes for each that's 128 KiB, just what the L1 cache holds. So these places can stay there from search to search.
- **Then the places no longer fit.** The eleventh look alone needs another 128 KiB, the twelfth 256 KiB, and the curve turns upwards. The 17th look has 65,536 possible places, 8 MiB of cache lines, and with the looks before it 16 MiB. That no longer fits into the L2 cache of 12 MiB. The values come from farther away. The processor's list of memory pages, the [TLB](../../../operating-systems-virtualization/memory-management/page-tables-the-tlb/README.md), has room for 3,072 pages here, and 256 MB are 15,625.
- **The last four looks are neighbors.** 16 keys lie on one cache line. When 16 are left, they lie on one line or on two neighbors, so at most two more trips to memory follow, for four looks. Together they took 105.3 ns, the four before them 614.2 ns.

The answers to "how many looks?" and "how long?" are therefore two different things. A thousand times more keys, from 32,000 to 32 million, need only 10 more looks, 25 instead of 15. From 1,000 to 1,000,000 keys the looks double, from 10 to 20, and the time without a branch grows from 41.8 to 157.9 ns.

**A round length is a bad length.** The first version of this measurement took powers of two, and it was slower. A control run compared the lengths side by side. With 1,048,576 keys, exactly 2²⁰, a search without a branch takes 249.6 ns, with 1,000,000 it's 181.3. With 33,554,432 keys (2²⁵) it's 1315.6 ns, with 32,000,000 941.2.

With a power of two the distances of the first looks are powers of two as well. A cache puts each address into a small group of places that depends on some bits of the address, and these addresses agree in just those bits. They push each other out, although the rest of the cache is empty. Khuong and Morin avoid such lengths in their measurements for this reason.

Sources: [[8]](#r8)

<a id="pr-18"></a>
## `PR-18` Branch Mispredictions & Branchless Search
<!-- On the Processor |  | Why the same loop is several times faster on a question that it knows -->
A processor starts on the next instructions before the last ones are done. At an `if` it has to **guess** where the program goes on. In most loops it guesses right almost always. In a binary search every look is a coin toss, since both halves are equally likely. Each wrong guess throws away the work that was started.

The control run shows how much that is. 1,000 keys all lie in the L1 cache, so memory plays no part. With random questions the loop with a branch needs 54.0 ns. If the same question comes again and again, the processor learns the way through the loop, and it takes 9.4 ns. For the loop without a branch it makes little difference, 41.7 against 41.8 ns: it works off all its steps, one after the other.

**Without a branch.** The comparison becomes a number, 0 or 1, and the number decides how far the finger moves:

```c
// No branch on the data: the comparison becomes a number, and the number moves the finger.
static int branchless(const u64 *a, size_t n, u64 x) {
    const u64 *p = a;
    while (n > 1) {
        size_t half = n / 2;
        p = p[half - 1] < x ? p + half : p;
        n -= half;
    }
    return *p == x;                            // needs n >= 1
}
```

Here's what `cc -O2` makes for the Mac's processor out of the textbook loop, written as people write it, with `if` and `else`:

```text
$ python3 loops.py
...
the textbook loop, left to the compiler
   0  lsr x10, x9, #1
   4  add x11, x0, x8, lsl #3
   8  ldr x11, [x11, x10, lsl #3]
   c  add x12, x10, #0x1
  10  sub x9, x9, x12
  14  cmp x11, x2
  18  csel x9, x9, x10, lo
  1c  csinc x10, xzr, x10, hs
  20  add x8, x10, x8
  24  cbnz x9, to 0
```

`csel` (conditional select) takes one of two values without any jump. So the compiler has removed the branch without being asked. The only jump left is `cbnz` at the end, back to the start of the loop, and that one is easy to guess. To measure a loop **with** a branch we had to stop it from doing that. Then a `b.hs` stands in the middle, a jump that depends on the comparison (`python3 loops.py` prints both). Another compiler, or a small change in the loop, decides otherwise. So look at the machine code before you explain a measurement with "branches".

![Four curves for 4 to 250 keys. The walk starts lowest and rises fastest, the two halving loops rise slowly, the loop without a branch below the one with a branch, the hash table is flat](./figures/small.svg)

*Figure 20: Up to 32 keys the walk wins, at 64 and 100 keys it's level with the search without a branch, and at 250 it takes twice as long. Measured by bench.c.*

**With large arrays the order turns round.** Up to 512 KB of keys the loop without a branch was ahead in every row, by a tenth to a third. At 2 and 8 MB the two are about level, and from 32 MB on, more than the L2 cache holds, the one with a branch wins. For 32 million keys it takes 602.1 ns, the one without 929.5 ns. Khuong and Morin give the reason: the guess isn't only a risk. While the value is still on its way from memory, the processor already fetches the next one for the half that it guessed, and every second guess is right. The loop without a branch has to wait for each value before it knows the next address.

If that's the reason, a loop without a branch should catch up when it fetches ahead by itself. So we gave it two hints per look, one for each key that may come next. For 32 million keys (another run, only a few variants taking turns) that's 551.1 ns, against 941.2 without the hints and 591.9 with a branch. So neither version is "the fast one": measure with your lengths.

Sources: [[8]](#r8)[[9]](#r9)

<a id="pr-19"></a>
## `PR-19` Eytzinger Layout
<!-- On the Processor |  | The same keys in the order in which they're looked at -->
If the first looks always go to the same places, why not put these places next to each other? Put the middle first, then the two middles of the halves, then the four middles of the quarters. This order is called the **Eytzinger layout**, after Michael Eytzinger, whose book on Europe's noble families from 1590 is credited with this numbering of ancestors: person k has the parents 2k and 2k + 1.

![Fifteen keys, twice. Above, sorted: the looks for 23 jump from 56 to 12 to 23 to 16. Below, in the order of the looks: 56, 12, 97, 5, 23, 91, 110, 2, 8, 16 and so on. The same looks go from left to right](./figures/eytzinger.svg)

*Figure 21: Same keys, same looks, another order. Position k is followed by 2k for "yes" and 2k + 1 for "no".*

```c
// The same keys in the order of the looks: b[1] is the middle, b[2] and b[3] are the next two middles.
static int eytzinger(const u64 *b, size_t n, u64 x) {
    size_t k = 1;
    while (k <= n) {
        __builtin_prefetch(b + 16 * k);        // four looks ahead: 16 neighbors on one line of 128 bytes
        k = 2 * k + (b[k] < x);
    }
    k >>= __builtin_ffsll(~k);                 // back to the last yes
    return k > 0 && b[k] == x;
}
```

- **The next step is a calculation**: `2 * k`, plus 1 if the key is too small. No branch.
- **It fetches ahead.** Four looks later the search stands on one of 16 neighbors, 16k to 16k + 15. They share one cache line, so a single hint to the memory (`__builtin_prefetch`) covers all of them. That's only true if `b` itself begins on a cache line. In C ask for it with `posix_memalign` or `aligned_alloc`, because `malloc` doesn't promise it. In the sorted order the 16 places would be on 16 lines.
- **The way back.** The digits of k in binary are the answers on the way. The last line removes the trailing "no" answers and the last yes, and then k is where the last yes was seen.

![Four curves for 1,000 to 32 million keys. The loop without a branch rises highest, the one with a branch less, the Eytzinger layout stays below both, the hash table lowest](./figures/large.svg)

*Figure 22: From 32 MB on the curves part. The vertical line marks 12 MiB of keys. The hash table needs more memory: 16 bytes or more per key here. Measured by bench.c.*

For 32 million keys the layout takes 342.8 ns. The price: the array is no longer sorted. The next larger key isn't the neighbor, ranges need more work, and an insertion means building it again. It suits lists that are built once and asked very often. Khuong and Morin tried it on many processors and found it usually the fastest for large arrays, against what earlier work had said.

Sources: [[8]](#r8)

<a id="pr-20"></a>
## `PR-20` Walk, Search or Hash Table
<!-- On the Processor |  | All five searches from 4 keys to 32 million, on one Mac -->
Ludmila wins against Quim on 480 pictures. On ten pictures he'd have been just as quick. Where's the border for a processor?

```text
$ python3 bench.py
Apple M1 Max, macOS 27.3, Apple clang version 21.0.0 (clang-2100.1.1.101), -O2
energy saving mode on
fastest clock seen 2.4 GHz, one cycle 0.41 ns

ns for one search, fastest of 9 rounds with 131072 questions
     keys        size    walk  branch  no branch  eytzinger    hash
        4        32 B     7.5    11.2        9.0       14.9    10.4
        8        64 B     9.1    15.9       13.1       16.0    10.4
       16       128 B    11.3    20.6       17.2       18.3     9.3
       32       256 B    15.3    25.4       21.2       21.1    11.0
       64       512 B    23.2    30.1       25.4       24.2    11.5
      100       800 B    31.9    32.6       29.4       27.8    10.3
      250        2 KB    65.3    40.3       33.5       30.4    11.9
     1000        8 KB   219.5    53.8       41.8       37.2    11.7
     4000       32 KB       -    63.1       49.9       43.7    11.7
    16000      128 KB       -    73.6       59.6       51.3    15.6
    64000      512 KB       -    94.9       85.6       68.1    18.5
   250000        2 MB       -   113.5      109.4       92.0    29.6
  1000000        8 MB       -   155.7      157.9      146.1    90.8
  4000000       32 MB       -   272.0      404.0      230.3   130.1
 16000000      128 MB       -   483.8      749.4      303.4   143.2
 32000000      256 MB       -   602.1      929.5      342.8   145.4

...
```

- **Up to 32 keys a sorted array is better walked than halved**, and up to about 100 it makes no difference. The walk reads keys that lie next to each other, always in the same direction. Its only guess that goes wrong is the last one. The storage engine LevelDB halves and then walks too, for another reason: it stores most keys only as the difference from the one before. Every 16th key is complete, so it halves over those and walks the rest. [[10]](#r10)[[11]](#r11)
- **For "is x there?" the hash table wins from 32 keys on**, at every length. Below that it's level with the walk. It needs one or two places instead of 25. This table is half full at most and has a very cheap hash. With long texts as keys the hash itself costs time, because it reads all of the text.
- **The sorted array wins where order counts**: the next larger key, a range, the first and the last. And where memory is short, because it stores nothing but the keys.
- **Between 1 MB and 256 MB** the time of all the halving searches grows much faster than the number of looks: most of it is waiting for memory.

Before the measurement, `python3 bench.py check` compared all its searches with the walk, on 12,870 small lists and 218,790 questions as in the Python version, and found no difference.

One thing this table can't show: each search waited for the one before. A program that has a thousand questions at once can let them overlap, and then the versions without branches gain.

<a id="rc-21"></a>
## `RC-21` The JDK's Search (2006)
<!-- Real Cases | Java | Nine years in one of the most used libraries, and even the cure had a fault -->
**What people saw.** A program that used `java.util.Arrays.binarySearch` died with an `ArrayIndexOutOfBoundsException`. The bug report, number 5045582, has the title "(coll) binarySearch() fails for size larger than 1<<30". 1 << 30 is 2³⁰, about a billion. It was filed on May 11, 2004 and closed as fixed for JDK 6 on April 29, 2006.

**What happened inside.** The line `int mid = (low + high) / 2;` ran over the end of 32 bits, as in the output above. Joshua Bloch, who had written the method, told the story himself on June 2, 2006. The fault had lain in wait "for nine years or so". And it wasn't only his: the version in Jon Bentley's book *Programming Pearls* had the same line. Bentley had proved it correct and tested it. Neither could help here, as we read it: a proof that takes the sum for an ordinary number misses the fault, and only an array of more than a billion entries shows it.

**The cause** is one line, and one silent assumption: that a sum of two valid positions is a valid number.

**What was changed.** `(low + high) >>> 1`. In Java 26 the line still stands like this. Java's test for the bug comes with a remark that a proper test "requires too much memory", so by default it runs with small arrays. The number for the real one goes on the command line.

**The cure had a fault too.** For C, the post first advised to add the two signed numbers and only then halve them without a sign. A reader from Nokia pointed out that the C standard doesn't define the sum of two signed numbers that overflows. The post was corrected on February 17, 2008: first take away the signs, then add.

**In the bakery**: the strip had grown so long that the two numbers under Ludmila's fingers, added up, no longer fitted on her slip of paper.

Sources: [[4]](#r4)[[5]](#r5)[[12]](#r12)[[13]](#r13)

<a id="rc-22"></a>
## `RC-22` TripAdvisor's Index (2014)
<!-- Real Cases | PostgreSQL | Fifty million rows on one plan, none on the other -->
**What people saw.** TripAdvisor moved a large internal database to new machines. The new pair first ran as a live copy of the old server (a streaming replica) and then took over. Right after that, some small indexes behaved strangely. The team blamed the takeover, built these indexes again and went on. Some time later an important query chose another way through the data. Matthew Kelly, who wrote the report, reduced it to a join of two tables over a single column: **50 million rows** with one method, **0 rows** with the other, the merge join.

**What happened inside.** A merge join walks through two sorted indexes side by side, and it relies on their order. The index had been sorted on the old server and copied byte by byte. PostgreSQL doesn't compare texts itself. It asks the C library of the operating system, glibc, with the function `strcoll`. Two versions of glibc gave two answers to the same question, whether `Ｍ` (a wide M, U+FF2D) or `ஐ` (a Tamil letter, U+0B90) comes first:

| Machine | glibc | Answer of `strcoll` |
|---|---|---:|
| Old server, CentOS 5.8 | 2.5 | 0, "equal" |
| New server, CentOS 6.4 | 2.12 | -1, "comes before" |

**The cause**: sorted by one rule, read by another. One pair in the wrong place near the beginning of the index was enough, and everything behind it was missing from the result. Had it stood at 85 %, says the report, they'd probably never have noticed.

![Two columns of names. In the left one, copied from the old server, a wide M stands before Ana, Ben and Cleo. In the right one, sorted by the new rule, it stands behind them. The merge goes past Ana, Ben and Cleo on the right while it waits for the M, and finds one pair instead of four](./figures/merge.svg)

*Figure 23: How one wrong place hides the rest. The rows and their places are invented, the mechanism is that of the report: whoever merges two lists never goes back.*

**What was changed.** Building the index again repaired it. How to prevent it was still being discussed inside the company when the report was written. What they decided isn't in it.

**It isn't only merge joins.** PostgreSQL's own wiki warns that with a changed order a query can miss rows that are there, and that duplicates can get into a unique index, because a search in the index turns off in the wrong direction. It names glibc 2.28 from August 1, 2018 as the version with a major change of the order. After such an update of the system, text indexes have to be rebuilt (`REINDEX`). The extension `amcheck` tests with `bt_index_check` whether an index is still in order by today's rule.

**In the bakery**: somebody else had hung up the strip, and in their country the calendar runs differently.

Sources: [[14]](#r14)[[15]](#r15)[[16]](#r16)

<a id="rc-23"></a>
## `RC-23` Go's Bisect Tool & Flaky Tests (2024)
<!-- Real Cases | Debugging | A search that pointed at a perfectly innocent loop -->
Halving finds bad cards as well as numbers. In 1983 Jon Bentley told how Roy Weil searched for one bad card in a deck of about a thousand. It couldn't be recognized by sight. The program had to run with a part of the cards, and each run took several minutes. Weil needed ten runs: 2¹⁰ = 1,024.

![A stack of several hundred punched cards, held by a rubber band. A red line drawn across the upper edge shows whether the cards are in order](./figures/card-deck.jpg)

*Figure 24: A program on punched cards, from about 1969. Look at the red line across the top edge: if a card is in the wrong place, the line is broken. It's a check of the order for the eye. Photo: ArnoldReinhold, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Punched_card_program_deck.agr.jpg). Scaled down.*

The Go team built a tool on this idea. When a change in the compiler makes a test fail, `bisect` switches the change on for one half of the program's places and off for the other, and halves until it knows the place.

**What people saw.** While the team was debugging failures from a new meaning of loop variables, the tool pointed at a loop in a cryptography package. The loop was trivial and completely correct. "At first, we were very scared", writes Russ Cox: if the change mattered there, something would have to be very wrong in the compiler.

**What happened inside.** The compiler was fine. The test was flaky: it failed at random. So the answers moved the fingers at random, and the search ended somewhere, on innocent code.

**The cause**: a question that doesn't always give the same answer at the same place.

**What was changed.** `bisect` got the option `-count=N`. It runs every trial N times and stops if the runs don't agree. The default is 2, so that every search has at least a small check. For a test that used to pass always and now fails half the time, Cox makes each look five runs, and only five passes count as a pass. He adds that flaky tests remain an area that needs more work.

**In the bakery**: the camera had a loose cable, and on some pictures the cake was missing although it stood in the window.

Sources: [[17]](#r17)

# Build your own
Six small files, Python 3.9 or later, no packages. You've seen the first two and the fourth in Level 2. Put them all into one folder, run them, and then try to break them.

<a id="by-24"></a>
## `BY-24` Build & Break
<!-- Build Your Own | Seven lines and their proof | One function, four uses, a test that would have caught Quim -->
The order is `step1.py` (the strip of the first night), `step2.py` (a sorted list), `step3.py` (the test), `step4.py` (no list any more), `broken.py` (Quim's two rules) and `break_it.py` (the second night). Each runs with `python3` and its name.

Steps 1, 2 and 4 stand complete in Level 2. Step 3 is the one that you should copy into your own projects. It compares with something that's too simple to be wrong:

```python
# Every variant against a plain walk, on all small lists.
from itertools import combinations_with_replacement
from step1 import first_yes
from step2 import contains, count, first, last, lower, upper

def walk(a, yes):                      # too simple to be wrong
    for i in range(len(a)):
        if yes(a[i]):
            return i
    return len(a)

lists = questions = 0
for n in range(9):                                                   # lengths 0 to 8
    for a in combinations_with_replacement(range(2, 18, 2), n):      # sorted, with equal values
        lists += 1
        for x in range(1, 18):                                       # each value, each gap, both ends
            questions += 1
            low, high = walk(a, lambda v: v >= x), walk(a, lambda v: v > x)
            there = x in a
            assert lower(a, x) == low and upper(a, x) == high
            assert contains(a, x) == there
            assert first(a, x) == (a.index(x) if there else None)
            assert last(a, x) == (n - 1 - a[::-1].index(x) if there else None)
            assert count(a, x) == a.count(x)
print(f"{lists:,} lists, {questions:,} questions, no difference")
```

Why only up to length 8? All faults of the loop on this page show themselves on lists of length 0, 1 or 2 already: the empty list, the missing value, the two last elements. The one exception is the overflow. No small list finds it, so think about the size of your numbers.

**Break it.** `python3 broken.py` puts Quim's two rules in the place of `first_yes` and lets the same test look for the shortest list that shows the fault. It needs no patience and no idea of where the fault is. These are the two rules, the test around them is the one of step 3 ([broken.py](./build/broken.py)):

```python
def rule_1(lo, hi, yes):                 # the right finger goes next to the picture
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if yes(mid): hi = mid - 1
        else: lo = mid
    return hi

def rule_2(lo, hi, yes):                 # stop only when both fingers are on one position
    for _ in range(100):
        if lo == hi: return hi
        mid = (lo + hi) // 2
        if mid >= 0 and yes(mid): hi = mid
        else: lo = mid
    return "no end"
```

```text
$ python3 broken.py
rule_1     list [2], x = 1: -1 instead of 0
rule_2     list [], x = 1: no end instead of 0
first_yes  no fault found
```

An empty list is enough for the second rule, and one value for the first. The third line is the function of this page.

Then let the cake come back. [break_it.py](./build/break_it.py) is the program of the second night, whose output stands in Level 3. This is its careful search:

```python
def careful(strip, step=20):                            # one look every 20 pictures, from the end
    p = 480
    while p > 0 and strip[p]:
        p -= step
    return first_yes(p, p + step, strip.__getitem__)
```

The program takes another length for the repair. With 40 pictures the halving is wrong more often. The careful search isn't, because only the time **after** the repair matters to it:

```text
$ python3 break_it.py 40
...
a repair of 40 pictures, at each of 339 places: 59 wrong answers, 17%
a look every 20 pictures from the end, then halving: 19 wrong answers
```

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | From paper to a strip without an end -->
**1. On paper.** A sorted list has 5,000 values. How many looks does a search need at most? And how many if you may ask the same list twice, once with `>= x` and once with `> x`, to count the equal values?

<details><summary>Answer</summary>

2¹² = 4,096 is too little for the 5,001 possible answers, 2¹³ = 8,192 is enough: 13 looks. Counting takes two searches, at most 26. That's better than walking from the first equal value to the last as soon as there are more than a few of them.

</details>

**2. The neighbor below.** Write `at_most(a, x)`: the largest value that isn't above x, or `None`. (At which minute did the door last open before minute 24?)

<details><summary>Answer</summary>

It stands one position before the first value that's too large. If that's position -1, there's none. The test compares with a walk.

```python
# Exercise 2: the last value that is at most x.
from step1 import first_yes

def at_most(a, x):
    i = first_yes(-1, len(a), lambda i: a[i] > x) - 1    # one before the first that's too large
    return a[i] if i >= 0 else None

doors = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print({x: at_most(doors, x) for x in (1, 2, 24, 99)})
for x in range(100):
    assert at_most(doors, x) == max((v for v in doors if v <= x), default=None)
```

```text
$ python3 ex2.py
{1: None, 2: 2, 24: 23, 99: 91}
```

</details>

**3. A strip without an end.** The camera is still running, and nobody knows the last picture. Find the first yes without a right finger, with few looks also when the answer is near the start.

<details><summary>Answer</summary>

Look for a yes first, and double the distance each time. The last no and the first yes are then the two fingers. For an answer at position p that's about 2 · log₂ p looks: once for the doubling and once for the halving. It's called **exponential search** or galloping. It loses against the normal search if you know the end, and wins if the answer is probably near the start.

```python
# Exercise 3: nobody knows where the strip ends.
from step1 import first_yes

def first_yes_without_end(yes):
    lo, hi = -1, 0
    while not yes(hi):                   # 0, 1, 3, 7, 15 ...: the distance doubles
        lo, hi = hi, 2 * hi + 1
    return first_yes(lo, hi, yes)

for answer in (0, 1, 5, 287, 1_000_000):
    looks = []
    assert first_yes_without_end(lambda p: looks.append(p) or p >= answer) == answer
    print(f"answer {answer:9,}: {len(looks):2} looks")
```

```text
$ python3 ex3.py
answer         0:  1 looks
answer         1:  2 looks
answer         5:  6 looks
answer       287: 18 looks
answer 1,000,000: 40 looks
```

It never ends if there's no yes at all. Real code needs a limit.

</details>

You need only the six files of the table for this. The other programs in the folder print the tables of Levels 2 and 3: `looks.py`, `libs.py`, `quim.py`, `forms.py`, `flaky.py`, `rootfloat.py`, `order.py`, `overflow.py`, `loops.py`, `pybench.py` and `bench.py`.

# Reference
For looking something up: the errors that sound right, the words, and the sources.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that sound right -->
| What people say | What's true |
|---|---|
| "It only works on sorted lists." | It needs a question whose answer changes once. Vans, versions and square roots have no list. |
| "Sorted is sorted." | The search has to compare by the same rule that sorted the list. Text, capital letters and languages differ. |
| "If nothing is found, I get -1." | Only from JavaScript's `indexOf`. Python gives a place, Java a negative number that contains the place, C gives `NULL`. |
| "It finds the first of equal values." | `bisect_left` and `lower_bound` do. Java's and C's functions promise nothing. |
| "Return as soon as it's equal, that's faster." | It saves one look of ten for 1,000 values, costs a second comparison in each, and gives any of the equal ones. |
| "The library is tested, so the middle can't be wrong." | Java's was, for nine years. The arrays were too short to show it. |
| "O(log n) always beats O(n)." | Not for a few dozen values, and not for a single question to an unsorted list. |
| "Without a branch it's always faster." | Up to 512 KB it was, on this Mac. From 32 MB on the version with the branch won. |
| "If the result looks right, the method was right." | In the second night 320 of 359 repairs led to the right picture by luck. |

<a id="rf-27"></a>
## `RF-27` Glossary
<!-- Reference |  | The words of this page in one line each -->
| Word | Meaning |
|---|---|
| **Branch misprediction** | The processor guessed the wrong way at an `if` and throws work away |
| **Branchless** | The comparison becomes a number that's calculated with, no jump |
| **Eytzinger layout** | The keys in the order of the looks: k, then 2k or 2k + 1 |
| **Exponential search** | Doubling the distance until the first yes, then halving |
| **Flaky test** | A test that gives different answers without a change |
| **Half-open** | A range that contains its start and not its end |
| **`lower`, `upper`** | First position with a value ≥ x, first with a value > x |
| **Monotone** | Changing in one direction only: no, no, yes, yes |
| **Overflow** | A result that doesn't fit into the bits of its number |
| **Predicate** | A function that answers yes or no |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Python 3.15 documentation, "bisect, Array bisection algorithm" [link](https://docs.python.org/3.15/library/bisect.html) | `read` |
| <a id="r2"></a>2 | Java SE 26 API, class `java.util.Arrays` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/Arrays.html) | `read` |
| <a id="r3"></a>3 | The Open Group, POSIX.1-2024, `bsearch()` [link](https://pubs.opengroup.org/onlinepubs/9799919799/functions/bsearch.html) | `read` |
| <a id="r4"></a>4 | Joshua Bloch, "Nearly All Binary Searches and Mergesorts are Broken", Google Research, June 2, 2006, updated 2008 [link](https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/) | `read` |
| <a id="r5"></a>5 | OpenJDK 26, `Arrays.java`, method `binarySearch0` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26%2B35/src/java.base/share/classes/java/util/Arrays.java) | `read` |
| <a id="r6"></a>6 | CPython 3.15.0, `_bisectmodule.c` [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Modules/_bisectmodule.c) | `read` |
| <a id="r7"></a>7 | MDN, `Array.prototype.sort()` [link](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort) | `read` |
| <a id="r8"></a>8 | Khuong, Morin, "Array Layouts for Comparison-Based Searching", arXiv 1509.05053, version of March 2017 [link](https://arxiv.org/abs/1509.05053) | `read` |
| <a id="r9"></a>9 | Sergey Slotin, "Binary Search", Algorithms for Modern Hardware [link](https://en.algorithmica.org/hpc/data-structures/binary-search/) | `read` |
| <a id="r10"></a>10 | LevelDB 1.23, `table/block.cc` [link](https://raw.githubusercontent.com/google/leveldb/1.23/table/block.cc) | `read` |
| <a id="r11"></a>11 | LevelDB 1.23, `options.h`, `block_restart_interval` [link](https://raw.githubusercontent.com/google/leveldb/1.23/include/leveldb/options.h) | `read` |
| <a id="r12"></a>12 | JDK bug 5045582, "(coll) binarySearch() fails for size larger than 1<<30" [link](https://bugs.java.com/bugdatabase/view_bug?bug_id=5045582) | `read` |
| <a id="r13"></a>13 | OpenJDK 26, test `Big.java` for bug 5045582 [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26%2B35/test/jdk/java/util/Arrays/Big.java) | `read` |
| <a id="r14"></a>14 | Matthew Kelly, "The dangers of streaming across versions of glibc: A cautionary tale", pgsql-general, August 6, 2014 [link](https://www.postgresql.org/message-id/BA6132ED-1F6B-4A0B-AC22-81278F5AB81E%40tripadvisor.com) | `read` |
| <a id="r15"></a>15 | PostgreSQL wiki, "Locale data changes" [link](https://wiki.postgresql.org/wiki/Locale_data_changes) | `read` |
| <a id="r16"></a>16 | PostgreSQL 17 documentation, "amcheck" [link](https://www.postgresql.org/docs/17/amcheck.html) | `read` |
| <a id="r17"></a>17 | Russ Cox, "Hash-Based Bisect Debugging in Compilers and Runtimes", July 18, 2024 [link](https://research.swtch.com/bisect) | `read` |
| <a id="r18"></a>18 | Go documentation, package `sort`, function `Search` [link](https://pkg.go.dev/sort) | `read` |
