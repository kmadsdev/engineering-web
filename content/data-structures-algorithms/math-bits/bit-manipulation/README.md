<!-- HP-04.59 | deep | M -->
# Bit Manipulation
`HP-04.59` [Data Structures & Algorithms](../../README.md) › Algorithms › Math & Bits · about 53 minutes

A computer can answer the same yes-or-no question for 64 people in one step, because it keeps the answers in one number, side by side. Search engines, file permissions, chess programs and the numbers under posts on X live from it. After this page you can explain the trick at dinner, use masks and shifts without their traps, choose between a bitmap and a list, and build a small compressed bitmap yourself.

**Needs**: [Arrays & Dynamic Arrays](../../linear-structures/arrays-dynamic-arrays/README.md). **Leads to**: [Bloom Filters](../../probabilistic-structures/bloom-filters/README.md), [Hash Functions](../../hash-based-structures/hash-functions/README.md), [Segment & Fenwick Trees](../../trees/segment-fenwick-trees/README.md), [SIMD Instructions](../../../hardware-silicon/cpu-execution/simd-instructions/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 7 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Pen-Friend Cards</a></td><td>How one look answers a question about sixteen people</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Coins on the Lights</a></td><td>How to read the names from the card without looking at all sixteen places</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Holes to Bits</a></td><td>The same cards inside a computer, their words, and where you used them today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 12 minutes</td></tr>
    <!-- Bit Operations -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Bit Operations</h3>
    <h8>Reading and changing single places</h8></td>
    <td nowrap><code>BO-04</code></td><td><a href="#bo-04">Bits & Place Values</a></td><td>What the ones and zeros of a number are worth, and how to write them short</td></tr>
    <tr><td nowrap><code>BO-05</code></td><td><a href="#bo-05">AND, OR, XOR & NOT</a></td><td>Which of the four operators answers which question</td></tr>
    <tr><td nowrap><code>BO-06</code></td><td><a href="#bo-06">Shifts & Masks</a></td><td>How to punch, close and ask for one single place</td></tr>
    <!-- Bitsets -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Bitsets</h3>
    <h8>Sets of members</h8></td>
    <td nowrap><code>BS-07</code></td><td><a href="#bs-07">Bitmask Sets</a></td><td>When a set fits into one number, and what your language calls it</td></tr>
    <tr><td nowrap><code>BS-08</code></td><td><a href="#bs-08">Flag Columns</a></td><td>Why eight yes-or-no answers in one database column are handy at first</td></tr>
    <tr><td nowrap><code>BS-09</code></td><td><a href="#bs-09">Bitmaps vs Lists</a></td><td>From how many members on the card beats the slip of paper</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 23 minutes</td></tr>
    <!-- Integer Tricks -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Integer Tricks</h3>
    <h8>Two's complement and shifts</h8></td>
    <td nowrap><code>TC-10</code></td><td><a href="#tc-10">Two's Complement & Lowest Set Bit</a></td><td>Why x & (x - 1) removes exactly the lowest one</td></tr>
    <tr><td nowrap><code>TC-11</code></td><td><a href="#tc-11">Shift Semantics & Sign Extension</a></td><td>What 1 &lt;&lt; 32 gives, and how a byte becomes a negative index</td></tr>
    <!-- Bit Instructions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Bit Instructions</h3>
    <h8>Count, find, collect</h8></td>
    <td nowrap><code>BI-12</code></td><td><a href="#bi-12">Population Count & Rank</a></td><td>How to count 64 lights without looking at 64 places</td></tr>
    <tr><td nowrap><code>BI-13</code></td><td><a href="#bi-13">Leading Zeros, PEXT & PDEP</a></td><td>Finding the first light, and collecting scattered bits into a small number</td></tr>
    <tr><td nowrap><code>BI-14</code></td><td><a href="#bi-14">Branchless Selection</a></td><td>How a comparison becomes a mask, and when that is slower</td></tr>
    <!-- Bitmap Indexes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Bitmap Indexes</h3>
    <h8>A billion members</h8></td>
    <td nowrap><code>BM-15</code></td><td><a href="#bm-15">Bitwise Filtering</a></td><td>What the filter of three cards costs, and why the order of the loops decides</td></tr>
    <tr><td nowrap><code>BM-16</code></td><td><a href="#bm-16">Roaring Bitmaps</a></td><td>How cards and slips live in one format, byte by byte</td></tr>
    <!-- Packed Fields -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Packed Fields</h3>
    <h8>Several numbers in one</h8></td>
    <td nowrap><code>PF-17</code></td><td><a href="#pf-17">Bit Fields & Snowflake IDs</a></td><td>How a date and a post ID share the places of one number</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two failures and one success</h8></td>
    <td nowrap><code>RC-18</code></td><td><a href="#rc-18">MySQL's Password Check, 2012</a></td><td>One in 256 wrong passwords opened the database</td></tr>
    <tr><td nowrap><code>RC-19</code></td><td><a href="#rc-19">Twitter's IDs in JavaScript, 2010</a></td><td>New post IDs that browsers would have rounded</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Redis Bitmaps at Spool, 2011</a></td><td>128 million users counted in 50 ms, and where the time really went</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one hole to Roaring</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">Bit Set in Five Steps</a></td><td>A card, coins, a count, a million members, and blocks</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Two Ways to Break It</a></td><td>A byte that reads the neighbor's memory, and a password check that says yes</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Four changes, from ten minutes to an evening, with answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>Seven sentences that sound right and aren't</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Bit Idioms</a></td><td>Sixteen expressions with their value for 180</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>The words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A club of pen friends, a kitchen table and a lamp. No computer needed.

<a id="id-01"></a>
## `ID-01` Pen-Friend Cards
<!-- The Idea | A scene | How one look answers a question about sixteen people -->
A club for pen friends has 16 members all over the world. Mirela and Tobias run it from a kitchen table. One evening somebody asks: "Who in Brazil would write to me?" A good match lives in Brazil, wrote a letter this year, and hasn't asked for a pause. Who is it?

![Left, Tobias walks down a list of names with a pencil. Right, Mirela holds two cards with holes over a lamp, and light comes through at five places](./figures/scene.svg)

*Figure 1: Tobias asks his questions name by name. Mirela asks the first two for all sixteen people at once.*

**Tobias has a list of names.** He starts with Ada. Did she write this year? No. Next is Bela. She did, but she doesn't live in Brazil. With 16 names and three questions he looks up to 48 times.

**Mirela has cards.** Each card stands for one property, such as "lives in Brazil". It has 16 places, and each place belongs to one member, always the same one: place 0 is Ada, 1 Bela, 2 Caio, 3 Davi, 4 Elis, 5 Flora, 6 Gil, 7 Hugo, 8 Ines, 9 Joana, and so on. The places are counted from the right. A **hole** means yes. No hole means no.

She lays the card "wrote this year" on the card "Brazil" and holds both over a lamp. Light comes through only where **both** cards have a hole: at 2, 4, 5, 7 and 9. One look, and all sixteen people are answered.

![Five rows of sixteen places. The cards active and Brazil share five holes. With the card letters welcome on top, four are left](./figures/stack.svg)

*Figure 2: Follow place 9 from top to bottom. Joana is active and lives in Brazil, but she asked for a pause, and the last card covers her.*

**The third question is harder.** The card "paused" has a hole at 3 and 9, for Davi and Joana. But Mirela wants the people who are **not** paused, and a lamp can't show a hole that isn't there. So she punches a counter-card with the title "letters welcome". It has a hole exactly where "paused" has none. Now three cards lie on the lamp, and four lights are left: Caio, Elis, Flora and Hugo.

People really worked like this. A guide from 1970 describes it for libraries of scientific articles: one card per topic, one place per article. The reader lays "immunodiffusion" on "New Zealand", holds both to the light, and sees which articles are about both. A card of 10 by 10 inches had room for about 10,000 articles. [[1]](#r1)

<a id="id-02"></a>
## `ID-02` Coins on the Lights
<!-- The Idea |  | How to read the names from the card without looking at all sixteen places -->
The card shows four lights. Now Mirela needs the names, one after the other, and she doesn't want to check the twelve dark places. She has a habit for that: write down the lowest light, which is the one farthest to the right, and put a coin on it. Then the next light is the lowest one.

![Four pictures of the same card. A coin covers place 2, then 4, then 5, then 7, and the notepad grows by one name each time](./figures/coins.svg)

*Figure 3: Four lights, four coins, four names. The dark places cost her nothing.*

With four lights she needs four turns, not sixteen. If only one light shone, she'd be done after one. Remember the coin: a computer does exactly this, and it needs only a subtraction to know where the coin goes.

**When a card is a waste.** Three members collect stamps with whales. A card for them has three holes and a lot of empty cardboard. With 16 members nobody minds. With a million members Mirela would take a slip of paper instead and write down three numbers. So a full property gets a card, and a rare one gets a slip.

<a id="id-03"></a>
## `ID-03` From Holes to Bits
<!-- The Idea |  | The same cards inside a computer, their words, and where you used them today -->
A computer has no cardboard, but it has numbers, and inside it every number is a row of places that are 1 or 0. A hole is a 1. No hole is a 0. So a whole card is **one number**.

![Eight places. The holes at 7, 5, 4 and 2 become ones, which are worth 128, 32, 16 and 4, together 180](./figures/number.svg)

*Figure 4: Each place is worth twice as much as its right neighbor. Mirela's four lights are the number 180.*

A processor, the part of a computer that calculates, lays two such numbers on top of each other in one step. On a usual computer or phone they have 64 places, so one step answers a question for 64 people.

| Word | At the kitchen table | In plain words |
|---|---|---|
| **Bit** | one place on a card | a 1 or a 0, one yes or no |
| **Word** | a card with 64 places | the number that a processor handles in one step |
| **Bitmap** | a very long card, made of many words | one yes or no for each member, in a fixed order |
| **AND** | two cards over the lamp | 1 where both have a 1 |
| **NOT** | the counter-card | every 1 becomes 0, and every 0 becomes 1 |
| **Mask** | a card that says which places you mean | a number you lay over another one to pick bits |
| **Popcount** | counting the lights | how many ones a number has |

**Where the picture stops being true**
- Mirela sees all lights at once, however large the card is. A processor takes 64 places in one simple step, then the next 64. Special ones take 512.
- She can't close a hole again. A computer turns a 1 back into a 0 as easily as the other way.
- She has to punch the counter-card first. A computer makes it on the way, in one step, and doesn't need to keep it.
- All her 16 places belong to somebody. A computer's row often has unused places at the end, and NOT turns those into "yes" as well.

**Where you've met it**
- A [search engine](../../../data-storage/database-families/search-engines/README.md) remembers the answer to a filter such as "in stock" as a card for all its documents. [[2]](#r2)
- The lock on a file in Linux or macOS, "you may read it, others may not", is a row of nine bits.
- A chess program keeps "where are the white pawns?" as one card with 64 places, one per square.
- The long number in the address of a post on X holds the time, a machine and a counter, side by side in one number.

**In one breath**: Give every person a fixed place, and write each property as a row of ones and zeros in one number, a 1 for yes and a 0 for no. Laying two rows on top of each other then answers a question for 64 people in one step, because a 1 is left only where both rows have a 1. And for a property that very few people have, a short list of their numbers is cheaper than a long row.

But how do you punch one hole into a number? And from how many people on is the slip better than the card?

# Level 2: How it works
The club has become an app with 1,000 million members. The cards are now rows of bits in memory, and a program lays them on top of each other.

A few words first. A **byte** is 8 bits. A **MB** is a million bytes, a **GB** 1,000 million. A **core** is the part of a processor that runs one program at a time, and an **instruction** is one step of it, such as "AND these two numbers". A **register** is a place inside the core for one word. **Memory** is outside and much slower. A **ms** is a thousandth of a second, a **ns** a thousandth of a thousandth of a ms.

```mermaid
flowchart LR
    A["active<br/>125 MB"] --> AND["AND<br/>64 members per step"]
    B["Brazil<br/>125 MB"] --> AND
    P["paused<br/>125 MB"] --> N["NOT"]
    N --> AND
    AND --> C["popcount<br/>how many?"]
    AND --> L["lowest bit<br/>who?"]
```

*Figure 5: The kitchen table as a program. Every arrow carries 64 members at a time.*

Somebody opens the app and asks for pen friends in Brazil. This happens:

1. The program finds the three bitmaps: active, Brazil, paused.
2. It loads the first word of each. That's members 0 to 63.
3. It calculates `active & brazil & ~paused`. The sign `&` is AND, and `~` is NOT.
4. If the question was "how many?", it counts the ones in the result. If it was "who?", it takes the lowest one, then the next, as Mirela does with her coins.
5. It goes on with members 64 to 127, and so on. 1,000 million members are 15,625,000 words.

## Reference app
| Parameter | Value | Origin |
|---|---|---|
| Members | 1,000 million, numbered from 0 | set |
| Active | 40 % = 400 million | set |
| Brazil | 5 % = 50 million | set |
| Paused | 0.1 % = 1 million | set |
| One bitmap | 1,000 million / 8 = 125 MB | calc |
| One member number in a list | 4 bytes | set |
| Speed of one core | 3,700 million ticks per second | set |
| What one core reads from memory | 37 GB per second | typ [[3]](#r3) |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="bo-04"></a>
## `BO-04` Bits & Place Values
<!-- Bit Operations | Reading and changing single places | What the ones and zeros of a number are worth, and how to write them short -->
In the number 180 the 8 stands for 80, because of its place. Bits work the same way, only that each place is worth twice its right neighbor and not ten times: 1, 2, 4, 8, 16, 32, 64, 128. That's why Mirela counts from the right. Place 0 is worth 1 in a small number and in a large one.

Long rows of bits are hard to read, so programmers cut them into groups of four and write one sign per group. Four bits have 16 patterns: `0` to `9`, then `a` to `f` for 10 to 15. That's **hexadecimal**, or hex, and it starts with `0x`.

| Card | Bits | Hex | Number |
|---|---|---|---:|
| active | `0101 1011 1111 0110` | `0x5bf6` | 23,542 |
| Brazil | `0010 0110 1011 1101` | `0x26bd` | 9,917 |
| paused | `0000 0010 0000 1000` | `0x0208` | 520 |
| the four matches | `0000 0000 1011 0100` | `0x00b4` | 180 |

Read the last row: `1011` is 8 + 2 + 1 = 11 = `b`, and `0100` is 4. In Python, Java and C you can write `0b10110100` or `0xb4` for 180 (C has `0b` officially since 2023).

| Places | Different numbers | Good for |
|---:|---:|---|
| 8 | 256 | one byte |
| 16 | 65,536 | a place in a block, later on this page |
| 32 | 4,294,967,296 | a member number: 1,000 million fit |
| 64 | about 18.4 million million million | one word of a bitmap |

**calc**: n places give 2 × 2 × ... (n times) numbers.

<a id="bo-05"></a>
## `BO-05` AND, OR, XOR & NOT
<!-- Bit Operations |  | Which of the four operators answers which question -->
Four signs are enough for every question about cards. Each works place by place, and no place knows about its neighbors.

| Operator | Sign | 1 where ... | Question for the club | 1100 with 1010 |
|---|---|---|---|---|
| AND | `a & b` | both have a 1 | active and in Brazil? | `1000` |
| OR | `a \| b` | at least one has a 1 | active or in Brazil? | `1110` |
| XOR | `a ^ b` | exactly one has a 1 | who differs between yesterday's card and today's? | `0110` |
| NOT | `~a` | there was a 0 | who isn't paused? | `~1100` is `0011`, with four places |

"Active but not paused" is `active & ~paused`. Processors often have one instruction for this pair.

NOT knows nothing about members. It also gives a 1 to every place where nobody sits: people who left, and the unused end of the last word. So keep a card `exists`, and for "who isn't paused?" ask `exists & ~paused`. In `active & brazil & ~paused` the first two cards already keep the empty places out.

In Python this matters even more. A whole number has no fixed width there, so NOT fills an endless row with ones: `~520` is −521, a negative number. Mirela would put down coins on it forever, and `bin(-521).count("1")` counts the ones of 521. Lay a card on it, as in `exists & ~paused`, and it's an ordinary row again.

XOR has a special gift: doing it twice changes nothing. `a ^ b ^ b` is `a` again. So yesterday's card and the difference give today's card, and today's card and the difference give yesterday's.

Two traps wait here. `&` isn't `&&`: `4 && 2` asks "are both different from zero?" and says yes, while `4 & 2` compares places and gives 0. And in C, Java and JavaScript, `x & 1 == 0` first compares 1 with 0, because `==` comes before `&` there, as × comes before +. (Java notices and refuses the program.) Write `(x & 1) == 0`. Python and Go bind the other way round.

<a id="bo-06"></a>
## `BO-06` Shifts & Masks
<!-- Bit Operations |  | How to punch, close and ask for one single place -->
To change one hole, you first need a card with a hole at just that place. That's a **mask**, and a **shift** makes it: `1 << 6` takes the number 1 and pushes its bits six places to the left. The result is 64, a single 1 at place 6. `x >> 7` pushes to the right, and what falls off the end is gone.

![Three sums with 180. OR with 1 << 6 adds place 6. AND with NOT 1 << 5 removes place 5. AND with 1 << 7 asks for place 7](./figures/masks.svg)

*Figure 6: The yellow column is the only one that the mask means. All others stay as they are, or become 0 if you only ask.*

| You want to | Write | With 180 |
|---|---|---|
| add place p | `x \| (1 << p)` | Gil, 6: 244 |
| remove place p | `x & ~(1 << p)` | Flora, 5: 148 |
| ask for place p | `(x >> p) & 1` | Hugo, 7: 1 = yes |
| flip place p | `x ^ (1 << p)` | Gil in, or out again: 244, then 180 |
| keep the lowest 4 places | `x & 0b1111` | 4 |
| keep places 4 to 7 | `(x >> 4) & 0b1111` | 11 |

In a bitmap of many words, which word holds member 1,000? Divide by 64: 15 whole words lie before, and 15 × 64 = 960, so 40 is left over. Member 1,000 is in word 15 at place 40. In Python, `m // 64` gives the whole part of the division and `m % 64` what's left over. Both are cheap here: `m // 64` is the same as `m >> 6`, and `m % 64` the same as `m & 63`.

In C, write `1ULL << p` as soon as p can be 31 or more, up to 63. The letters ask for 64 places without a minus sign, while a plain `1` usually has only 32 there. JavaScript's `<<` works with 32 places as well, and has `BigInt` for more.

<a id="bs-07"></a>
## `BS-07` Bitmask Sets
<!-- Bitsets | Sets of members | When a set fits into one number, and what your language calls it -->
If there are at most 64 possible members, and they're known from the start, the whole set fits in one number. Weekdays, permissions, squares of a chess board. Two sets are then united, intersected or compared in one instruction, and the program doesn't have to ask for memory.

File permissions in Linux are such a set, and you can look at them. The command `chmod 640 letter.txt` says who may use the file. It sets nine bits, three for the owner, three for the group, three for everybody else:

| | read | write | run | Digit |
|---|:-:|:-:|:-:|---:|
| owner | 1 | 1 | 0 | 6 |
| group | 1 | 0 | 0 | 4 |
| others | 0 | 0 | 0 | 0 |

A chess board has 64 squares, so one word per kind of piece and color describes a position: 12 words. All white pawns move one step forward with `pawns << 8`, and `& ~occupied` removes those that would hit something.

The names to look for, language by language:

| Language | Up to 64 members | More |
|---|---|---|
| Python | an `int` | the same `int`, it grows |
| Java | `EnumSet`, kept as bits inside [[4]](#r4) | `BitSet` |
| C++ | `uint64_t` | `std::bitset<n>`, its size stands in the program |
| Go, Rust, C | `uint64`, `u64`, `uint64_t` | an array of words |

A set of 20 weekday shifts doesn't need more than this. A set of strings does: they have no fixed places, so take a [hash set](../../hash-based-structures/hash-maps-sets/README.md), which calculates a place from the text.

<a id="bs-08"></a>
## `BS-08` Flag Columns
<!-- Bitsets |  | Why eight yes-or-no answers in one database column are handy at first -->
There's a second way to arrange holes. Mirela has one card per **property**. A library card like the one below is the opposite: one card per **book** or member, with one place per property around its edge. A hole that's cut open to the edge means yes. Push a needle through one place of the whole pile and lift: the cards with a yes stay behind. [[26]](#r26)

![An empty card with a row of holes along each of its four edges, letters next to them, and one cut corner](./figures/library-card.jpg)

*Figure 7: A Hungarian library card with holes along all four edges. One such card describes one item. Photo: unknown author, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Lyukk%C3%A1rtya.jpg). Scaled down.*

A database is a program that keeps tables, here one with a row per member. The edge of the card becomes a **flag column**: each member's row has one number, and its bits mean "active" (1), "Brazil" (2), "paused" (4). It's good when you read one member and need all the answers. It's bad when you ask for all members with one property, because of how a database finds rows quickly. It keeps an **index**, a sorted list of values with the rows they stand in, like the index of a book. An ordinary one sorts whole numbers. All rows with the value 4 lie together in it. But the bit "paused" is set in the values 4 to 7, 12 to 15, 20 to 23 and so on, so the matches lie in many places. SQLite, a small database, says how it would search 10,000 members:

```text
$ python3 flags.py
flags = 4        SEARCH members USING INDEX by_flags (flags=?)
flags & 4 <> 0   SCAN members
flags & 4 <> 0   SCAN members USING INDEX paused
```

`SEARCH` goes straight to the rows. `SCAN members` reads all 10,000. Before the third line the program made a small extra index that holds only the 10 paused rows, a **partial index**, and now the database walks through that one:

```sql
CREATE INDEX paused ON members (id) WHERE flags & 4 <> 0;
```

How an index is built is in [B-Tree Indexes](../../../data-storage/index-types/b-tree-indexes/README.md).

| | One column per answer | One flag column |
|---|---|---|
| Space for 8 answers | up to 8 bytes | 1 byte |
| New answer | change the table | take the next free bit |
| Meaning | the name says it | a list somewhere else has to say it |
| Search | an index per column | a partial index per bit |

Two rules help for years. Keep the list of bit names next to the code that uses it, and never give an old bit a new meaning. And change a bit inside the database, `SET flags = flags | 4`. If two programs read the number, change it and write it back, one of the two changes is lost.

<a id="bs-09"></a>
## `BS-09` Bitmaps vs Lists
<!-- Bitsets |  | From how many members on the card beats the slip of paper -->
The card or the slip? A bitmap costs 1 bit for every member, also for those who aren't in it. A list costs 4 bytes = 32 bits, but only for those who are. So they cost the same when 1 in 32 members has the property.

![Two lines that cross at 31.25 million members. The list rises with the members, the bitmap stays at 125 MB. Dots mark 4, 200 and 1,600 MB](./figures/list-or-bitmap.svg)

*Figure 8: Left of 31.25 million members the slip is smaller, right of it the card. Both axes grow by factors of ten. The dots are paused, Brazil and active as lists. Computed by arithmetic.py: 4 bytes × members against 125 MB.*

By hand: 1,000 million bits are 125 MB. In 125 MB fit 125 million / 4 = 31.25 million numbers of 4 bytes. That's 3.125 % of the members.

| Card | Members | As a list | As a bitmap | Take |
|---|---:|---:|---:|---|
| active | 400 million | 1,600 MB | 125 MB | bitmap |
| Brazil | 50 million | 200 MB | 125 MB | bitmap |
| paused | 1 million | 4 MB | 125 MB | list |

Space isn't everything:
- **Asking for one member** costs one look in a bitmap. In a sorted list of 1 million it takes about 20 steps, each cutting the rest in half.
- **Combining** is what bitmaps are for. Two of them always fit, place by place. Two lists have to be walked side by side.
- **A property with many values** needs a bitmap for each. The birthday has 366 values without the year, so 366 bitmaps = 45.75 GB, and nearly all of it is zeros. A list of members per day takes 4 GB in all. There's a third way: write the number of the day in binary. It has 9 places, so 9 bitmaps = 1.125 GB hold it, one per place. That's a **bit-sliced index**. Asking for one day then reads all nine, each as it is or turned over with NOT.
- **Members who leave** keep their place, or everybody behind them would get a new number in every bitmap. Real systems collect such holes and renumber from time to time.

Paused wants a list, active wants a bitmap, and one question needs both. Level 3 shows the format that mixes them. But first: how can a single subtraction know where Mirela's next coin goes, and what do 125 MB cost in milliseconds?

# Level 3: Under the hood
The same cards, now with registers, cycles and caches. The four matches stay the number 180.

Three more words. A **cycle** is one tick of a core, 0.27 ns at 3.7 GHz. A **cache** is a small fast memory next to the core: L1 is the smallest and fastest, then L2 and L3. A **branch** is a jump that the core guesses in advance, and a wrong guess throws work away.

## Reference core
| Parameter | Value | Origin |
|---|---|---|
| Processor | AMD EPYC 9354 (Zen 4), 3.7 GHz | set |
| Caches | L1d 32 KiB, L2 1 MiB per core | typ |
| Memory for one core | 37 GB/s = 10 bytes per cycle, measured on a Genoa-X with the same Zen 4 core | typ [[3]](#r3) |
| `popcnt`, 64 bits | 1 cycle, 4 per cycle | [[5]](#r5) |
| `tzcnt` and `blsr`, 64 bits | 1 cycle, 4 per cycle | [[5]](#r5) |
| `vpopcntq`, 512 bits | 1 per cycle | [[5]](#r5) |
| Wrongly guessed branch | 13 cycles in the common case | [[6]](#r6) |
| Own measurements | Apple M1 Max at 2.44 GHz, L1d 128 KiB, clang 21 | |

<a id="tc-10"></a>
## `TC-10` Two's Complement & Lowest Set Bit
<!-- Integer Tricks | Two's complement and shifts | Why x & (x - 1) removes exactly the lowest one -->
Mirela's coin always goes on the lowest light. The processor finds the place with a subtraction, because subtracting 1 changes a number only up to its lowest 1.

![Slow motion of 180 and 179. The borrow runs through places 0 and 1 and ends at place 2. AND removes place 2. Then 176, 160 and 128 lose their lowest one](./figures/lowest-bit.svg)

*Figure 9: Done by hand, the borrow walks from the right through all the zeros and stops at the first 1. That's the coin. Times computed for the reference core.*

| Time | What happens | x | x − 1 | x & (x − 1) | Notepad |
|---:|---|---|---|---|---|
| 0.00 ns | `tzcnt` counts 2 zeros at the right | `10110100` | | | 2 Caio |
| | place 0 is 0, borrows, becomes 1 | | `.......1` | | |
| | place 1 is 0, borrows, becomes 1 | | `......11` | | |
| | place 2 is 1, pays, becomes 0. The borrow ends | | `.....011` | | |
| | places 3 to 7 stay | | `10110011` | | |
| 0.27 ns | AND keeps what both have | | | `10110000` | |
| 0.54 ns | next turn, place 4 | `10110000` | `10101111` | `10100000` | 4 Elis |
| 0.81 ns | place 5 | `10100000` | `10011111` | `10000000` | 5 Flora |
| 1.08 ns | place 7. Nothing is left | `10000000` | `01111111` | `00000000` | 7 Hugo |

**calc**: `blsr` does the subtraction and the AND together in one cycle, and each turn needs the result of the one before. 4 turns are 4 cycles, 4 / 3.7 GHz = 1.08 ns. The end of the loop often costs more than the loop: if the core guessed a fifth turn, 13 cycles = 3.5 ns are lost.

**The circuit doesn't walk.** Place by place is how you subtract on paper. Inside the core, extra logic works out all borrows at the same time, so all 64 places are done within the same cycle, wherever the lowest 1 is.

**Why −x works too.** Computers write −x as "flip all places, then add 1". That's **two's complement**, and it makes subtraction the same circuit as addition. Take 180 in 8 places:

| | Bits | |
|---|---|---|
| x | `10110100` | 180 |
| ~x | `01001011` | every place flipped |
| −x = ~x + 1 | `01001100` | the carry ran through two ones and stopped at place 2 |
| x & −x | `00000100` | only the lowest 1 is left |

Above the lowest 1, −x is the opposite of x, so AND gives 0 there. Below it both have zeros. Only at the lowest 1 itself both have a 1. That's true for every number except 0, which has no 1 at all: `0 & -0` is 0.

So `x & -x` **shows** the light, and `x & (x - 1)` **covers** it. Three uses:
- `x > 0 && (x & (x - 1)) == 0` asks whether x is a power of two: one light, and nothing left after the coin.
- A [Fenwick tree](../../trees/segment-fenwick-trees/README.md) jumps by `i & -i` to its next cell.
- Swiss tables loop over their matches this way: [Hash Maps & Sets](../../hash-based-structures/hash-maps-sets/README.md).

**Use unsigned numbers for cards.** The lowest negative number, `0x8000...`, has only its highest place set, and no positive partner. For a signed x, C leaves both −x and x − 1 undefined there. Java wraps around, so `x & (x - 1)` is 0 and the test without `x > 0` would call a negative number a power of two. With `uint64_t` every line above holds for all values, 0 included.

Sources: [[5]](#r5)[[6]](#r6)

<a id="tc-11"></a>
## `TC-11` Shift Semantics & Sign Extension
<!-- Integer Tricks |  | What 1 << 32 gives, and how a byte becomes a negative index -->
Push the only hole of a card out at the left end, and the card should be empty. Mostly it is, but not when you push by the whole width of the card at once. C, Java, Go and Python give different answers, and C none at all.

| | `1 << 32` with 32 places | Why |
|---|---|---|
| C | undefined | a count as large as the width isn't allowed [[7]](#r7) |
| x86 instruction | 1 | only the lowest 5 bits of the count are used, 6 for 64-bit numbers [[8]](#r8) |
| Java `int` | 1 | the language demands the same 5 bits [[9]](#r9) |
| JavaScript | 1 | the same, run in Node 26 |
| Go `uint32` | 0 | the language allows any count [[10]](#r10) |
| Python | 4,294,967,296 | an `int` grows |

"Undefined" isn't theory. The same line of C, compiled by one compiler into one program, gives two answers:

```text
$ python3 traps.py
1 << 31: register 2147483648, vector lane 2147483648
1 << 32: register 1, vector lane 0
1 << 33: register 2, vector lane 0
byte 0xc3 as signed char: -61, as an index: 0xffffffffffffffc3
256 cut to signed char: 0, 256 != 0: 1
```

The first number went through an ordinary register, which keeps only 5 bits of the count: 32 becomes 0, 33 becomes 1. The other went through a vector instruction, chosen by the compiler because the loop had eight equal steps, and there the counts 32 and 33 gave 0. So the result of `1 << 32` may change when somebody turns on optimization. Test the count before you shift.

**Sign extension** is the second trap, in the last two lines. A `signed char` in C has 8 places, and the highest one counts as −128. The byte `0xc3`, which begins the letter ë in UTF-8, is 195 as an unsigned byte and 195 − 256 = −61 as a signed one. When C makes it wider, it copies the highest bit into all new places, so that −61 stays −61. As an array index that's `0xffffffffffffffc3`: 61 cells **before** the array.

- Whether plain `char` is signed depends on the platform. On 64-bit ARM Linux it's unsigned [[11]](#r11), on x86-64 Linux signed [[30]](#r30), and clang 21 makes it signed on Macs with ARM too. So the bug can hide on one of them.
- **The rule**: turn a byte into `unsigned char`, or write `& 0xff`, before you use it as an index or make it wider.
- **Shifting right copies the sign too.** Java, Go and Python fill in the highest bit, so −3 `>>` 1 is −2, and −1 stays −1 forever. C leaves the result for negative numbers to the compiler [[7]](#r7). With an unsigned number, or `>>>` in Java, zeros come in.
- The reverse way loses bits. 256 is `0x100`. Cut to 8 places, 0 is left, although 256 isn't 0. That line decides the first real case below.

The password function crypt_blowfish had the first bug until June 2011. Characters with 8 bits were extended with their sign, and in some passwords the one to three characters before such a character were ignored. [[12]](#r12)

<a id="bi-12"></a>
## `BI-12` Population Count & Rank
<!-- Bit Instructions | Count, find, collect | How to count 64 lights without looking at 64 places -->
How many matches are there? One could take the coins and count the turns. It goes faster when all neighbors add up at the same time, like people in a row who first count in pairs, then in groups of four.

![Eight places 10110100. Pairs add up to 1, 2, 1, 0, groups of four to 3 and 1, and all eight to 4](./figures/popcount.svg)

*Figure 10: Every box of a line is added at the same time, inside one number. 64 places need six such steps instead of 64.*

In code the pairs are `(x & 0x5555...) + (x >> 1 & 0x5555...)`: the mask `0101...` keeps the right place of each pair, and the shift brings the left one next to it. Step 3 of the program below does it. Today a processor has this tree in silicon as an instruction. x86 calls it `popcnt`, and compilers use it only if you allow it: `clang -O2` for plain x86-64 emits the long way, `-mpopcnt` the instruction. For 64-bit ARM the same compiler (clang 21) goes through a vector register, with `cnt` and then `addv`. If it may use ARMv8.9, one `cnt` on an ordinary register is enough.

**How long do 1,000 million bytes take?** That's all eight cards of 125 MB. The slower of two things decides: counting, or fetching. The core can start four `popcnt` per cycle, but every result also has to be added up, and additions need the same four calculating units. [[6]](#r6) So an ordinary loop gets two words per cycle at best.

| Way, on the reference core | Bytes per cycle | Counting | Fetching | Together |
|---|---:|---:|---:|---:|
| one `popcnt` per cycle | 8 | 33.8 ms | 27.0 ms | 33.8 ms |
| two per cycle | 16 | 16.9 ms | 27.0 ms | 27.0 ms |
| `vpopcntq`, 64 bytes at a time | 64 | 4.2 ms | 27.0 ms | 27.0 ms |

**calc**, first row by hand: 10⁹ bytes / 8 = 125 million words, / 3.7 GHz = 33.8 ms. Memory: 10⁹ / 37 GB/s = 27.0 ms. The border is 10 / 8 = 1.25 words per cycle. Whoever counts faster than that waits for memory, and a wider instruction gains nothing.

**Rank** asks "how many ones are below place p?". In a word it's one mask more: `popcount(x & ((1 << p) - 1))`. For 180 and place 7 that's 3. In a long bitmap you store the count at regular distances and count only the rest. The structure Poppy needs 64 bits of such counts per 2,048 bits, that's 3.1 %, for our members 3.9 MB, and at most two cache misses. [[13]](#r13) It turns a bitmap into an index: "Elis is the 2nd match, so her photo is number 1 in the packed array", counted from 0.

<a id="bi-13"></a>
## `BI-13` Leading Zeros, PEXT & PDEP
<!-- Bit Instructions |  | Finding the first light, and collecting scattered bits into a small number -->
Where's the lowest light, and where's the highest? Both questions are "how many dark places come before it?", counted from the right or from the left.

| Question | 180 as a 64-bit word | C | Used for |
|---|---:|---|---|
| zeros at the right (trailing) | 2 | `__builtin_ctzll(x)` | the next free page, slot or CPU |
| zeros at the left (leading) | 56 | `__builtin_clzll(x)` | 63 − 56 = 7 = log₂ rounded down, size classes |

For 0 there's no light to find. GCC and Clang leave the result of both undefined then [[14]](#r14), so the loop tests for 0 first. x86's `tzcnt` and `lzcnt` answer 64.

**PEXT** collects the places that a mask names and pushes them together. **PDEP** spreads them out again. Take 180 and the mask with places 3, 4 and 7:

| | Bits |
|---|---|
| x | `10110100` |
| mask | `10011000` |
| at place 7, 4, 3 of x | `1`, `1`, `0` |
| `pext(x, mask)` | `00000110` = 6 |
| `pdep(6, mask)` | `10010000` |

Chess programs turn the pieces that stand in a rook's way into the index of a table like this. [[25]](#r25) It pays only if you know the machine: on Zen 2 one PEXT takes 18 cycles, and only one can start every 19. On Zen 3 and 4 it's 3 cycles, one per cycle, on Intel since Haswell too. [[5]](#r5)[[15]](#r15) A program that's fast on the laptop can be 19 times slower at this step on an older server.

<a id="bi-14"></a>
## `BI-14` Branchless Selection
<!-- Bit Instructions |  | How a comparison becomes a mask, and when that is slower -->
The lamp doesn't decide anything. It shows all places, whatever they hold. Code can work like that too: instead of jumping to one of two answers, it computes a mask and lets AND and OR choose.

```c
uint64_t m = -(uint64_t)(a < b);     // a < b: all ones. Otherwise: all zeros
uint64_t smaller = (a & m) | (b & ~m);
```

With a = 180 and b = 148 the comparison is 0, so m is 0, and `b & ~0` = 148 is left.

**When it pays.** If the comparison is a coin toss, the core guesses wrong every second time: 0.5 × 13 cycles = 6.5 cycles on average (**calc** [[6]](#r6)). Compilers make a compare and a conditional move of such code, 1 cycle each. [[5]](#r5)

**When it loses.** If the answer is nearly always the same, the guess is right and free, and the core already works with the result while the comparison still runs. Without the jump it has to wait for both a and b. So write the plain `a < b ? a : b` first. Compilers often turn it into a conditional move by themselves. Then look at the machine code or measure. More in [Branch Prediction](../../../hardware-silicon/cpu-execution/branch-prediction/README.md).

<a id="bm-15"></a>
## `BM-15` Bitwise Filtering
<!-- Bitmap Indexes | A billion members | What the filter of three cards costs, and why the order of the loops decides -->
Three cards of 125 MB lie in memory: active, Brazil, paused. The steps are simple, so nearly all the time goes into fetching the cards. What counts is how often each byte travels.

**Three loops**, as a database runs them, one operator after the other. The result needs a card of its own:

| Loop | Read | Written | Travels |
|---|---|---|---:|
| `t = active & brazil` | 2 cards | 1, which is also read first | 4 × 125 MB |
| `t = t & ~paused` | 2 cards | 1, already here | 3 × 125 MB |
| count the ones of t | 1 card | | 1 × 125 MB |

Together 8 × 125 MB = 1,000 MB, or 27.0 ms on the reference core.

**Three loops over small pieces.** Take 32 KiB of each card, do all three steps, then take the next 32 KiB. The result stays in the cache and is written over again and again. Only the three cards travel: 375 MB, 10.1 ms. **One loop** that does everything per word moves the same 375 MB and needs no result card. But it has to exist for each combination of filters: somebody writes it, or the database compiles it while the query waits.

![Three curves over the size of one bitmap. All fall when the bitmaps no longer fit into the first cache. One loop stays on top, whole bitmaps at the bottom](./figures/filter.svg)

*Figure 11: Up to 32 KiB per bitmap, three cards and the result fit into the first cache, 128 KiB on this machine. Beyond that, one loop still reads the most per second, and three loops over whole bitmaps the least. The size axis grows by factors of ten. Measured by bench.py on an Apple M1 Max.*

The program first counts the ones of a single bitmap, small and large. "One word" takes 64 places per turn, "vectorized" is the same source when the compiler may take several words at once. The last three lines are our filter with 1,000 million members:

```text
$ python3 bench.py
one word, 32 KiB                0.0021 ms   15.3 GB/s  131346 ones
one word, 1 GB                 64.6660 ms   15.5 GB/s  4000032725 ones
vectorized, 32 KiB              0.0006 ms   50.6 GB/s  131346 ones
vectorized, 1 GB               21.5590 ms   46.4 GB/s  4000032725 ones
filter, whole bitmaps          12.7170 ms   29.5 GB/s  124994772 ones
filter, blocks of 32 KiB        9.8300 ms   38.1 GB/s  124994772 ones
filter, one pass                6.5710 ms   57.1 GB/s  124994772 ones
...
```

- **The filter.** Pieces save time, but less than the 8 to 3 of the calculation, which assumed that only memory is slow. Here the three small loops also wait for their own instructions: they read about as fast as in the caches right of the drop. One loop has the fewest instructions and wins.
- **One word per turn** is equally slow in the cache and in memory, so the instructions are the limit there, and not memory. 15.3 GB/s at 2.44 GHz are about 1.3 cycles per word. We expected 1, and the rest is not explained.

**Two cores, one word.** Punching a hole reads a whole word, changes it and writes it back. If two cores do that to the same word at the same time, one hole can get lost, even if they mean different members:

| Step | Core 1 adds Gil, place 6 | Core 2 adds Davi, place 3 | In memory |
|---:|---|---|---:|
| 1 | reads 180 | reads 180 | 180 |
| 2 | writes 180 \| 64 = 244 | | 244 |
| 3 | | writes 180 \| 8 = 188 | 188 |

Both together should be 252. Gil is gone, and nothing reports it. The cure is an instruction that does all three steps without a gap, in C `atomic_fetch_or(&w[m >> 6], 1ULL << (m & 63))`. [[7]](#r7) It costs more than a plain OR, above all when several cores keep changing words that lie close together. The other cure needs no such instruction: each core fills a bitmap of its own, and one OR at the end joins them.

**What to take from it**: work in pieces that fit into the cache, and only then look for a wider instruction. [SIMD Instructions](../../../hardware-silicon/cpu-execution/simd-instructions/README.md) has the wide ones.

<a id="bm-16"></a>
## `BM-16` Roaring Bitmaps
<!-- Bitmap Indexes |  | How cards and slips live in one format, byte by byte -->
Paused wants a slip, active wants a card. And some properties are full at one end and empty at the other: members of the first month, for example. **Roaring** cuts the long card into blocks of 65,536 places and decides for each block. [[16]](#r16)[[17]](#r17)

| Form of a block | Bytes | Best for |
|---|---|---|
| list | 2 per member, sorted | up to 4,096 members |
| bitmap | always 8,192 | more than that |
| runs, "from 1,000 on, 30,000 in a row" | 2 + 4 per run | members side by side |

Two bytes are enough per member, because the block already knows the front part of the number. Member 65,545 is block 1, place 9. The border follows: 8,192 / 2 = 4,096.

![Three lines. The list rises by 2 bytes per member and meets the flat bitmap line at 4,096 members. Runs of strewn members rise twice as fast at first](./figures/roaring.svg)

*Figure 12: Below 4,096 members the list is smaller, above it the bitmap. Runs lose when members are strewn at random, since nearly each one is a run of its own. Computed by arithmetic.py: 2n, 8,192 and 2 + 4 × the expected runs.*

| Card | Members per block | Form | Roaring | Only bitmap | Only list |
|---|---:|---|---:|---:|---:|
| active | 26,214 | bitmap | 125 MB | 125 MB | 1,600 MB |
| Brazil | 3,277 | list | 100 MB | 125 MB | 200 MB |
| paused | 66 | list | 2 MB | 125 MB | 4 MB |

**calc**, Brazil by hand: 1,000 million / 65,536 = 15,259 blocks. 5 % of 65,536 are 3,277 members, times 2 bytes = 6,554 bytes per block, times 15,259 = 100 MB. Each block adds 8 bytes of description, 0.12 MB in all. The members are assumed to be strewn evenly.

**The bytes in a file.** Take the four matches and member 65,545, so two blocks. These are all 34 bytes, written by `payload.py` after the published format:

```text
$ python3 payload.py roaring
00  3a 30 00 00 02 00 00 00
08  00 00 03 00 01 00 00 00
10  18 00 00 00 20 00 00 00
18  02 00 04 00 05 00 07 00
20  09 00
```

![34 bytes in rows of eight: cookie, number of blocks, two descriptions, two positions, then the numbers 2, 4, 5, 7 and 9](./figures/roaring-bytes.svg)

*Figure 13: The low byte of every number comes first. The count is stored minus 1, so 4 members are `03 00`, and even a full block of 65,536 fits into two bytes.*

- `3a 30 00 00` is 12,346. It says: a Roaring bitmap without runs.
- `18 00 00 00` is 24: block 0 begins at byte 24, line `18`. Its four numbers follow.
- Nothing names the form of a block. Up to and including 4,096 members it's a list, above that a bitmap.
- With more than 4,096 members, block 0 would be 8,192 bytes, one bit per place. The first byte stands for members 0 to 7. If 2, 4, 5 and 7 are the only ones among those eight, it's `b4`: our 180.

**Laying two blocks on each other** depends on their forms. Two bitmaps are 1,024 ANDs of words. A list and a bitmap are one question per number of the list. Two lists are walked side by side.

**Galloping.** When one list is far shorter, don't walk. For each number of the short one, jump ahead in the long one by 1, 2, 4, 8 places until you're past it, then search back by halves. For 10 numbers against 4,000, walking takes up to 4,010 steps, galloping about 2 × 10 × log₂(400) = 173 (**calc**). The library CRoaring changes to such a search when one list is more than 64 times as long as the other. [[27]](#r27)

**When Roaring loses.** It saves memory, not always time. For Brazil against active it asks 3,277 questions per block, where two plain bitmaps need 1,024 ANDs, which vector instructions do many at a time. If a card fits into memory and is dense, or everything is over in a few MB, a plain bitmap is simpler and quicker.

<a id="pf-17"></a>
## `PF-17` Bit Fields & Snowflake IDs
<!-- Packed Fields | Several numbers in one | How a date and a post ID share the places of one number -->
A card doesn't have to hold only yes and no. Give the first nine places to one small number, the next four to another, and one word carries several facts. The highest places decide when you sort, so put there what should come first.

![A blue card with twelve rows of places and letters printed along its top edge. White holes form three slanted lines on the left](./figures/punched-card.jpg)

*Figure 14: Packed fields from before the screen. Each column of this punched card is one character. The rows at the top say which third of the alphabet, the rows below which letter: A to I have a hole in the first row and one in row 1 to 9, J to R in the second row and one in 1 to 9. Photo: Gwern, derivative work by agr, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Blue-punch-card-front-horiz.png). Scaled down.*

**A date in 21 bits**: `year << 9 | month << 5 | day`. The day needs 5 places (up to 31), the month 4 (up to 15), and the year gets the rest. December 22, 2026 is 1,037,718, or `0xfd596`. Later dates are larger numbers. Every field needs a check before it goes in: day 33 has six places, and the sixth falls into the month.

**A Snowflake ID** is the same idea, with 64 places. Twitter built it in 2010, so that many machines can hand out numbers without asking each other:

![The places of an ID: 41 bits of time, 10 bits of machine, 12 bits of counter. Below, the same ID as a double, whose last byte is 0](./figures/snowflake.svg)

*Figure 15: Time stands in the highest places, so newer posts have larger IDs. Forced into a double, the machine and the time survive here, but number 5 is lost. Computed by payload.py.*

```text
$ python3 payload.py id
sent        2135344599659597829  0x1da244998fc25005
            time 1797940800000 = 2026-12-22T12:00:00.000+00:00  machine 37  number 5
as a double 2135344599659597824  0x1da244998fc25000
            time 1797940800000 = 2026-12-22T12:00:00.000+00:00  machine 37  number 0
doubles lie 256 apart here; 2^53 was passed on 2010-11-28T22:14:18.305+00:00 and 41 bits end on 2080-07-10T17:30:30.209+00:00
```

By hand: 41 bits hold 2,199,023,255,552 ms = 69.7 years. 12 bits are 4,096 IDs per machine and ms. In Twitter's code the ten bits of the machine are two fields of five, a data center and a worker, and time starts at 1,288,834,974,657 ms, which is November 4, 2010. [[18]](#r18)

A JavaScript number is a **double**: it keeps 53 significant bits, and this ID has 61. So 61 − 53 = 8 bits are rounded away, and doubles lie 2⁸ = 256 apart. The rule for every interface: **send an ID with more than 53 bits as text**. How such IDs behave when clocks jump is in [Unique ID Generation](../../../distributed-systems/coordination-services/unique-id-generation/README.md).

<a id="rc-18"></a>
## `RC-18` MySQL's Password Check, 2012
<!-- Real Cases | Two failures and one success | One in 256 wrong passwords opened the database -->
**What people saw.** On June 9, 2012 Sergei Golubchik, security coordinator of MariaDB, published a hole in MariaDB and MySQL. Whoever knew a user name, and `root` nearly always exists, could log in with **any** password by trying again and again. About 300 attempts were enough, he wrote, in a fraction of a second. [[19]](#r19) Two days later the security company Rapid7 showed it as one line for the command line, with the password "bad" 1,000 times in a loop. [[20]](#r20)

**What happened inside.** Server and client don't send the password. Both compute a check value from it and a random text, new for every connection. The server compares the two values with `memcmp`, which answers 0 for "equal" and any other number for "different":

```c
my_bool check_scramble(...)                                          /* my_bool is a char, 8 places */
    return memcmp(hash_stage2, hash_stage2_reassured, SHA1_HASH_SIZE);         /* 5.5.23 */
    return test(memcmp(hash_stage2, hash_stage2_reassured, SHA1_HASH_SIZE));   /* 5.5.24 */
```

![memcmp answers 23,041 and the byte 01 is kept: different. It answers 23,040, the byte 00 is kept, and 0 means equal](./figures/cut.svg)

*Figure 16: Mirela would say: somebody tore off all but the last eight places of the card, looked at them, found no hole, and called the card empty. The two answers are made up as an example.*

**The cause.** The answer is an `int` with 32 places. The function returns only 8 of them. If those 8 happen to be zeros, "different" becomes "equal". With a random value that happens once in 256. The chance that at least one of 300 attempts gets in is 1 − (255/256)³⁰⁰ = 69 % (**calc**).

**Who was hit.** Only builds whose `memcmp` returns numbers outside −128 to 127, such as a version in Linux's C library that used vector instructions. As far as Golubchik knew, the vendors' own binaries were safe. Rapid7 lists 64-bit Ubuntu from 10.04 to 12.04 among the confirmed ones, and Red Hat Enterprise Linux 4 to 6 as not vulnerable. [[20]](#r20)

**What was changed.** `test(...)` turns every number except 0 into 1 before it's cut. MySQL 5.1.63, 5.5.24 and 5.6.6 have it. [[19]](#r19)[[21]](#r21)

<a id="rc-19"></a>
## `RC-19` Twitter's IDs in JavaScript, 2010
<!-- Real Cases |  | New post IDs that browsers would have rounded -->
**What people saw.** In October 2010 Twitter wanted to switch its post IDs to Snowflake, and didn't. On October 18 Matt Harris of Twitter explained why to the developers who use its interface: before the launch the team had noticed that languages such as JavaScript can't hold whole numbers with more than 53 bits. [[22]](#r22)

**What happened inside.** The IDs went out as numbers in JSON, a text format for data. JavaScript reads each number as a double. Twitter's own test line, run here in Node 26:

```text
sent:    {"id": 10765432100123456789, "id_str": "10765432100123456789"}
id:      10765432100123458000
id_str:  10765432100123456789
```

The first one is another post, or none. No error appears.

**The cause** is the time in the highest places. The old IDs simply counted up, and the example in Harris's message, 12738165059, has 34 bits. A Snowflake ID passes 53 bits as soon as the time field needs more than 31 bits: 2³¹ ms after the start, which is 24.9 days (**calc**).

| Date | Announced on October 18, 2010 |
|---|---|
| by October 22 | IDs also appear as text, in fields such as `id_str` |
| November 4 | Snowflake is turned on |
| November 26 | IDs pass 53 bits |

Our calculation gives November 28 for the last line, two days later than the plan. Whether it came exactly so, the message can't say. The start of time in Twitter's code is indeed November 4. The text fields stayed: today's documentation says "Always use string IDs in your code". [[23]](#r23)

In the club: the notepad had room for 53 places, the new member cards had more, and nobody noticed that the last places were rounded.

<a id="rc-20"></a>
## `RC-20` Redis Bitmaps at Spool, 2011
<!-- Real Cases |  | 128 million users counted in 50 ms, and where the time really went -->
**What they wanted.** Spool, a small company, wanted to know at any moment how many different people had used its product today. Such numbers usually came from a job that ran every hour or every night. In November 2011 it described another way: one bitmap per action and day, one place per user, kept in the database Redis. [[24]](#r24)

**What they measured**, in a simulation with 128 million users on a MacBook Pro. (Spool didn't have that many, as the post says itself.)

| Different users in | Bitmaps, 16 MB each | Time | Time per bitmap |
|---|---:|---:|---:|
| one day | 1 | 50.2 ms | 50.2 ms |
| 7 days | 7, joined with OR | 392.0 ms | 56.0 ms |
| 30 days | 30, joined with OR | 1,624.8 ms | 54.2 ms |

**What happened inside.** 128 million / 8 = 16 MB. The code in the post fetches the whole bitmap from Redis into a Java program, turns it into a `BitSet`, and counts there. The same post says that counting 1,000 million bits takes 21.1 ms. At that pace 128 million take 2.7 ms (**calc**). So about 47 of the 50 ms were something else. The post doesn't split them. The fetching and unpacking of 16 MB is our reading.

**What they proposed**: keep the counts of finished days, and the joined bitmaps of the days before, so that only today has to be fetched and joined.

**Today** the bitmap can stay where it is. Redis has two commands for it since version 2.6: `BITCOUNT` counts inside the server, and `BITOP OR` joins several days there. [[28]](#r28)[[29]](#r29) Then one number travels instead of 16 MB. Both still read every byte, so the work has moved to the server. For large bitmaps Redis advises to run `BITOP` on a replica, a copy of the server, because the main one can't serve others meanwhile.

In the club: holding the card over the lamp took a moment. Carrying it from the cellar took the evening. A filter belongs where the cards are.

# Build your own
Five small files, Python 3.9 or later, nothing to install. Put them into one folder.

<a id="by-21"></a>
## `BY-21` Bit Set in Five Steps
<!-- Build Your Own | From one hole to Roaring | A card, coins, a count, a million members, and blocks -->
**Step 1. A card is a number.** Three one-line functions punch, close and ask. `punch` makes a card from places.

```python
# Step 1: a card with 64 places is one whole number
NAMES = "Ada Bela Caio Davi Elis Flora Gil Hugo Ines Joana Kofi Lena Milo Nina Otto Pia".split()

def add(card, place):    return card | (1 << place)
def remove(card, place): return card & ~(1 << place)
def has(card, place):    return (card >> place) & 1 == 1

def punch(*places):
    card = 0
    for place in places:
        card = add(card, place)
    return card

active = punch(1, 2, 4, 5, 6, 7, 8, 9, 11, 12, 14)
brazil = punch(0, 2, 3, 4, 5, 7, 9, 10, 13)
paused = punch(3, 9)

if __name__ == "__main__":
    both = active & brazil
    result = both & ~paused
    for name, card in [("active", active), ("brazil", brazil), ("both", both), ("paused", paused), ("result", result)]:
        print(f"{name:7}{card:016b}  {card}")
    print("Hugo writes back:", has(result, 7), " Joana:", has(result, 9))
    assert remove(both, 9) == result == 180
```

```text
$ python3 step1.py
active 0101101111110110  23542
brazil 0010011010111101  9917
both   0000001010110100  692
paused 0000001000001000  520
result 0000000010110100  180
Hugo writes back: True  Joana: False
```

The same rows as in the scene, and the result is 180.

**Step 2. Coins.** `lowest` finds the light and `card - 1` covers it. The table of the slow motion comes out, one row per coin. `holes` needs a card that isn't negative: `holes(~paused)` would never end.

```python
# Step 2: visit only the holes, the lowest one first
from step1 import NAMES, active, brazil, paused

def lowest(card):
    return (card & -card).bit_length() - 1     # the place of the lowest hole

def holes(card):
    while card:
        yield lowest(card)
        card &= card - 1                       # cover the lowest hole

if __name__ == "__main__":
    card = active & brazil & ~paused
    turns = 0
    while card:
        place = lowest(card)
        print(f"{card:08b} & {card - 1:08b} = {card & (card - 1):08b}   place {place}  {NAMES[place]}")
        card &= card - 1
        turns += 1
    print(turns, "turns instead of 16")
    assert list(holes(180)) == [2, 4, 5, 7] and list(holes(0)) == []
```

```text
$ python3 step2.py
10110100 & 10110011 = 10110000   place 2  Caio
10110000 & 10101111 = 10100000   place 4  Elis
10100000 & 10011111 = 10000000   place 5  Flora
10000000 & 01111111 = 00000000   place 7  Hugo
4 turns instead of 16
```

**Step 3. Count.** Once with the coins, once with the tree of neighbors. `rank` counts only what lies below a place.

```python
# Step 3: count the holes, first one by one, then all at once
from step1 import active, brazil, paused
from step2 import holes

M1, M2, M4 = 0x5555555555555555, 0x3333333333333333, 0x0F0F0F0F0F0F0F0F

def count_loop(card):
    return sum(1 for _ in holes(card))

def count_tree(x, show=False):                 # 64 places, no loop
    pairs = (x & M1) + (x >> 1 & M1)           # 32 sums of 2 bits
    fours = (pairs & M2) + (pairs >> 2 & M2)   # 16 sums of 4 bits
    bytes_ = (fours + (fours >> 4)) & M4       # 8 sums of 8 bits
    if show:
        print(f"{x:08b} -> {pairs:08b} -> {fours:08b} -> {bytes_:08b}")
    return (bytes_ * 0x0101010101010101 & 2**64 - 1) >> 56     # add the 8 sums

def rank(card, place):                         # holes below this place
    return count_tree(card & ((1 << place) - 1))

if __name__ == "__main__":
    card = active & brazil & ~paused
    print("count", count_tree(card, show=True), " below place 7:", rank(card, 7))
    for x in [0, 180, active, brazil, 2**64 - 1, 0x123456789ABCDEF0]:
        assert count_tree(x) == count_loop(x) == bin(x).count("1")
```

```text
$ python3 step3.py
10110100 -> 01100100 -> 00110001 -> 00000100
count 4  below place 7: 3
```

The arrows are the lines of the popcount figure. The `assert` compares three ways of counting.

**Step 4. A million members.** Python's whole numbers grow as needed, so one number can have a million places. But adding a hole to such a long number copies all of it, 50,000 times for Brazil. So `club` first punches the holes into a row of 125,000 bytes, 8 places each, and `int.from_bytes` turns the row into one number at the end. Active, Brazil and paused get the shares of the reference app.

```python
# Step 4: a million members. Cards against lists of numbers
import random, sys
MEMBERS = 1_000_000

def club():
    rnd = random.Random(59)
    everybody = range(MEMBERS)
    lists = {"active": rnd.sample(everybody, 400_000),
             "brazil": rnd.sample(everybody, 50_000),
             "paused": rnd.sample(everybody, 1_000)}
    cards = {}
    for name, members in lists.items():
        row = bytearray(MEMBERS // 8)
        for m in members:
            row[m // 8] |= 1 << m % 8          # byte m // 8, place m % 8
        cards[name] = int.from_bytes(row, "little")
    return lists, cards

def by_card(c):
    return bin(c["active"] & c["brazil"] & ~c["paused"]).count("1")

def by_list(l):
    active, paused = set(l["active"]), set(l["paused"])
    return sum(1 for m in l["brazil"] if m in active and m not in paused)

if __name__ == "__main__":
    lists, cards = club()
    for name in lists:
        print(f"{name:7} list {4 * len(lists[name]):9,} bytes   card {MEMBERS // 8:7,} bytes")
    print("found", by_card(cards), "by card,", by_list(lists), "by list")
    assert by_card(cards) == by_list(lists)
```

```text
$ python3 step4.py
active  list 1,600,000 bytes   card 125,000 bytes
brazil  list   200,000 bytes   card 125,000 bytes
paused  list     4,000 bytes   card 125,000 bytes
found 19964 by card, 19964 by list
```

With 40 % × 5 % × 99.9 % we expect 19,980 matches. As in Level 2, the lists of active and Brazil are larger than the card, and the list of paused is smaller. The border is 1 member in 32, here 31,250.

**Step 5. Blocks.** Now each block of 65,536 members picks its form, and `both` handles all pairs of forms.

```python
# Step 5: a small Roaring. Each block of 65,536 members picks its own form
from step2 import holes
from step4 import MEMBERS, club, by_card
BLOCK, LIMIT = 65_536, 4_096

def pack(members):
    blocks = {}
    for m in sorted(members):
        blocks.setdefault(m // BLOCK, []).append(m % BLOCK)
    return {key: shrink(low) for key, low in blocks.items()}

def shrink(low):                               # a sorted list, or a card
    if len(low) <= LIMIT:
        return low
    row = bytearray(BLOCK // 8)
    for v in low:
        row[v // 8] |= 1 << v % 8
    return int.from_bytes(row, "little")

def both(a, b):                                # AND of two blocks
    if isinstance(a, int) and isinstance(b, int):
        x = a & b
        return shrink(list(holes(x))) if bin(x).count("1") <= LIMIT else x
    if isinstance(a, int):
        a, b = b, a                            # a is a list now
    if isinstance(b, int):
        row = b.to_bytes(BLOCK // 8, "little")
        return [v for v in a if row[v // 8] >> v % 8 & 1]
    return sorted(set(a) & set(b))

def intersect(p, q):
    return {key: both(p[key], q[key]) for key in p if key in q}

def size(p):
    return sum(BLOCK // 8 if isinstance(b, int) else 2 * len(b) for b in p.values())

def length(p):
    return sum(bin(b).count("1") if isinstance(b, int) else len(b) for b in p.values())

if __name__ == "__main__":
    lists, cards = club()
    packed = {name: pack(members) for name, members in lists.items()}
    for name, p in packed.items():
        kinds = ["card" if isinstance(b, int) else "list" for b in p.values()]
        print(f"{name:7}{kinds.count('card'):3} cards {kinds.count('list'):3} lists {size(p):8,} bytes")
    hits = intersect(packed["active"], packed["brazil"])
    stop = intersect(hits, packed["paused"])
    print("found", length(hits) - length(stop), "by blocks,", by_card(cards), "by card")
    assert length(hits) - length(stop) == by_card(cards)
```

```text
$ python3 step5.py
active  16 cards   0 lists  131,072 bytes
brazil   0 cards  16 lists  100,000 bytes
paused   0 cards  16 lists    2,000 bytes
found 19964 by blocks, 19964 by card
```

A million members are 16 blocks, the last one only partly filled. Active takes 16 bitmaps of 8,192 bytes, a little more than the plain card, because the last block is a whole one too. Brazil takes lists, as computed for the large app.

**What's quicker?** `race.py` times five ways through the same million members, on an Apple M1 Max with Python 3.14:

```text
$ python3 race.py
three cards, AND and AND NOT       0.091 ms
the same, and the holes counted    1.743 ms
blocks of step 5                   5.847 ms
sets that exist already            3.529 ms
lists, sets built each time       29.606 ms
```

The first line only makes the result, all others count it too. The cards win, since Python hands each AND to one loop in C. Counting costs more than the filter, because `bin()` writes a text with a million signs first. Our blocks are slow: they walk through lists in Python itself. Real Roaring libraries do that in C or Java, so don't judge the format by the toy. Python's sets are quicker than our blocks if they exist already. The last line starts from the lists: it has to build two sets first, and then asks for each of the 50,000 Brazilians in Python.

`traps.py`, `payload.py`, `flags.py`, `bench.py` and `arithmetic.py` in the page's folder print the other tables.

<a id="by-22"></a>
## `BY-22` Two Ways to Break It
<!-- Build Your Own |  | A byte that reads the neighbor's memory, and a password check that says yes -->
Python has no `signed char`, so this program imitates one: it keeps 8 places and counts the highest as −128. In front of our table lie 128 bytes that belong to somebody else.

```python
# Break it: a byte above 127 as an index, and an answer cut to one byte
import hashlib

def signed_char(n):                            # what a C "signed char" keeps of n
    n &= 0xFF
    return n - 256 if n > 127 else n

memory = bytes([0xAA] * 128) + bytes(range(256))      # a neighbor's 128 bytes, then our table
TABLE = 128                                    # here the table starts
for name, index in [("signed", signed_char(0xC3)), ("masked", signed_char(0xC3) & 0xFF)]:
    print(f"{name}: index {index:4}, reads {memory[TABLE + index]:#04x}")

def memcmp(a, b):                              # may return any whole number, as C allows
    return int.from_bytes(a[:4], "big") - int.from_bytes(b[:4], "big")

def token(password, attempt):                  # another random string per attempt
    return hashlib.sha1(password + attempt.to_bytes(4, "big")).digest()

def let_in(attempt, cut):
    answer = memcmp(token(b"wrong", attempt), token(b"right", attempt))
    return (signed_char(answer) if cut else answer) == 0

TRIES = 100_000
for name, cut in [("cut to a byte", True), ("whole answer", False)]:
    inside = [a for a in range(TRIES) if let_in(a, cut)]
    print(f"{name}: {len(inside)} of {TRIES:,} wrong passwords got in, the first at attempt {inside[0] + 1 if inside else '-'}")
assert 330 < len([a for a in range(TRIES) if let_in(a, True)]) < 450      # expected: 100,000 / 256 = 391
```

```text
$ python3 broken.py
signed: index  -61, reads 0xaa
masked: index  195, reads 0xc3
cut to a byte: 400 of 100,000 wrong passwords got in, the first at attempt 385
whole answer: 0 of 100,000 wrong passwords got in, the first at attempt -
```

- **The index.** Our table holds the value 195 at place 195. The signed byte reads 61 cells before the table and gets `0xaa` from the neighbor. No error, just a wrong value. The mask `& 0xff` repairs it.
- **The password.** Of 100,000 wrong passwords we expect 100,000 / 256 = 391 to get in. The whole answer lets none in. The first success came at attempt 385, later than the 300 of the report. With 385 attempts the chance is 78 %, so that's ordinary bad luck.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Four changes, from ten minutes to an evening, with answers -->
**1. Who changed?** (10 minutes) Today Davi writes again and Ines stops. Find both with one operator, then say who's new and who's gone.

<details><summary>Answer</summary>

XOR leaves a 1 where the two cards differ. AND with today's card gives the new ones, AND with the old card those who left.

```python
from step1 import NAMES, active
from step2 import holes

today = active ^ (1 << 3 | 1 << 8)             # Davi writes again, Ines stops
changed = active ^ today
print("changed:", [NAMES[p] for p in holes(changed)])
print("new:", [NAMES[p] for p in holes(changed & today)])
print("gone:", [NAMES[p] for p in holes(changed & active)])
assert today ^ changed == active               # the same XOR takes it back
```

```text
$ python3 ex1.py
changed: ['Davi', 'Ines']
new: ['Davi']
gone: ['Ines']
```

</details>

**2. A date in one number** (15 minutes). Pack year, month and day so that sorting the numbers sorts the dates. What happens to day 33?

<details><summary>Answer</summary>

The year goes into the highest places. Day 33 is `100001`. Its sixth place falls on the lowest place of the month: 12 is `1100`, and becomes 13. The day that's left is 1. So check each field before you pack it.

```python
def pack(year, month, day):
    return year << 9 | month << 5 | day        # 4 bits for the month, 5 for the day

def unpack(d):
    return d >> 9, d >> 5 & 0b1111, d & 0b11111

d = pack(2026, 12, 22)
print(d, hex(d), unpack(d))
days = [(2026, 12, 22), (2025, 12, 31), (2026, 1, 31), (2026, 12, 3)]
assert sorted(days) == [unpack(p) for p in sorted(pack(*day) for day in days)]
print("wrong on purpose:", unpack(pack(2026, 12, 33)))
```

```text
$ python3 ex2.py
1037718 0xfd596 (2026, 12, 22)
wrong on purpose: (2026, 13, 1)
```

</details>

**3. How many before me?** (30 minutes) Build `rank` for the card "Brazil" with a million places. It may read at most 256 bytes of the card per question.

<details><summary>Answer</summary>

A directory keeps the number of holes before every 2,048th place. The question reads one entry and counts the rest. With 8 bytes per entry the directory needs 3.1 % of the card, like Poppy.

```python
from bisect import bisect_left
from step4 import club

lists, cards = club()
row = cards["brazil"].to_bytes(125_000, "little")
STEP = 256                                     # bytes = 2,048 places

directory = [0]                                # holes before each step
for i in range(0, len(row), STEP):
    directory.append(directory[-1] + bin(int.from_bytes(row[i:i + STEP], "little")).count("1"))

def rank(place):                               # holes below this place
    start = place // 8 // STEP * STEP
    rest = int.from_bytes(row[start:start + STEP], "little") & ((1 << place - start * 8) - 1)
    return directory[start // STEP] + bin(rest).count("1")

in_order = sorted(lists["brazil"])
for place in [0, 1, 2_047, 2_048, 654_321, 999_999]:
    assert rank(place) == bisect_left(in_order, place)
print("Brazilians below 654,321:", rank(654_321), " directory:", len(directory), "numbers")
```

```text
$ python3 ex3.py
Brazilians below 654,321: 32795  directory: 490 numbers
```

</details>

**4. The third form** (an evening). Give the blocks runs: pairs of "first member" and "how many follow". When do they win, and when do they lose badly?

<details><summary>Answer</summary>

30,000 members in a row are one run of 4 bytes, and 2 bytes for the number of runs. The strewn members of "active" make 15,698 runs, and those cost more than the list.

```python
from step4 import club
from step5 import BLOCK, pack, size

def runs(low):                                 # [2, 3, 4, 9] -> [(2, 2), (9, 0)]
    out = []
    for v in low:
        if out and v == out[-1][0] + out[-1][1] + 1:
            out[-1] = (out[-1][0], out[-1][1] + 1)
        else:
            out.append((v, 0))
    return out

def bytes_of(low):                             # list, card, runs
    return 2 * len(low), BLOCK // 8, 2 + 4 * len(runs(low))

assert runs([2, 3, 4, 9]) == [(2, 2), (9, 0)]
morning = list(range(1_000, 31_000))           # 30,000 members who joined one after the other
lists, _ = club()
strewn = sorted(m for m in lists["active"] if m < BLOCK)
for name, low in [("in a row", morning), ("strewn", strewn)]:
    print(f"{name:9}{len(low):6,} members  list {bytes_of(low)[0]:6,}  card {bytes_of(low)[1]:5,}  runs {bytes_of(low)[2]:6,} bytes")
```

```text
$ python3 ex4.py
in a row 30,000 members  list 60,000  card 8,192  runs      6 bytes
strewn   26,083 members  list 52,166  card 8,192  runs 62,794 bytes
```

A real library therefore counts the runs first and keeps the smallest of the three forms.

</details>

# Reference
To look something up: mistakes, expressions, words and sources.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference | To look things up | Seven sentences that sound right and aren't -->
| People say | In fact |
|---|---|
| "Bit tricks make every program faster." | Compilers already turn `x / 8` for unsigned x into a shift. The gain is in 64 answers at once, not in clever single lines. |
| "Shifting by the width gives 0." | In C it's undefined. This page got 1 and 0 from the same program. |
| "`x >> 1` is `x / 2`." | For negative numbers it isn't: −3 `>>` 1 is −2 in Java, and −3 / 2 is −1. |
| "`x & -x` finds the lowest bit of every number." | 0 has none. The result is 0, and `ctz(0)` is undefined in C. |
| "A wider instruction halves the time." | Only if the data is already in the cache. From memory, a core reads 10 bytes per cycle here, and `vpopcntq` could count 64. |
| "Bitmaps are always smaller than lists." | Only if more than 1 in 32 members have the property, with numbers of 4 bytes. In a Roaring block with 2-byte numbers, more than 1 in 16. |
| "JavaScript would complain about an ID that's too large." | It rounds without a word. Send it as text. |

**calc**: in a block, 4,096 of 65,536 is 1 in 16. The core: see [Population Count & Rank](#bi-12).

<a id="rf-25"></a>
## `RF-25` Bit Idioms
<!-- Reference |  | Sixteen expressions with their value for 180 -->
Values for x = 180 = `10110100` in 8 places, and p counts from 0 at the right. x is unsigned, and p is at most 63. **calc**

| You want | Write | 180 gives |
|---|---|---|
| add place p | `x \| 1 << p` | p = 6: 244 |
| remove place p | `x & ~(1 << p)` | p = 5: 148 |
| flip place p | `x ^ 1 << p` | p = 7: 52 |
| ask for place p | `x >> p & 1` | p = 7: 1 |
| the lowest 1 alone | `x & -x` | 4 |
| without the lowest 1 | `x & (x - 1)` | 176 |
| the lowest 1 and all below | `x ^ (x - 1)` | 7 |
| fill the zeros below the lowest 1 | `x \| (x - 1)` | 183 |
| the lowest p places | `x & ((1 << p) - 1)` | p = 5: 20 |
| ones below place p | popcount of that | p = 5: 2 |
| a power of two? | `x && !(x & (x - 1))` | no |
| divisible by 8? | `(x & 7) == 0` | no, 4 is left |
| round up to a multiple of 64 | `(x + 63) & ~63` | 192 |
| place of the highest 1 | 63 − leading zeros | 7 |
| in a but not in b | `a & ~b` | |
| number of places that differ | popcount of `a ^ b` | |

**At the edges**, with 64 places in C:
- For x = 0, "the lowest 1 and all below" and "fill the zeros" give 64 ones, and the place of the highest 1 is undefined.
- `(1 << p) - 1` can't make a mask of all 64 places, because `1ULL << 64` is undefined. Write `~0ULL` for it.
- Rounding up gives 0 for the 63 largest numbers.
- Use `~63ULL`. With `~63u` the upper 32 places become 0 as well.

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | The words of this page in one line each -->
| Word | Means |
|---|---|
| Bitmap index | one bitmap per value of a column |
| Bit field | some neighboring places of a word that hold one small number |
| Carry, borrow | what one place passes on to its left neighbor in a sum or a subtraction |
| Container | what Roaring calls a block of 65,536 places in one of its forms |
| Flag column | one number per row whose bits are answers |
| Hex | a way to write four bits as one sign, 0 to 9 and a to f |
| Little endian | the lowest byte of a number comes first in memory |
| Popcount | the number of ones in a word |
| Rank | the number of ones below a place |
| Sign extension | copying the highest bit into new places when a number gets wider |
| Two's complement | writing −x as ~x + 1 |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | P. S. Dale, "The Optical Coincidence System of Indexing Information", Tuatara 18(3), December 1970 [link](https://nzetc.victoria.ac.nz/tm/scholarly/tei-Bio18Tuat03-t1-body-d1.html) | `read` |
| <a id="r2"></a>2 | Adrien Grand, "Frame of Reference and Roaring Bitmaps", Elastic, February 17, 2015 [link](https://www.elastic.co/blog/frame-of-reference-and-roaring-bitmaps) | `read` |
| <a id="r3"></a>3 | Chips and Cheese, "Genoa-X: Server V-Cache Round 2" [link](https://chipsandcheese.com/p/genoa-x-server-v-cache-round-2) | `read` |
| <a id="r4"></a>4 | Oracle, "EnumSet", Java SE 26 API [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/EnumSet.html) | `read` |
| <a id="r5"></a>5 | Agner Fog, "Instruction tables" (Zen 1 to Zen 4) [link](https://www.agner.org/optimize/instruction_tables.pdf) | `read` |
| <a id="r6"></a>6 | AMD, "Software Optimization Guide for the AMD Zen4 Microarchitecture", 57647, 1.00 [link](https://www.amd.com/system/files/TechDocs/57647.zip) | `read` |
| <a id="r7"></a>7 | C11 draft N1570, 6.5.7 "Bitwise shift operators" [link](https://port70.net/~nsz/c/c11/n1570.html) | `read` |
| <a id="r8"></a>8 | "SAL/SAR/SHL/SHR", from the Intel Software Developer's Manual [link](https://www.felixcloutier.com/x86/sal:sar:shl:shr) | `read` |
| <a id="r9"></a>9 | Java Language Specification, SE 26, 15.19 "Shift Operators" [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-15.html) | `read` |
| <a id="r10"></a>10 | The Go Programming Language Specification, go1.27.0, "Operators" [link](https://raw.githubusercontent.com/golang/go/go1.27.0/doc/go_spec.html) | `read` |
| <a id="r11"></a>11 | Procedure Call Standard for the Arm 64-bit Architecture, 2024Q3 [link](https://raw.githubusercontent.com/ARM-software/abi-aa/2024Q3/aapcs64/aapcs64.rst) | `read` |
| <a id="r12"></a>12 | Solar Designer, "crypt_blowfish 1.1", Openwall, June 21, 2011 [link](https://www.openwall.com/lists/announce/2011/06/21/1) | `read` |
| <a id="r13"></a>13 | Zhou, Andersen, Kaminsky, "Space-Efficient, High-Performance Rank & Select Structures on Uncompressed Bit Sequences", SEA 2013 [link](https://www.cs.cmu.edu/~dga/papers/zhou-sea2013.pdf) | `read` |
| <a id="r14"></a>14 | GCC 16.1.0 manual, "Bit Operation Builtins" [link](https://raw.githubusercontent.com/gcc-mirror/gcc/releases/gcc-16.1.0/gcc/doc/extend.texi) | `read` |
| <a id="r15"></a>15 | uops.info, PEXT r64, measured on Zen 2 and others [link](https://uops.info/html-instr/PEXT_R64_R64_R64.html) | `read` |
| <a id="r16"></a>16 | RoaringFormatSpec, commit e7b5d62 [link](https://raw.githubusercontent.com/RoaringBitmap/RoaringFormatSpec/e7b5d62c8c0535b469a5831b392c3d8bc7c7dfba/README.md) | `read` |
| <a id="r17"></a>17 | Lemire, Ssi-Yan-Kai, Kaser, "Consistently faster and smaller compressed bitmaps with Roaring", 2016 [link](https://arxiv.org/abs/1603.06549) | `read` |
| <a id="r18"></a>18 | Twitter, snowflake-2010, IdWorker.scala [link](https://raw.githubusercontent.com/twitter-archive/snowflake/snowflake-2010/src/main/scala/com/twitter/service/snowflake/IdWorker.scala) | `read` |
| <a id="r19"></a>19 | Sergei Golubchik, "Security vulnerability in MySQL/MariaDB sql/password.c", oss-security, June 9, 2012 [link](https://www.openwall.com/lists/oss-security/2012/06/09/2) | `read` |
| <a id="r20"></a>20 | Rapid7, "CVE-2012-2122: A Tragically Comedic Security Flaw in MySQL", June 11, 2012 [link](https://www.rapid7.com/blog/post/2012/06/11/cve-2012-2122-a-tragically-comedic-security-flaw-in-mysql/) | `read` |
| <a id="r21"></a>21 | MySQL, sql/password.c at 5.5.24 [link](https://raw.githubusercontent.com/mysql/mysql-server/mysql-5.5.24/sql/password.c) and 5.5.23 [link](https://raw.githubusercontent.com/mysql/mysql-server/mysql-5.5.23/sql/password.c) | `read` |
| <a id="r22"></a>22 | Matt Harris, "Snowflake: An update and some very important information", Twitter Development Talk, October 18, 2010 [link](https://groups.google.com/g/twitter-development-talk/c/ahbvo3VTIYI) | `read` |
| <a id="r23"></a>23 | X, "X IDs", developer documentation, read in December 2026 [link](https://docs.x.com/fundamentals/x-ids) | `read` |
| <a id="r24"></a>24 | Spool, "Fast, easy, realtime metrics using Redis bitmaps", November 29, 2011, archived [link](https://web.archive.org/web/2012/http://blog.getspool.com/2011/11/29/fast-easy-realtime-metrics-using-redis-bitmaps/) | `read` |
| <a id="r25"></a>25 | Chessprogramming wiki, "BMI2", PEXT bitboards [link](https://chessprogramming.org/BMI2) | `read` |
| <a id="r26"></a>26 | Wikipedia, "Edge-notched card", read in December 2026 [link](https://en.wikipedia.org/wiki/Edge-notched_card) | `read` |
| <a id="r27"></a>27 | CRoaring v4.3.1, src/containers/array.c [link](https://raw.githubusercontent.com/RoaringBitmap/CRoaring/v4.3.1/src/containers/array.c) | `read` |
| <a id="r28"></a>28 | Redis, "BITCOUNT", command reference, read in December 2026 [link](https://redis.io/docs/latest/commands/bitcount/) | `read` |
| <a id="r29"></a>29 | Redis, "BITOP", command reference, read in December 2026 [link](https://redis.io/docs/latest/commands/bitop/) | `read` |
| <a id="r30"></a>30 | System V Application Binary Interface, AMD64 supplement, "Fundamental types", text of March 12, 2025, read in December 2026 [link](https://gitlab.com/x86-psABIs/x86-64-ABI/-/raw/master/x86-64-ABI/low-level-sys-info.tex) | `read` |
