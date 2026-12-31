<!-- HP-04.01 | deep | L -->
# Big O, Omega & Theta
`HP-04.01` [Data Structures & Algorithms](../../README.md) › Complexity › Asymptotic Analysis · about 64 minutes

Big O says how the work of a program grows when its data grows. It's the first question about every algorithm, because a program that's quick with a hundred names can need hours with a million. After this page you can read the growth from code, measure it with a clock, state it exactly with O, Omega and Theta, and say when the slower-looking choice is the right one.

**Needs**: nothing. Level 2 expects that you know variables, functions and loops. **Leads to**: [Best, Average & Worst Case](../best-average-worst-case/README.md), [Amortized Analysis](../amortized-analysis/README.md), [Hash Maps & Sets](../../hash-based-structures/hash-maps-sets/README.md), [Cache-Friendly Layouts](../../optimization/cache-friendly-layouts/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Wedding Jobs</a></td><td>Why one job stays easy at 1,000 guests and another takes two months</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Small Weddings & Large Ones</a></td><td>Why the job that loses at 100 guests can win at 10</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Guests to Data</a></td><td>The same question about programs, its six words, and where you met it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Growth -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Growth</h3>
    <h8>From a loop to O(n²)</h8></td>
    <td nowrap><code>GR-04</code></td><td><a href="#gr-04">Step Counting</a></td><td>How to count the steps of a loop, and what you may drop afterwards</td></tr>
    <tr><td nowrap><code>GR-05</code></td><td><a href="#gr-05">Growth Classes</a></td><td>The eight kinds of growth, their names, and what each does to a second</td></tr>
    <tr><td nowrap><code>GR-06</code></td><td><a href="#gr-06">Logarithms</a></td><td>Where log n comes from, and why it's nearly a constant</td></tr>
    <!-- Cost from Code -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cost from Code</h3>
    <h8>Reading it line by line</h8></td>
    <td nowrap><code>CR-07</code></td><td><a href="#cr-07">Loops</a></td><td>Five rules that turn code into a class</td></tr>
    <tr><td nowrap><code>CR-08</code></td><td><a href="#cr-08">Hidden Loops</a></td><td>The lines that look like one step and are a loop</td></tr>
    <tr><td nowrap><code>CR-09</code></td><td><a href="#cr-09">Two Variables</a></td><td>Why n · m and n + m need both letters</td></tr>
    <!-- Choosing -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Choosing</h3>
    <h8>Which one to take</h8></td>
    <td nowrap><code>CH-10</code></td><td><a href="#ch-10">Time & Space of Three Finders</a></td><td>Three ways to find a double, their time and their memory</td></tr>
    <tr><td nowrap><code>CH-11</code></td><td><a href="#ch-11">Doubling Test</a></td><td>How to guess the class of a function that you can't read</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 26 minutes</td></tr>
    <!-- Steps -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Steps</h3>
    <h8>One list, three counters</h8></td>
    <td nowrap><code>SM-12</code></td><td><a href="#sm-12">Three Finders in Slow Motion</a></td><td>Eight names, one double, and why the fewest steps aren't always the shortest time</td></tr>
    <!-- Bounds -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Bounds</h3>
    <h8>O, Omega, Theta</h8></td>
    <td nowrap><code>BO-13</code></td><td><a href="#bo-13">Upper, Lower & Tight Bounds</a></td><td>Three promises with two constants, c and n₀, worked out for one wedding day</td></tr>
    <tr><td nowrap><code>BO-14</code></td><td><a href="#bo-14">Bounds & Cases</a></td><td>Why O doesn't mean worst case, and Omega doesn't mean best case</td></tr>
    <tr><td nowrap><code>BO-15</code></td><td><a href="#bo-15">Order of Growth</a></td><td>What the equals sign means, which rules hold, and which growth wins in the end</td></tr>
    <tr><td nowrap><code>BO-16</code></td><td><a href="#bo-16">Lower Bounds of Problems</a></td><td>Why no sort by comparing beats n log n, and how a machine from 1949 gets around it</td></tr>
    <!-- Constants -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Constants</h3>
    <h8>When the slower class wins</h8></td>
    <td nowrap><code>CF-17</code></td><td><a href="#cf-17">Insertion Sort Cutoff</a></td><td>Where a quadratic sort beats merge sort, measured, and what real libraries do with it</td></tr>
    <tr><td nowrap><code>CF-18</code></td><td><a href="#cf-18">Memory & Processors</a></td><td>Two things that counting steps leaves out: where the data lies, and how many work</td></tr>
    <tr><td nowrap><code>CF-19</code></td><td><a href="#cf-19">Long Numbers</a></td><td>When a single multiplication isn't a single step, and which class lies between n and n²</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Growth in production</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">GTA Online, 2021</a></td><td>Two hidden loops that cost players four of six minutes</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Python's Digit Limit, 2022</a></td><td>Why int() refuses 4,301 digits since a security update</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Multiplication in n log n</a></td><td>The best class ever proved for multiplying, and why no computer uses it</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From a counter to a verdict</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Growth Meter in Four Steps</a></td><td>Count, time, judge, repair</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Fooling the Meter</a></td><td>A small n, a lucky list and a sort that likes order</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Four exercises with answers, from reading to proving</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Looking things up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">Common Mistakes</a></td><td>What people get wrong, and what's right</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Glossary</a></td><td>Every term and symbol of the page in one line</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Three weddings, with 10, 100 and 1,000 guests. No computer needed.

<a id="id-01"></a>
## `ID-01` Wedding Jobs
<!-- The Idea | A scene | Why one job stays easy at 1,000 guests and another takes two months -->
A family celebrates three weddings in one year. Ten guests come to the first, a hundred to the second, and a thousand to the third, because the whole town is invited. The jobs of the day are the same each time. Which of them get out of hand?

![A round table at a wedding with candles, flowers, empty glasses and a small paper bag at each place](./figures/wedding-table.jpg)

*Figure 1: Every guest needs a chair, a plate and a glass. That's work that grows with the guests, but it's the harmless kind. Photo: Ossewa, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Wedding_table_SA1.jpg). Scaled down.*

- **Ring the bell for dinner.** Once, however many come.
- **Find Aunt Zelda in the seating plan.** The plan is sorted by name, so nobody reads it from the top. You look at the name in the middle: Zelda comes after it, so the first half is out. Then the middle of the rest, and so on. That takes at most 4 looks for 10 guests, 7 for 100, and 10 for 1,000.
- **Set the plates.** Benno, the waiter, needs 20 seconds for each guest: about 3 minutes, half an hour, five and a half hours.
- **Photograph every pair.** The parents want a picture of each guest with each other guest. Iskra, the photographer, needs 10 seconds per picture. For 10 guests that's 45 pictures, and she's done in 8 minutes.

![Three pictures. With 10 guests Iskra takes 45 pictures in 8 minutes and is pleased. With 100 guests she counts 4,950 pictures, which take 14 hours. With 1,000 guests there are 499,500 pictures, 58 days without a break](./figures/photographer.svg)

*Figure 2: Ten times the guests, a hundred times the pictures. Iskra didn't become slower. Her job grows faster than the party.*

Why so many? Each of the 100 guests stands next to 99 others. That's 100 × 99 = 9,900, and because Mei with Karim is the same picture as Karim with Mei, half of it: 4,950.

One job is worse still. Two families don't get along, and somebody suggests for the first row of chairs: "Let's try every order until no enemies sit side by side." For 10 people in a row there are 3,628,800 orders. One try a second would take 42 days. For 20 people there are more than two billion billion orders, and nobody will ever try them all.

So the useful question isn't "How long does the job take?" The answer depends on the day, the waiter and the camera. The useful question is: **"What happens when twice as many guests come?"**

| Job | Twice the guests means | 100 guests | 200 guests |
|---|---|---:|---:|
| Ring the bell | the same work | 1 time | 1 time |
| Find Aunt Zelda | one look more | 7 looks | 8 looks |
| Set the plates | twice the work | 100 plates | 200 plates |
| Photograph every pair | four times the work | 4,950 pictures | 19,900 pictures |
| Try every order | hopeless | | |

What can Iskra do for the third wedding? Work faster? With a camera twice as fast she'd still need 29 days. She has to change the job. She takes only the pairs within each table of ten. That's 45 pictures per table, and with 100 tables 4,500 pictures: twelve and a half hours. It isn't the same album, since guests from different tables aren't in a picture together. But it's a job that a few photographers can do in a day, and when twice as many guests come, it's twice the work and not four times.

