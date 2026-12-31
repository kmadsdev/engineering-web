<!-- HP-04.04 | deep | M -->
# Amortized Analysis
`HP-04.04` [Data Structures & Algorithms](../../README.md) › Complexity › Asymptotic Analysis · about 60 minutes

Some operations are nearly always cheap and now and then terribly expensive. Amortized analysis counts what a long row of them costs together, and turns that into a promise per operation. After this page you can prove such a promise in three ways, find the structure for which it breaks, and say when the promise is no help at all, because somebody is waiting for exactly the expensive one.

**Needs**: [Big O, Omega & Theta](../big-o-omega-theta/README.md). **Leads to**: [Arrays & Dynamic Arrays](../../linear-structures/arrays-dynamic-arrays/README.md), [Hash Maps & Sets](../../hash-based-structures/hash-maps-sets/README.md), [Load Factor & Rehashing](../../hash-based-structures/load-factor-rehashing/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Full Album</a></td><td>Why one evening takes three hours when nearly all the others take ten seconds</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Jar of Coins</a></td><td>How the cheap evenings pay for the expensive one</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Three Ways to Lose</a></td><td>A thrifty granddaughter, an uncle at the border, and a visitor who has to wait</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Albums to Arrays</a></td><td>The same collector in a computer, his words, and where you met him today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Ways of Counting -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Ways of Counting</h3>
    <h8>From one evening to all of them</h8></td>
    <td nowrap><code>CO-05</code></td><td><a href="#co-05">One Operation & the Whole Row</a></td><td>What amortized means, and why it isn't an average with luck in it</td></tr>
    <tr><td nowrap><code>CO-06</code></td><td><a href="#co-06">Aggregate Method</a></td><td>Add up the whole row, then divide</td></tr>
    <tr><td nowrap><code>CO-07</code></td><td><a href="#co-07">Accounting Method</a></td><td>Give each operation a price, and show that the jar never runs dry</td></tr>
    <tr><td nowrap><code>CO-08</code></td><td><a href="#co-08">Potential Method</a></td><td>Read the savings from the structure itself, without keeping a book</td></tr>
    <!-- Growing & Shrinking -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Growing & Shrinking</h3>
    <h8>Which rules keep the promise</h8></td>
    <td nowrap><code>GR-09</code></td><td><a href="#gr-09">Growth by a Fixed Amount</a></td><td>Why ten more places each time costs n²/20</td></tr>
    <tr><td nowrap><code>GR-10</code></td><td><a href="#gr-10">Shrinking Without Thrashing</a></td><td>Why an array gives back room at a quarter and not at a half</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 26 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>The jar at work</h8></td>
    <td nowrap><code>SM-11</code></td><td><a href="#sm-11">Seventeen Appends in Slow Motion</a></td><td>Where each coin goes when the array grows from 8 to 16 and to 32</td></tr>
    <!-- Proofs & Attacks -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Proofs & Attacks</h3>
    <h8>Other structures, every row, old versions</h8></td>
    <td nowrap><code>PR-12</code></td><td><a href="#pr-12">Binary Counter</a></td><td>Why adding 1 flips only two bits on average, and when it doesn't</td></tr>
    <tr><td nowrap><code>PR-13</code></td><td><a href="#pr-13">Every Row Up to Ten</a></td><td>How a program looks for the row that breaks the promise</td></tr>
    <tr><td nowrap><code>PR-14</code></td><td><a href="#pr-14">Old Versions</a></td><td>How the same savings get spent a thousand times</td></tr>
    <!-- Measured -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Measured</h3>
    <h8>What the machine does with the promise</h8></td>
    <td nowrap><code>ME-15</code></td><td><a href="#me-15">Real List in Memory</a></td><td>The five fields of a Python list, before and after a move</td></tr>
    <tr><td nowrap><code>ME-16</code></td><td><a href="#me-16">Slowest Single Append</a></td><td>One append in 16 million takes 13 ms, and what else can make one slow</td></tr>
    <!-- In Large Systems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>In Large Systems</h3>
    <h8>Paying in small parts, fleets, and a jar that exists</h8></td>
    <td nowrap><code>SY-17</code></td><td><a href="#sy-17">Two Buffers at Once</a></td><td>How to turn the promise for the row into one for each operation</td></tr>
    <tr><td nowrap><code>SY-18</code></td><td><a href="#sy-18">Synchronized Growth</a></td><td>Why servers that were started together stand still together</td></tr>
    <tr><td nowrap><code>SY-19</code></td><td><a href="#sy-19">A Jar That Exists</a></td><td>Go's garbage collector keeps real credit for every goroutine</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Promises that broke</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Hot Split in Go & Rust, 2013</a></td><td>A function call at a border that became slow, and two languages that gave up on it</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Exact Reservations, 2026</a></td><td>How a line that should save work turned twice as many places into one more</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one place to a tested promise</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Array & Jar in Five Steps</a></td><td>About 200 lines, and the promise tested on every short row</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Five exercises from a sum by hand to a second proof</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">Common Mistakes</a></td><td>What people get wrong about amortized costs</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Potentials & Formulas</a></td><td>Four structures with their potentials, and the sums of this page</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>The words of this page in one sentence each</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A stamp collector, his albums and a jar of coins. No computer needed.

<a id="id-01"></a>
## `ID-01` Full Album
<!-- The Idea | A scene | Why one evening takes three hours when nearly all the others take ten seconds -->
Mr. Ferenc collects stamps. Every evening he puts one new stamp into his album with a pair of tweezers. That takes ten seconds.

![Two pages of an old stamp album, full of stamps from Canada in rows, a few places still empty](./figures/album.jpg)

*Figure 1: Each stamp has its place, and the number of places is fixed when the album is printed. Look at the few places that are still free: when they're gone, the next stamp needs another album. Photo: bomont57, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Canadian_postage_stamps_on_album_pages.jpg). Scaled down.*

Mr. Ferenc wants all his stamps in one album, in the order in which they came. So when the album is full, he buys one with **twice as many places** and moves all the old stamps over. His first album was a folded card with room for a single stamp. Then came one with 2 places, then 4, then 8, and on evening 513 one with 1,024.

On evening 1,024 the last free place is taken. On evening 1,025 he comes home with one stamp and a new album with 2,048 places. First he moves 1,024 old stamps, then he puts in the new one. That's 1,025 stamps at ten seconds each: 2 hours, 50 minutes and 50 seconds. On this evening his granddaughter Dilys comes for dinner.

![Three pictures. Evening 1,024: one stamp is placed. Evening 1,025: a new album with 2,048 places, 1,025 stamps are placed. The same evening: dinner is cold, and Dilys says that this hobby takes far too much time](./figures/evening.svg)

*Figure 2: Dilys saw one evening of 1,025, and it was the worst one. What she says is true for that evening and wrong for the hobby.*

Is she right? Count all the stamps that he has ever placed. New ones: 1,025. Moved ones: 1 + 2 + 4 + 8 and so on up to 1,024, which makes 2,047. Together that's 3,072 in 1,025 evenings, just under **three stamps per evening**. Three stamps are half a minute. That's what the hobby really takes. The long evening is part of this number, not an exception to it.

<a id="id-02"></a>
## `ID-02` Jar of Coins
<!-- The Idea |  | How the cheap evenings pay for the expensive one -->
Dilys doesn't believe in sums. So Mr. Ferenc shows her a jar. The rule is simple: every evening he throws in **three coins**, and for each stamp that he places, new or old, he takes **one coin** out.

- One of the three coins pays for tonight's stamp. It comes out again at once.
- Two coins stay in the jar.

![Three pictures. Every evening three coins go in and one comes out for each placing. On evening 1,024 there are 1,025 coins in the jar. On evening 1,025 three go in and 1,025 come out, and 3 are left](./figures/jar-comic.svg)

*Figure 3: On the evening before the big move the jar is at its fullest. The big move empties it, but never quite.*

On evening 1,025 the jar has 1,025 coins. He throws in three, takes out 1,025, and three are left. Is that luck? No. The album had 1,024 places, and half of them, 512, were filled since the last move. Each of those 512 stamps left two coins behind: one for its own move, and one for an older stamp whose coins are gone already. That makes 1,024, exactly what the move costs. It works for each album in the same way, because each one is twice as large as the one before.

Mr. Ferenc doesn't guess how often he'll have to move, and he doesn't hope for a good year. **He counts.** However many evenings he collects, three coins per evening are enough.

<a id="id-03"></a>
## `ID-03` Three Ways to Lose
<!-- The Idea |  | A thrifty granddaughter, an uncle at the border, and a visitor who has to wait -->
**The thrifty album.** Dilys starts her own collection. Twice as many places seems wasteful to her, so she always buys an album with only **ten more places**: 10, 20, 30. On evening 361 she moves 360 stamps, which takes an hour. Ten evenings later she moves 370. In her first year she places 7,025 stamps, about 19 per evening, and her grandfather only needed 876. In the second year it gets worse. Three coins are too few for her, and so is every other fixed number, because her moves come at the same pace while they get larger.

**The uncle at the border.** Uncle Olek is given stamps and also gives some away. He likes small albums: as soon as his stamps fit into an album of half the size, he changes to it. One day he has 512 stamps in an album with 512 places. Look at what happens to him.

![Three pictures. Uncle Olek has 512 stamps in an album with 512 places. One more comes: 512 stamps move into an album with 1,024 places. One goes: 512 stamps move back into the small one](./figures/uncle.svg)

*Figure 4: Growing alone is fine, and shrinking alone is fine too. But both at the same border make every single evening an expensive one.*

He never gets to save anything, because between two moves there's no cheap evening. The first move empties his jar, and the second one, a day later, finds nothing in it.

**The visitor.** Mrs. Varga comes on evening 1,025 and wants to see stamp number 700, just one. But all the stamps lie on the table, and she waits for nearly three hours. "Shared out over all evenings it's only half a minute", says Mr. Ferenc. That's true, and no comfort to her.

The uncle and the visitor can be helped:

![Three pictures. Olek keeps the big album until only 256 stamps are left, so one more or one less moves nothing. Mr. Ferenc keeps both albums open and moves two old stamps with each new one. Mrs. Varga finds stamp 700 in the old album within seconds](./figures/cures.svg)

*Figure 5: Olek waits longer before he changes back. Mr. Ferenc spreads the move over many evenings: one new stamp and two old ones, half a minute each time, until the old album is empty. After that it's ten seconds again.*

Now no evening takes Mr. Ferenc longer than half a minute: three stamps while the old album is emptied, and one stamp after that. The price: for more than a year two albums lie on his table, and whoever looks for a stamp may have to look in both.

<a id="id-04"></a>
## `ID-04` From Albums to Arrays
<!-- The Idea |  | The same collector in a computer, his words, and where you met him today -->
A program keeps things in a row too: the messages of a chat, the lines of a text, the photos on your phone. Such a row is called an **array**. The computer keeps it in its **memory**. Imagine a very long shelf with numbered places, shared by all programs. A program asks for a piece of the shelf, gets so many places next to each other, and gives them back when it's done. The places behind its piece may belong to somebody else, so the piece can't simply be made longer. So when the piece is full, the program asks for a larger one and copies everything over. You've never noticed, because each copy takes a tiny part of a second. But it happens all the time.

| In the scene | In the computer | In one sentence |
|---|---|---|
| The album | **Buffer** | A piece of the computer's memory with a fixed number of places. |
| The number of places | **Capacity** | How many values fit before the next move. |
| Putting in a new stamp | **Append** | Add one value at the end of the row. |
| Moving the old stamps | **Copy** | Write each old value into the new buffer. |
| Three coins per evening | **Amortized cost** | A fixed price for each step that's always enough, counted from the first stamp on, however long you go on. It isn't an average that good luck keeps low. To amortize means to pay for something big in small parts. |
| The coins in the jar | **Credit** | What the cheap operations have paid ahead. |
| Olek at the border | **Thrashing** | Growing and shrinking in turns, without any work getting done. |
| Two albums on the table | **Incremental copying** | Keep both buffers and move a little at a time, so that nobody waits long, as Mrs. Varga did. |

- **Where the picture stops being true.** There's no jar in the computer. The coins stand on the paper of the person who proves that the program is fast enough, and the program knows nothing of them. An old buffer is given back and used for something else, and nobody has to pay for the new one. And a computer has no dinner that gets cold, but it may have a user who waits.
- **Where you've met it.** A phone contract with a price per month is the same idea: the expensive phone comes on the first day, and the bill comes in equal parts. There you pay afterwards, and Mr. Ferenc pays ahead.

**In one breath**: If an expensive evening only comes after enough cheap ones, the cheap ones can pay for it ahead, and then each evening has a small fixed price that's always enough. That isn't luck and isn't a guess, it's counted. But it's a promise about all evenings together, and not about the one on which somebody is waiting.

How do you find that price for a program, and how do you prove that it holds for every row of operations?

# Level 2: How it works
Dilys writes a program that keeps Mr. Ferenc's list: one entry per stamp, and each new one is added at the end. That's called an **append**. Other collectors join, and soon there are a million appends, one after the other. The words that you need:

- An **array** is a row of values, one after the other. The program that owns it knows three things: its **size** (how many values are in it), its **capacity** (how many fit) and where its buffer lies.
- A **store** is the unit in which this page counts: one value is written into one place. A copy of n values is n stores.
- An **operation** is one call from outside, such as an append. A **row of operations** is any number of them, one after the other.
- A **byte** is the unit of memory. A letter takes one, a large whole number takes 8.
- **O(1)** means that the cost stays below a fixed number, and **O(n)** that it grows at most as fast as the number of values. [Big O, Omega & Theta](../big-o-omega-theta/README.md) has the exact definitions.

![The array holds size 4, capacity 4 and the place of its buffer. The old buffer with A, B, C and D is full. An arrow with 4 copies leads to a new buffer with 8 places, in which E takes the fifth](./figures/parts.svg)

*Figure 6: The parts at the moment when a full array gets its fifth value. The program outside only knows the array at the top, so it doesn't notice that the buffer below has changed.*

One append goes like this:

1. Compare size and capacity. If there's a free place, go on with step 5.
2. Ask the system for a buffer with twice the capacity.
3. Copy all values, one store each.
4. Give the old buffer back, and remember the new one.
5. Store the new value behind the last one, and add 1 to the size.

## Reference array
| Parameter | Value | Origin |
|---|---:|---|
| Size of a value | 8 bytes | set |
| First capacity | 1 place | set |
| Growth | twice the capacity | set |
| Appends in the long row | 1,000,000 | set |
| Growths in this row | 20, up to a capacity of 1,048,576 | calc |
| Copies in this row | 2,048,575 stores in all, less 1,000,000 for the new values = 1,048,575 | calc |
| Dearest single append | number 524,289, with 524,289 stores | calc |
| Price per append | 3 coins | calc |
| Time of a store in the slow motion | 1 ns | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="co-05"></a>
## `CO-05` One Operation & the Whole Row
<!-- Ways of Counting | From one evening to all of them | What amortized means, and why it isn't an average with luck in it -->
"How expensive is an append?" has two honest answers. The dearest one of a million costs 524,289 stores. A million of them cost 2,048,575 stores together, so 2.05 each. Both are true, and they answer different questions.

[Big O](../big-o-omega-theta/README.md#bo-14) keeps two questions apart. Which **case**: do you look at the luckiest input, the worst one or a typical one? And which **bound**: do you say "at most so much", "at least so much", or both? This page adds the third: **one operation, or a long row of them?**

| Question | Answer for the append | Good for |
|---|---|---|
| Worst case of one operation | O(n): it may copy everything | whoever waits for exactly this call |
| Worst case of a whole row that begins with an empty array, divided by its length | O(1): never more than 3 stores | a loop, a file that's read, a night's work |
| Average case of one operation | needs an assumption about which inputs are likely | inputs that are known to be random |

The second line is the **amortized cost**. Robert Tarjan's survey of 1985 explains the idea under this name. The word comes from finance, where it means putting money aside at intervals to pay a debt. Tarjan sets it apart from the average case: an average over inputs rests on assumptions about chance that may be false. An amortized cost is averaged over the operations of a row, and the row may be the worst one there is.

- **No luck is involved.** An opponent who knows your program and chooses every operation can't make the row dearer than promised.
- **Every order counts** that the structure allows. That's a strong claim, and [`PR-13`](#pr-13) tries all of them.
- **The row begins with an empty array.** Whoever starts counting at the full array with 1,024 values sees a first append with 1,025 stores. The promise still holds if you add what was saved before: the 1,025 coins in the jar.
- **Both kinds can meet.** A [hash map](../../hash-based-structures/hash-maps-sets/README.md), a table that finds a value by its name, also grows by moving everything: that part is amortized. But how many names want the same place depends on chance, and an average over chance is called **expected**. So its insert is O(1) "expected and amortized", and those are two different words.

The manuals of programming languages use the word in this sense. In C++ the growing array is called `vector`, and the language's standard promises "(amortized) constant time" at its end. In Java it's called `ArrayList`, and the documentation says that n additions need O(n) time. Neither says anything about a single one.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)

<a id="co-06"></a>
## `CO-06` Aggregate Method
<!-- Ways of Counting |  | Add up the whole row, then divide -->
The first way is the one with which Mr. Ferenc answered Dilys: add up everything, then divide by the number of evenings. It's called the **aggregate method**.

A row of n appends has two kinds of stores:

- **New values**: n stores, one each.
- **Copies**: the growths copy 1, 2, 4, 8 and so on. The last one copies c values, and c is smaller than n.

The copies are easy to add if you begin with the largest. The one before it is half as large, the one before that a quarter: c + c/2 + c/4 + ... + 1. However long this row gets, it stays under 2c. Try it with a walk to a door: first half the way, then half of the rest, then again half of the rest. You come closer and closer and never go past the door. Here c is the first half, so the door stands at 2c. Exactly it's 2c − 1: 4 + 2 + 1 = 7 = 2 × 4 − 1.

**One row by hand**, a million appends: the last growth copies c = 524,288 values. All growths together copy 2 × 524,288 − 1 = 1,048,575. With the new values that's 2,048,575 stores, or 2.05 per append.

In general: n + 2c − 1 with c < n is less than 3n. So the amortized cost of an append is less than 3 stores, for each n.

![Graph of the stores of appends 1 to 140. Needles stand at 2, 3, 5, 9, 17, 33, 65 and 129, each nearly twice as high as the one before, the last with 129 stores. The average so far runs flat between 1 and 3](./figures/needles.svg)

*Figure 7: Each needle is nearly twice as high as the last one, and also twice as far away from it. That's why the average stays flat. Computed by figures/draw.py with the rule of build/step1.py.*

![Graph of the average alone, on an axis from 0 to 4. It jumps at each growth, to 2.98 at append 129, sinks back to 2, and stays below a line at 3](./figures/average.svg)

*Figure 8: The average jumps with each needle and sinks again until the next one. It comes close to 3 and never gets there. Computed by figures/draw.py.*

This way is short, and it's enough when there's only one kind of operation. When values also leave, or searches come in between, it gets hard: what's the sum over "any mix"? Then the other two ways are better.

<a id="co-07"></a>
## `CO-07` Accounting Method
<!-- Ways of Counting |  | Give each operation a price, and show that the jar never runs dry -->
The second way is the jar. You **choose** a price for each kind of operation, and then you show one thing: the jar never goes below zero. If that's true at each moment, then what was paid covers what was done, for every row. It's called the **accounting method**, and Tarjan calls it the banker's view: a computer that runs on coins.

Why 3 for the append?

| Coin | Pays for |
|---|---|
| 1 | the store of the new value |
| 2 | the copy of this value at the next growth |
| 3 | the copy of an older value that has moved before and has no coin left |

When the buffer with capacity c is full, c/2 values are new in it. Each has two coins, so c coins are ready for c copies.

What happens with a price of 2? The program knows, and stops at the first missing coin:

```text
$ python3 step2.py 2
 appends     stores  coins paid  left in the jar
       5  the jar is 2 short: 2 coins are too few
```

On append 5 four values move, and only two values came since the last growth. The third coin isn't generosity. It's for the older half.

A price that's too high isn't wrong, only useless: "at most 10 per append" is also true. You look for the smallest one that always works.

Source: [[1]](#r1)

<a id="co-08"></a>
## `CO-08` Potential Method
<!-- Ways of Counting |  | Read the savings from the structure itself, without keeping a book -->
The third way asks a clever question: can you see from the album alone how many coins must be in the jar? You can. An album that has just been changed is half full, and there's nearly nothing in the jar. A full one means a full jar. In between it's two coins per stamp:

**jar = 2 × size − capacity + 1**

A formula that reads the savings from the state is called a **potential**, written Φ (phi). Tarjan calls this the physicist's view: a weight that's lifted step by step stores energy, and one fall sets it free.

The amortized cost of an operation is then defined as its real cost plus the change of the potential:

**amortized = real + Φ after − Φ before**

Now add this up over a row. The jar after the first operation is the jar before the second one. So it appears twice, once with plus and once with minus, and disappears. That happens to each Φ but the very first and the very last. What's left: all real costs = all amortized costs − Φ at the end + Φ at the start. So if Φ starts at 0 and never goes below 0, the real costs can't be more than the promised ones.

| Append | Real cost | Φ before | Φ after | Amortized |
|---|---:|---:|---:|---:|
| There's room | 1 | 2s − c + 1 | 2(s + 1) − c + 1 | 1 + 2 = **3** |
| Full, s = c | c + 1 | c + 1 | 2(c + 1) − 2c + 1 = 3 | c + 1 + 3 − (c + 1) = **3** |

Two lines, and the proof is done for every row of appends. There's no sum in it and no "the next growth".

**One row by hand**, append 1,025: real cost 1,025. Before: 2 × 1,024 − 1,024 + 1 = 1,025. After: 2 × 1,025 − 2,048 + 1 = 3. Amortized: 1,025 + 3 − 1,025 = 3.

![Saw blade graph of the coins in the jar over 140 appends. It climbs by two coins with each append to 129 at a full capacity of 128, and falls to 3 at append 129](./figures/potential.svg)

*Figure 9: The potential climbs slowly and falls at once, and each fall pays for a move: 126 coins at append 129, and the 3 new ones, make its 129 stores. Computed by figures/draw.py, and tested against the counted jar in build/step2.py for a million appends.*

**How do you find a potential?** Ask what the expensive step clears away. The growth clears away "full", so the potential measures how full the buffer is. The carry of a counter clears away ones, so it counts ones ([`PR-12`](#pr-12)). At the expensive step it has to fall by the cost of the step, less the price that you want to charge: here by 1,025 − 3 = 1,022. And each cheap step may raise it only by a small fixed amount.

Source: [[1]](#r1)

<a id="gr-09"></a>
## `GR-09` Growth by a Fixed Amount
<!-- Growing & Shrinking | Which rules keep the promise | Why ten more places each time costs n²/20 -->
Dilys's thrifty albums are a real mistake in real programs ([`RC-21`](#rc-21)). With 10 places more each time, the growths don't get rarer while they get dearer.

**One row by hand**, 1,000 appends with capacities 10, 20, 30 and so on: the growths copy 10 + 20 + ... + 990 = 10 × 99 × 100 / 2 = 49,500 values. With the 1,000 new ones that's 50,500 stores, or 50.5 per append. Doubling needs 1,000 + 1,023 = 2,023, so 2.02 per append.

![Graph of the average stores per append up to 1,000 appends. With 10 places more it climbs in a straight line to 50.5. With doubling it stays under 3](./figures/fixed.svg)

*Figure 10: For the thrifty rule no fixed price is enough. Its average climbs as long as values come. Computed by figures/draw.py.*

- **A larger fixed amount only shifts the problem.** With k places more at a time, n appends copy about n²/(2k) values. With 1,000 places more, a million appends copy 499,500,000 values, 500 for each append. With 10 it's 50 billion, and doubling copies about one million.
- **The factor needn't be 2.** Any fixed factor g above 1 works, at a price of less than 1 + g/(g − 1) stores: 3 for g = 2, 4 for 1.5, 10 for 1.125. A small factor wastes less room and copies more. Which one each language takes is told in [Arrays & Dynamic Arrays](../../linear-structures/arrays-dynamic-arrays/README.md).
- **If you know the number, say it once at the start.** Then nothing is copied at all. In C++ that's `v.reserve(1000000);` before the loop, in Java `new ArrayList<>(1_000_000)`. Python's list has no such call: build it at full length with `[None] * n` and fill it by position. But never say it inside a loop, before each append: that's the thrifty album with one place more.

<a id="gr-10"></a>
## `GR-10` Shrinking Without Thrashing
<!-- Growing & Shrinking |  | Why an array gives back room at a quarter and not at a half -->
Uncle Olek's rule in a program: when values leave and the rest fits into half the buffer, change to half the capacity. At the border between 512 and 513 values each operation copies 512 of them:

```text
$ python3 step3.py half
512 appends: 1023 stores
500 times append and pop at the border: 513000 stores, 513.0 per operation
```

Now the repaired rule. Shrink only when a **quarter** is left, and then to half the capacity:

```text
$ python3 step3.py quarter
512 appends: 1023 stores
500 times append and pop at the border: 1512 stores, 1.512 per operation
```

The first append at the border copied 512 values, and after that nothing moved any more.

| Rule | Right after a move the buffer is | Until the next move there are at least |
|---|---|---|
| Shrink at a half | after growth just over half full, after shrinking completely full | 1 operation |
| Shrink at a quarter | half full, after growing and after shrinking | c/4 operations |

The second column is the whole secret. After every move the array needs a distance to **both** borders that's a fixed share of its capacity. Then there are always enough cheap operations in between to pay for the next move: 3 coins per append and 2 per removal are enough, for every mix.

- **The price** is room: a buffer may be three quarters empty before anything is given back. Many libraries don't give anything back by themselves.
- **Not only halves and quarters.** Python's list shrinks when it's less than half full. But then it takes a buffer with only about an eighth more places than it needs, so the next border is a share of its size away in both directions, and there's no thrashing.
- **The same trap is everywhere** where a border has something expensive on both sides: a company that starts one more computer when the others are 70 % busy, and stops it again at 69 %, or a stack that gets a new piece and loses it again ([`RC-20`](#rc-20)).

What do these moves look like in slow motion, does the promise really hold for every row, and how long does the unlucky one wait?

Source: [[4]](#r4)

# Level 3: Under the hood
The promise under attack: every row of operations, old versions, a real computer's clock, and whole fleets. The machine for all times on this page:

| Part | Value |
|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns |
| Memory | pages of 16 KiB, so 2,048 values of 8 bytes on each |
| Clock | reads take about 19 ns here and are part of each printed time |
| Compiler | Apple clang, `-O2` |

<a id="sm-11"></a>
## `SM-11` Seventeen Appends in Slow Motion
<!-- Slow Motion | The jar at work | Where each coin goes when the array grows from 8 to 16 and to 32 -->
Watch the two evenings on which Mr. Ferenc buys an album, now with 8 and 16 stamps. One store takes 1 ns (set), and the appends follow each other without a pause.

![Slow motion in eight steps. Eight values fill a buffer. Append 9 fetches 16 places, copies 8 values and pays 9 coins. Appends 10 to 16 save 2 coins each. Append 17 fetches 32 places, copies 16 values, and 3 coins are left](./figures/slowmo.svg)

*Figure 11: The jar climbs to 9 and 17 and falls to 3 both times. Times: 1 ns per store. The numbers are those of build/step1.py and build/step2.py.*

| Time | What happens | Stores in all | Coins paid in | Jar |
|---:|---|---:|---:|---:|
| 15 ns | 8 appends are done, the buffer with 8 places is full | 15 | 24 | 9 |
| 15 ns | Append 9 brings 3 coins. A buffer with 16 places is fetched | 15 | 27 | 12 |
| 23 ns | 8 old values are copied | 23 | 27 | 4 |
| 24 ns | Value 9 is stored, the old buffer goes back | 24 | 27 | 3 |
| 31 ns | Appends 10 to 16 store one value each. Full again | 31 | 48 | 17 |
| 31 ns | Append 17 brings 3 coins. A buffer with 32 places is fetched | 31 | 51 | 20 |
| 47 ns | 16 old values are copied | 47 | 51 | 4 |
| 48 ns | Value 17 is stored, the old buffer goes back | 48 | 51 | 3 |

- **Append 17 takes 17 ns, append 16 takes 1 ns.** Whoever only sees the sum, 48 ns for 17 appends, doesn't see this.
- **The low point is always 3**, right after a move. At the start of the row, with 1 and 2 values, the jar holds 2 and 3. It never comes near zero once values are in it.
- **What the picture leaves out**: fetching a buffer and giving it back count nothing here. [`ME-16`](#me-16) measures them, and they aren't free.

<a id="pr-12"></a>
## `PR-12` Binary Counter
<!-- Proofs & Attacks | Other structures, every row, old versions | Why adding 1 flips only two bits on average, and when it doesn't -->
The mileage counter in an old car does the same thing as the albums. Nearly always one wheel turns by one digit. Every ten miles a second wheel turns with it, and now and then nearly all of them.

![The number wheels of a mileage counter in the dark. Several wheels stand between two digits at the same time](./figures/odometer.jpg)

*Figure 12: Six of the seven wheels turn at the same moment: an 8 becomes a 9, and five nines become zeros. It's the big move of this counter, and it was paid for by all the small steps before. Photo: Tony Webster from Portland, Oregon, United States, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Odometer_Flip_%2815806065471%29.jpg). Scaled down.*

A computer's counter has wheels with only two digits, 0 and 1. Adding 1 turns all ones at the right end into zeros and the next zero into a one. From 7 to 8 that's `0111` to `1000`: four bits flip.

- **Aggregate**: the last bit flips at every step, the one before at every second, the next at every fourth. For n steps that's n + n/2 + n/4 + ..., less than 2n flips.
- **Potential**: Φ = the number of ones. A step that turns k ones into zeros and one zero into a one costs k + 1 flips, and Φ changes by 1 − k. Together exactly 2.
- **By hand**, from 7 to 8: 4 flips, and the ones fall from 3 to 1. 4 − 2 = 2.

The program holds this against every step and looks for the dearest row. It does the same for two other structures of this page:

```text
$ python3 rows.py others
counter, only up:     potential step at most 2, 512 steps flip 1023 bits, 2.00 each
counter, up and down: the dearest 512 steps flip 3327 bits, 6.50 each
queue of two stacks:  potential step at most 3, the dearest 128 operations cost 382 steps, 2.98 each
splay tree:           4081 searches in all trees of up to 7 keys, all within the bound
1,000 appends, each to the same saved version of 1,024 values: 1025000 stores, promised 4025
splay tree, chain of 511: the first search turns 510 times, 511 searches 4.34 each
```

- **A counter that only goes up** stays under 2 flips per step.
- **A counter that goes up and down** breaks the promise. Between 255 and 256 nine bits flip each time, in both directions. That's Uncle Olek again. The cure is in [`BY-23`](#by-23).
- **A queue made of two stacks** takes values in on the left and gives them out on the right, and turns the left one over when the right one is empty. Each value is moved once, so Φ = 2 × the values on the left, and 3 coins per value put in and 1 per value taken out are always enough. The dearest row puts in 127 values and takes out one.
- **A splay tree** is a search tree that keeps no notes about its balance. After each search it turns the found key up to the root. One search may be as bad as in a chain, 510 turns, but the row is cheap. Its promise exists **only** as an amortized one: at most 3 × (rank of the root − rank of the key) + 1 turns, where a rank is the binary logarithm of a subtree's size. Whoever starts with a finished tree adds its potential once, as with the full album. Its inventors Daniel Sleator and Robert Tarjan name the drawback themselves: a single operation can be expensive, which may hurt in real-time applications.
- **The fifth line** belongs to [`PR-14`](#pr-14).

Source: [[5]](#r5). Program: [rows.py](rows.py)

<a id="pr-13"></a>
## `PR-13` Every Row Up to Ten
<!-- Proofs & Attacks |  | How a program looks for the row that breaks the promise -->
"For every row of operations" is a large claim. For short rows you can simply try them all. Ten operations, each an append (+) or a removal (−), make 525 rows of up to 10 that never remove from an empty array. After each single step the program compares two things: the real cost plus the change of the potential with the price (3 or 2 coins), and the sum so far with everything promised.

```text
$ python3 step5.py
shrink at a quarter
  525 rows, a step above its price in 0, a sum above the promise in 0
  the dearest: +++++++++- with 25 stores
shrink at a half
  525 rows, a step above its price in 323, a sum above the promise in 33
  the dearest: +++++-+-+- with 37 stores
```

- **Shrinking at a quarter** passes: not one step is above its price.
- **Shrinking at a half** fails. The dearest row fills 4 places and then goes back and forth at the border: `+++++-+-+-`. This search found the uncle by itself.
- **Two counts, two meanings.** In 323 rows a step is dearer than its price by *this* potential. That alone proves nothing, because another potential might fit. In 33 rows the real sum is above the promise. That's the proof.

The potential here has a second half, because an array can also be nearly empty: 2 × size − capacity from half full on, and capacity/2 − size below. It's 0 at exactly half full, where every move ends, and it grows towards both borders.

Ten operations are few. For long rows nobody can try all: 512 operations have about 2⁵⁰⁷. But the cost of the next step depends only on size and capacity, not on how the array got there. So the program keeps the dearest way to each pair of the two and forgets the others. That gives the exact worst row, up to any length:

```text
$ python3 rows.py arrays
stores per operation, n =            10       32      128      512
grow by 10 places                  1.00     2.88     7.09    26.90
double, shrink at a half           3.70     9.47    33.49   129.50
double, shrink at a quarter        2.50     2.53     2.70     2.74
double, never shrink               2.50     1.97     1.99     2.00
```

![Graph of the dearest row of each length up to 256 operations. Shrinking at a half climbs in steps to 65 stores per operation. Ten places more climbs to 14. Shrinking at a quarter stays under 3](./figures/worst.svg)

*Figure 13: The worst case of whole rows, exact for every length. Only the rule with the quarter keeps a price. The curve of the half reads n/4: a row that fills n/2 places and then dances at the border. Computed by rows.py graph.*

**One value by hand**, shrinking at a half and n = 512: 256 appends cost 256 + 255 = 511 stores. Then 256 operations at the border cost 257 each, 65,792. Together 66,303, or 129.5 per operation.

This is a good test for your own structures too: a class, a price per operation, a potential, and all short rows. It takes seconds and finds borders that nobody thought of.

<a id="pr-14"></a>
## `PR-14` Old Versions
<!-- Proofs & Attacks |  | How the same savings get spent a thousand times -->
The proof has a hidden condition. Mr. Ferenc has **one** jar and one full album. Now imagine a machine that copies his desk on evening 1,024, a thousand times. On each copy stands the same full album, and on each one somebody adds a stamp. A thousand big moves, and the 1,025 coins were only saved once.

That happens in programs when old versions stay usable. A full array with 1,024 values is kept, and a thousand callers each append one value to this same version. Each append copies 1,024 values:

| Row | Real cost | Promised |
|---|---:|---:|
| 1,000 appends, one after the other | 1,024 copies + 1,000 = 2,024 | 1,000 × 3 + 1,025 saved = 4,025 |
| 1,000 appends, each to the same saved version | 1,000 × 1,025 = 1,025,000 | 4,025 |

Structures whose old versions stay usable are called **persistent**. They're normal in functional languages, and the same thing happens wherever a program branches off a saved state: undo, snapshots, one common list of defaults to which each request adds something.

Chris Okasaki showed in his thesis of 1996 how both fit together. If the expensive step is put off (**lazy evaluation**) and its result is remembered, all versions that need it share one result. Then the step is paid for once. His example is the queue of two stacks: put in n values, keep this version, and ask the same version n times for its tail (all but the oldest value). Each time the whole left stack is turned over, n² + n steps in all. Credits that are saved ahead don't work there. He uses debts instead, which have to be paid off before anybody may use the result, and paying a debt twice does no harm.

If you can't do that: for branched versions count the worst case of the single operation, or share the parts that don't change, as trees do.

Source: [[6]](#r6). Program: the fifth line of `rows.py others` in [`PR-12`](#pr-12)

<a id="me-15"></a>
## `ME-15` Real List in Memory
<!-- Measured | What the machine does with the promise | The five fields of a Python list, before and after a move -->
Python's list is this array, and you can look at it while it grows. In memory it begins with five numbers of 8 bytes. The program reads them with `ctypes`, right before and right after an append that moves the values:

```text
$ python3 pylist.py
Python 3.15.3

append 1245            before             after
references                  2                 2
type               4351912936        4351912936
size                     1244              1245
values at        509814030336      509814243328
capacity                 1244              1404

capacities: 4, 8, 16, 24, 32, 40, 52, 64, 76, 92, 108, 128 ... 1056084
1,000,000 appends: 86 growths, 33 of them moved the values, 0.3 values per append
```

- **References and type** are what every Python object has: how many places in the program point to it, and what it is.
- **Size** goes up by 1.
- **Values at** is the address of the buffer, the number of its first byte in memory. It's another one after the append. Whoever had kept the old address would now read memory that belongs to somebody else. In C and C++ this is a common bug.
- **Capacity** grows by about an eighth. The comment in Python's source explains the aim: "enough to give linear-time amortized behavior over a long sequence of appends()". With a factor of 1.125 the formula of [`GR-09`](#gr-09) gives a price of 10 stores.
- **Most growths didn't move anything.** When memory behind the buffer is free, the system may simply make it longer. So counted copies are an upper bound, and the real price is lower than the proof says.

The addresses are different in each run. The capacities aren't: Python 3.9 and 3.15 printed the same ones.

Source: [[4]](#r4). Program: [pylist.py](pylist.py)

<a id="me-16"></a>
## `ME-16` Slowest Single Append
<!-- Measured |  | One append in 16 million takes 13 ms, and what else can make one slow -->
Mrs. Varga doesn't ask for the average. So this program takes the time of **each single** append, 16,777,217 of them with 8 bytes each. It starts with 2,048 places and does it in five ways:

```text
$ python3 append.py
16,777,217 appends, 5 rounds in turns. Times in ns, the clock's own time included
                          per append        longest that grows             longest other first on page
double and copy                 21.1    13069875 to   13999833       38625 to    9925917          1188
two buffers                     20.6       15417 to      19042      634000 to    9795333          1794
two buffers, old kept           20.4       16709 to      28750       43583 to    9689500          1793
reserved                        19.5           0 to          0       25750 to    9743625          1229
reserved and touched            19.0           0 to          0       93084 to    7725084            19

double and copy, smallest of the rounds
    append    this one, ns    longest until the next growth, ns
      2049            6083                    42
      4097            6208                   834
      8193            9334                   875
     16385           15041                  1958
     32769           26875                  1250
     65537           54000                  1417
    131073           95791                  2667
    262145          215875                  2834
    524289          427000                  8208
   1048577          786625                 14583
   2097153         1579125                 18917
   4194305         3243000                 21167
   8388609         6680209                 38625
  16777217        13069875     the row ends here

one move of 8,388,608 values (64 MiB), in us
  copy into fresh pages 5856, the same copy again 1518, give the old ones back 494
without any copying
  touch each of 4,096 fresh pages once 4099, give them back 430
```

![Graph with two logarithmic axes. The time of the 14 appends that grow doubles from step to step, up to more than 10 milliseconds. The longest other append in between stays below 100 microseconds](./figures/append.svg)

*Figure 14: The line is a guide for the eye: twice the values, twice the time. The lower dots show the longest append that did not grow, and they aren't zero. Smallest of 5 rounds for each dot, measured by append.py.*

**The five ways cost the same on average**, about 20 ns with the clock, and gaps this small are a tie. The longest append doesn't: over 10 ms with the move in one piece, and in the quietest round under 0.1 ms where nothing large is copied at once or given back. Two sentences about the same program, both true: "an append takes 20 ns" and "an append can take 13,069,875 ns".

What makes a single append slow? Each cause has a row in which it's switched off:

| Cause | Switched off in | What it costs |
|---|---|---|
| The move itself | reserved | the longest append of all, over 10 ms |
| **Fresh memory**: the system hands out a page when it's first touched | reserved and touched | 1,229 ns for the first append on each page, against 19 ns |
| **Giving back** the old buffer of 64 MiB | two buffers, old kept | 634,000 ns or more in one append |
| **Other work of the computer** interrupts the program | nowhere | even the row with nothing left to do has single appends of 93,084 ns and more |

- **The longest one is the last**, number 16,777,217. It moves 16,777,216 values, 128 MiB. The move before it, number 8,388,609, is half as large and takes half as long.
- **Most of the move isn't copying.** The last lines split the move of 64 MiB: 5,856 µs into fresh pages, and only 1,518 µs for the same copy into pages that are there already. The rest is the system preparing 4,096 new pages. The control run copies nothing and only writes one value into each of 4,096 fresh pages: that alone takes 4,099 µs. This and the plain copy together make about the time of the move.
- **Giving back costs time without any copying too.** 64 MiB from which nothing was ever copied take 430 µs to give back.
- **What holds beyond this Mac**: a system that hands out pages at the first touch makes a large move pay for them, and giving back many pages takes time. The shares belong to this machine, with its pages of 16 KiB and its energy-saving mode. The program also asks the system for each buffer directly. A usual `malloc` may hand out memory that's been touched before, or make the block longer where it is, and then the move is cheaper.
- **Percentiles don't see it.** 14 of 16.8 million appends grow. In a list of p50, p99 and p99.9 (the time that 50, 99 or 99.9 % stay under) there's no trace of them. Only the maximum shows them, or a count of "over 1 ms". [Tail Latency](../../../reliability-performance/performance-laws/tail-latency/README.md) is about this kind of number.
- **Reserving helps against moves and not against fresh memory.** A program that can't wait touches its memory once before the work begins.

Programs: [append.c](append.c), [append.py](append.py)

<a id="sy-17"></a>
## `SY-17` Two Buffers at Once
<!-- In Large Systems | Paying in small parts, fleets, and a jar that exists | How to turn the promise for the row into one for each operation -->
Mr. Ferenc's second cure works in a program too. When the array is full, a second buffer is opened, but nothing moves yet. From then on each append stores its value in the new buffer and moves two old ones along. This is called **incremental copying**, and what it gives is a real worst case: at most 3 stores per append, for each single one.

![Two buffers. In the old one values 1 and 2 have moved and 3 and 4 still count. In the new one stand 1 and 2, then two places kept for 3 and 4, then the new value 5, then three free places](./figures/two-buffers.svg)

*Figure 15: During the move the array is in two pieces. A reader who asks for value 3 needs the old buffer, and one who asks for value 5 the new one. One number, "2 have moved", tells them which.*

**Is it fast enough?** The old buffer has c values, and the new one has c free places. With two per append the move is over after c/2 appends, when half of the free places are still empty. Even one per append would do, just in time.

What it costs:

- **Every read asks first** which buffer to look in, as long as a move is on. In a hash table a search for a missing key looks in both.
- **Two buffers for longer.** Any growth needs both for a moment. Here they stay for half the time until the next growth.
- **Work can hide in "open a buffer".** If the new one has to be filled with zeros, that's c stores in one go again. The measurement above shows the other end: giving the old one back was the longest step. A program that can't wait lets another thread do that, or keeps the memory.
- **If nobody calls, nothing moves.** A quiet structure stays in two pieces.
- **A value that leaves in the middle of a move** must also leave the old buffer. Otherwise it's moved later, on top of a newer value that has taken its place. `pop` in step 4 of [`BY-22`](#by-22) does this with one line.

Two well-known servers do this with their hash tables:

| System | Who moves | How much at a time |
|---|---|---|
| Redis 8.2 | each lookup or change in a table that's moving, and a timer besides | one group of keys, and at most 10 empty ones on the way. The timer: 1 ms in every 100 ms |
| memcached 1.6 | a thread of its own | one group of keys, then it lets the others go on |

Opening the second buffer has its own pause: memcached 1.6.39 stops all its worker threads while it fetches the new table, filled with zeros, and swaps the two. Only the moving afterwards happens beside the normal work.

Redis says in its configuration file for whom even this is too much: with "hard latency requirements" its timer should be off, because now and then an answer can come 2 ms late.

Which promise do you need?

```mermaid
flowchart TB
    A{"Does somebody wait<br/>for a single operation?"} -->|"no: a job, a file,<br/>a report"| B["The promise for the row<br/>is enough"]
    A -->|yes| C{"Do you know<br/>the final size?"}
    C -->|yes| D["Reserve once<br/>at the start"]
    C -->|no| E{"Is the longest step<br/>below your limit?"}
    E -->|yes| B
    E -->|no| F["Two buffers, or<br/>a tree or list<br/>that never moves"]
```

*Figure 16: Three questions. The last one needs a measured maximum, not an average.*

Sources: [[7]](#r7)[[8]](#r8)[[9]](#r9)

<a id="sy-18"></a>
## `SY-18` Synchronized Growth
<!-- In Large Systems |  | Why servers that were started together stand still together -->
Now the visitor's bad evening for a whole company. Servers are started together after an update, and each fills a hash table in its memory. For hours all is well. Then many of them stop at the same time, for two seconds, and the monitoring shows no cause: no new version, no more visitors than before.

**The sum**: a table with 2²⁴ = 16,777,216 entries, 1,000 new ones per second (both set). It's full after 16,777 seconds, 4 hours and 39 minutes. Each entry that moves costs one visit to main memory, about 100 ns (typ): 1.68 seconds in one piece. The program plays 200 fleets for each row:

```text
$ python3 fleet.py
a table with 16777216 entries is full after 4:39:37, its move takes 1.68 s
                                             first        last   at once  at worst
copies of the same data              3     4:39:37     4:39:37         3         3
shares of the load, by chance       60     4:39:28     4:39:45        14        22
each grows at 50 to 100 % full      60     2:21:53     4:38:38         1         3
```

- **Copies of the same data** get the same writes in the same order. So all three are full at the same write, and there's no healthy one left to turn to. This is the dangerous case, because the copies exist to stand in for each other.
- **Servers that share the load** drift apart by chance, but only by seconds: after 16.8 million entries the scatter is √16,777,216 = 4,096 entries, about 4 seconds. In a typical fleet 14 of 60 stand still at once at the worst moment.
- **The cure is chance on purpose.** Each server grows at a share of its own between 50 and 100 % full. The growths are spread over more than two hours. The price: a table that grows at half full has used half of its room.
- **For copies of the same data** the share has to differ from copy to copy. It mustn't be computed from the data, or all copies compute the same one.
- **What the model leaves out**: callers who try again, load that changes over the day, and tables that move in small steps. Those have no pause that could coincide.

You see it before it happens: watch size and capacity of the large tables, not only their memory. When you know the rate, you know the hour.

Program: [fleet.py](fleet.py)

<a id="sy-19"></a>
## `SY-19` A Jar That Exists
<!-- In Large Systems |  | Go's garbage collector keeps real credit for every goroutine -->
Our jar stands only on paper. In the runtime of the language Go it's a field in memory.

Go cleans up unused memory while the program runs. The program must not make new garbage faster than the collector finds the old. So while a collection is running, each goroutine (Go's light thread) that asks for memory has an account. The field is called `gcAssistBytes`, and its comment in the source reads like Mr. Ferenc's rule: if it's positive, the goroutine "has credit to allocate gcAssistBytes bytes without assisting".

1. Each request for memory takes its bytes from the account.
2. Below zero the goroutine is in debt. First it takes credit that the workers in the background have saved.
3. If that isn't enough, it has to help the collector itself before it goes on. It does a bit more than needed, so that it has credit for the next requests.

| | Mr. Ferenc's jar | Go's account |
|---|---|---|
| Where it is | in the proof | in memory, one per goroutine |
| Pays in | every append, 3 coins | work for the collector, one's own or that of the background |
| Takes out | every store | every request for memory |
| Below zero | the proof is wrong | the goroutine has to work first |

The difference: here the program really decides by it. A proof has turned into a control. And it's visible in the same way as the big move, because a request for memory that's usually instant sometimes takes longer: this goroutine is working off its debt.

How a collector finds garbage is told in [Tracing Garbage Collection](../../../languages-compilers/runtime-memory/tracing-garbage-collection/README.md).

Sources: [[10]](#r10)[[11]](#r11)

<a id="rc-20"></a>
## `RC-20` Hot Split in Go & Rust, 2013
<!-- Real Cases | Promises that broke | A function call at a border that became slow, and two languages that gave up on it -->
Uncle Olek's border lay inside the running programs of two languages.

**What people saw.** A Rust program with a tight loop could suddenly become much slower. Brian Anderson of the Rust team wrote about "unpredictable and severe drops in performance", on November 4, 2013. Go had the same trouble and called it the "hot split".

**What happened inside.** Each running thread needs a **stack**, the memory for the function calls that aren't finished. Both languages wanted very many threads, so each began with a small stack. When it was full, the next call got an additional piece, and when this call returned, the piece was given back. Growing and shrinking had the same border.

```mermaid
sequenceDiagram
    participant L as Loop
    participant S as Stack, nearly full
    participant M as Memory
    L->>S: call a small function
    S->>M: no room: fetch a new piece
    M-->>S: here
    S-->>L: function returns
    S->>M: piece is empty: give it back
    Note over L,M: the loop goes round, and all of it happens again
```

*Figure 17: One call, one piece more. One return, one piece less. If the border happens to lie inside a loop, each round pays for both.*

**The cause** is a border that's crossed again and again. Each crossing switches to another piece, and fetches and frees it as well. Anderson adds that it's expensive even if the piece is kept for the next time, because the switch itself has a cost. So waiting longer before giving back, the cure for the albums, only takes away a part of it here. Nothing is copied, unlike with the albums, and the promise breaks all the same: between two expensive steps there's no cheap work that could pay for them.

**What was changed.** Rust gave up the pieces. Anderson's mail announces it: the team would rely on the operating system instead, which hands out large stacks page by page. Go 1.3, tagged in June 2014, changed to one connected stack: if it's full, all of it moves to a larger place. The release notes say that this "amortizes well and eliminates the old 'hot spot' problem". Today's source shows both rules of this page: the new stack is twice as large, and the collector only halves a stack of which less than a quarter is used.

**In the language of the scene**: Uncle Olek used to add a thin second album for one stamp and to throw it away the next day. Now he keeps a single one, doubles it when it's full, and halves it only when less than a quarter is used.

Sources: [[12]](#r12)[[13]](#r13)[[14]](#r14)[[15]](#r15)

<a id="rc-21"></a>
## `RC-21` Exact Reservations, 2026
<!-- Real Cases |  | How a line that should save work turned twice as many places into one more -->
Dilys's thrifty album was in two well-known C++ libraries, and both times it came in through a line that looks like good care: `reserve`, "make room for so many".

**What people saw.** `unordered_dense` is a hash map for C++. A user filled its variant with segments, whose values lie in blocks of a fixed size, and measured:

| Entries | Before, s | Repaired, s |
|---:|---:|---:|
| 1,000,000 | 0.333 | 0.210 |
| 2,000,000 | 1.331 | 0.443 |
| 4,000,000 | 5.391 | 1.022 |
| 8,000,000 | 21.804 | 2.301 |

Before the repair, twice the entries took four times as long. That's the sign of n².

![Graph with two logarithmic axes. With reserve(size + 1) the time climbs from 0.05 to 21.8 seconds between a quarter million and 8 million entries. Repaired, it ends at 2.3 seconds](./figures/reserve.svg)

*Figure 18: Up to half a million entries nobody would have noticed. Drawn by figures/draw.py. Values as the report prints them, from its author's computer.*

**The cause** was one line. The map keeps a small array with the addresses of its blocks. Before each new block, version 4.9.0 called

```cpp
m_blocks.reserve(m_blocks.size() + 1);
```

The aim was a good one: if memory runs out, nothing should get lost halfway. But the usual C++ libraries take `reserve` at its word and make room for **exactly** that many. So the array was full again after each block, and the next block copied all addresses once more. The line switched the doubling off.

**What was changed.** On August 10, 2026 the repair was merged: reserve only when the array is full, and then for a larger number that grows by a factor.

**The second one** is in ROOT, the software with which physicists at CERN analyze their measurements. A function appended whole arrays and said `reserve(size + n)` before each of them. Its commit of November 23, 2026 tells about a model of the ATLAS experiment: one step took 29 seconds with 18 channels (parts of the model) and 35 minutes with 36. The array held 24.6 million numbers of 8 bytes, about 200 MB, and was copied on every call. The repair took the line out.

- **The numbers don't fit n² alone.** Twice the channels would then mean four times the time, and 35 minutes are 72 times 29 seconds. The commit doesn't say why. It doesn't say either how many calls and values the smaller model had.
- **The rule**: `reserve` belongs once before a loop, with the final number. Inside a loop it has to grow by a factor, or it has to go.

**In the language of the scene**: somebody told Mr. Ferenc to buy a larger album in good time, every evening, with exactly one more place.

Sources: [[16]](#r16)[[17]](#r17)[[18]](#r18)

# Build your own
An array that grows, a jar that must never run dry, and the two rules that break it. You need Python 3.9 or later and nothing else. Steps 1 and 2 are printed whole. Of the later ones you see the core, and the rest, which only runs and prints it, is in the linked file. Put all files into one folder, because most of them import an earlier one, open a terminal there and type for example `python3 step1.py`.

<a id="by-22"></a>
## `BY-22` Array & Jar in Five Steps
<!-- Build Your Own | From one place to a tested promise | About 200 lines, and the promise tested on every short row -->
**Step 1: an array that grows.** Python's own list grows by itself, so here it only plays the part of a buffer with a fixed number of places. Each store is counted.

```python
# step1.py: an array that grows, and a counter for every store
class Array:
    def __init__(self):
        self.buffer = [None]                    # room for one value
        self.size = 0
        self.stores = 0                         # values written into a place so far

    def append(self, value):
        if self.size == len(self.buffer):       # full: move first
            self.move(2 * len(self.buffer))
        self.buffer[self.size] = value
        self.size += 1
        self.stores += 1

    def move(self, capacity):
        new = [None] * capacity
        for i in range(self.size):
            new[i] = self.buffer[i]
            self.stores += 1
        self.buffer = new


if __name__ == "__main__":
    array = Array()
    print("append  capacity  stores now  in all  per append")
    for n in range(1, 18):
        before = array.stores
        array.append("stamp %d" % n)
        print("%6d  %8d  %10d  %6d  %10.2f" % (
            n, len(array.buffer), array.stores - before, array.stores, array.stores / n))
    assert array.stores == 17 + 1 + 2 + 4 + 8 + 16
```

```text
$ python3 step1.py
append  capacity  stores now  in all  per append
     1         1           1       1        1.00
     2         2           2       3        1.50
     3         4           3       6        2.00
     4         4           1       7        1.75
     5         8           5      12        2.40
     6         8           1      13        2.17
     7         8           1      14        2.00
     8         8           1      15        1.88
     9        16           9      24        2.67
    10        16           1      25        2.50
    11        16           1      26        2.36
    12        16           1      27        2.25
    13        16           1      28        2.15
    14        16           1      29        2.07
    15        16           1      30        2.00
    16        16           1      31        1.94
    17        32          17      48        2.82
```

Look at the last column: it jumps with each growth and sinks again, and it never reaches 3.

**Step 2: the jar.** Each append pays in 3 coins and takes one out per store. New is the check after each append: the jar may not go below zero, and the formula 2 × size − capacity + 1 has to say the same as the counted coins.

```python
# step2.py: every append puts coins into a jar, every store takes one out
import sys
from step1 import Array


class JarArray(Array):
    def __init__(self, coins):
        super().__init__()
        self.coins = coins
        self.jar = 0

    def append(self, value):
        before = self.stores
        super().append(value)
        self.jar += self.coins - (self.stores - before)


if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) > 1 else "3"
    if word not in ("1", "2", "3", "4"):
        sys.exit("How many coins per append? Say 1, 2, 3 or 4.")
    array = JarArray(int(word))
    print(" appends     stores  coins paid  left in the jar")
    for n in range(1, 1_000_001):
        array.append(n)
        if array.jar < 0:
            print("%8d  the jar is %d short: %d coins are too few" % (n, -array.jar, array.coins))
            break
        if array.coins == 3:                    # the potential says the same without counting
            assert array.jar == 2 * array.size - len(array.buffer) + 1
        if n in (16, 17, 1_024, 1_025, 1_000_000):
            print("%8d  %9d  %10d  %15d" % (n, array.stores, n * array.coins, array.jar))
```

```text
$ python3 step2.py
 appends     stores  coins paid  left in the jar
      16         31          48               17
      17         48          51                3
    1024       2047        3072             1025
    1025       3072        3075                3
 1000000    2048575     3000000           951425
```

1,000,000 appends, and not one of them found the jar empty. The line of append 1,025 is Mr. Ferenc's long evening: 3,072 stores, 3,075 coins, 3 left. **Break it**: `python3 step2.py 2` pays two coins only. Its output is in [`CO-07`](#co-07), and it ends at append 5.

**Step 3: values leave.** The new class inherits everything and adds `pop`. The word behind the program's name chooses the rule.

```python
# step3.py: values can leave, and an empty array gives room back
import sys
from step1 import Array


class ShrinkingArray(Array):
    def __init__(self, rule):
        super().__init__()
        self.share = {"half": 2, "quarter": 4}[rule]    # shrink at 1/2 or at 1/4

    def pop(self):
        if self.size == 0:
            raise IndexError("pop from an empty array")
        self.size -= 1
        value = self.buffer[self.size]
        self.buffer[self.size] = None
        self.stores += 1
        if len(self.buffer) > 1 and self.size * self.share <= len(self.buffer):
            self.move(len(self.buffer) // 2)
        return value
```

Whole file: [step3.py](build/step3.py).

**Break it**: `half` is Uncle Olek. Both outputs are in [`GR-10`](#gr-10): 513 stores per operation against 1.5.

**Step 4: two buffers.** Nothing big ever happens. The `assert` is the promise that the old buffer is empty before the new one is full. `pop` cuts the value out of the old buffer too, if it still lies there. This array doesn't give back room.

```python
# step4.py: two buffers, and two old values move with every append
from itertools import product


class SteadyArray:
    def __init__(self):
        self.old, self.new = [], [None]
        self.moved = 0                          # old values that have moved already
        self.size = 0
        self.stores = 0

    def append(self, value):
        if self.size == len(self.new):          # full: open a second buffer, move nothing yet
            assert self.moved == len(self.old), "the last move isn't finished"
            self.old, self.new = self.new, [None] * (2 * len(self.new))
            self.moved = 0
        self.new[self.size] = value
        self.size += 1
        self.stores += 1
        for _ in range(2):
            if self.moved < len(self.old):
                self.new[self.moved] = self.old[self.moved]
                self.moved += 1
                self.stores += 1

    def pop(self):
        value = self.get(self.size - 1)
        self.size -= 1
        if self.size < len(self.old):           # it must not be moved later
            del self.old[self.size:]
            self.moved = min(self.moved, self.size)
        return value

    def get(self, i):
        if not 0 <= i < self.size:
            raise IndexError(i)
        waiting = self.moved <= i < len(self.old)
        return self.old[i] if waiting else self.new[i]
```

Whole file: [step4.py](build/step4.py).

```text
$ python3 step4.py
append  1024: 1 stores,    0 old values still wait
append  1025: 3 stores, 1022 old values still wait
append  1535: 3 stores,    2 old values still wait
append  1536: 3 stores,    0 old values still wait
1,000,000 appends: 2048575 stores, and never more than 3 for one append
2,048 rows with pops in the middle of a move: every value in its place
```

As many stores as in step 2, but in equal parts. The last line tries every row of 10 appends and pops, begun in the middle of a move. **Break it**: delete the two lines behind `if self.size < len(self.old)` and the `if` itself, and a value is wrong. One thing is hidden: `[None] * n` fills the new buffer in one go, and the program doesn't count that. The language C can fetch memory without filling it.

**Step 5: try every row.** This is the test from [`PR-13`](#pr-13), with its output there. It knows nothing about borders and finds the bad one all the same.

```python
# step5.py: every row of up to 10 operations, held against the promise after each step
from itertools import product
from step3 import ShrinkingArray


def potential(array):
    size, capacity = array.size, len(array.buffer)
    return 2 * size - capacity if 2 * size >= capacity else capacity / 2 - size


def play(rule, row):
    """What the row cost, and whether a step or the sum so far was dearer than promised."""
    array = ShrinkingArray(rule)
    promised, dear_step, dear_sum = potential(array), False, False
    for operation in row:
        stores, before = array.stores, potential(array)
        if operation == "+":
            array.append("stamp")
        elif array.size:
            array.pop()
        else:
            return None                         # nothing to take out: not a row
        price = 3 if operation == "+" else 2
        promised += price
        assert potential(array) >= 0
        dear_step |= array.stores - stores + potential(array) - before > price
        dear_sum |= array.stores > promised
    return array.stores, dear_step, dear_sum
```

Whole file: [step5.py](build/step5.py).

The other programs of this page print its tables: `rows.py arrays`, `rows.py others`, `fleet.py`, `pylist.py` and, on a Mac with developer tools, `append.py`.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Five exercises from a sum by hand to a second proof -->
**1. By hand.** An array starts with 1 place and doubles. How many stores do 100 appends take, and how many of the 300 coins are left?

<details><summary>Answer</summary>

The growths copy 1 + 2 + 4 + 8 + 16 + 32 + 64 = 127 values, and with the 100 new ones that's 227 stores. 73 coins are left. The formula says the same: 2 × 100 − 128 + 1 = 73. [answer1.py](build/answer1.py) counts:

```text
$ python3 answer1.py
stores 227 | coins 300 | jar 73 = 2 x 100 - 128 + 1
```

</details>

**2. Three times as many.** The array grows by a factor of 3 instead of 2. Which price is enough now? Guess first: more or less than 3?

<details><summary>Answer</summary>

Less: 2.5. Between two growths c values become 3c, so 2c new ones pay for the next move of 3c values: 1.5 coins each, and one for the own store. The larger the factor, the closer the price comes to 2, and the more room stands empty: right after a growth by 4 nearly three quarters.

Program: [answer2.py](build/answer2.py).

```text
$ python3 answer2.py
factor 2: 3.000 coins per append, formula 1 + 2/1
factor 3: 2.500 coins per append, formula 1 + 3/2
factor 4: 2.333 coins per append, formula 1 + 4/3
```

</details>

**3. A queue of two stacks.** A stack gives back the newest value first, a queue the oldest. Values come in on the left stack. Whoever wants the oldest value takes it from the right one. If that's empty, the whole left stack is turned over into it. Write it, find a price for "put" and "get", and test all rows of up to 10.

<details><summary>Answer</summary>

Each value is put in (1 step), turned over once (2 steps: out and in) and taken out (1 step). So "put" pays 3 and "get" pays 1. The potential is 2 × the number of values on the left.

```python
class Queue:
    def __init__(self):
        self.left, self.right, self.steps = [], [], 0

    def put(self, value):
        self.left.append(value)
        self.steps += 1

    def get(self):
        if not self.right:                      # turn the whole left stack over
            while self.left:
                self.right.append(self.left.pop())
                self.steps += 2
        self.steps += 1
        return self.right.pop()
```

Whole file, with the test: [answer3.py](build/answer3.py).

```text
$ python3 answer3.py
525 rows: 3 coins per put and 1 per get are always enough
```

</details>

**4. Up and down.** ([`PR-12`](#pr-12) explains bits and flips.) A binary counter that also counts down breaks its promise at 1,023 and 1,024, where 11 bits flip in each direction. Find a way to count up and down with a small amortized price.

<details><summary>Answer</summary>

Take two counters that only go up, one for the steps up and one for the steps down. The value is their difference. Each step costs less than 2 flips, amortized. The price: reading needs a subtraction, and both counters keep growing even if the value stays small.

Program: [answer4.py](build/answer4.py).

```text
$ python3 answer4.py
1,000 steps at the border: 11000 flips with one counter, 1996 with two
```

</details>

**5. One instead of two.** Step 4 moves two old values with each append. Is one enough? Think of the last moment before the new buffer is full, then change the program.

<details><summary>Answer</summary>

Yes, exactly. c old values have to move, and c new ones come before the next growth. The last old value moves with the last append before it. There's no reserve then, and each append costs 2 stores at most, but the two buffers stay all the time.

```python
# answer5.py: is one old value per append enough?
from step4 import SteadyArray


class Tight(SteadyArray):
    def append(self, value):
        if self.size == len(self.new):
            assert self.moved == len(self.old), "the last move isn't finished"
            self.old, self.new, self.moved = self.new, [None] * (2 * len(self.new)), 0
        self.new[self.size] = value
        self.size += 1
        if self.moved < len(self.old):          # one, where step4 moves two
            self.new[self.moved] = self.old[self.moved]
            self.moved += 1
```

Whole file: [answer5.py](build/answer5.py).

```text
$ python3 answer5.py
append 2047: 1 old values still wait
append 2048: 0 old values still wait
5,000 appends, every value in its place
```

</details>

# Reference
The errors, potentials, words and sources, to look things up.

<a id="rf-24"></a>
## `RF-24` Common Mistakes
<!-- Reference | To look things up | What people get wrong about amortized costs -->
| What people say | What's right |
|---|---|
| "Amortized means average, so with bad luck it's slower." | There's no luck in it. The promise holds for the worst row of operations that exists. |
| "Append is O(1), so no append is slow." | The amortized cost is O(1). One append of n may copy all values: over 10 ms in the measurement of this page. |
| "Doubling wastes room, so I grow by 1,000 places at a time." | Then n appends copy about n²/2,000 values. With a million that's 500 per append. |
| "`reserve` always helps." | Once before the loop. In front of each append, with the exact number, it makes n² out of n. |
| "Grow when full, shrink at half full: that's symmetric." | It's thrashing. After a move both borders have to be a fixed share of the size away. |
| "The p99 is fine, so nobody waits." | 14 slow ones among 16.8 million are in no percentile that's usually drawn. Look at the maximum. |
| "Amortized O(1) also holds for saved versions." | The credit is there only once. If a thousand callers go on from the same full version, each pays for the whole move. |
| "The jar is a variable in my program." | It exists only in the proof. (Go's collector is an exception, on purpose.) |

<a id="rf-25"></a>
## `RF-25` Potentials & Formulas
<!-- Reference |  | Four structures with their potentials, and the sums of this page -->
| Structure | Expensive step | Potential Φ | Amortized |
|---|---|---|---|
| Array that doubles | copies everything | 2 × size − capacity + 1 | append 3 |
| ... and halves at a quarter | copies everything, both ways | 2 × size − capacity from half full on, capacity/2 − size below | append 3, removal 2 |
| Binary counter, only up | carry through all ones | number of ones | 2 flips |
| Queue of two stacks | turns the left stack over | 2 × values on the left | put 3, get 1 |
| Splay tree | turns a deep key up to the root | sum of log₂ of all subtree sizes | search 3 log₂ n + 1 turns |

| Quantity | Formula | Here |
|---|---|---|
| Amortized cost | real cost + Φ after − Φ before | 1,025 + 3 − 1,025 = 3 |
| Sum of a row | real costs ≤ amortized costs + Φ at the start, if Φ is never below 0 | 1,000,000 appends: 2,048,575 ≤ 3,000,000 |
| Copies with doubling | 2c − 1, c = the last capacity that was full | 1,048,575 |
| Price with factor g | less than 1 + g/(g − 1) | 3, or 4 for 1.5 |
| Copies with k places more | about n²/(2k) | 49,500 for n = 1,000, k = 10 |

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | The words of this page in one sentence each -->
| Word | Meaning |
|---|---|
| **Accounting method** | Give each operation a price and show that the savings never go below zero. Also: banker's view. |
| **Aggregate method** | Add up the real costs of the whole row and divide by its length. |
| **Amortized cost** | A price per operation that covers every row of them that begins with an empty structure, also the worst. If it begins later, what was saved before is added once. |
| **Capacity** | How many values fit into the buffer. |
| **Credit** | What cheap operations have paid ahead. |
| **Incremental copying** | Move a few old values with each operation, so that none is expensive. |
| **Persistent** | Old versions stay usable after a change. |
| **Potential (Φ)** | A number computed from the state that says how much must be saved by now. Also: physicist's view. |
| **Store** | One value written into one place, the unit of cost on this page. |
| **Thrashing** | Expensive steps back and forth at a border, without any use. |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Tarjan, "Amortized Computational Complexity", SIAM Journal on Algebraic and Discrete Methods 6(2), 1985 [link](https://www.math.u-szeged.hu/~hajnal/courses/MSc_AlgoBony/2023/Tarjan.pdf) | `read` |
| <a id="r2"></a>2 | Working draft of the C++ standard, class template vector (opened in December 2026) [link](https://eel.is/c++draft/vector) | `read` |
| <a id="r3"></a>3 | Java SE 25, class ArrayList [link](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayList.html) | `read` |
| <a id="r4"></a>4 | CPython 3.14.2, Objects/listobject.c, list_resize [link](https://raw.githubusercontent.com/python/cpython/v3.14.2/Objects/listobject.c) | `read` |
| <a id="r5"></a>5 | Sleator, Tarjan, "Self-Adjusting Binary Search Trees", Journal of the ACM 32(3), 1985 [link](https://www.cs.cmu.edu/~sleator/papers/self-adjusting.pdf) | `read` |
| <a id="r6"></a>6 | Okasaki, "Purely Functional Data Structures", PhD thesis, Carnegie Mellon University, 1996 [link](https://www.cs.cmu.edu/~rwh/students/okasaki.pdf) | `read` |
| <a id="r7"></a>7 | Redis 8.2.0, src/dict.c, dictRehash and _dictRehashStep [link](https://raw.githubusercontent.com/redis/redis/8.2.0/src/dict.c) | `read` |
| <a id="r8"></a>8 | Redis 8.2.0, redis.conf, activerehashing [link](https://raw.githubusercontent.com/redis/redis/8.2.0/redis.conf) | `read` |
| <a id="r9"></a>9 | memcached 1.6.39, assoc.c, assoc_maintenance_thread [link](https://raw.githubusercontent.com/memcached/memcached/1.6.39/assoc.c) | `read` |
| <a id="r10"></a>10 | Go 1.26.0, src/runtime/runtime2.go, gcAssistBytes [link](https://raw.githubusercontent.com/golang/go/go1.26.0/src/runtime/runtime2.go) | `read` |
| <a id="r11"></a>11 | Go 1.26.0, src/runtime/mgcmark.go, gcAssistAlloc [link](https://raw.githubusercontent.com/golang/go/go1.26.0/src/runtime/mgcmark.go) | `read` |
| <a id="r12"></a>12 | Anderson, "Abandoning segmented stacks in Rust", rust-dev, November 4, 2013 [link](https://web.archive.org/web/20131107015411/https://mail.mozilla.org/pipermail/rust-dev/2013-November/006314.html) | `read` |
| <a id="r13"></a>13 | Go 1.3 release notes, in the source at go1.3.3 [link](https://raw.githubusercontent.com/golang/go/go1.3.3/doc/go1.3.html) | `read` |
| <a id="r14"></a>14 | Go, commit of the tag go1.3 with its date [link](https://api.github.com/repos/golang/go/commits/go1.3) | `read` |
| <a id="r15"></a>15 | Go 1.26.0, src/runtime/stack.go, newstack and shrinkstack [link](https://raw.githubusercontent.com/golang/go/go1.26.0/src/runtime/stack.go) | `read` |
| <a id="r16"></a>16 | unordered_dense, pull request 188, "Fix potential quadratic complexity caused by reserve(size + 1)", August 2026 [link](https://api.github.com/repos/martinus/unordered_dense/pulls/188) | `read` |
| <a id="r17"></a>17 | unordered_dense, the changed lines of pull request 188 [link](https://api.github.com/repos/martinus/unordered_dense/pulls/188/files) | `read` |
| <a id="r18"></a>18 | ROOT, commit "Avoid quadratic copying in CodegenContext::buildArg", November 23, 2026 [link](https://api.github.com/search/commits?q=%22CodegenContext%22+quadratic+copying+buildArg&per_page=3) | `read` |