![Left, 100 dots in a circle with a line from each to each, so dense that it's a colored disk. Right, ten small circles of ten dots, each with the lines inside only. Below them: 4,950 pictures and 450 for 100 guests, 499,500 and 4,500 for 1,000](./figures/tables.svg)

*Figure 3: Pairs within the tables only. The number of tables grows with the guests, the work per table stays the same. Computed by `growth.py wedding`.*

<a id="id-02"></a>
## `ID-02` Small Weddings & Large Ones
<!-- The Idea |  | Why the job that loses at 100 guests can win at 10 -->
Now a second lesson, which is forgotten more often than the first. Iskra gets a camera that needs only 1 second per picture. Benno still needs 20 seconds per plate. Who is done first?

![Two curves over the number of guests, a straight line for the plates and a bending curve for the pictures. They cross at 41 guests and 820 seconds. Left of it the pictures are quicker, right of it the plates](./figures/tie.svg)

*Figure 4: Up to 40 guests the pictures of all pairs are done sooner than the plates. At 41 both take 820 seconds, and from there on the pictures lose by more and more. Computed by `growth.py wedding`.*

- **At 10 guests** Iskra needs 45 seconds and Benno 200. The job with the bad growth wins, because each of its steps is short.
- **At 41 guests** it's a tie: 820 pictures at 1 second, 41 plates at 20 seconds.
- **At 1,000 guests** Benno needs five and a half hours, and Iskra nearly six days.

A faster camera moves the point where the two cross. It doesn't remove it. **With many guests the growth decides, with few guests the time per step.** Both sentences are needed, and much of this page is about knowing which one applies.

<a id="id-03"></a>
## `ID-03` From Guests to Data
<!-- The Idea |  | The same question about programs, its six words, and where you met it -->
A computer has the same jobs with names in place of guests. Find a contact: that's Aunt Zelda in the seating plan. Print a label for each customer: that's plates. Check whether somebody is on the guest list twice, by comparing each name with each other name: that's Iskra with her pairs.

A computer is fast. If one comparison takes a billionth of a second, a thousand names are compared, each with each, in half a thousandth of a second. Nobody notices. A million names take more than eight minutes. The program is still the same, and it's still correct. It just met a bigger wedding.

And there's a better way, at the wedding as well as in the computer. Take a card for each guest and a box with 366 compartments, one for each day of the year. Karim's card goes into the compartment of his birthday, March 14. If he's on the list a second time, the second card comes to the same compartment and meets the first one there. So each card is compared only with the few in its own compartment. For 1,000 guests that's 1,000 cards to put away and about 1,400 comparisons, because only one pair in 366 shares a birthday: 499,500 / 366. One thing is still missing. With 2,000 guests each compartment holds twice as many cards, and there are twice as many cards to compare, so it's four times the comparisons, about 5,500. The box has to grow with the guests. With as many compartments as cards, twice the guests are twice the work and no more.

![A row of eight compartments, March 11 to 18. Cards of Mei, Karim and Zelda lie in three of them. A second card with the name Karim comes down to March 14, where the first one lies](./figures/box.svg)

*Figure 5: The rule "your birthday is your compartment" brings equal cards together. Nobody has to look into the other compartments. Computed by `growth.py wedding`, if the birthdays are spread evenly over the year.*

| Word | At the wedding | In plain words |
|---|---|---|
| **Algorithm** | the way a job is done | A recipe of exact steps that solves a task. |
| **n** | the number of guests | How much data there is: names in a list, letters in a text. |
| **Step** | one look, one plate, one picture | A small piece of work that takes about the same time each time. |
| **Growth** | the same, one look more, twice, four times | What happens to the number of steps when n gets larger. |
| **Constant** | 20 seconds per plate, 1 second per picture | The time of a single step. It doesn't change when more guests come. |
| **Big O** | "pictures grow like guests times guests" | The short way to write the growth and leave out the constant: O(n²), read "oh of n squared". |

- **Where the picture stops being true.** Benno's plates all take the same time. A computer keeps its data in millions of numbered places, its memory, and fetches what it needs like a waiter from the kitchen. What it has just used still stands on the table and comes at once. What has to be fetched can take a hundred times as long. And two photographers can share the pictures. That halves the time, but the growth stays: with twice the guests, each of them has four times the work again.
- **Where you've met it.** Your phone finds one contact among thousands before you've finished typing. An app that was quick when you got it opens slower each year, as your messages pile up. That can have many reasons, and one of them is a job that grows faster than your data.

**In one breath**: Don't ask how long a job takes. Ask what happens to the work when twice as many guests come: it stays the same, takes one step more, doubles, grows to four times as much, or gets hopeless. For large amounts that growth decides, for small ones the time of a single step does, and Big O is the short way to write down the growth.

How do you see in a program which kind of growth it has, before a million names arrive?

# Level 2: How it works
The weddings have moved to the web. A site lets couples upload their guest lists and sends the invitations. Most lists have 100 names. Then a company invites its 1,000,000 customers to an anniversary.

```mermaid
flowchart LR
    A["Couple or company<br/>uploads a list"] --> B["The site reads<br/>n names"]
    B --> C{"Is anybody on<br/>the list twice?"}
    C --> D{"Who wants<br/>no mail?"}
    D --> E["One invitation<br/>per guest"]
    F["No-mail list,<br/>m names"] --> D
```

*Figure 6: The way of a guest list through the site. Each box has its own growth.*

1. The site reads the list, name by name: Benno's plates, twice the names are twice the work.
2. It looks for guests who are on the list twice: Iskra's pairs, or the box with compartments. This step is the example of the whole page.
3. It looks up each guest in a second list, of people who want no mail.
4. It sends an invitation to everybody who's left: plates again.

The words for this level:

- **Input**: the data that a function gets, here a list of names. **n** is its length.
- **Running time**: the number of steps that a function makes for an input of length n, written T(n). Sometimes it's the seconds on a real machine, and then the text says so.
- **Set**: a collection that answers "is this name in it?" without going through all its names. It's the box with the compartments. The set calculates the compartment from the name itself, and it moves to a bigger box before the old one is crowded. So it looks at one name, or at a few, however many there are. [Hash Maps & Sets](../../hash-based-structures/hash-maps-sets/README.md) shows how.
- **Exponent**: the small raised number. In n² it's 2, and it says how often n is multiplied with itself.
- **ms, µs, ns**: a thousandth, a millionth and a billionth of a second.

## Reference guest list
| Symbol or value | Means | Here | Origin |
|---|---|---:|---|
| n | names on the list | 8, 1,000 or 1,000,000 | set |
| m | length of a second list, if there's one | 1,000 | set |
| T(n) | exact number of steps for n names | see each topic | calc |
| log₂ n | how often n can be halved until 1 is left | 3 for 8, about 10 for 1,000, about 20 for 1,000,000 | calc |
| one step | for tables that turn steps into time | 1 ns | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="gr-04"></a>
## `GR-04` Step Counting
<!-- Growth | From a loop to O(n²) | How to count the steps of a loop, and what you may drop afterwards -->
Before you can talk about growth, you count. Here is Iskra's way as a program: compare each name with each name behind it.

```python
def has_double(names):
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            if names[i] == names[j]:
                return True
    return False
```

Take 8 names, and assume that none is doubled, so that nothing ends early. The first name is compared with 7 others, the second with the 6 behind it, and the last with none.

![A square of 8 by 8 fields. The 28 fields above the diagonal are filled, one row for each name, with 7, 6, 5, 4, 3, 2, 1 and 0 fields](./figures/triangle.svg)

*Figure 7: Each filled field is one comparison. They fill a little less than half of the square, whatever its size.*

T(8) = 7 + 6 + 5 + 4 + 3 + 2 + 1 + 0 = 28 comparisons. For any n it's **T(n) = n(n − 1)/2 = n²/2 − n/2**. Now drop what doesn't matter for the growth, in two moves:

1. **Keep the part that grows fastest.** For n = 1,000 the first part is 500,000 and the second is 500. For n = 1,000,000 the second part is a millionth of the first.
2. **Drop the constant in front.** The ½ doesn't change what happens when n doubles. Neither does the question whether one round of the loop is one step or five.

What's left is n², and engineers write: the function takes **O(n²)** time. You lose something here on purpose. O(n²) no longer says how many seconds. It says that for long lists ten times the names mean about a hundred times the work, on this computer and on every other.

**calc**: n = 1,000 gives 499,500 comparisons, n = 2,000 gives 1,999,000. That's 4.002 times as many. The missing exactness is the n/2 that was dropped.

<a id="gr-05"></a>
## `GR-05` Growth Classes
<!-- Growth |  | The eight kinds of growth, their names, and what each does to a second -->
Nearly every program you meet falls into one of eight classes. Learn the third column by heart, because it's the one that you can see with a clock.

| Class | Name | Twice the names | Typical code | n = 1,000 | n = 1,000,000 |
|---|---|---|---|---:|---:|
| O(1) | constant | the same | read `names[5]` | 1 ns | 1 ns |
| O(log n) | logarithmic | one step more | halve a sorted list until one is left | 10 ns | 20 ns |
| O(n) | linear | × 2 | one loop over all names | 1 µs | 1 ms |
| O(n log n) | "n log n" | a bit more than × 2 | sort | 10 µs | 20 ms |
| O(n²) | quadratic | × 4 | each name with each other | 1 ms | 17 minutes |
| O(n³) | cubic | × 8 | three loops inside each other | 1 s | 32 years |
| O(2ⁿ) | exponential | the time is squared | try each choice of guests | hopeless | hopeless |
| O(n!) | factorial | worse than squared | try each order in a row of chairs | hopeless | hopeless |

**calc**, with 1 ns per step and a constant of 1. The quadratic row is n² = 10¹² steps for a million names, so 1,000 seconds. The comparisons of `has_double` are half of that, a bit over 8 minutes.

![Six lines on axes where each mark is ten times the one before. Constant is flat, log n nearly flat, n and n log n run close together, n² and n³ rise more steeply. A dashed line marks one second](./figures/classes.svg)

*Figure 8: On axes where each mark means ten times more, every power of n is a straight line, and its slope is the exponent. One second is enough for a billion names with a linear algorithm, for about 32,000 with a quadratic one, and for 1,000 with a cubic one. Computed by `growth.py table`, 1 ns per step.*

Two borders in this table matter more than the others:

- **Between n log n and n².** Below it, a million names are a matter of milliseconds. Above it, they're a coffee break or worse. Most repairs in practice move a program across this border.
- **Between n³ and 2ⁿ.** Below it, a faster computer still buys something: with n³, 10 times the names are 1,000 times the steps, so a computer that's 1,000 times faster takes a list that's 10 times as long. Above it, the same computer takes 10 names more, because 2¹⁰ is 1,024. No hardware helps there.

<a id="gr-06"></a>
## `GR-06` Logarithms
<!-- Growth |  | Where log n comes from, and why it's nearly a constant -->
A logarithm answers one question: how often can I halve this until 1 is left? 1,000 names become 500, 250, 125 and so on, and after 9 halvings one is left. Looking at that one too makes 10 looks. That's Aunt Zelda in the seating plan.

![A bar for 1,000 names, below it bars for 500, 250, 125, 62, 31, 15, 7, 3 and 1. Each is half as long as the one above](./figures/halving.svg)

*Figure 9: Ten looks for 1,000 names. A second thousand would add one bar on top, and no more.*

- **Search in sorted data** is the standard case: O(log n). A thousand names need 10 looks, a million 20, a billion 30. [Binary Search](../../algorithm-paradigms/binary-search/README.md) has the code. A database with an index finds one row among a billion as quickly, because an index is a sorted list, as the seating plan is. [B-Tree Indexes](../../../data-storage/index-types/b-tree-indexes/README.md) are the usual way to store it.
- **Doubling** is the same thing backwards. A loop with `j = j * 2` that starts at 1 reaches 1,000 after 10 rounds.
- **n log n** appears when all n names take part in each of log n rounds. [Merge sort](../../sorting-selection/merge-sort/README.md) does that: it sorts halves, and halves of halves, and in each of the 20 rounds for a million names it touches every name once.

The base hardly matters. Log₂ counts halvings, log₁₀ counts how often you can divide by ten. For 1,000,000 that's 19.9 and 6. One division by ten does the work of 3.32 halvings, whatever n is. So the two differ by a constant, and that's dropped. In O(log n) no base is written.

<a id="cr-07"></a>
## `CR-07` Loops
<!-- Cost from Code | Reading it line by line | Five rules that turn code into a class -->
You can read the growth of most functions without running them. Five rules are enough.

| Code | Rule | Steps | Class |
|---|---|---|---|
| `for x in names: a(x)`<br/>`for x in names: b(x)` | One after the other: **add**, and the larger one wins | 2n | O(n) |
| `for x in names:`<br/>`  for y in names: ...` | One inside the other: **multiply** | n · n | O(n²) |
| `for i in range(n):`<br/>`  for j in range(i): ...` | The inner loop gets shorter or longer: **add up the rows**. It's half of the square, and a half is a constant | n(n − 1)/2 | O(n²) |
| `while n > 1: n = n // 2` | The rest is **divided** each time: count the halvings | about log₂ n | O(log n) |
| `for x in names:`<br/>`  for k in range(10): ...` | An inner loop with a **fixed** length is a constant | 10n | O(n) |

The last rule is Iskra's cure with the tables of ten: each guest meets 9 others, however many come. Programs do the same when they compare only customers with the same postcode. It's linear as long as the groups stay small, and it misses doubles in two different groups.

Two traps wait here:

- **Two loops inside each other aren't always n².** What counts is how often the innermost line runs in total. A loop that halves k each time, with an inner loop of k rounds, makes n + n/2 + n/4 + ... rounds, and that's less than 2n. It's linear. Exercise 2 counts it.
- **`if` and `return` can end a loop early.** Then the count depends on the data and not only on n. `has_double` stops after one comparison if the first two names are equal. Say which case you count. Without a word about it, engineers mean the worst one.

<a id="cr-08"></a>
## `CR-08` Hidden Loops
<!-- Cost from Code |  | The lines that look like one step and are a loop -->
The most common mistake isn't a nested loop. It's a single harmless line with a loop inside, called from a loop. Python's `name in names` on a list looks at one name after the other. In a loop over n names that's quadratic, and no second `for` is to be seen.

Each line here was run n times and then 2n times. The last column is what a clock sees when the amount doubles.

```text
$ python3 hidden.py
Python 3.15.3, best of 3
line, done n times               n       ms   2n: ms  ratio
x in list                    5,000    239.5    962.8    4.0
x in set                   100,000      4.8     10.0    2.1
set.add(x), equal hashes     1,000     33.3    133.0    4.0
list.pop(0)                 50,000    246.2   1016.0    4.1
deque.popleft()            100,000      4.3      8.8    2.0
text = part + text          10,000     67.1    269.7    4.0
text += part                10,000      0.6      1.2    2.0
text += part, long text    400,000     56.9    202.4    3.6
the same, old text kept     10,000     67.6    265.7    3.9
"".join(parts)              10,000      0.2      0.5    2.0
```

*Measured on an Apple M1 Max. Of several runs the fastest counts, since whatever else the computer does can only make a run slower. `part` is a line of 64 letters. In the first two rows the number that's looked for is never there, so each search goes to the end.*

- **`x in list`** compares up to n values, **`x in set`** calculates the place. The set took 4.8 ms for 100,000 searches, the list 239.5 ms for 5,000.
- **`list.pop(0)`** takes the first element out and moves all others one place forward. The manual of Python says so and names the cure: a `deque`, a line that's open at both ends. [[1]](#r1)
- **`text = part + text`** copies the whole text each time. The manual warns of "a quadratic runtime cost in the total sequence length" and advises to collect the parts in a list and to `join` them at the end, which copies each part once. [[2]](#r2)
- **`text += part`** should be just as bad, and with 10,000 parts it isn't. CPython, the program that most people mean by "Python", notices that no other variable holds the old text, and tries to make it longer where it is instead of copying it. Don't build on that favor. For a text of 26 MB and more the ratio was 3.6. Nothing is copied there either, but on this Mac (macOS 27.3, Python 3.15) the system keeps one more piece of memory for each growth, and the next growth takes longer the more pieces there are ([Strings](../../linear-structures/strings/README.md#sm-13)). And as soon as a second variable holds the old text, the same line is quadratic at 10,000 parts too.
- **A set** is quick because it calculates a different place for nearly every value. The number that it calculates is called a **hash**. In the row "equal hashes" all values are made to have the same one. Then the set has to compare each new value with all the others, and it's as slow as a list.

Ask of each call in a loop: **does it touch all the data?** Sorting, copying, taking a part of a list (`names[1:]` copies all names but the first), `max`, or asking a database for a row that it can only find by reading all rows. Each of them can turn an innocent loop into n².

Sources: [[1]](#r1)[[2]](#r2)

<a id="cr-09"></a>
## `CR-09` Two Variables
<!-- Cost from Code |  | Why n · m and n + m need both letters -->
The company has a second list: customers who don't want any mail. Before the invitations go out, each of the n = 1,000,000 customers is looked up in the list of m = 1,000 names. How much work is that?

- **With two lists**: n · m = 1,000,000 × 1,000 = 1,000,000,000 comparisons, 1 second at 1 ns each. Write **O(n · m)**. Whoever writes O(n²) here says 1,000 times too much, and whoever writes O(n) hides the second list.
- **With a set**: put the m names in a set, then ask once per customer. That's m + n = 1,001,000 steps, about 1 ms. Write **O(n + m)**.

Why not just O(n), since m is so much smaller? Because next year 900,000 customers may be on the second list. Drop a letter only if you know that it stays small. The same holds for graphs, networks of points and connections: their algorithms take O(V + E), points plus connections, because neither number follows from the other ([Graph Representations](../../graphs/graph-representations/README.md)).

**calc**: if both lists have 1,000,000 names, the first way needs 10¹² comparisons, or 17 minutes, and the second 2,000,000 steps, or 2 ms.

<a id="ch-10"></a>
## `CH-10` Time & Space of Three Finders
<!-- Choosing | Which one to take | Three ways to find a double, their time and their memory -->
There are three natural ways to find a doubled guest. You can compare each pair. You can sort the list first, because then equal names stand next to each other. Or you can walk through the list once and remember each name in a set.

![Three lines on axes where each mark is ten times the one before. Every pair rises steeply and ends at 16,000 names with more than a second. Sort first and the set run nearly side by side up to a million names and stay under a second](./figures/finders.svg)

*Figure 10: Measured with `dup.py`: Python 3.15.3 on an Apple M1 Max, lists without a double, best of 3 runs. The steep line has slope 2, the others about 1.*

| | Every pair | Sort first | Set |
|---|---:|---:|---:|
| Time | O(n²) | O(n log n) | O(n), expected |
| Extra memory (**space**) | O(1) | O(n), for a sorted copy | O(n) |
| 8 names | 1.3 µs | 0.6 µs | 0.7 µs |
| 1,000 names | 10.4 ms | 146.4 µs | 75.5 µs |
| 16,000 names | 3.5 s | 3.3 ms | 1.2 ms |
| 1,024,000 names | 4.0 hours, calculated | 433.1 ms | 123.6 ms |
| Extra memory, 1,000,000 names | nearly none | 12 MB | 50 MB |

- **Space is counted like time**: what has to be stored on top of the input, as n grows. The set remembers every name, so it's O(n). For each name it keeps the calculated number and where the name lies in memory, and it keeps empty places too. The pairs need two counters, however long the list is.
- **Take the set** as a rule. "Expected" means: as long as the calculated numbers spread the names well over the places, and they nearly always do. Level 3 comes back to it.
- **Take the sort** if memory is short, if you need the names in order anyway, or if the list lies sorted already. Then the comparison of neighbors alone is O(n) and needs no extra memory.
- **No memory to spare?** If the list may be reordered, sort it in place. Heapsort does that in O(n log n) with O(1) extra memory.
- **Take every pair** only if the list can be neither changed nor copied, or for a handful of names if it's the shortest code. It's the slowest of the three even at 8 names here, but nobody notices a microsecond.

**calc**: 1,024,000 is 64 times 16,000, and 64² = 4,096. So 3.5 s become 4.0 hours. Nobody ran that.

<a id="ch-11"></a>
## `CH-11` Doubling Test
<!-- Choosing |  | How to guess the class of a function that you can't read -->
Sometimes you can't read the code: it's a library, a database, or 2,000 lines that somebody else wrote. Then ask Level 1's question with a clock. Run it with n and with 2n, and divide the times.

| Time(2n) / Time(n) | Exponent = log₂ of the ratio | Class |
|---:|---:|---|
| about 1 | 0 | O(1) or O(log n) |
| about 2 | 1 | O(n) or O(n log n) |
| about 3 | 1.58 | O(n^1.58), see Level 3 |
| about 4 | 2 | O(n²) |
| about 8 | 3 | O(n³) |
| it doesn't come back | | O(2ⁿ) or worse |

The rows of `dup.py` show how clean that is, and where it isn't:

```text
$ python3 dup.py
Python 3.15.3, best of 3, the three ways take turns
        n  every pair     x  sort first     x       set     x
        8      1.3 µs            0.6 µs          0.7 µs
      500      2.6 ms           67.2 µs         39.0 µs
    1,000     10.4 ms  3.99    146.4 µs  2.18   75.5 µs  1.94
    2,000     51.2 ms  4.93    328.2 µs  2.24  155.1 µs  2.05
    4,000    215.9 ms  4.22    722.1 µs  2.20  296.4 µs  1.91
    8,000    871.0 ms  4.03      1.6 ms  2.17  626.4 µs  2.11
   16,000       3.5 s  4.02      3.3 ms  2.12    1.2 ms  1.94
...
```

The rows up to 1,024,000 are in Figure 10.

- **Every pair** gives values around 4, with one that stands out: 4.93 from 1,000 to 2,000 names. The number of comparisons grows 4.002-fold there, so each comparison must have become slower. The next output looks for the reason.
- **Sort and set** both stay near 2. The clock can't tell O(n) from O(n log n): in theory the ratios at a million are 2 and 2 · 20.9 / 19.9 = 2.1. A larger set also lies in slower memory (Level 3), which can lift the ratio. For the set it was 2.32 from 512,000 to 1,024,000 names.
- **The first doublings lie.** Starting the function costs a fixed time, a clock can't show less than its smallest tick, and other programs disturb. All three hide the growth. Trust times above about a millisecond, and three ratios in a row that agree.
- **The test sees only the data that you give it.** A list with a double at the front ends at once, and the quadratic finder looks constant. Build your own shows it.

What made each comparison slower beyond 1,000 names? Two suspects, each tried alone:

```text
$ python3 jump.py
Python 3.15.3, best of 7, ns per comparison
500 names                             21.0
1,000 names                           20.8
2,000 names                           25.7
4,000 names                           26.9
1,000 names, 4 times as far apart     21.2
1,000 names, indices from 2,000 on    27.3
only counting, j below 1,000           4.5
only counting, j from 2,000 on        11.3
```

Names that lie farther apart in memory change next to nothing. The other suspect did it: the **numbers** i and j. Python 3.15 keeps the whole numbers up to 1,024 ready [[15]](#r15), and each larger one has to be made anew. The last two rows show that for the counting alone. With 1,000 names no index is that large, with 2,000 names most values of j are. The constant went up once, and the class stayed the same. That's why a single ratio proves nothing.

Once you know the class, you can predict. Quadratic, and 1 s today: ten times the data takes 100 s. That's the cheapest load test there is.

You can now read growth and measure it. But O(n²) hid a constant and a whole computer. What exactly does the letter O promise, what do Omega and Theta add, and where does counting steps go wrong on a real machine?

# Level 3: Under the hood
Now exactly: what the three letters promise, what no algorithm can beat, and where a real machine disagrees with the count. The measurements come from one computer.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | measured |
| Memory | cache lines of 128 bytes, L1 data cache 128 KiB per core, L2 cache 12 MiB per group of cores, 64 GB | documented and measured |
| Languages | Python 3.15.3, clang 21 with `-O2` | |
| Each time | the best of several runs in which the compared ways take turns, and no conclusion from a gap of less than a third | |

A **cache** is a small fast memory next to the processor that keeps what was used last. It works in **lines**: whoever asks for one byte gets its 127 neighbors too. [Latency Numbers](../../../system-design/capacity-estimation/latency-numbers/README.md) has the times of all levels.

<a id="sm-12"></a>
## `SM-12` Three Finders in Slow Motion
<!-- Steps | One list, three counters | Eight names, one double, and why the fewest steps aren't always the shortest time -->
Eight guests are on the list, and Karim is on it twice: Mei, Karim, Zelda, Jonas, Priya, Karim, Oskar, Lena. The three finders start at the same moment, and each one makes one comparison or one question per step.

![Animation: three rows with the same eight names. In the first, pairs are compared one after the other and Karim is found after 11 steps. In the second the names move into order, which takes 19 steps, and two more find the neighbors. In the third the set grows by a name per step and finds Karim after 6](./figures/slow.svg)

*Figure 11: One step of each finder at a time. The set is done first, the sort last. Counted by `finders.py`.*

```text
$ python3 finders.py
step  every pair        sort, then neighbors    set
   1  Mei = Karim?      Karim before Mei?       Mei in the set?
   2  Mei = Zelda?      Zelda before Mei?       Karim in the set?
   3  Mei = Jonas?      Jonas before Zelda?     Zelda in the set?
   4  Mei = Priya?      Jonas before Mei?       Jonas in the set?
   5  Mei = Karim?      Jonas before Karim?     Priya in the set?
   6  Mei = Oskar?      Priya before Zelda?     Karim in the set?
   7  Mei = Lena?       Priya before Mei?
   8  Karim = Zelda?    Karim before Zelda?
   9  Karim = Jonas?    Karim before Priya?
  10  Karim = Priya?    Karim before Mei?
  11  Karim = Karim?    Karim before Karim?
  12                    Oskar before Zelda?
  13                    Oskar before Priya?
  14                    Oskar before Mei?
  15                    Lena before Zelda?
  16                    Lena before Priya?
  17                    Lena before Oskar?
  18                    Lena before Mei?
  19                    Lena before Karim?
  20                    Jonas = Karim?
  21                    Karim = Karim?
...
```

- **Every pair** needs 7 comparisons for Mei, all in vain, and finds the second Karim as the 4th partner of the first: 7 + 4 = 11. Without a double it needs all 28.
- **Sort first** spends 19 comparisons on the order. (This is insertion sort, the way most people sort playing cards.) Then Karim stands next to Karim, and two more comparisons find it.
- **The set** asks one question per name. The sixth name is already in it.

So the sort loses this race by far. For 8 names without a double, though, the clock in the table of the three finders says 0.6 µs for the sort, 0.7 for the set and 1.3 for the pairs. **Steps aren't time.** Python's `sorted` runs as compiled C, while each comparison of the pairs passes through the interpreter. This constant decides at 8 names. At 1,000 the growth does: the pairs need 499,500 comparisons. The card player's sort would still need about 250,000, because it's quadratic too. `sorted` merges sorted pieces and gets by with about 8,700 (counted by `growth.py sort`).

<a id="bo-13"></a>
## `BO-13` Upper, Lower & Tight Bounds
<!-- Bounds | O, Omega, Theta | Three promises with two constants, c and n₀, worked out for one wedding day -->
O, Omega and Theta are promises about a function for all n from some size on. The functions here count steps or seconds, so they're never negative. Take one with a bump: at the second wedding a single person does both jobs, all the pictures at 1 second and all the plates at 20 seconds. The day takes **T(n) = n(n − 1)/2 + 20n** seconds. At 10 guests the plates decide, at 1,000 the pictures.

| Letter | Says | Promise in full | Here |
|---|---|---|---|
| **O**(f), "Big O" | grows **at most** like f | there are c > 0 and n₀ so that T(n) ≤ c · f(n) for all n ≥ n₀ | T(n) ≤ 1 · n² for n ≥ 39 |
| **Ω**(f), "Omega" | grows **at least** like f | there are c > 0 and n₀ so that T(n) ≥ c · f(n) for all n ≥ n₀ | T(n) ≥ ½ · n² for n ≥ 1 |
| **Θ**(f), "Theta" | grows **exactly** like f | there are c₁ > 0, c₂ > 0 and n₀ so that c₁ · f(n) ≤ T(n) ≤ c₂ · f(n) for all n ≥ n₀ | ½ · n² ≤ T(n) ≤ 1 · n² for n ≥ 39 |

![Three curves over the number of guests. T(n) starts above n squared, meets it at 39 guests and then stays between half of n squared and n squared](./figures/bounds.svg)

*Figure 12: Up to 38 guests the upper promise is broken, and it doesn't matter: it only holds from n₀ = 39 on. After that T(n) never leaves the band again. Computed by `growth.py bounds`.*

**By hand**, n = 39: 39 · 38 / 2 + 20 · 39 = 741 + 780 = 1,521 = 39². For larger n, T(n) ≤ n² means n²/2 + 19.5n ≤ n², so 19.5n ≤ n²/2, so n ≥ 39. And T(n) ≥ n²/2 holds always, because 19.5n is never negative.

- **c and n₀ are fixed numbers.** You choose them once, and then they hold for every larger n. A "constant" that grows with n isn't one.
- **c absorbs the machine.** A camera twice as slow changes c and not the class. That's the reason why the letters hold on every computer.
- **n₀ absorbs the small cases**, and that's where the danger is. Nothing in the notation says whether n₀ is 39 or a billion. The last real case shows one that's far larger than the number of atoms in the universe.
- **Many pairs of c and n₀ work.** With c = 2 the upper promise holds from n = 13 on. One pair is enough for a proof.

Paul Bachmann used the O in a book on number theory in 1894. Donald Knuth brought Ω and Θ into computer science in 1976, in a letter of a few pages with the definitions above. [[3]](#r3)

Sources: [[3]](#r3)

<a id="bo-14"></a>
## `BO-14` Bounds & Cases
<!-- Bounds |  | Why O doesn't mean worst case, and Omega doesn't mean best case -->
"O is the worst case, Ω the best and Θ the average." You'll hear this in every second interview, and it's wrong. They're two separate questions:

1. **Which case?** Among all inputs of length n, take the worst, the best or the average one. That gives a function, for example "comparisons in the worst case".
2. **Which bound?** Describe this function from above (O), from below (Ω) or from both sides (Θ).

Insertion sort puts each name into the already sorted part to its left, by comparing it with one neighbor after the other. How many comparisons it makes depends on the order in which the names arrive.

| Case | Input | Comparisons | n = 500 | n = 1,000 | Tight bound |
|---|---|---:|---:|---:|---|
| Best | sorted already | n − 1 | 499 | 999 | Θ(n) |
| Average | random order, mean of 20 lists | about n²/4 | 63,302 | 251,167 | Θ(n²) |
| Worst | backwards | n(n − 1)/2 | 124,750 | 499,500 | Θ(n²) |

Counted by `growth.py cases`.

Each row can have all three letters. "The best case is O(n)" is true, and so is "the worst case is Ω(n²)". The second is even the useful one: it says that there are inputs that hurt. And without naming a case: insertion sort is O(n²) and Ω(n), because these two hold for every input. There's no single Θ for all inputs together.

One more word belongs here: **expected**. A lookup in a set takes O(1) expected steps, averaged over the random hash values. In the worst case all names want the same place, and one lookup takes O(n): that's the row "equal hashes" in the output of `hidden.py`. [Hash Maps & Sets](../../hash-based-structures/hash-maps-sets/README.md) tells how attackers used that.

And **amortized** is something else again. When a set or a Python list is full, the next name makes it move everything to a larger place, and that single step costs O(n). But the place grows by a factor each time, so it happens so rarely that n additions cost O(n) together, and O(1) each on average over the whole row. No chance is involved, so it's a promise and not an expectation ([Amortized Analysis](../amortized-analysis/README.md)). [Best, Average & Worst Case](../best-average-worst-case/README.md) is a subject of its own, too.

<a id="bo-15"></a>
## `BO-15` Order of Growth
<!-- Bounds |  | What the equals sign means, which rules hold, and which growth wins in the end -->
"n = O(n²)" is a true sentence, and "O(n²) = n" is nonsense. The equals sign is an old habit. O(n²) is a whole family, all functions that grow at most like n², and "=" means "belongs to". Knuth defended the habit and called it one-way equality. [[3]](#r3)

So a linear algorithm is also O(n²), as somebody with 10 dollars has at most 100. It's true and useless. When engineers say O, they nearly always mean Θ, the tight one. Say Θ if somebody could misunderstand, and give the smallest O that you know.

| Rule | Example | Careful |
|---|---|---|
| Constant factors drop out | 7n = Θ(n) | not in the exponent: 2²ⁿ = 4ⁿ isn't O(2ⁿ) |
| In a sum the fastest wins | n² + 20n = Θ(n²) | only for a fixed number of parts |
| Loops multiply | n rounds of O(log n) = O(n log n) | rounds may differ in cost |
| The base of a logarithm drops out | log₂ n = 3.32 · log₁₀ n | not in an exponent either: 2^(log₂ n) = n, but 2^(log₁₀ n) = n^0.30 |
| Every power of n with an exponent above 0 beats every power of log n | (log₂ n)² = O(√n) | in the end: with c = 1 only from n = 65,536 on |

Two more letters are strict. **o(f)**, "little o", means that T(n)/f(n) goes to 0: n = o(n²), but n² isn't o(n²). **ω(f)** is its mirror image. If O is ≤, then o is <, Ω is ≥, ω is > and Θ is =.

This comparison has one hole. Two numbers can always be compared, two functions can't. A program that takes n steps for odd n and n² for even n is O(n²) and Ω(n), and no Θ with a simple function fits.

**calc**: at n = 65,536 = 2¹⁶ the logarithm is 16, its square is 256, and √65,536 is 256 too. At n = 1,000 the square of the logarithm still leads, 99 against 32.

Sources: [[3]](#r3)

<a id="bo-16"></a>
## `BO-16` Lower Bounds of Problems
<!-- Bounds |  | Why no sort by comparing beats n log n, and how a machine from 1949 gets around it -->
So far a bound belonged to an algorithm. The strongest use of Ω is for a **problem**: no algorithm, also none that somebody will invent tomorrow, can do it with fewer steps on the inputs that are hardest for it.

Sort three names by asking only "does this one come before that one?" There are 3 · 2 · 1 = 6 possible orders, and each answer is yes or no:

```mermaid
flowchart TB
    A{"a before b?"} -->|yes| B{"b before c?"}
    A -->|no| C{"a before c?"}
    B -->|yes| R1["a b c"]
    B -->|no| D{"a before c?"}
    D -->|yes| R2["a c b"]
    D -->|no| R3["c a b"]
    C -->|yes| R4["b a c"]
    C -->|no| E{"b before c?"}
    E -->|yes| R5["b c a"]
    E -->|no| R6["c b a"]
```

*Figure 13: Six orders need six ends. With two questions there are only four, so some lists need a third.*

With k questions a tree has at most 2ᵏ ends, and n names have n! orders. So 2ᵏ ≥ n!, or k ≥ log₂(n!), and that grows like n log n. For 3 names it's 3 questions, for 8 names 16, and for a million 18,488,885 (`growth.py sort`). Merge sort needs at most 18,951,425 comparisons for a million names (**calc**: 20n − 2²⁰ + 1), 2.5 % above this floor. No sort by comparing can promise a million names with more than these 2.5 % saved. That's why **sorting by comparisons is Ω(n log n) in the worst case**. A lucky input can be cheaper: a list that's in order already needs only the n − 1 comparisons that prove it.

A lower bound holds only for the questions that it allows. This machine never compares two cards:

![A gray steel machine as long as a desk, with a card feed on the right and a row of thirteen open pockets along the front](./figures/card-sorter.jpg)

*Figure 14: An IBM 082 card sorter. A brush feels one column of a punched card, and the hole decides the pocket: ten for the digits, two for the rows that mark letters, one for blanks and errors. Photo: Joe Mabel, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:LCM_-_IBM_082_Card_Sorter_01.jpg). Scaled down.*

The operator sorted by the last digit first, stacked the pockets in order, and ran all cards again for the digit before it. For numbers with 6 digits that's 6 runs, however many cards there are. Wikipedia, the only source that could be opened for it, gives the 082 a speed of 650 cards a minute [[4]](#r4). At that speed 10,000 cards took 6 · 10,000 / 650 = 92 minutes, and 20,000 took 185. That's **radix sort**, O(d · n) for d digits. It doesn't break the bound, it asks other questions: "which digit is this?" has ten answers, not two.

The set does the same with doubles. By comparisons alone, finding a double is Ω(n log n) in the worst case as well, if each answer says which of the two names comes first. Whoever may only ask "are these two equal?" even needs all n(n − 1)/2 pairs: any pair left out could be the double. The set calculates a place from the name, and that's no comparison.

Sources: [[4]](#r4)

<a id="cf-17"></a>
## `CF-17` Insertion Sort Cutoff
<!-- Constants | When the slower class wins | Where a quadratic sort beats merge sort, measured, and what real libraries do with it -->
Iskra beat Benno up to 40 guests. The same happens inside every sort function that you use. Insertion sort is Θ(n²) on random data, merge sort Θ(n log n). Here both sort random numbers of 4 bytes, in C:

![Two curves over the length of the list, with unequal steps. Insertion sort is lower on the left and rises more steeply. The curves cross between 64 and 256 numbers](./figures/cutoff.svg)

*Figure 15: The time per list divided by its length, so that the crossing can be seen. Measured with `cross.c` on an Apple M1 Max, best of 9 rounds over about a million numbers.*

```text
$ python3 bench.py cross
    n insertion ns     merge ns  merge, cut 16  compares i  compares m
    8         63.1        136.7           61.3        19.3        15.7
   16        159.9        323.4          156.8        72.7        45.7
   32        397.6        735.8          407.3       276.0       121.5
   64       1060.0       1646.9          993.4      1067.8       305.0
   96       1975.7       2669.4         1670.9      2369.3       514.4
  128       3174.3       3668.3         2363.9      4187.4       736.1
  192       6430.0       5894.2         3881.2      9349.8      1218.8
  256      10884.3       8099.4         5451.7     16588.2      1726.2
  512      40776.9      17632.8        12399.9     65955.6      3962.4
clearly faster, by a third or more: insertion sort up to n = 96, merge sort from n = 256 on
merge sort of 4,096 numbers, short pieces go to insertion sort:
pieces up to   1:    176 us
pieces up to   8:    137 us
pieces up to  16:    134 us
pieces up to  32:    132 us
pieces up to  64:    137 us
pieces up to 128:    156 us
```

- **The crossing.** Only a gap of a third or more counts here, since smaller ones can come from the run and not from the sort. Insertion sort won up to n = 96, merge sort from n = 256 on. The crossing lies between them, and this measurement can't say where.
- **Not because of fewer comparisons.** At 128 numbers insertion sort makes about 4,190 of them and merge sort 736. But a step of insertion sort is one comparison and one move to the place next door. Merge sort also has function calls and copies to pay for.
- **The mix wins in the end.** Up to 32 numbers it's about as fast as insertion sort, and at 256 it clearly beats both. Real sorts do the same: they split large lists and hand short pieces to insertion sort. The last lines ask how short. Without any border the sort takes about a third longer than with a border of 16 or 32. From 8 to 64 the times lie too close together to name a best one. Real libraries chose borders in this range or close to it:

| Library | Hands to insertion sort | |
|---|---|---|
| Python 3.15 `sorted` | the whole list if it's shorter than 64, and later pieces of at most 64. Its insertion sort looks up the place by halving | [[5]](#r5) |
| Java 26 `Arrays.sort` for numbers | pieces shorter than 44, some up to 65 and more | [[6]](#r6) |
| GCC 16 `std::sort` | pieces of up to 16 | [[7]](#r7) |

The lesson isn't "O doesn't matter for small n". It's that these libraries **use a quadratic algorithm on purpose, with a border that n can't cross**. A quadratic loop without such a border is a bet that no list will ever get long.

Sources: [[5]](#r5)[[6]](#r6)[[7]](#r7)

<a id="cf-18"></a>
## `CF-18` Memory & Processors
<!-- Constants |  | Two things that counting steps leaves out: where the data lies, and how many work -->
Counting steps assumes a simple computer: each addition, each comparison and each access to memory costs the same. This model is called the **RAM model**, for "random access machine". Add up n numbers, and it says Θ(n), whether they lie in an array or in a linked list, where each number holds the address of the next. A real computer has another opinion.

![Three lines over the number of elements. The array stays near 0.1 nanoseconds, the list in order near 1.7, and the shuffled list climbs in stairs to more than 100](./figures/memory.svg)

*Figure 16: The same additions, three layouts. All three are Θ(n). Measured with `memory.c` on an Apple M1 Max, ns per element, best of 9 runs.*

```text
$ python3 bench.py memory
          n  array ns list, in order list, shuffled
       1024      0.09           1.64           1.64
       4096      0.10           1.64           1.65
      16384      0.10           1.64           4.98
      65536      0.12           1.64           6.82
     262144      0.12           1.69           9.56
    1048576      0.13           1.69          36.23
    4194304      0.13           1.69          79.24
   16777216      0.13           1.69         124.52
shuffled, from 262144 to 1048576: 4 times the elements, 15 times the time
```

- **The array** needs 0.13 ns per number. The processor adds several at once, and because the addresses are simple it fetches the next lines before they're needed.
- **The list in order** costs 1.69 ns per element. Each address stands in the element before it, so nothing can be added ahead of time.
- **The shuffled list** is the control: same program, same number of elements, same additions, and only the order in memory differs. It costs the same as long as everything fits in the first cache, and 124.52 ns at 16 million elements, because nearly every step waits for main memory.

So the "constant" isn't one. It grows in stairs with n, from cache to cache. That can fool the doubling test: from 262,144 to 1,048,576 elements the shuffled walk took 15 times as long for 4 times the data. A linear program should show 4 there, a quadratic one 16. It doesn't change the class, since memory has a slowest level. But a factor like this is larger than log₂ n will ever be in practice: log₂ of a billion is 30. An O(n log n) algorithm that reads in order can beat an O(n) one that jumps.

**Processors** are the other thing. With p of them, T(n) becomes T(n)/p at best. That's a constant, so 8 photographers take Iskra's pictures in an eighth of the time and the job stays Θ(n²). In the same time they manage only √8 = 2.8 times as many guests (**calc**: 2.8² is about 8). For 10 times the guests at the same speed you'd need 100 photographers. Whoever answers growth with hardware pays for the square.

<a id="cf-19"></a>
## `CF-19` Long Numbers
<!-- Constants |  | When a single multiplication isn't a single step, and which class lies between n and n² -->
`a * b` is one step, as long as both fit into 64 bits. Python's whole numbers have no limit, and there each operation is a loop over the digits. Turn a text of n digits into a number with `int(text)` and double n:

![Three lines on axes where each mark is ten times more. Reading a decimal number rises most steeply in Python 3.9, less steeply in 3.15, and hexadecimal text rises least](./figures/ints.svg)

*Figure 17: Time to turn a text into a number. The old Python has slope 2, the new one about 1.6, and hexadecimal text slope 1 in both. Measured with `ints.py` on an Apple M1 Max.*

```text
$ python3 ints.py
Python 3.9.6, ms, best of 3
  digits  int(text)     str(n)   hex text
   4,300      0.188      0.310      0.006
  50,000     25.897     44.945      0.069
 100,000    103.838    178.228      0.140
 200,000    416.030    710.721      0.278
 400,000   1669.299   2842.057      0.555
Python 3.15.3, ms, best of 3
  digits  int(text)     str(n)   hex text
   4,300      0.186      0.311      0.006
  50,000      7.312     14.119      0.069
 100,000     22.076     42.052      0.138
 200,000     66.607     47.378      0.275
 400,000    200.287    107.806      0.549
```

- **Python 3.9** reads 400,000 digits in 1669.299 ms. Each doubling takes 4 times as long: Θ(n²).
- **Python 3.15** has a second method for long numbers, written in Python itself because at that size "asymptotic behavior is what dominates runtime". [[8]](#r8) For `int(text)` each doubling takes about 3 times as long. Log₂ 3 is 1.58, and Θ(n^1.58) is a famous class: Karatsuba's multiplication, which does three half-size products where school does four. The exponent of a clock led to the algorithm.
- **`str(number)`** goes another way in the new Python. Above 450,000 bits, about 135,000 digits, it calculates with the module `decimal`, written in C. That's why 200,000 digits cost hardly more than 100,000. [[8]](#r8) A single ratio near a change of method says nothing about the class.
- **Hexadecimal text** is linear in both. Base 16 fits the computer's base 2, so each digit goes to its place and nothing has to be recalculated. That's the control: the length of the text isn't the problem, the change of base is.

The rule: **n is the size of the input in digits or bits, not its value.** A loop `for d in range(2, k)` that tests whether k is prime is linear in the value k and exponential in the length of k. One digit more, ten times the work.

Sources: [[8]](#r8)

<a id="rc-20"></a>
## `RC-20` GTA Online, 2021
<!-- Real Cases | Growth in production | Two hidden loops that cost players four of six minutes -->
**What people saw.** The online mode of Grand Theft Auto V, a game from 2013 [[16]](#r16), took minutes to load. In February 2021 a player with the name t0st measured it on their own, older PC: about 6 minutes, while the story mode of the same game started in about one. In a poll that they found, more than 80 % were waiting longer than 3 minutes. [[9]](#r9)

**What happened inside.** t0st had no source code. They stopped the running program again and again and noted where it was. One processor core was busy for about four minutes, in two places:

1. **A hidden loop.** The game read a price list, 10 MB of text with about 63,000 entries such as this one:

```json
{"key": "WP_WCT_TINT_21_t2_v9_n2", "price": 45000, "statName": "CHAR_KIT_FM_PURCHASE20",
 "storageType": "BITFIELD", "bitShift": 7, "bitSize": 1, "category": ["CATEGORY_WEAPON_MOD"]}
```

   For each value it called a function that appeared to be `sscanf`. It reads one number from a text, and before that it called `strlen`, which walks to the end of the text to learn its length. So each small value cost a walk through all the megabytes behind it.
2. **Every pair.** Each entry was then stored in a list, after a comparison with all entries already in it: (63,000² + 63,000)/2 = 1,984,531,500 checks by the report's count. All entries were different, so not one check found anything.

![Four bars: 360 seconds originally, 270 with only the search for doubles removed, 170 with only the reading repaired, 110 with both](./figures/gta.svg)

*Figure 18: t0st's own measurements, in seconds: 6:00, 4:30, 2:50 and 1:50. Numbers from the report. [[9]](#r9)*

**The cause** was neither the network nor the disk. Two loops were quadratic in the length of the price list. t0st writes that they hadn't known either that `sscanf` reads to the end first. How long the list was when the code was written isn't in the report.

**What was changed.** t0st's patch remembered the length of the long text and skipped the search. Loading fell to 1:50, or by 69 %. Rockstar, the studio behind the game, paid them 10,000 dollars, and t0st reported on March 16, 2021 that an update was out. They measured again on the same computer and wrote "Fully fixed!", without a new time. How Rockstar repaired it wasn't told.

**Played again**, with an invented price list of the same size, one `sscanf` per entry, on this page's computer, one run for each row:

```text
$ python3 bench.py gta
 entries     MB  sscanf ms  strtol ms         checks    list ms  hash ms
    7875   1.29      131.5       0.11       31003875       15.8     0.12
   15750   2.58      522.8       0.22      124023375       63.9     0.14
   31500   5.17     2087.5       0.40      496109250      251.2     0.21
   63000  10.33     8439.8       0.84     1984468500     1015.9     0.53
```

Twice the entries, about four times the time for `sscanf` and for the list. `strtol` reads the same number and stops behind it, and that's all the difference. The checks are n(n − 1)/2 here, since an entry isn't compared with itself. **calc**: 63,000 walks through 5.2 MB on average are 325 GB of text, for 63,000 small numbers. The whole list of 63,000 entries is still "small data", and it was enough.

In the language of the wedding: for each plate, Benno walked once around the whole hall to count the chairs.

Sources: [[9]](#r9)[[16]](#r16)

<a id="rc-21"></a>
## `RC-21` Python's Digit Limit, 2022
<!-- Real Cases |  | Why int() refuses 4,301 digits since a security update -->
**What people saw.** On September 6, 2022, new versions of Python came out [[17]](#r17), and reading or printing a very long number now ended in `ValueError: Exceeds the limit (4300) for integer string conversion`. Among the first to notice were the makers of mathematical software such as SageMath and SymPy, where numbers with thousands of digits are normal. [[10]](#r10)

**What happened inside.** `int(text)` and `str(number)` were quadratic in the number of digits, as the topic before showed for Python 3.9. Web servers call `int()` on what strangers send: a number in an address, a form or a JSON message.

**The cause** of the limit was the idea of an attack. A stranger sends one number with 400,000 digits, a message of 0.4 MB. The old Python needs 1669.299 ms of a core for it, on this page's computer. A few such messages a second keep a server busy. Several people had reported this to the Python security team since early 2020. The problem got the number CVE-2020-10735. [[11]](#r11)

| When | What |
|---|---|
| Early 2020 | the first of several reports reaches the Python security team |
| August 8, 2022 | the public issue 95778 is opened |
| September 6, 2022 | 3.10.7, 3.9.14, 3.8.14 and 3.7.14 come out with the limit (the date on python.org) |
| September 8, 2022 | the discussion about broken programs begins |

**What was changed.** The class stayed quadratic, and n got a border: 4,300 digits by default. It holds for `int(text)` and `str(number)`, for printing, and for `int(text, base)` with every base that isn't a power of 2. Bases 2, 4, 8, 16 and 32, `hex()` and `int.from_bytes()` are linear and have no limit. At that length the conversion takes 0.188 ms. Whoever needs more calls `sys.set_int_max_str_digits(n)`, or starts Python with `-X int_max_str_digits=n` or the variable `PYTHONINTMAXSTRDIGITS`. The lowest limit is 640. A 0 takes the limit away, for the whole program and also for what strangers send, so a higher number is the safer choice. [[12]](#r12) It's the insertion sort's trick once more: a quadratic algorithm is fine behind a border that n can't cross. The bill was paid by the programs with honest long numbers, and the change came in a small update of old versions too, where people don't expect one.

In the language of the wedding: the photographer still takes every pair, and the door now closes after the fortieth guest.

Sources: [[10]](#r10)[[11]](#r11)[[12]](#r12)[[17]](#r17)

<a id="rc-22"></a>
## `RC-22` Multiplication in n log n
<!-- Real Cases |  | The best class ever proved for multiplying, and why no computer uses it -->
**What people saw.** In 2021 the Annals of Mathematics published a way to multiply two numbers of n bits in O(n log n) steps, by David Harvey and Joris van der Hoeven. Schönhage and Strassen had conjectured in 1971 that this is the right order, and nobody had reached it. [[13]](#r13)

**What's inside.** The method turns one long product into many shorter ones in many dimensions, and the proof works with 1,729 dimensions. The authors define the size from which it runs: **n₀ = 2^(1729¹²)** bits. For anything shorter, they write, any convenient method may be used, "such as the classical O(n²) algorithm". They also say openly that they made no attempt to keep the constants small. In section 5.4 they outline changes with which the proof needs only 9 dimensions, at the price of "various technical complications". From which size that version would hold isn't written there. The aim was the proof.

**How large is that?** **calc**: 1729¹² is about 7.1 · 10³⁸. The number of *bits* of the smallest input is a 2 with that exponent. The atoms of the visible universe are estimated at about 10⁸⁰ [[18]](#r18), which is 2²⁶⁶. So this input can't be written down, not even with one atom per bit.

**What computers do instead.** They pick by size. CPython multiplies by the school method, Θ(n²), up to 70 of its internal digits of 30 bits, and by Karatsuba's Θ(n^1.58) from there on. [[14]](#r14) Most programs never leave the quadratic part, and it's the right choice for them. Libraries for very long numbers go on, with a method that Schönhage and Strassen published in 1971. In the GMP library it's "probably the most widely used" one for large numbers, says the article. [[13]](#r13)

| Method | Class | From |
|---|---|---|
| School | Θ(n²) | 1 digit |
| Karatsuba, in CPython | Θ(n^1.58) | more than 70 · 30 = 2,100 bits, about 630 decimal digits |
| Schönhage and Strassen, in GMP | O(n log n · log log n) | very long numbers |
| Harvey, van der Hoeven | O(n log n) | proof starts at 2^(7.1 · 10³⁸) bits, used nowhere |

Algorithms like this one are called **galactic**. They're not useless: this one reached the order that had been conjectured for 50 years. Whether fewer steps are possible is still open, the paper says. But it shows what n₀ may hide in a perfectly true O.

In the language of the wedding: a better way to do the caterer's sums, proved only for weddings larger than anybody can ever invite.

Sources: [[13]](#r13)[[14]](#r14)[[18]](#r18)

# Build your own
A growth meter: give it a function, and it tells you the class. About a hundred lines, in four steps. You need Python 3.9 or later. Make a folder, save the four steps in it as `step1.py`, `step2.py`, `step3.py` and `step4.py`, open a terminal in this folder, and type what stands behind the `$`. Each step imports the one before. The times here come from Python 3.9 on the page's computer. Yours will differ, and the ratios should be close.

<a id="by-23"></a>
## `BY-23` Growth Meter in Four Steps
<!-- Build Your Own | From a counter to a verdict | Count, time, judge, repair -->
**Step 1: count** (`step1.py`). No clock yet, so the result is the same on every computer.

```python
"""Step 1: count the steps of a job, for n guests and for twice as many."""

def every_pair(names):
    steps = 0
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            steps += 1
            if names[i] == names[j]:
                return steps
    return steps

if __name__ == "__main__":
    for n in (10, 100, 1000):
        steps = every_pair([f"guest {k}" for k in range(n)])
        assert steps == n * (n - 1) // 2
        twice = every_pair([f"guest {k}" for k in range(2 * n)])
        print(f"{n:>4} guests {steps:>7,} steps, twice as many {twice:>9,}   x {twice / steps:.3f}")
```

```text
$ python3 step1.py
  10 guests      45 steps, twice as many       190   x 4.222
 100 guests   4,950 steps, twice as many    19,900   x 4.020
1000 guests 499,500 steps, twice as many 1,999,000   x 4.002
```

The ratio comes closer to 4 from above. At 10 guests the dropped part, −n/2, still matters. (190 is the number of pairs at the wedding with 20 guests.)

**Step 2: take the time** (`step2.py`). Now the meter works for functions without a counter. It doubles n by itself until a run takes 0.2 seconds. It takes the best of 5 runs, and it asks for the processor time: the seconds in which the processor really worked for this program, without the pauses in which it worked for others.

```python
"""Step 2: use the clock instead of a counter. Works for every function that takes a list."""
import random, sys, time
from step1 import every_pair

def guests(n):
    return [f"{number:010x}" for number in random.sample(range(16 ** 10), n)]

def seconds(job, make, n, runs=5):
    """Processor time of the fastest of some runs. Disturbances can only make a run slower."""
    best = float("inf")
    for _ in range(runs):
        data = make(n)                     # fresh data, made before the clock starts
        start = time.process_time()
        job(data)
        best = min(best, time.process_time() - start)
    return best

def measure(job, make=guests, n=125, limit=0.2, most=520_000):
    """Doubles n until one run takes longer than the limit, or n is `most`. Returns [(n, seconds), ...]."""
    rows = [(n, seconds(job, make, n))]
    while rows[-1][1] < limit and 2 * n <= most:
        n *= 2
        rows.append((n, seconds(job, make, n)))
    return rows

def show(rows):
    for k, (n, spent) in enumerate(rows):
        print(f"{n:>9,} {spent * 1e3:>9.3f} ms", f"  x {spent / rows[k - 1][1]:.2f}" if k else "")

if __name__ == "__main__":
    print("Python", sys.version.split()[0])
    show(measure(every_pair))
```

```text
$ python3 step2.py
Python 3.9.6
      125     0.560 ms
      250     2.216 ms   x 3.96
      500     9.250 ms   x 4.17
    1,000    37.317 ms   x 4.03
    2,000   149.018 ms   x 3.99
    4,000   596.889 ms   x 4.01
```

**Step 3: judge** (`step3.py`). The ratio is 2 to the power of the exponent, so the logarithm gives the exponent back. It takes the last four doublings and leaves out the largest and the smallest exponent. The important part is the two answers in which the meter refuses: too fast, and no steady growth.

```python
"""Step 3: let the meter name the class, and say when it doesn't know."""
import math
from step2 import every_pair, guests, measure, show

NAMES = [(0, 0.15, "constant or log n"), (0.85, 1.35, "n or n log n"), (1.85, 2.2, "n^2"), (2.85, 3.2, "n^3")]

def judge(rows):
    """Reads the exponent from the last four doublings: the ratio is 2 to the power of it."""
    slow = [spent for n, spent in rows if spent > 5e-4][-5:]
    if len(slow) < 5:
        return "too fast to judge: fewer than 5 sizes above 0.5 ms"
    powers = sorted(math.log2(b / a) for a, b in zip(slow, slow[1:]))
    low, high = powers[1:3]                # the smallest and the largest are left out
    if high - low > 0.5:
        return "no steady growth: exponents " + ", ".join(f"{p:.1f}" for p in powers)
    power = (low + high) / 2
    for low, high, name in NAMES:
        if low <= power <= high:
            return f"grows like {name} (exponent {power:.2f})"
    return f"exponent {power:.2f}, between the classes"

def meter(job, make=guests):
    rows = measure(job, make)
    show(rows[-5:])
    print(f"{job.__name__}: {judge(rows)}")
    return rows

assert judge([(n, 1e-6 * n) for n in (2000, 4000, 8000, 16000, 32000)]).startswith("grows like n or")
assert judge([(n, 1e-9 * n * n) for n in (2000, 4000, 8000, 16000, 32000)]).startswith("grows like n^2")
assert judge([(1, 1e-6), (2, 1e-6)]).startswith("too fast")

if __name__ == "__main__":
    meter(every_pair)
```

```text
$ python3 step3.py
      250     2.208 ms
      500     9.282 ms   x 4.20
    1,000    37.315 ms   x 4.02
    2,000   149.188 ms   x 4.00
    4,000   596.591 ms   x 4.00
every_pair: grows like n^2 (exponent 2.00)
```

**Step 4: repair** (`step4.py`). The finder with a set is tested first, then measured. At the end stands the question that matters: what happens at the size that's coming? (It measures every pair once more. Those rows are left out here.)

```python
"""Step 4: repair the slow finder, measure the repair, and compare the two at the size that's coming."""
from step3 import every_pair, meter

def with_a_set(names):
    seen = set()
    for name in names:
        if name in seen:
            return True
        seen.add(name)
    return False

# the repair has to give the right answer first
assert with_a_set(["Mei", "Karim", "Zelda", "Karim"]) and not with_a_set(["Mei", "Karim"]) and not with_a_set([])

if __name__ == "__main__":
    slow = meter(every_pair)
    fast = meter(with_a_set)
    n, spent = slow[-1]
    print(f"every_pair at 1,000,000, calculated: {spent * (1e6 / n) ** 2 / 3600:.1f} hours")
    n, spent = fast[-1]
    print(f"with_a_set at 1,000,000, calculated: {spent * 1e6 / n:.2f} s")
```

```text
$ python3 step4.py
...
   32,000     3.093 ms
   64,000     6.109 ms   x 1.98
  128,000    13.063 ms   x 2.14
  256,000    28.239 ms   x 2.16
  512,000    64.883 ms   x 2.30
with_a_set: grows like n or n log n (exponent 1.10)
every_pair at 1,000,000, calculated: 10.4 hours
with_a_set at 1,000,000, calculated: 0.13 s
```

A set for a million names takes a fraction of a second, and every pair takes hours. For the set the meter names both n and n log n, because a clock can't tell them apart.

<a id="by-24"></a>
## `BY-24` Fooling the Meter
<!-- Build Your Own |  | A small n, a lucky list and a sort that likes order -->
Each of these runs fools a clock without the function being changed. The program feeds the meter with other sizes and other lists.

```python
"""Three ways to fool the meter. Run: python3 fooled.py small | lucky | sorted"""
import random, sys
from step3 import every_pair, guests, judge, measure, meter, show

def with_a_double(n):                      # the double stands at the front of the list
    names = guests(n)
    return [names[0]] + names[:-1]

def insertion_sort(numbers):
    for i in range(1, len(numbers)):
        x, j = numbers[i], i
        while j > 0 and numbers[j - 1] > x:
            numbers[j] = numbers[j - 1]
            j -= 1
        numbers[j] = x

way = sys.argv[1] if len(sys.argv) == 2 else ""
if way == "small":
    rows = measure(every_pair, n=4, limit=1e-4)
    show(rows)
    print("every_pair:", judge(rows))
elif way == "lucky":
    meter(every_pair, with_a_double)
elif way == "sorted":
    print("sorted lists")
    meter(insertion_sort, lambda n: list(range(n)))
    print("random lists")
    meter(insertion_sort, lambda n: random.sample(range(n), n))
else:
    sys.exit("say small, lucky or sorted")
```

**A small n.** The meter stops early, as somebody does who tests with ten names:

```text
$ python3 fooled.py small
        4     0.001 ms
        8     0.003 ms   x 3.00
       16     0.010 ms   x 3.33
       32     0.041 ms   x 4.10
       64     0.150 ms   x 3.66
every_pair: too fast to judge: fewer than 5 sizes above 0.5 ms
```

The first times are a few microseconds, and this clock counts whole microseconds. A ratio of such numbers is mostly rounding. Starting the function and its loops also costs a fixed time, which hides the growth at the start. Nobody can read a class from these rows.

**A lucky list.** The double stands at the front, and the quadratic finder stops at the first comparison:

```text
$ python3 fooled.py lucky
   32,000     0.009 ms
   64,000     0.007 ms   x 0.78
  128,000     0.007 ms   x 1.00
  256,000     0.011 ms   x 1.57
  512,000     0.012 ms   x 1.09
every_pair: too fast to judge: fewer than 5 sizes above 0.5 ms
```

Microseconds, however long the list is. The meter refuses to judge, because nothing took half a millisecond. A test with friendly data says nothing about the worst case.

**A sorted list.** Insertion sort on data that's in order already, and then on random data:

```text
$ python3 fooled.py sorted
sorted lists
   32,000     3.636 ms
   64,000     7.372 ms   x 2.03
  128,000    14.639 ms   x 1.99
  256,000    29.170 ms   x 1.99
  512,000    58.420 ms   x 2.00
insertion_sort: grows like n or n log n (exponent 1.00)
random lists
      250     1.712 ms
      500     7.688 ms   x 4.49
    1,000    32.584 ms   x 4.24
    2,000   137.733 ms   x 4.23
    4,000   572.546 ms   x 4.16
insertion_sort: grows like n^2 (exponent 2.08)
```

The same function, two classes: Θ(n) in its best case, Θ(n²) on average. Each measurement is right. Only the sentence "insertion sort is linear" would be wrong. So always say which data you measured.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Four exercises with answers, from reading to proving -->
1. **Find the tie.** Iskra's old camera needs 10 seconds per picture, Benno 20 seconds per plate. Up to how many guests is Iskra faster?
2. **Read four loops.** Give the class of each, then count the steps for n = 1,024 and 2,048:
   (one) `for i in range(0, n, 2)`,
   (two) `for i in range(n): for j in range(i, min(i + 5, n))`,
   (three) `for i in range(n)`, and inside `j = 1`, `while j < n: j *= 2`,
   (four) `k = n`, `while k >= 1`, and inside `for j in range(k)`, then `k //= 2`.
3. **Prove it.** Show that 3n² + 10n is Θ(n²): give c and n₀ for both sides. Then show that n² isn't O(n).
4. **Repair it.** `[name for name in left if name in right]` finds the names on both of two lists. What's its class if both have n/2 names? Repair it and measure both.

<details><summary>Answer 1</summary>

10 · n(n − 1)/2 = 20n, so n − 1 = 4 and n = 5. At 5 guests both take 100 seconds. With 4 guests Iskra needs 60 seconds and Benno 80, so she's faster up to 4. The camera of 1 second moved this point to 41.

</details>

<details><summary>Answer 2</summary>

```python
"""Exercise 2: count the steps of four loops, for n and for 2n."""
def one(n): return sum(1 for i in range(0, n, 2))
def two(n): return sum(1 for i in range(n) for j in range(i, min(i + 5, n)))
def three(n):
    steps = 0
    for i in range(n):
        j = 1
        while j < n:
            j, steps = j * 2, steps + 1
    return steps
def four(n):
    steps, k = 0, n
    while k >= 1:
        steps, k = steps + sum(1 for j in range(k)), k // 2
    return steps
for job in (one, two, three, four):
    a, b = job(1024), job(2048)
    print(f"{job.__name__:<6} {a:>7,} {b:>7,}   x {b / a:.2f}")
```

```text
$ python3 answer2.py
one        512   1,024   x 2.00
two      5,110  10,230   x 2.00
three   10,240  22,528   x 2.20
four     2,047   4,095   x 2.00
```

One is n/2, so O(n). Two has at most 5 rounds inside, so O(n). Three has log₂ n rounds inside: n · log₂ n = 1,024 · 10, so O(n log n). Four is the surprise: 1,024 + 512 + 256 + ... + 1 = 2,047, less than 2n, so O(n), in spite of two loops. The ratios of one, two and four are 2, and only three is above it.

</details>

<details><summary>Answer 3</summary>

Below: 3n² + 10n ≥ 3n² for all n ≥ 1, so c = 3 and n₀ = 1. Above: 10n ≤ n² as soon as n ≥ 10, so 3n² + 10n ≤ 4n² with c = 4 and n₀ = 10. Both together are Θ(n²).

If n² were O(n), there would be a c with n² ≤ c · n for all n from some n₀ on. Divide by n: n ≤ c. But n grows past every fixed c. So no such c exists.

</details>

<details><summary>Answer 4</summary>

Each of n/2 names is searched among n/2 others: up to n²/4 comparisons, O(n²). A set on the right makes it O(n) expected.

```python
"""Exercise 4: the names that stand on both lists, before and after the repair."""
from step2 import guests
from step3 import meter

def both_slow(names):
    left, right = names[::2], names[1::2]
    return [name for name in left if name in right]

def both_fast(names):
    left, right = names[::2], set(names[1::2])
    return [name for name in left if name in right]

sample = ["Mei", "Lena", "Karim", "Mei", "Lena", "Oskar"]    # left: Mei, Karim, Lena   right: Lena, Mei, Oskar
assert both_slow(sample) == both_fast(sample) == ["Mei", "Lena"]
meter(both_slow)
meter(both_fast)
```

```text
$ python3 answer4.py
    1,000     2.609 ms
    2,000    10.669 ms   x 4.09
    4,000    42.026 ms   x 3.94
    8,000   167.509 ms   x 3.99
   16,000   669.230 ms   x 4.00
both_slow: grows like n^2 (exponent 2.00)
   32,000     1.849 ms
   64,000     3.395 ms   x 1.84
  128,000     7.741 ms   x 2.28
  256,000    17.698 ms   x 2.29
  512,000    39.674 ms   x 2.24
both_fast: grows like n or n log n (exponent 1.18)
```

The order and the repeated names of the left list are kept, and the `assert` checks that. Whoever writes `set(left) & set(right)` loses both.

</details>

The page's other programs print its tables: `growth.py` (`wedding`, `table`, `bounds`, `cases`, `sort`, `limits`), `finders.py`, `dup.py`, `jump.py`, `hidden.py`, `ints.py`, and `bench.py` with `cross`, `memory` or `gta`, which needs a C compiler.

# Reference
The page in short, for looking things up.

<a id="rf-26"></a>
## `RF-26` Common Mistakes
<!-- Reference | Looking things up | What people get wrong, and what's right -->
| People say | It's rather like this |
|---|---|
| "O means the worst case, Ω the best." | Case and bound are two questions. The worst case has an O, an Ω and a Θ, and so has the best. |
| "O(n) is faster than O(n²)." | From some n₀ on. Below that the constant decides, and it can be 41 guests or more atoms than there are. |
| "The function is O(n²), so it's quadratic." | O is only a ceiling. A linear function is O(n²) too. Quadratic means Θ(n²). |
| "Two nested loops are n²." | Count the innermost line. With a fixed or a shrinking inner loop it's often linear. |
| "One line is one step." | `x in list`, `pop(0)` and copies of a text are loops. |
| "Twice the time per doubling proves O(n)." | O(n log n) looks the same on a clock, and a linear walk through shuffled memory can show far more than 2 while it outgrows a cache. |
| "A hash set is O(1)." | Expected. In the worst case a lookup is O(n). |
| "More servers solve it." | They divide by a constant. For ten times the data a quadratic job needs a hundred times the machines. |
| "Our lists are short." | Then write the border into the code. Python's limit of 4,300 digits is one. |

<a id="rf-27"></a>
## `RF-27` Glossary
<!-- Reference |  | Every term and symbol of the page in one line -->
| Term | Meaning |
|---|---|
| **n**, **m** | Size of the input, size of a second input. For numbers: digits or bits, not the value. |
| **T(n)** | Number of steps for an input of size n. |
| **O(f)** | Grows at most like f: T(n) ≤ c · f(n) for a fixed c > 0 and all n from n₀ on. |
| **Ω(f)** | Grows at least like f: T(n) ≥ c · f(n) for a fixed c > 0 and all n from n₀ on. |
| **Θ(f)** | Both, so it grows exactly like f. |
| **o(f)**, **ω(f)** | Strictly slower than f, strictly faster than f. |
| **c**, **n₀** | The constant in a bound, and the size from which the bound holds. |
| **log₂ n** | How often n can be halved until 1 is left. |
| **Growth class** | All functions with the same Θ: constant, logarithmic, linear, n log n, quadratic, cubic, exponential, factorial. |
| **Expected** | Averaged over random choices, such as the hash values of a set. |
| **Amortized** | The average over a long row of operations, of which a few are expensive. No chance involved. |
| **Galactic algorithm** | One that wins only at sizes that never occur. |
| **Doubling test** | Time at 2n divided by time at n. Its log₂ is the exponent. |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Python 3.15 documentation, `collections.deque` [link](https://docs.python.org/3.15/library/collections.html) | `read` |
| <a id="r2"></a>2 | Python 3.15 documentation, Built-in Types, "Common Sequence Operations" [link](https://docs.python.org/3.15/library/stdtypes.html) | `read` |
| <a id="r3"></a>3 | D. E. Knuth, "Big Omicron and Big Omega and Big Theta", SIGACT News, April to June 1976 [link](https://danluu.com/knuth-big-o.pdf) | `read` |
| <a id="r4"></a>4 | Wikipedia, "Punched card sorter", with IBM's manuals as its sources [link](https://en.wikipedia.org/wiki/IBM_card_sorter) | `read` |
| <a id="r5"></a>5 | CPython 3.15.0, `Objects/listobject.c` (`MAX_MINRUN`) [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Objects/listobject.c), and 3.14.2, `Objects/listsort.txt` [link](https://raw.githubusercontent.com/python/cpython/v3.14.2/Objects/listsort.txt) | `read` |
| <a id="r6"></a>6 | OpenJDK 26, `DualPivotQuicksort.java` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26%2B35/src/java.base/share/classes/java/util/DualPivotQuicksort.java) | `read` |
| <a id="r7"></a>7 | GCC 16.1, `stl_algo.h` (`_S_threshold`) [link](https://raw.githubusercontent.com/gcc-mirror/gcc/releases/gcc-16.1.0/libstdc%2B%2B-v3/include/bits/stl_algo.h) | `read` |
| <a id="r8"></a>8 | CPython 3.15.0, `Lib/_pylong.py` [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Lib/_pylong.py) | `read` |
| <a id="r9"></a>9 | t0st, "How I cut GTA Online loading times by 70%", February 28, 2021, with updates of March 15 and 16 [link](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) | `read` |
| <a id="r10"></a>10 | "Int/str conversions broken in latest Python bugfix releases", discuss.python.org, September 2022 [link](https://discuss.python.org/t/int-str-conversions-broken-in-latest-python-bugfix-releases/18889) | `read` |
| <a id="r11"></a>11 | CPython issue 95778, "CVE-2020-10735: Prevent DoS by large int<->str conversions" [link](https://github.com/python/cpython/issues/95778) | `read` |
| <a id="r12"></a>12 | Python 3.15 documentation, "Integer string conversion length limitation" [link](https://docs.python.org/3.15/library/stdtypes.html#integer-string-conversion-length-limitation) | `read` |
| <a id="r13"></a>13 | D. Harvey, J. van der Hoeven, "Integer multiplication in time O(n log n)", Annals of Mathematics 193, 2021, authors' copy [link](https://www.texmacs.org/joris/nlogn/nlogn.pdf) | `read` |
| <a id="r14"></a>14 | CPython 3.15.0, `Objects/longobject.c` (`KARATSUBA_CUTOFF`) [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Objects/longobject.c), and `longintrepr.h` (30 bits per digit) [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Include/cpython/longintrepr.h) | `read` |
| <a id="r15"></a>15 | CPython 3.15.0, `pycore_runtime_structs.h` (`_PY_NSMALLPOSINTS`) [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Include/internal/pycore_runtime_structs.h) | `read` |
| <a id="r16"></a>16 | Wikipedia, "Grand Theft Auto V" (date of release) [link](https://en.wikipedia.org/wiki/Grand_Theft_Auto_V) | `read` |
| <a id="r17"></a>17 | python.org, release pages of 3.10.7 [link](https://www.python.org/downloads/release/python-3107/), 3.9.14 [link](https://www.python.org/downloads/release/python-3914/), 3.8.14 [link](https://www.python.org/downloads/release/python-3814/) and 3.7.14 [link](https://www.python.org/downloads/release/python-3714/) | `read` |
| <a id="r18"></a>18 | Wikipedia, "Observable universe", section "Matter content: number of atoms" [link](https://en.wikipedia.org/wiki/Observable_universe) | `read` |
