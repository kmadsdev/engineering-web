<!-- HP-04.16 | deep | M -->
# Hash Functions
`HP-04.16` [Data Structures & Algorithms](../../README.md) › Data Structures › Hash-Based Structures · about 59 minutes

A hash function is a rule that turns anything, a name, a photo or an address, into a number of a fixed size, always the same number for the same thing. Tables in memory, databases, download checks and servers that share work all stand on it. After this page you can build one, measure whether it's any good, say which kind answers which question, and explain how one web form kept a server busy for hours.

**Needs**: [Bit Manipulation](../../math-bits/bit-manipulation/README.md) for Level 3. **Leads to**: [Hash Maps & Sets](../hash-maps-sets/README.md), [Hash Partitioning](../../../distributed-systems/sharding-strategies/hash-partitioning/README.md), [Consistent Hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md), [Cryptographic Hashes](../../../security/cryptographic-primitives/cryptographic-hashes/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Quiz Night Seating</a></td><td>How 240 people find their tables without a list, and why the first two rules fail</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Names Chosen on Purpose</a></td><td>How six friends beat the best rule, and why a number from a hat stops them</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Tables to Buckets</a></td><td>The same hall inside a computer, its eight words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 12 minutes</td></tr>
    <!-- Keys to Buckets -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Keys to Buckets</h3>
    <h8>From a name to a place</h8></td>
    <td nowrap><code>KB-04</code></td><td><a href="#kb-04">Keys, Bytes & Buckets</a></td><td>What goes in, what comes out, and how a long number becomes a bucket</td></tr>
    <tr><td nowrap><code>KB-05</code></td><td><a href="#kb-05">Bucket Spread</a></td><td>How to measure whether a rule spreads its keys, and what "good" can mean at best</td></tr>
    <tr><td nowrap><code>KB-06</code></td><td><a href="#kb-06">Combining Fields</a></td><td>One hash for a first name and a last name, and three ways that look right and aren't</td></tr>
    <!-- Choosing a Function -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Choosing a Function</h3>
    <h8>Which one, and how long</h8></td>
    <td nowrap><code>CF-07</code></td><td><a href="#cf-07">Checksum, Hash or Cryptographic Hash</a></td><td>Four kinds that look alike and answer four different questions</td></tr>
    <tr><td nowrap><code>CF-08</code></td><td><a href="#cf-08">Birthday Collisions</a></td><td>Why 77,163 keys are enough for a collision among 4.3 billion hashes</td></tr>
    <tr><td nowrap><code>CF-09</code></td><td><a href="#cf-09">Hash Stability</a></td><td>Why a hash may only be stored if its function can never change</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 28 minutes</td></tr>
    <!-- Mixing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Mixing</h3>
    <h8>From one bit to all 64</h8></td>
    <td nowrap><code>MX-10</code></td><td><a href="#mx-10">FNV-1a Step by Step</a></td><td>Anna and Anne in slow motion, with every value and its time</td></tr>
    <tr><td nowrap><code>MX-11</code></td><td><a href="#mx-11">Avalanche Effect</a></td><td>Flip one bit of the key, count how often each bit of the hash changes</td></tr>
    <tr><td nowrap><code>MX-12</code></td><td><a href="#mx-12">Fibonacci Hashing</a></td><td>How far a single multiplication goes, and why you take the high bits</td></tr>
    <tr><td nowrap><code>MX-13</code></td><td><a href="#mx-13">Finalizers & Wide Multiplication</a></td><td>Two ways to carry influence in both directions, and what each of them still can't do</td></tr>
    <!-- Speed & Checks -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Speed & Checks</h3>
    <h8>What it costs</h8></td>
    <td nowrap><code>SP-14</code></td><td><a href="#sp-14">Time per Hash</a></td><td>Seven functions from 4 bytes to 64 KiB, measured</td></tr>
    <tr><td nowrap><code>SP-15</code></td><td><a href="#sp-15">CRC-32</a></td><td>A remainder that finds every short damage and stops no stranger</td></tr>
    <!-- Attacks -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Attacks</h3>
    <h8>When strangers pick the keys</h8></td>
    <td nowrap><code>AT-16</code></td><td><a href="#at-16">Seed-Independent Collisions</a></td><td>Why a secret at the start isn't enough, and 1,024 keys that prove it</td></tr>
    <tr><td nowrap><code>AT-17</code></td><td><a href="#at-17">SipHash</a></td><td>A 128-bit key mixed into four words, and a round of 14 small operations</td></tr>
    <!-- Hashes in Large Systems -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Hashes in Large Systems</h3>
    <h8>When two programs must agree</h8></td>
    <td nowrap><code>HL-18</code></td><td><a href="#hl-18">Cross-Language Hashes</a></td><td>A fault that takes hours: one formula, three languages, three results for Zoë</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three hashes that were the weak point</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Hash Flooding, December 2011</a></td><td>One request against PHP, ASP.NET, Java, Python and Ruby at once</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Node.js and Its Seed</a></td><td>The same hole four times: a frozen seed, a public constant, and numbers without a hash</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Cassandra's Almost-MurmurHash</a></td><td>A wrong sign that can't be repaired, because the data already lies where it says</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Learn by doing</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Hash Function in Four Steps</a></td><td>From the rule at the door to a tested 64-bit hash</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Pippa's Program</a></td><td>Break it: 1,000 names for one table, then two cures, of which one fails</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Three exercises from easy to hard, with answers that run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Eight sentences that sound right and aren't</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>Five sums and the words of the page</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A quiz night in a village hall. No computer needed.

<a id="id-01"></a>
## `ID-01` Quiz Night Seating
<!-- The Idea | A scene | How 240 people find their tables without a list, and why the first two rules fail -->
Desmond runs a quiz night in the village hall. 240 people come, and there are 30 long tables, numbered from 0 to 29, each with 16 places. Friends who sit together always win, so Desmond wants strangers at every table. A seating plan would take him all afternoon, and half of the people only sign up at the door.

![Two black boards with white chalk letters. Left: our quiz night is back. Right: every Tuesday from 7 pm, minimum team entry is 4 people](./figures/quiz-notice.jpg)

*Figure 1: A pub invites teams of at least four. Desmond wants the opposite: whoever comes together should sit apart. Photo: Alan Tennyson, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Covid-19_%27Alert_Level_2%27_pub_quiz_notice.jpg). Scaled down.*

So **the name decides**. A rule hangs at the door, and all guests work out their own table from their first name. Nobody keeps a list. Whoever goes to the bar and forgets the table works it out again, and gets the same one. The only question is: which rule?

- **First Friday: the first letter.** A sits at table 0, B at table 1, and so on. Sally, Sam, Simon and 25 others all go to table 18, which has 16 places. At table 16, for Q, sits nobody. Tables 26 to 29 stay empty too, because the alphabet has only 26 letters.
- **Second Friday: add up the letters.** A counts 1, B counts 2, up to Z with 26. After table 29 you go on counting at table 0. Now all 240 have a place. But Nora, Arno and Roan, who came together, meet at table 18 again: their names have the same four letters, and a sum doesn't care about the order.
- **Third Friday: mix after every letter.** Start with 0. For each letter: add its number, **multiply by 623, and keep only the last three digits**. At the end multiply by 30 and cut off the last three digits. What's left is a table from 0 to 29. Anna's last number is 208. Times 30 that's 6,240, and without the last three digits it's 6: table 6. Everybody has a phone that can do that.

![The hall on the first Friday. The rule at the door says A goes to table 0 and B to table 1. At table 18, for S, stand 28 people for 16 places, table 16 for Q is empty, and Desmond asks: 28 here, and nobody there?](./figures/hall.svg)

*Figure 2: The first letter as a rule. It's quick, and everybody can do it. But names don't begin with all letters equally often.*

![Three bar charts with one bar for each of 30 tables. First letter: 28 people at table 18, and five tables empty. Adding up: between 1 and 15 people. Times 623: between 2 and 15 people, without a pattern](./figures/tables.svg)

*Figure 3: The first rule overfills three tables and leaves five empty. The other two spread the people, but only the third also takes groups apart. Counted for 240 first names by seats.py and times.py.*

Look at what the third rule does with Anna and Anne. Until the last letter they calculate the same thing. Then one letter is different, and they sit fifteen tables apart.

![Two rows of calculations. Anna: 000, 623, 851, 895, 208, table 6. Anne: the same until 895, then 700, table 21](./figures/letters.svg)

*Figure 4: Follow the boxes. A small difference in the name becomes a large one in the number, because it's multiplied before the front digits are thrown away.*

Nobody can look at a name now and guess the table. But the rule isn't luck: whoever does the calculation gets the same answer every time. And it isn't perfectly even either. Table 21 has 15 people, table 15 has 2. That's normal. If 240 people drew their table from a pot, it would look the same.

<a id="id-02"></a>
## `ID-02` Names Chosen on Purpose
<!-- The Idea |  | How six friends beat the best rule, and why a number from a hat stops them -->
Pippa and her five friends don't want to sit with strangers. And the rule hangs at the door, for everybody to read.

![Four pictures. Pippa reads the rule at the door. At home she writes down nicknames that lead to table 7. Six friends sit at table 7. A week later 60 people stand at table 7 with its 16 places, and Desmond asks why only here](./figures/pippa.svg)

*Figure 5: The rule spreads names that come by chance. It can't spread names that somebody picked to fit.*

- **Fourth Friday: six friends.** Pippa's own name leads to table 24. So the evening before she tries nicknames. One in 30 leads to table 7, so each friend needs about 30 tries. At the door they write Pipa, Toto, Nena, Ludo, Tori and Gene on their name tags, sit down together at table 7, and win.
- **Fifth Friday: sixty.** Word has spread, and 60 people come with a nickname for table 7. There are 16 places. 44 people stand around the table, nobody can play, and most of the other 29 tables have places left.

Desmond could search for a better rule. It wouldn't help: any rule that everybody can read, everybody can try out at home. So he keeps a part of it back.

![Three pictures. Desmond has the names written down and closes the door. Then he draws 739 from a hat. The six friends now have to go to six different tables](./figures/hat.svg)

*Figure 6: First the names are fixed, then the number is drawn. Work that was done at home is worth nothing.*

**Sixth Friday: the hat.** Everybody writes a name on a tag, and the door is closed. Only then does Desmond draw a number from a hat, 739, and tonight everybody multiplies by 739 instead of 623. Pipa goes to table 21, Toto to 18, Nena to 15, Ludo to 1, Tori to 28 and Gene to 29.

The hat has a price. Next Friday there's another number, so Anna has another table. For one evening that doesn't matter. But if Desmond had printed the table numbers on yearly tickets, all of them would now be wrong.

<a id="id-03"></a>
## `ID-03` From Tables to Buckets
<!-- The Idea |  | The same hall inside a computer, its eight words, and where you used it today -->
A computer has this problem all day long. It holds a million names and must find one of them at once. So it does what Desmond's guests do: it calculates from the name **where** the name belongs, puts it there, and later goes straight to the same place. The rule is called a **hash function**, and the number that comes out is the **hash**.

![Anna's name goes into the rule. A number with 20 digits comes out, and it leads to place 540 in a long row of places](./figures/idea.svg)

*Figure 7: Anna's way in the computer. Nobody searches: the long number says which place is hers.*

| In the hall | In the computer | In plain words |
|---|---|---|
| A guest's name | **Key** | What goes into the rule: a name, a number, a whole photo. |
| The rule at the door | **Hash function** | A calculation that turns any key into a number, always the same one for the same key. |
| The number after the last letter | **Hash** | What comes out. In a computer it often has 20 digits instead of 3. |
| A table | **Bucket** | One of the places that the keys are shared out to. |
| Two guests at one table | **Collision** | Two different keys end up in the same place. It's normal. |
| Anna and Anne far apart | **Avalanche** | One small change in the key changes about half of the hash. |
| The number from the hat | **Seed** | A number that changes the whole rule. If nobody else may know it, it's a secret key. |
| Sixty people for table 7 | **Hash flooding** | Somebody sends many keys on purpose that all land in one bucket. |

- **Where the picture stops being true.** Desmond tells everybody his number, because the door is closed. A computer's door never closes, new keys arrive all the time, so it has to keep the number to itself. And a rule for tables only has to look like chance. If a hash must prove that nobody changed a contract, even with years to try, a much stronger kind is needed, made so that nobody can find a second contract with the same number. It's called a cryptographic hash.
- **Where you've met it.** Your browser remembers which links you've clicked. A cloud folder can notice that you uploaded the same photo twice. A large website can work out from your user name on which of its computers your data lies.

**In one breath**: A hash function turns a name into a number that looks like chance but is always the same, so everybody can work out the right place without a list. A good one uses every letter and its order, so that similar names end up far apart. And if strangers can pick the names, it needs a secret number, or they all pick the same place.

How does a computer calculate with letters, how do you see whether a rule is good, and which of the many hash functions do you take?

# Level 2: How it works
The quiz goes online. Instead of 240 guests there are 1,000,000 players, and their names are shared out over the buckets of a table in memory and over 16 servers. Desmond's rule still works, with more digits.

A few words first. A **bit** is a digit that can only be 0 or 1. A **byte** is 8 bits, and holds a number from 0 to 255. Bytes are written in **hexadecimal**, two characters each, from `00` to `ff`: `41` is 4 × 16 + 1 = 65. **Xor**, written ⊕, lays two numbers over each other bit by bit: equal bits give 0, different ones 1. A **server** is a computer that answers others over the network.

![Four boxes in a row. The key Anna, its bytes 41 6e 6e 61, the hash fbc53d1fed00e61c. Its first 4 bits lead to server 15, its last 10 bits to bucket 540](./figures/computer.svg)

*Figure 8: The parts, now with their real values. Step 1 makes bytes, step 2 mixes, steps 3 and 4 cut.*

1. The key becomes **bytes**. "Anna" is `41 6e 6e 61`.
2. The **hash function** mixes them into 64 bits, here `fbc53d1fed00e61c`.
3. The **bucket** is a part of these bits: the last 10 are 540, for a table with 1,024 buckets.
4. If the app runs on 16 servers, another part says which one: the first 4 bits are `f`, so server 15 of 0 to 15.

## Reference app
| Parameter | Value | Origin |
|---|---|---|
| The hall | 240 names, 30 tables, numbers of three digits | set |
| Players of the app | 1,000,000, the key is the name | set |
| Hash | 64 bits, so 2⁶⁴ = 18,446,744,073,709,551,616 different values | set |
| Table in memory | 1,024 buckets = 2¹⁰ in small examples, 65,536 = 2¹⁶ in measurements | set |
| Servers | 16 | set |
| Computer for all runs, **LAB-MAC** | Apple M1 Max, Python 3.15.3, Java 26, Node 26, clang | the computer used |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="kb-04"></a>
## `KB-04` Keys, Bytes & Buckets
<!-- Keys to Buckets | From a name to a place | What goes in, what comes out, and how a long number becomes a bucket -->
Desmond's guests began with "A is 1". A computer has such a table already, and the choice of table is the first thing that can go wrong.

- **Text needs an encoding.** In **UTF-8** the letter A is one byte, `41`, and ë is two, `c3 ab`. Other encodings write other bytes, and other bytes give another hash. "Zoë" is where services disagree ([`HL-18`](#hl-18)).
- **Capitals count.** "Anna" and "anna" are different keys. If they should be one player, make them equal *before* hashing.
- **The hash has a fixed size**, whether the key is a letter or a film. So there are more keys than hashes, and collisions can't be ruled out. A table therefore keeps the full key and compares it, as [Hash Maps & Sets](../hash-maps-sets/README.md) shows.
- **From the hash to the bucket** there are four usual ways:

| Way | In code | Good to know |
|---|---|---|
| Take the last bits | `h & 1023` for 1,024 buckets | `&` keeps only the bits that are 1 in both numbers, and 1023 is ten ones. The cheapest. Only for 2, 4, 8, 16 ... buckets, and only if the *low* bits are well mixed |
| Take the first bits | `h >> 54` | `>>` moves the bits 54 places to the right, so only the first 10 of 64 are left. Uses the *high* bits |
| Multiply and cut | `(h * 30) >> 64` for 30 buckets, in Python | Desmond's "times 30, cut off three digits". Any number of buckets. Uses the high bits |
| Remainder | `h % 30` | `%` is what's left after dividing by 30, always 0 to 29. Any number of buckets. A division is slower than the other three |

The code is Python, whose numbers have any length and here no sign. **Other languages need care**: in Java a 64-bit hash can be negative, so use `h >>> 54`, `Math.unsignedMultiplyHigh(h, 30)` and `Long.remainderUnsigned(h, 30)`. In C the product needs 128 bits, `(unsigned __int128)h * 30 >> 64`.

The rest of the page is about step 2, the mixing. A bad mix ruins every one of these four.

<a id="kb-05"></a>
## `KB-05` Bucket Spread
<!-- Keys to Buckets |  | How to measure whether a rule spreads its keys, and what "good" can mean at best -->
A good rule isn't perfectly even. It's as uneven as chance, for **every** kind of key that you'll get. So you need two things: the number that chance would give, and nasty keys.

**What chance gives.** Throw 50,000 keys into 65,536 buckets. One bucket stays empty if all 50,000 miss it, and each misses it with a probability of 1 − 1/65,536. So 65,536 × (1 − (1 − 1/65,536)⁵⁰'⁰⁰⁰) = 34,977 buckets are used (**calc**), and the rest stay empty although there would be room for all.

Four kinds of keys that real programs have: counting numbers, addresses in steps of 1,024, ids whose last 22 bits are always 0 (one per millisecond, the time stands in front), and keys that somebody has chosen. And six rules: the key itself, a single multiplication by a fixed number called PHI, 2⁶⁴ divided by 1.618 (its last or its first bits; why this number is in [`MX-12`](#mx-12)), FNV-1a and `finish`, which you'll build yourself, and SipHash, which has a secret. Here they're only names. Look at which rows change from column to column, Level 3 takes the rules apart.

```text
$ python3 spread.py
by chance 34,977 buckets would be used
buckets used / longest list        1, 2, 3 ...      every 1,024th   one per ms << 22     chosen for PHI
key itself, low bits         50,000 /     1         64 /   782          1 /50,000     50,000 /     1
times PHI, low bits          50,000 /     1         64 /   782          1 /50,000     50,000 /     1
times PHI, high bits         48,663 /     2     34,958 /     2     33,421 /     2          1 /50,000
fnv1a, low bits              44,207 /     2     36,408 /     3     35,894 /     4     34,894 /     7
finish, low bits             35,054 /     7     34,977 /     6     34,938 /     7     35,077 /     7
siphash-1-3, low bits        35,017 /     6     34,951 /     7     34,877 /     6     35,012 /     7
bits used twice: server 3 of 16 (low 4 bits) got 49,949 keys. Low 16 bits fill 4,096 buckets, high 16 bits 34,929
```

- **Column "every 1,024th"**: the rule "take the key itself" uses 64 buckets of 65,536, because the last 10 bits are always 0 and 2¹⁶ / 2¹⁰ = 64. The longest list has 782 keys.
- **Column "one per ms"**: 22 zeros at the end are more than the 16 bits that the bucket takes. All 50,000 keys share one bucket.
- **Row "key itself"** also has a perfect column: 1, 2, 3 ... fill 50,000 buckets without a single collision. That's better than chance. It's why simple rules survive so many tests: the test had nice keys.
- **Last two rows**: about 35,000 buckets and a longest list of 6 or 7, whatever the keys. That's what "good" looks like.
- **Last column**: a stranger who knows the rule and picks keys for it beats the one row that they aimed at. [`AT-16`](#at-16) is about them.
- **Last line**: the same bits can't be used twice. If the last 4 bits chose the server, they're equal for all keys on it. Its table with 65,536 buckets then uses 65,536 / 16 = 4,096 of them. Take the server from one end of the hash and the bucket from the other.

Runs: [spread.py](spread.py)

<a id="kb-06"></a>
## `KB-06` Combining Fields
<!-- Keys to Buckets |  | One hash for a first name and a last name, and three ways that look right and aren't -->
A key often has several parts: first name and last name, or user and day. The rule for the whole has the same enemies as the rule for a name: order that gets lost, and borders that get lost.

| Way | What goes wrong |
|---|---|
| Add or xor the hashes: `h(a) + h(b)` | Rose Mary and Mary Rose collide. With xor every pair of equal parts gives 0: Otto Otto and Anna Anna |
| Glue the texts: `h(a + b)` | "Ann" + "abel" and "Anna" + "bel" are the same text |
| Glue with a sign between: `h(a + "/" + b)` | safe only if the sign can't occur in a part. A stranger will type it |
| **Length in front of each part**, then one hash over everything | nothing: order and borders both count |

Your language has a function for it: `hash((first, last))` in Python, `Objects.hash(first, last)` in Java. Both count the order. Use them inside one program, and the last row of the table for anything that leaves it. Exercise 2 of [`BY-24`](#by-24) runs adding, xor, gluing and the lengths.

<a id="cf-07"></a>
## `CF-07` Checksum, Hash or Cryptographic Hash
<!-- Choosing a Function | Which one, and how long | Four kinds that look alike and answer four different questions -->
All of them turn many bytes into a short number. The question behind them is different, and the wrong kind fails only on the day it matters. A **checksum** is the plainest one: the sender adds a short number calculated from the message, the receiver calculates it again, and if the two differ, something broke on the way. **CRC-32** is the usual one, with 32 bits.

```mermaid
flowchart TB
    Q{"Who could cause<br/>a wrong answer?"}
    Q -->|"only chance:<br/>a damaged cable or disk"| C["<b>Checksum</b><br/>CRC-32"]
    Q -->|"nobody: I need places<br/>in my own table"| H["<b>Fast hash</b><br/>wyhash, XXH3"]
    Q -->|"a stranger picks the keys,<br/>and I can keep a secret"| K["<b>Keyed hash</b><br/>SipHash, secret key"]
    Q -->|"a stranger would gain from<br/>two files with one hash"| S["<b>Cryptographic hash</b><br/>SHA-256"]
```

*Figure 9: Start with who might want the wrong answer. Speed is the second question.*

| Kind | It answers | It doesn't | Size |
|---|---|---|---|
| Checksum (CRC-32) | Did this packet arrive undamaged? | whether somebody changed it and fixed the checksum too | 32 bits |
| Fast hash (wyhash, XXH3, FNV-1a) | Where does this key go? Are these two files probably equal? | anything against somebody who picks the keys | 64 or 128 bits |
| Keyed hash (SipHash) | Where does this key go, if strangers pick it? | whether two files are equal, for somebody without the key | 64 bits |
| Cryptographic hash (SHA-256) | Is this exactly the file that was published? | who published it. That takes a signature or a shared secret | 256 bits |

- **A checksum is no protection.** The program below takes a payment order, changes the name and the amount, and adds 4 bytes so that the CRC-32 is the same as before. That works without a secret and without luck: in a CRC every bit of the message flips a fixed pattern of bits in the result, so you can calculate which bits to add ([`SP-15`](#sp-15)).

```text
$ python3 crc.py
...
b'pay Anna 10' a325a3da
b'pay Pipa 99\x9d,\x1d\xe7' a325a3da
```

- **None of them hides a password.** All four are made to be fast, and whoever steals the hashes tries billions of passwords. Passwords have functions of their own that are slow on purpose, such as Argon2.
- **What stands behind "cryptographic"** is that nobody knows a way to find a second file with the same hash, or to go back from the hash to an unknown file, that would be quicker than trying. A fast hash promises neither, so never use one for a signature or a proof. The subject has a page of its own: [Cryptographic Hashes](../../../security/cryptographic-primitives/cryptographic-hashes/README.md).

Runs: [crc.py](crc.py). Sources: [[3]](#r3)[[20]](#r20)

<a id="cf-08"></a>
## `CF-08` Birthday Collisions
<!-- Choosing a Function |  | Why 77,163 keys are enough for a collision among 4.3 billion hashes -->
How many people must be at the quiz until two share a birthday? 23 are enough for a chance of one half, although a year has 365 days. What counts isn't the number of people but the number of **pairs**, and 23 people form 23 × 22 / 2 = 253 pairs.

For hashes it's the same sum. With n keys and b bits, the expected number of pairs with equal hashes is **n × (n − 1) / 2 / 2ᵇ**. One row by hand: the 1,000,000 players have 1,000,000 × 999,999 / 2 = 499,999,500,000 pairs. With 32 bits there are 4,294,967,296 hashes, so 116.4 pairs collide.

```text
$ python3 birthday.py
bits     keys for a chance of 1/2     pairs among 1 million     chance among 1 billion
  16                          301               7,629,386.9                        1.0
  32                       77,163                     116.4                        1.0
  64                5,056,937,541                   2.7e-08                    2.7e-02
 128   21,719,381,355,163,561,984                   1.5e-27                    1.5e-21
16 bits, 302 keys: formula 0.500, counted 0.502
32 bits, 1 million keys: 116.4 pairs. 64 bits, 1 billion keys: 2.67%
```

![A curve of the chance of a collision against the number of keys. Near 0 at 10,000 keys, 50 percent at 77,163, almost 100 percent at 300,000](./figures/birthday.svg)

*Figure 10: With 32 bits the chance goes from "never seen" to "always" between 10,000 and 300,000 keys. A test with 1,000 keys says nothing about production. Computed by birthday.py.*

- **In a table a collision costs a comparison**, and that's all. So 64 bits are plenty there, and 32 often do.
- **If the hash stands *for* the key**, a collision is a wrong answer: two photos counted as one, one of them deleted. A billion files with 64 bits have a chance of 2.7 % that this happens somewhere. Take 128 bits or more, or compare the files when the hashes are equal.
- **The formula is for hashes that look like chance.** If somebody searches for collisions in a fast hash, they need far fewer tries.

Runs: [birthday.py](birthday.py)

<a id="cf-09"></a>
## `CF-09` Hash Stability
<!-- Choosing a Function |  | Why a hash may only be stored if its function can never change -->
Desmond's yearly tickets with printed table numbers became wrong with the first number from the hat. The same happens to every hash that outlives the program that made it: in a file, in a database, or in another service.

| Hash | Who may keep it |
|---|---|
| Python's `hash("Anna")` | nobody. It has a new secret in each process, that is, each time a program is started [[17]](#r17) |
| Rust's `HashMap` hasher | nobody. "The internal algorithm is not specified", says its source, and each map gets random keys [[19]](#r19) |
| Java's `"Anna".hashCode()` | the formula stands in the documentation of `String` [[18]](#r18), so it's stable. It has only 32 bits, and anybody can make collisions |
| FNV-1a, XXH3, SipHash with a fixed key, SHA-256 | everybody, because the function is published with test values. The name of the function has to be kept too |

- **What's hidden in it**: a cache whose keys are hashes, the number that says which server holds a row, a folder name made of a hash. Nobody thinks of them as "stored hashes" until a new version of the language turns every lookup into a miss.
- **Store the name with the value**: `xxh3:9c1f...`, not `9c1f...`. Then a second function can live beside the first one.
- **Test it.** Write five keys and their hashes by hand into a test, one of them empty and one with a letter like ë. The test fails on the day somebody swaps the library.
- **Changing it is a move, not a setting.** Every key gets a new place. What that means for data on many servers, and how to move less, is the subject of [Hash Partitioning](../../../distributed-systems/sharding-strategies/hash-partitioning/README.md) and [Consistent Hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md).
- **Stable and secret don't go together well.** A stored hash needs the same key for years, and whoever learns it can flood you for years. If strangers pick the keys, keep the secret hash for the table in memory, and a published one for what's stored.

What happens inside the box "mix", why does one multiplication almost work, and how can a secret seed be there and still not protect anybody?

# Level 3: Under the hood
Anna and Anne again, now bit by bit. Then the speed of seven functions, the ways to attack them, and three cases in which a hash was the weak point.

## Reference: the machines
| Parameter | Value | Origin |
|---|---|---|
| REF-M | one core of a server processor (AMD Zen 4) at 3.7 GHz: 1 **cycle**, its smallest step, is 0.27 ns. Shift, xor and add take 1 cycle, a multiplication of 64 bits 3 [[23]](#r23) | set, typ |
| LAB-MAC | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz instead of 3.2, so 1 cycle is 0.41 ns. clang `-O2`. All times in nanoseconds with one decimal come from it, except in the slow motion | the computer used |
| FNV-1a, 64 bits | start `cbf29ce484222325`, prime `100000001b3` [[1]](#r1) | the RFC's text |
| Finalizer of MurmurHash3 | shift 33, factors `ff51afd7ed558ccd` and `c4ceb9fe1a85ec53` [[2]](#r2) | its source |
| PHI | `9e3779b97f4a7c15` = 2⁶⁴ / 1.618..., made odd | calc |

**Words of this level.** **State**: the number that a hash function carries from one piece of the key to the next, Desmond's three digits. **Mod 2⁶⁴**: keep only the last 64 bits, as Desmond kept the last three digits. **Shift** `h >> 33`: move all bits 33 places towards the low end, and those that fall off are gone. **Finalizer**: the last mixing after the last piece of the key.

<a id="mx-10"></a>
## `MX-10` FNV-1a Step by Step
<!-- Mixing | From one bit to all 64 | Anna and Anne in slow motion, with every value and its time -->
FNV-1a is Desmond's third rule with other numbers: for each byte, put it in, multiply, keep the end. "Put in" is xor instead of plus, the factor is a prime number of 41 bits instead of 623, and "the last three digits" are the last 64 bits. It's named after Fowler, Noll and Vo, and since February 2026 it's written up in RFC 9923. That's a document for information, not an internet standard [[1]](#r1).

**One step by hand.** The prime `100000001b3` is 2⁴⁰ + 435. So multiplying by it means: take 435 times the number, and add the number moved up by 40 bits.

```text
start ⊕ 41 (the letter A)       cbf29ce484222364
× 435, last 64 bits             8d40984c860222ec
moved up by 40 bits             2223640000000000
sum                             af63fc4c860222ec
```

After four letters the two names have hashes that still look alike: `1469cb8a...` and `1469cf8a...`. That's why a **finalizer** follows. Watch the number of different bits:

![Slow motion in eleven steps. The states of Anna and Anne as eight bytes each. They're equal until the last letter, then 1 bit differs, then 11, 10, 35, 35, 33 and at the end 34](./figures/mixing.svg)

*Figure 11: Two states side by side. The circled bytes differ. One multiplication leaves the front untouched, the finalizer reaches every byte. Times are calculated for REF-M. Values from steps.py.*

```text
$ python3 steps.py
 0.0 ns  start value     cbf29ce484222325  cbf29ce484222325   0 bits differ
 0.3 ns  xor 41          cbf29ce484222364  cbf29ce484222364   0 bits differ
 1.1 ns  times prime     af63fc4c860222ec  af63fc4c860222ec   0 bits differ
 1.4 ns  xor 6e          af63fc4c86022282  af63fc4c86022282   0 bits differ
 2.2 ns  times prime     09083807b5a0a2e6  09083807b5a0a2e6   0 bits differ
 2.4 ns  xor 6e          09083807b5a0a288  09083807b5a0a288   0 bits differ
 3.2 ns  times prime     f999bd199ff42d18  f999bd199ff42d18   0 bits differ
 3.5 ns  xor 61 / 65     f999bd199ff42d79  f999bd199ff42d7d   1 bit differs
 4.3 ns  times prime     1469cb8acbe9449b  1469cf8acbe94b67  11 bits differ
 4.9 ns  xor shift 33    1469cb8ac1dda15e  1469cf8ac1ddaca2  10 bits differ
 5.7 ns  times ff51...   41c4350f0cefa046  ec38659cc4b5d5ba  35 bits differ
 6.2 ns  xor shift 33    41c4350f2c0dbac1  ec38659cb2a9e774  35 bits differ
 7.0 ns  times c4ce...   fbc53d1f90e27893  64b1f36195b8fa9c  33 bits differ
 7.6 ns  xor shift 33    fbc53d1fed00e61c  64b1f361a7e0032c  34 bits differ
```

- **The times** are sums of cycles: a step of FNV-1a is 1 for xor and 3 for the multiplication, so four letters take 16 cycles. The finalizer has 3 × (shift, xor) + 2 multiplications = 3 × 2 + 2 × 3 = 12. Together 28 cycles / 3.7 = 7.6 ns (**calc**).
- **"times prime", last time**: 1 different bit became 11. The last three digits differ, and one in the middle, where the shift by 40 put the change. The first four digits are `1469` in both hashes. A table with 65,536 buckets that takes the *first* 16 bits would put Anna and Anne together.
- **"times ff51..."**: the jump from 10 to 35. The factor has about as many ones as zeros, so each different bit is added in at many places.
- **34 at the end** is near 32, the half of 64. Not exactly half: with a fair coin, 64 throws give 28 to 36 heads in about three quarters of all tries.

Sources: [[1]](#r1)[[2]](#r2)[[23]](#r23). Runs: [steps.py](steps.py)

<a id="mx-11"></a>
## `MX-11` Avalanche Effect
<!-- Mixing |  | Flip one bit of the key, count how often each bit of the hash changes -->
One pair of names proves nothing. The real test takes every bit of the key, flips it, and asks of every bit of the hash: did it change? It should, in half of all cases. Always would be as bad as never, because then somebody could calculate it.

![Three squares of 64 by 64 cells. One multiplication: a black triangle covers half of it. FNV-1a: black areas in the lowest rows and a saw of black triangles at the right edge. The finalizer: completely white](./figures/avalanche.svg)

*Figure 12: Each row is one bit of an 8-byte key, each column one bit of the hash. After one multiplication a bit never reaches the places below its own. Counted over 1,000 keys by avalanche.py.*

```text
$ python3 avalanche.py
8-byte keys, 64 x 64 = 4,096 pairs of input bit and output bit
identity     mean   1.0 of 64 bits   never moves 4,032   lowest 0.00   highest 1.00
times PHI    mean  16.0 of 64 bits   never moves 2,018   lowest 0.00   highest 1.00
fnv1a        mean  25.6 of 64 bits   never moves   604   lowest 0.00   highest 1.00
finish       mean  32.0 of 64 bits   never moves     0   lowest 0.45   highest 0.55
wyhash       mean  32.0 of 64 bits   never moves     0   lowest 0.44   highest 0.56
siphash-1-3  mean  32.0 of 64 bits   never moves     0   lowest 0.44   highest 0.56
```

- **times PHI**: 2,016 of the 4,096 pairs lie below the diagonal and can't ever move (64 × 63 / 2). Two more are black because a bit of the factor is 0.
- **fnv1a**: the first bytes of the key go through up to eight multiplications and are mixed well. The last byte gets only one, so its rows are mostly black. Anna and Anne differ in exactly that byte. The black saw at the right edge is the rule of all multiplications again: the lowest bits of the hash hear only of the lowest bits of each byte.
- **finish, wyhash, siphash**: no cell is dark. With 1,000 keys, a cell that is really 0.5 scatters by √(0.25 / 1,000) = 0.016, and the outermost of 4,096 cells by about 3.7 times that, 0.06. So 0.44 to 0.56 is what chance gives.

This test finds bad functions. It doesn't prove a good one: wyhash passes it here and loses to an attacker in [`AT-16`](#at-16).

Runs: [avalanche.py](avalanche.py)

<a id="mx-12"></a>
## `MX-12` Fibonacci Hashing
<!-- Mixing |  | How far a single multiplication goes, and why you take the high bits -->
Desmond's factor is 623, and his table comes from the *front* digits. Both have a reason. In a multiplication a digit has influence on its own place and on those to its left, never to its right: the last digit of a product depends only on the last digits of the factors. So the front digits have heard of everybody, and the last digit of nobody but the last:

```text
    47
  × 23
  ----
   141      3 × 47
   94       2 × 47, one place further left
  ----
  1081      the last digit, 1, comes from 7 × 3 = 21 alone
```

![A mechanical calculator without its cover. Rows of number wheels, a drum with setting levers, and a crank on the right](./figures/brunsviga.jpg)

*Figure 13: A Brunsviga 15 without its cover. When a number wheel of such a machine passes 9, it moves the next higher one by one step. The influence runs in one direction only, as in a processor. Photo: CEphoto, Uwe Aranas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Mechanical-calculator-Brunsviga-15-01.jpg). Scaled down.*

**Fibonacci hashing** is this and nothing else: `(key * PHI) >> (64 - bits)`. One multiplication, one shift, 3 + 1 = 4 cycles. The factor is 2⁶⁴ divided by the golden ratio 1.618..., and 623 lies near 1,000 / 1.618 = 618 for the same reason: multiples of this share of the whole circle spread especially evenly.

![A line with 16 buckets. The keys 1 to 8 land in 9, 3, d, 7, 1, b, 5 and f, no two next to each other](./figures/golden.svg)

*Figure 14: Neighboring keys land far apart, and eight keys leave no large gap. The bucket is the first hex digit of the product.*

- **Good for**: your own counting numbers and pointers, in a table that takes the high bits. The table in [`KB-05`](#kb-05) shows it: 48,663 buckets for 1, 2, 3 ..., better than chance.
- **Low bits of the product are useless**: in the same table "times PHI, low bits" is exactly as bad as no hash at all.
- **It can be undone.** PHI is odd, so there's a number that multiplies it back to 1 modulo 2⁶⁴. Whoever multiplies 0, 1, 2 ... by it gets keys whose products are 0, 1, 2 ..., with 48 zeros in front for 50,000 of them: all in bucket 0.
- **The rule of thumb**: after one multiplication take the high bits. Before you may take the low ones, something has to bring the high ones down. That's the shift in the finalizer.

Sources: [[26]](#r26)[[27]](#r27). Runs: [spread.py](spread.py)

<a id="mx-13"></a>
## `MX-13` Finalizers & Wide Multiplication
<!-- Mixing |  | Two ways to carry influence in both directions, and what each of them still can't do -->
Multiplying carries influence up, a shift with xor carries it down. Do both in turn, and after a few rounds every bit has reached every other. The finalizer of MurmurHash3 is such a chain: shift, times, shift, times, shift [[2]](#r2). Its five lines are `finish` in [`BY-22`](#by-22).

**How many rounds?** The engineers of Node.js measured it in 2026 for numbers of 24 bits. Their scale runs from 1,000 (a flipped bit stays alone) to 0 (perfect) [[12]](#r12):

| Mixing | Bias |
|---|---:|
| the number itself, or xor with a secret | 1,000 |
| times a secret, plus another one | 797.5 |
| one round of shift, xor and multiplication | 446.9 |
| two rounds | 3.4 |

With other secret factors two rounds were sometimes worse, so the final version has three. One pair can't show this: in Figure 11 a single round already brought Anna and Anne to 35 different bits. Over many keys the second round makes the difference.

**The wide multiplication** does both directions at once. Two numbers of 64 bits have a product of 128 bits. Lay the upper half over the lower one with xor, and the high bits have come down. Functions such as wyhash [[21]](#r21) are made of little else:

```c
static inline uint64_t mix(uint64_t a, uint64_t b) {
    __uint128_t r = (__uint128_t)a * b;
    return (uint64_t)r ^ (uint64_t)(r >> 64);
}
```

wyhash takes 16 bytes of the key per `mix`, 8 in each factor, each first xored with a constant or the state. FNV-1a needs 16 multiplications for them, one after the other.

- **What a finalizer can't do**: hide anything. Every line of it can be undone, so whoever knows the function goes back from the hash to the key.
- **What a wide multiplication can't do**: survive a zero. If one factor is 0, the product is 0, and whatever was in the other factor is gone.

Sources: [[2]](#r2)[[12]](#r12)[[21]](#r21)

<a id="sp-14"></a>
## `SP-14` Time per Hash
<!-- Speed & Checks | What it costs | Seven functions from 4 bytes to 64 KiB, measured -->
Most keys are short: a name, an id, an address of 60 letters. There the beginning and the end of a function decide, not its speed on a film.

```text
$ python3 speed.py
ns per key        4        8       16       32       64      256     1024     4096    65536
crc32           7.8      4.1      5.3      7.8     12.6     42.0    159.5    629.3  10036.4      6.5 GB/s
wyhash          8.6      8.6      8.6      8.8     10.4     20.4     58.3    206.6   3218.2     20.4 GB/s
times31         7.4     12.3     22.0     41.7     80.9    316.2   1257.5   5023.3  80309.1      0.8 GB/s
fnv1a           9.0     15.5     28.6     54.7    107.1    420.7   1675.5   6697.7 107127.3      0.6 GB/s
siphash13      24.4     17.9     21.0     27.1     39.6    114.2    411.2   1604.7  25490.9      2.6 GB/s
siphash24      29.9     26.0     32.1     43.7     67.7    209.7    777.1   3050.6  48527.3      1.4 GB/s
sha256        243.7    228.8    214.9    179.2    265.5    343.8    747.2   2374.8  34945.5      1.9 GB/s
```

![Five curves of time against length. CRC-32 and wyhash stay lowest. FNV-1a starts below SipHash and crosses it before 16 bytes. SHA-256 starts at about 200 ns and stays flat until its curve meets that of FNV-1a](./figures/speed.svg)

*Figure 15: Below 16 bytes nearly everything is fast enough. Above, a function that takes one byte at a time falls behind. Measured by speed.py on LAB-MAC: fastest of 25 rounds, each key found through the hash before it, as in a chain of lookups. Four runs agreed, others on the busy computer were mostly 15 to 25 % slower, nearly the same for all functions.*

- **FNV-1a and "times 31" go byte by byte.** Each step waits for the one before. 1,024 bytes take 1675.5 ns, so 0.6 GB/s. That's 4 cycles for each byte on this computer: 1 for the XOR and 3 for the multiplication. "Times 31" gets by with 3. For 8 bytes FNV-1a needs 15.5 ns and SipHash-1-3 17.9. At 16 bytes SipHash is already ahead, 21.0 against 28.6 ns.
- **wyhash** takes 8.6 ns for 4 bytes and 8.8 ns for 32.
- **The price of a secret**: for a key of 8 bytes, 17.9 ns instead of the 8.6 of wyhash. One look into main memory costs about 100 ns (**typ**). In a table that doesn't fit into the caches, the safe hash is hard to notice.
- **SHA-256** has a special unit in this processor and still needs 179.2 ns for 32 bytes, through Apple's library. It's made for another question. That it takes longer for 4 bytes than for 32 isn't explained here.
- **CRC-32** is one instruction for 8 bytes here. Fast, but see the next topic before you use it for a table.
- **Faster still**: XXH3 works on several pieces of the key side by side, in the processor's wide registers. Its makers measured 31.5 GB/s on an Intel i7-9700K, faster than that computer could read its memory, 28.0 GB/s [[22]](#r22).

Measure with *your* lengths. A list by GB/s puts functions first that you won't notice on 12 bytes.

Sources: [[21]](#r21)[[22]](#r22). Runs: [speed.c](speed.c), [speed.py](speed.py)

<a id="sp-15"></a>
## `SP-15` CRC-32
<!-- Speed & Checks |  | A remainder that finds every short damage and stops no stranger -->
A checksum has another aim than a table hash. It doesn't have to look like chance. It has to change **for certain** when a cable damages a few bits. CRC gets this from a division: the message is one long number, and the checksum is the remainder.

The division works without borrowing: instead of minus there's xor. By hand, with the message 1101 and the divisor 1011. Three zeros are added, as many as the remainder will have digits:

```text
1101000
1011          the front is 1: xor with 1011
 1100         0110, next digit 0
 1011
  1110        0111, next digit 0
  1011
   1010       0101, next digit 0
   1011
    001       the remainder
```

CRC-32 does the same with a divisor of 33 bits. Here is a real one. Every PNG image ends with these 12 bytes, and the last four are the CRC-32 of the four letters before them:

```text
00 00 00 00   49 45 4e 44   ae 42 60 82
length 0      "IEND"        CRC-32
```

```text
$ python3 crc.py
1101 divided by 1011 leaves 001
CRC-32 of IEND, the last piece of every PNG image: ae426082
one flipped bit, all 12,000 places:   found 12000
32 bits in a row damaged, 100,000 x:  found 100000
b'pay Anna 10' a325a3da
...
```

- **A damage is a number that's laid over the message with xor.** It stays hidden only if it's divisible by the divisor. A damage that spans at most 32 bits is too short for that. So it's always found, whichever bits are hit. The run tried 100,000 of them.
- **Longer damage** slips through with a chance of about 1 in 2³², if it looks like chance.
- **The weakness is the same fact.** Because everything is xor, the change of the CRC depends only on the change of the message, not on the message. So 4 chosen bytes can set any CRC, and [`CF-07`](#cf-07) did it. A secret start value doesn't help either: it falls out when two messages of one length are compared.

Sources: [[20]](#r20). Runs: [crc.py](crc.py)

<a id="at-16"></a>
## `AT-16` Seed-Independent Collisions
<!-- Attacks | When strangers pick the keys | Why a secret at the start isn't enough, and 1,024 keys that prove it -->
Desmond drew the *factor* from the hat, not the starting number. Why? Take his rule with 623 and begin with a secret number instead of 0. For two names of five letters, the secret goes into both results as the same number: secret × 623⁵. If the names had the same three digits before, they have the same ones now. The secret **drops out**.

That sum is for rules that add. FNV-1a puts each byte in with xor, so there the secret start doesn't fall out as simply. It's still no protection: nothing runs downwards in a multiplication ([`MX-12`](#mx-12)), so the last 10 bits of its hash depend only on the last 10 bits of the start. That's 1,024 possibilities, and a stranger tries them all at home. In SipHash the secret isn't a start that one step uses up: it fills the whole state ([`AT-17`](#at-17)).

Real functions have this hole, and not only old ones:

```text
$ python3 blind.py
times 31, secret start      1,024 names, different hashes: [1, 1, 1, 1, 1]
wyhash, secret seed only    1,024 keys,  different hashes: [1, 1, 1, 1, 1]
wyhash, secret constants    1,024 keys,  different hashes: [1024, 1024, 1024, 1024, 1024]
wyhash, CONDOM 2            1,024 keys,  different hashes: [1024, 1024, 1024, 1024, 1024]
SipHash-1-3, secret key     1,024 keys,  different hashes: [1024, 1024, 1024, 1024, 1024]
one of the keys: db28b4a0d17e03e7b6685fa8063104b630313233343536373839616263646566
```

- **times 31, secret start**: "Aa" gives 65 × 31 + 97 = 2,112, and "BB" 66 × 31 + 66 = 2,112. Ten such pairs in a row make 2¹⁰ = 1,024 names. The start is multiplied by 31²⁰ in all of them. One hash for all, whatever the secret.
- **wyhash, secret seed**: its loop multiplies (bytes 0 to 7 ⊕ a constant) by (bytes 8 to 15 ⊕ seed). The constant stands in the published source. Whoever sends exactly this constant makes the first factor 0.

![Three parts of a key of 32 bytes. The first 8 bytes equal the public constant, so xor gives 0. Zero times anything is 0, and the seed is gone](./figures/blind.svg)

*Figure 16: The seed is secret, but it's multiplied by 0. The eight bytes next to it can be anything, so there are 2⁶⁴ such keys with one hash. A processor stores the lowest byte first, so the constant stands in the key back to front.*

- **Two repairs.** Compiled with `WYHASH_CONDOM=2`, wyhash lays the product over the factors with xor instead of replacing them, so a zero no longer wipes out the seed [[21]](#r21). The default is 1, and the two give different hashes, so it can't be switched for stored ones. Or the constants are secret too, and nobody knows any more what gives 0. Node.js chose this way in the end ([`RC-20`](#rc-20)). The run shows that *this* attack is gone with each of them. It proves nothing about others.
- **It isn't a rare slip.** In 2012 the same was reported for the MurmurHash family, in Ruby, JRuby, Rubinius and Java, where that function was there but not switched on by default [[14]](#r14).

- **There are rules with a proof.** Draw a random odd factor, multiply, take the high bits: that's Desmond's hat for numbers of a fixed size. Any two keys share one of m buckets with a chance of at most 2/m [[25]](#r25). The proof holds for keys that were fixed *before* the factor was drawn, by somebody who sees none of the results. A server can promise neither.

The question to ask of a "seeded" hash is therefore: does the secret take part in *every* step, in a way that can't be canceled?

Sources: [[14]](#r14)[[21]](#r21)[[25]](#r25). Runs: [blind.py](blind.py)

<a id="at-17"></a>
## `AT-17` SipHash
<!-- Attacks |  | A 128-bit key mixed into four words, and a round of 14 small operations -->
SipHash was made in 2012 for this, among other things: short keys, strangers who choose them, and a secret that stays in. It has no multiplication and no table, only adding, rotating and xor.

```mermaid
flowchart LR
    K["Secret key, 128 bits<br/>k0 and k1"] --> V["State: 4 words<br/>v0 v1 v2 v3<br/>k0 and k1, each twice,<br/>⊕ 4 constants"]
    V --> M["For each 8 bytes m:<br/>v3 ⊕ m<br/>c rounds<br/>v0 ⊕ m"]
    M -->|"next 8 bytes"| M
    M --> E["End:<br/>v2 ⊕ ff<br/>d rounds"]
    E --> H["v0 ⊕ v1 ⊕ v2 ⊕ v3<br/>64 bits"]
```

*Figure 17: The key fills the whole state before the first byte arrives, and each piece of the message goes in twice, with rounds in between.*

```c
v0 += v1;  v1 = rotl(v1, 13) ^ v0;  v0 = rotl(v0, 32);
v2 += v3;  v3 = rotl(v3, 16) ^ v2;
v0 += v3;  v3 = rotl(v3, 21) ^ v0;
v2 += v1;  v1 = rotl(v1, 17) ^ v2;  v2 = rotl(v2, 32);
```

- **One round** is 4 additions, 6 rotations and 4 xors, 14 operations.
- **Why nothing cancels**: adding carries from bit to bit, xor doesn't. The two can't be exchanged, so there's no simple formula in which the key would fall out.
- **The name says the rounds.** SipHash-c-d does c rounds for each 8 bytes and d at the end. The paper proposes 2-4 [[3]](#r3). Rust's `HashMap` uses 1-3 [[19]](#r19), which is faster and has a smaller margin.
- **How the time grows (calc)**: the last piece carries the length, so 8 bytes are 2 pieces and 64 bytes are 9. With 1-3 that's 2 + 3 = 5 rounds and 9 + 3 = 12, 2.4 times as many. Measured: 17.9 and 39.6 ns.
- **What it promises**: whoever doesn't know the key can't guess a hash, not even after seeing many others. That's a claim that people have tried to break, not a proof. With only 64 bits it isn't a replacement for SHA-256: whoever knows the key finds collisions as in [`CF-08`](#cf-08).
- **The key must stay secret.** Take it from the system's random source, a new one for each process. Never write it into a log, a prepared image of the program, or an answer. Exercise 3 of [`BY-24`](#by-24) shows how few answers give a weak secret away.
- **A limit on the input still helps.** A hash protects one table. A thousand form fields are enough for any honest form.

Sources: [[3]](#r3)[[19]](#r19)

<a id="hl-18"></a>
## `HL-18` Cross-Language Hashes
<!-- Hashes in Large Systems | When two programs must agree | A fault that takes hours: one formula, three languages, three results for Zoë -->
Three services share the players out over servers: hash of the name, then the remainder. One is written in Python, one in Java, one in JavaScript. All three use FNV-1a, the tests are green, and still some players lose their score.

```text
$ python3 agree.py
name     Python           %16 %12  Java             %16 %12  JavaScript       %16 %12
Anna    1469cb8acbe9449b  11   3  1469cb8acbe9449b  11   3  1469cb8acbe9449b  11   3
Pippa   f2b130cc09259139   9   1  f2b130cc09259139   9   1  f2b130cc09259139   9   1
Zoë     17a3b76d1a6f5cbc  12   4  1782b96d1a542cbc  12   0  e450951a25233ef7   7   3  <- differ
Jürgen  3412c31bef48d94a  10   6  8b444fe3eb7db54a  10   6  acdf1f1e995997cf  15   3  <- differ
Łukasz  8d0891d006295b47   7   3  b4c4f6ce23bcc547   7  11  ae7b4752bf8ac67e  14   2  <- differ
Java's own h % 16 and h % 12 for Pippa: -7 -3
```

![Three rows. Python feeds the bytes 5a 6f c3 ab. Java feeds 5a 6f and two negative numbers. JavaScript feeds 5a 6f eb. Three different hashes come out](./figures/agree.svg)

*Figure 18: The formula is the same. What goes into it isn't.*

| What you see | Cause | Repair |
|---|---|---|
| Java differs for every byte above 127 | a Java `byte` goes from −128 to 127. `c3` becomes −61, and in 64 bits that's `ffffffffffffffc3` | `(b & 0xff)` |
| JavaScript differs for every letter outside the first 128 | `charCodeAt` gives the UTF-16 unit `eb`, not the UTF-8 bytes `c3 ab` | `new TextEncoder().encode(name)` |
| Java's server is −7 for Pippa, not 9, although the hash is right | a Java `long` has a sign, and `%` keeps it. The last line of the run | `Long.remainderUnsigned(h, 16)`, as in the table above |
| Python's `hash()` of a text differs at every start, that of a whole number doesn't | a new secret in each process, used only for text and bytes [[17]](#r17) | a published function |
| "Zoë" differs from "Zoë" in one language | ë can be one character, or an e with two dots after it | bring both into one form (NFC) before hashing |

- **Look at the columns "%16".** For Java they agree with Python although the hashes don't. The wrong bits stand in places 8 and higher, and in a multiplication nothing runs downwards ([`MX-12`](#mx-12)). So the last 8 bits are right, and with 16 servers nobody notices. On the day somebody adds or removes servers and there are 12, Zoë has two homes.
- **How to find it in minutes instead of hours**: compare the whole hash *and* the server, not only the server. Do it for five fixed keys in all languages: an empty one, "a", "Zoë", one with 100 letters, and one with an emoji. That test belongs in the build of each service.

Runs: [agree.py](agree.py), [Agree.java](Agree.java), [agree.js](agree.js)

<a id="rc-19"></a>
## `RC-19` Hash Flooding, December 2011
<!-- Real Cases | Three hashes that were the weak point | One request against PHP, ASP.NET, Java, Python and Ruby at once -->
Sixty nicknames for table 7, sent by one person in one letter. On 28 December 2011 Alexander Klink and Julian Wälde showed at the 28th Chaos Communication Congress in Berlin that most of the web could be stopped this way [[9]](#r9).

**What people saw.** The numbers come from the advisory [[4]](#r4). It describes tests of the two researchers and names no website that was attacked.

| System | One request | Keeps busy | Bandwidth to keep one core busy for good |
|---|---|---|---|
| PHP 5 | about 500 kB | a core i7 for 60 s, where the time limit ended it | 70 to 100 kbit/s |
| ASP.NET | not given | a Core 2 for up to 90 s, the usual limit of the web server | 30 kbit/s |
| Java, Tomcat 6.0.32 | 2 MB | an i7 for about 44 minutes | 6 kbit/s |
| Python, Plone (a 32-bit processor) | 1 MB | a Core Duo for about 7 minutes | 20 kbit/s |
| Ruby, but not CRuby 1.9 | 2 MB | an i7 for about 6 hours | 850 bit/s |

On 64-bit Python the colliding names were too long to be more than "an academic attack", and CRuby 1.9 had a random part in its hash since 2008 [[4]](#r4).

**What happened inside.** A web server puts the fields of a form into a hash table before the program sees them, and the sender picks the names of the fields. PHP's rule was "times 33, add the next letter". Two short texts with one hash are enough to build as many as you like:

```text
Ez   69 × 33 + 122 = 2399
FY   70 × 33 +  89 = 2399

POST /index.php HTTP/1.1
Content-Type: application/x-www-form-urlencoded

EzEzEz=&EzEzFY=&EzFYEz=&EzFYFY=&FYEzEz=&FYEzFY=&FYFYEz=&FYFYFY=
```

n pairs give 2ⁿ names. Where a rule had no such pairs, the two researchers met in the middle: calculate forwards from many beginnings, backwards from the wanted hash over many endings, and look for a match. For 32 bits that takes about 2¹⁶ tries for each name instead of 2³² [[4]](#r4).

**The sum (calc).** The slides count 10 bytes per field. So 500 kB are 50,000 names, and each one is compared with all before it: 50,000 × 49,999 / 2 = 1.25 billion comparisons. In 60 s that's 48 ns for each. Twice the names, four times the time. How long the same takes with Java's two kinds of map is measured in [Hash Maps & Sets](../hash-maps-sets/README.md).

| When | What |
|---|---|
| August 2003 | Scott Crosby and Dan Wallach describe the attack at USENIX Security and try it on two versions of Perl, the web proxy Squid and the network monitor Bro. After six minutes of chosen packets Bro lost up to 71 % of its traffic [[5]](#r5). Perl gets a seed, later Ruby 1.9 too |
| 1 and 29 November 2011 | The makers of the languages are told, then Microsoft [[4]](#r4) |
| 28 December | Talk and advisory. Tomcat already has versions with a limit of 10,000 parameters, CRuby 1.8.7-p357 and JRuby 1.6.5.1 a randomized hash. Oracle "has decided there is nothing that needs to be fixed within Java itself" [[4]](#r4) |
| 29 December | Microsoft publishes MS11-100, one day later. ASP.NET then accepts 1,000 form fields [[6]](#r6)[[7]](#r7) |
| 10 January 2012 | PHP 5.3.9 brings `max_input_vars` [[8]](#r8), 1,000 by default |
| 2012 | SipHash is published [[3]](#r3), and collisions in MurmurHash are reported [[14]](#r14) |

**The cause**: a public rule, and keys picked by strangers. It had been known for eight years.

**What was changed**: Ruby took the hat at once. PHP, ASP.NET and Tomcat limited the number of fields. 1,000 names need at most 1,000 × 999 / 2 = 499,500 comparisons, 24 ms at 48 ns each (**calc**). That's Desmond taking only so many names from one person at the door: quick to do, but it protects only what's counted. PHP counts the fields of forms, addresses and cookies, Microsoft also files and the members of JSON [[7]](#r7). A table that the program fills from somewhere else stays open. Python got its secret in 2012, Java's texts have none to this day ([Hash Maps & Sets](../hash-maps-sets/README.md)).

Sources: [[3]](#r3)[[4]](#r4)[[5]](#r5)[[6]](#r6)[[7]](#r7)[[8]](#r8)[[9]](#r9)[[14]](#r14)

<a id="rc-20"></a>
## `RC-20` Node.js and Its Seed
<!-- Real Cases |  | The same hole four times: a frozen seed, a public constant, and numbers without a hash -->
Desmond has a hat, and still the number is known. Node.js runs JavaScript on Google's engine V8, and V8 got a secret seed soon after the talk in Berlin. The flood came back three times, each time by another door.

| When | The door | Who shut it |
|---|---|---|
| December 2011 | no seed at all | V8 draws a seed at every start, in Node.js from version 0.11.8 [[13]](#r13) |
| 2015 to July 2017 | To start faster, Node.js loaded a prepared image of the memory. Hash tables were in it, and with them **the seed of the day it was built**. Every copy of a release had the same one [[13]](#r13) | first the image was switched off, then V8 learned to fill in a new seed |
| Node.js 24.0.0, 2025 | V8 changed to a faster function, rapidhash, a relative of wyhash. Its constants stood in the source, "without seeding" [[12]](#r12). An attacker "can generate collisions even without knowing the hash-seed" [[10]](#r10): CVE-2025-27209, July 15 | Node.js went back to the old function for a time. Then the constants were drawn at the start too [[12]](#r12) |
| until March 24, 2026 | Texts that look like whole numbers below 2²⁴, such as "1234", weren't hashed at all. Their number was the hash: CVE-2026-21717, in Node.js 20, 22, 24 and 25 [[11]](#r11) | a secret mixing of three rounds that can be undone, because V8 reads the number back out of the hash [[12]](#r12) |

**What happened inside in 2026.** A table with 2¹⁹ places takes the last 19 bits. The example of the Node.js team is a JSON file of about 2 MB. Its first 131,071 numbers fill exactly the places that a search for "1234" visits. Then "1234" follows 131,072 times, and each time the search walks past all of them: 131,071 × 131,072 = 17.2 billion steps (**calc**). They report "about half a minute" on a MacBook [[12]](#r12), which makes about 1.7 ns for each step.

**The cause** was never the formula alone. It was a secret that didn't reach all of it: frozen into a file, missing from the constants, or skipped for one kind of key.

**What to take from it**: test the *finished program*, not the function. Start it twice and see that the same key lands in different places. Do it for every kind of key: short and long texts, numbers, texts that look like numbers.

Sources: [[10]](#r10)[[11]](#r11)[[12]](#r12)[[13]](#r13)

<a id="rc-21"></a>
## `RC-21` Cassandra's Almost-MurmurHash
<!-- Real Cases |  | A wrong sign that can't be repaired, because the data already lies where it says -->
Imagine that Desmond had miscalculated the letter Z on the first evening, and 1,000 yearly tickets had been printed with it. From then on the mistake is the rule.

**What people see.** The database Cassandra shares its rows out over servers by a hash of the key, MurmurHash3. In its source stands this comment [[15]](#r15):

> hash3_x64_128() is *almost* MurmurHash 3.0. It was supposed to match, but we didn't catch a sign bug with the result that it doesn't. Unfortunately, we can't change it now without breaking Murmur3Partitioner.

**What happened inside.** It's the row "Java" of [`HL-18`](#hl-18). MurmurHash3 takes 16 bytes at a time, and the last up to 15 bytes one by one:

```text
C++    case 15: k2 ^= ((uint64_t)tail[14]) << 48;            0 to 255
Java   case 15: k2 ^= ((long) key.get(offset+14)) << 48;     -128 to 127
```

For the full blocks the Java code has its `& 0xff`. For the rest it's missing. So keys with plain English letters are right, and a key like "Zoë" isn't:

```text
$ python3 cassandra.py
Anna  41 6e 6e 61  MurmurHash3 6e89e3018f3b4882   Cassandra 6e89e3018f3b4882   same
Zoë   5a 6f c3 ab  MurmurHash3 5382ff715c5a05f0   Cassandra e770b2c42dd5e400   different
```

**The cause**: the missing `& 0xff` in the last up to 15 bytes. A test that compares with the original only for plain letters can't see it.

**What was changed**: nothing, on purpose. The hash decides which server holds a row. With the right formula, a node would look for old rows in the wrong place. Instead everybody else copies the mistake: the official Java driver, which sends each query straight to the right server, has "an adapted version of the MurmurHash.hash3_x64_128 from Cassandra", with the same missing `& 0xff` [[16]](#r16).

**What to take from it**: before the first row is stored, compare with published test values, one of them with bytes above 127. Afterwards the function is what the data says it is. So give it a name of its own.

Sources: [[2]](#r2)[[15]](#r15)[[16]](#r16)[[24]](#r24). Runs: [cassandra.py](cassandra.py)

# Build your own
You need Python 3.9 or later and nothing else. All files lie in the folder [build](build), the list of the 240 names is [guests.py](build/guests.py).

<a id="by-22"></a>
## `BY-22` Hash Function in Four Steps
<!-- Build Your Own | Learn by doing | From the rule at the door to a tested 64-bit hash -->
**Step 1: two simple rules, and a counter that judges them.** `fill` is the most important function of the whole page: it takes any rule and counts.

```python
# Step 1: two simple rules. Run: python3 seats.py
from guests import GUESTS

TABLES = 30

def numbers(name):                      # A = 1, B = 2 ... Z = 26
    return [ord(letter) - 64 for letter in name.upper()]

def first_letter(name):                 # A is table 0, B is table 1
    return numbers(name)[0] - 1

def add_up(name):                       # after table 29 comes table 0 again
    return sum(numbers(name)) % TABLES

def fill(rule, names=GUESTS):           # how many people sit at each table
    seats = [0] * TABLES
    for name in names:
        seats[rule(name)] += 1
    return seats

def report(title, rule, names=GUESTS):
    seats = fill(rule, names)
    print(f"{title:13} fullest {max(seats):3}   emptiest {min(seats)}   nobody at {seats.count(0)} tables")

if __name__ == "__main__":
    report("first letter", first_letter)
    report("add up", add_up)
    for name in ("Nora", "Arno", "Roan"):
        print(name, numbers(name), "sum", sum(numbers(name)), "-> table", add_up(name))
```

```text
$ python3 seats.py
first letter  fullest  28   emptiest 0   nobody at 5 tables
add up        fullest  15   emptiest 1   nobody at 0 tables
Nora [14, 15, 18, 1] sum 48 -> table 18
Arno [1, 18, 14, 15] sum 48 -> table 18
Roan [18, 15, 1, 14] sum 48 -> table 18
```

"First letter" puts 28 people at one table. "Add up" spreads well, but the three names show what it can't see.

**Step 2: the order counts.** One line is new: the number so far is multiplied before the next letter comes.

```python
# Step 2: a rule in which the order counts. Run: python3 times.py
from seats import TABLES, numbers, report

def number(name, times=623, start=0):
    h = start
    for n in numbers(name):
        h = (h + n) * times % 1000      # add, multiply, keep the last three digits
    return h

def table(name, times=623, start=0):
    return number(name, times, start) * TABLES // 1000   # 0 to 999 becomes 0 to 29

if __name__ == "__main__":
    report("times 623", table)
    for name in ("Nora", "Arno", "Roan", "Anna", "Anne"):
        print(f"{name}  {number(name):03}  -> table {table(name)}")
```

```text
$ python3 times.py
times 623     fullest  15   emptiest 2   nobody at 0 tables
Nora  424  -> table 12
Arno  398  -> table 11
Roan  894  -> table 26
Anna  208  -> table 6
Anne  700  -> table 21
```

Nora, Arno and Roan are apart. By hand for Anna: (0 + 1) × 623 = 623, (623 + 14) × 623 = 396,851, and only 851 stays.

**Step 3: 64 bits.** Letters become bytes, "keep three digits" becomes `& MASK`, and at the end comes a **finalizer**, a last round of mixing after the last letter. The long constants aren't secret and not to be understood: start value and prime are published in RFC 9923, and the two factors in `finish` were found by its author. [`MX-10`](#mx-10) shows what each line does. The two `assert` lines compare with the published values [[1]](#r1).

```python
# Step 3: the same idea with 64 bits, as real programs use it. Run: python3 fnv.py
MASK = 2**64 - 1                        # "keep the last three digits" becomes "keep the last 64 bits"

def fnv1a(data):                        # data: bytes
    h = 0xcbf29ce484222325              # the official start value
    for byte in data:
        h = (h ^ byte) * 0x100000001b3 & MASK
    return h

def finish(h):                          # the finalizer of MurmurHash3
    h ^= h >> 33
    h = h * 0xff51afd7ed558ccd & MASK
    h ^= h >> 33
    h = h * 0xc4ceb9fe1a85ec53 & MASK
    h ^= h >> 33
    return h

if __name__ == "__main__":
    assert fnv1a(b"") == 0xcbf29ce484222325 and fnv1a(b"a") == 0xaf63dc4c8601ec8c
    for name in ("Anna", "Anne"):
        h = fnv1a(name.encode("utf-8"))
        print(f"{name}  fnv1a {h:016x}   finish {finish(h):016x}")
```

```text
$ python3 fnv.py
Anna  fnv1a 1469cb8acbe9449b   finish fbc53d1fed00e61c
Anne  fnv1a 1469cf8acbe94b67   finish 64b1f361a7e0032c
```

**Step 4: the avalanche test.** Flip each bit of the key, and count how many bits of the hash change. 32 of 64 is the goal.

```python
# Step 4: flip one bit of the key and count how many bits of the hash change. Run: python3 flip.py
import random
from fnv import fnv1a, finish

def test(rule, size=8, keys=2000):
    random.seed(1)                      # the same keys at every run
    changed = [0] * (8 * size)          # one counter for each bit of the key
    for _ in range(keys):
        key = random.randbytes(size)
        before = rule(key)
        for bit in range(8 * size):
            other = bytearray(key)
            other[bit // 8] ^= 1 << bit % 8
            changed[bit] += bin(before ^ rule(bytes(other))).count("1")
    return [c / keys for c in changed]

if __name__ == "__main__":
    for title, rule in (("fnv1a", fnv1a), ("fnv1a + finish", lambda key: finish(fnv1a(key)))):
        mean = test(rule)
        print(f"{title:15} of 64 bits change: first byte {min(mean[:8]):4.1f} to {max(mean[:8]):4.1f}"
              f"   last byte {min(mean[-8:]):4.1f} to {max(mean[-8:]):4.1f}")
```

```text
$ python3 flip.py
fnv1a           of 64 bits change: first byte 28.9 to 31.9   last byte  9.2 to  9.4
fnv1a + finish  of 64 bits change: first byte 31.9 to 32.2   last byte 32.0 to 32.1
```

The last byte of the key moves only about 9 bits in plain FNV-1a. With `finish`, every byte moves 32.

<a id="by-23"></a>
## `BY-23` Pippa's Program
<!-- Build Your Own |  | Break it: 1,000 names for one table, then two cures, of which one fails -->
Now you're Pippa. The program tries names of five letters until 1,000 of them end on the same three digits, and sends all of them to the hall.

```python
# Break it: find 1,000 names for one table, then try two ways to stop that. Run: python3 pippa.py
from itertools import islice, product
from statistics import median
from seats import fill
from times import number, table

tries = 0
def twins(target=240):                  # five-letter names that all end on the same three digits
    global tries
    for letters in product("ABCDEFGHIJKLMNOPQRSTUVWXYZ", repeat=5):
        tries += 1
        if number("".join(letters)) == target:
            yield "".join(letters)

gang = list(islice(twins(), 1000))
print(f"{len(gang):,} names after {tries:,} tries: {gang[0]}, {gang[1]}, {gang[2]} ... {gang[-1]}")
print("the rule on the door    fullest table", max(fill(table, gang)))

fullest = [max(fill(lambda n: table(n, start=s), gang)) for s in range(1000)]
print(f"secret start            fullest table {min(fullest)} to {max(fullest)}, for all 1,000 secrets")

secrets = [m for m in range(1, 1000) if m % 2 and m % 5]       # numbers that end in 1, 3, 7 or 9
fullest = [max(fill(lambda n: table(n, times=m), gang)) for m in secrets]
print(f"secret in every step    fullest table {median(fullest):.0f} in the middle case of {len(secrets)} secrets,",
      f"above 100 for {sum(f > 100 for f in fullest)}")
```

```text
$ python3 pippa.py
1,000 names after 988,003 tries: AAAFE, AAANU, AABIG ... CEFOC
the rule on the door    fullest table 1000
secret start            fullest table 1000 to 1000, for all 1,000 secrets
secret in every step    fullest table 44 in the middle case of 400 secrets, above 100 for 28
```

- **The rule on the door**: 1,000 names at one table. 1 in 1,000 names fits, so about a million tries, one or two seconds.
- **Secret start**: still 1,000 at one table, for **every** secret. That's [`AT-16`](#at-16) in the hall.
- **Secret in every step**: sort the results of all 400 secrets, and the one in the middle has 44 names at its fullest table. 1,000 names at 30 tables are 33 for each on average, and the fullest always has more. So 44 is what chance looks like.
- **The toy has limits.** 28 of the 400 secrets still leave more than 100 at a table, factors such as 1 or 999, which hardly mix. And 400 secrets are quickly tried. SipHash has 2¹²⁸ keys, and no bad ones are known.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Three exercises from easy to hard, with answers that run -->
**1. (Easy)** A programmer writes Desmond's rule as they learned it: `h = h * 31 + n`, and at the end `h % 30`. Nora, Arno and Roan meet again. Why?

<details><summary>Answer</summary>

Take any number so far, say 18. Times 31 it's 18 × 30 + 18. Dividing by 30 throws the first part away, and 18 is left as if nobody had multiplied. So "times 31" does nothing here, and the rule only adds. The factor and the number of buckets must fit each other. With 32 buckets 31 isn't 1, but it's like −1: letters are added and subtracted in turn, still a weak mix.

```python
# Exercise 1: the same rule with "remainder of 30" and times 31. Run: python3 ex1.py
from guests import GUESTS
from seats import TABLES, add_up, numbers

def times31(name):                      # what a programmer would write first
    h = 0
    for n in numbers(name):
        h = h * 31 + n
    return h % TABLES

same = sum(times31(name) == add_up(name) for name in GUESTS)
print(f"{same} of {len(GUESTS)} guests get the table of the adding rule")
print("31 % 30 =", 31 % 30, "  with 32 tables:", 31 % 32)
```

```text
$ python3 ex1.py
240 of 240 guests get the table of the adding rule
31 % 30 = 1   with 32 tables: 31
```

</details>

**2. (Medium)** Write one hash for a first name and a last name. Try adding, gluing and xor first, and find a pair that breaks each of them.

<details><summary>Answer</summary>

`True` means: two different people, one hash. Only the last way says `False` three times.

```python
# Exercise 2: one hash for two fields. Run: python3 ex2.py
from fnv import fnv1a, finish

def h(text):
    return finish(fnv1a(text.encode("utf-8")))

def with_lengths(*fields):              # the length in front says where each field ends
    raws = [field.encode("utf-8") for field in fields]
    return finish(fnv1a(b"".join(len(raw).to_bytes(4, "little") + raw for raw in raws)))

print("add the hashes     ", h("Rose") + h("Mary") == h("Mary") + h("Rose"))
print("glue the texts     ", h("Ann" + "abel") == h("Anna" + "bel"))
print("xor, equal fields  ", h("Otto") ^ h("Otto") == h("Anna") ^ h("Anna"))
print("lengths in front   ", with_lengths("Rose", "Mary") == with_lengths("Mary", "Rose"),
      with_lengths("Ann", "abel") == with_lengths("Anna", "bel"), with_lengths("Otto", "Otto") == with_lengths("Anna", "Anna"))
```

```text
$ python3 ex2.py
add the hashes      True
glue the texts      True
xor, equal fields   True
lengths in front    False False False
```

</details>

**3. (Hard)** Tonight's secret factor is 739, but Pippa stands in the hall and sees who sits where. How many people does she have to watch until she knows the number?

<details><summary>Answer</summary>

Two for this secret, and never more than four. There are 400 possible numbers. Only about one in 30 puts the first person at the right table, so about 13 are left. Only one in 30 of those also fits the second person, so mostly nothing wrong is left. So a secret must be large, and the rule must not give it away in its answers. And size alone isn't enough: if a rule can be calculated backwards, from the hash to the secret, one answer gives everything away. Iteration order, error messages with a hash in them, and even response times are the seats that a server shows to strangers.

```python
# Exercise 3: Pippa watches who sits where and works out the number from the hat. Run: python3 ex3.py
from guests import GUESTS
from times import table

NUMBERS = [m for m in range(1, 1000) if m % 2 and m % 5]

def watch(secret, show=False):          # how many people she has to watch
    left = NUMBERS
    for count, name in enumerate(GUESTS, 1):
        left = [m for m in left if table(name, times=m) == table(name, times=secret)]
        if show:
            print(f"{name:6} sits at table {table(name, times=secret):2}: {len(left):3} of 400 numbers are still possible")
        if len(left) == 1:
            return count

watch(739, show=True)
counts = [watch(m) for m in NUMBERS]
print("people to watch, for all 400 secrets:", {n: counts.count(n) for n in sorted(set(counts))})
```

```text
$ python3 ex3.py
Aaron  sits at table  1:  13 of 400 numbers are still possible
Abel   sits at table 28:   1 of 400 numbers are still possible
people to watch, for all 400 secrets: {2: 262, 3: 126, 4: 12}
```

</details>

The other programs of this page print the tables of Levels 2 and 3: [hashes.py](hashes.py) (all functions with their published values), [steps.py](steps.py), [avalanche.py](avalanche.py), [spread.py](spread.py), [birthday.py](birthday.py), [crc.py](crc.py), [blind.py](blind.py), [agree.py](agree.py) (needs Node and Java), [cassandra.py](cassandra.py) and [speed.py](speed.py) (needs a Mac with Apple's compiler).

# Reference
What people get wrong, the sums, the words and the sources in one place.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | To look things up | Eight sentences that sound right and aren't -->
| People say | What's true |
|---|---|
| "A good hash fills the buckets evenly" | It fills them like chance. 240 people at 30 tables: one has 15, one has 2 ([`KB-05`](#kb-05)) |
| "No collisions in the test, so it's fine" | Counting numbers collide less than chance allows with *no* hash. Steps of 1,024 fill 64 of 65,536 buckets |
| "A secret seed stops flooding" | Only if it can't drop out. 1,024 keys collided for every seed that was tried ([`AT-16`](#at-16)) |
| "The avalanche test passed, so it's safe" | It finds clumsy rules. wyhash passes it, and with public constants it still gives collisions to anybody who wants some |
| "CRC protects a message" | Against a cable. 4 bytes were enough to give a changed order the old CRC ([`CF-07`](#cf-07)) |
| "SHA-256 is best everywhere" | For a key of 8 bytes it took 228.8 ns, SipHash 17.9 ([`SP-14`](#sp-14)). And without a secret it doesn't even stop Pippa: with 30 tables, every 30th name lands at table 7 under any public rule |
| "64 bits never collide" | A billion keys: 2.7 %. Against somebody who searches, far fewer tries are needed than 2⁶⁴ |
| "Same function name, same hash" | Encoding, signs, seed and even a bug belong to it ([`HL-18`](#hl-18), [`RC-21`](#rc-21)) |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | Five sums and the words of the page -->
| Sum | Formula | On this page |
|---|---|---|
| Buckets used | m × (1 − (1 − 1/m)ⁿ) | 34,977 of 65,536 for 50,000 keys |
| Pairs with one hash | n (n − 1) / 2 / 2ᵇ | 116.4 for a million keys and 32 bits |
| Keys for a chance of one half | 1.1774 × √(2ᵇ) | 77,163 for 32 bits |
| Comparisons in a flood | n (n − 1) / 2 | 1.25 billion for 50,000 names |
| FNV-1a | h = (h ⊕ byte) × (2⁴⁰ + 435) mod 2⁶⁴ | 4 cycles per byte |

The eight words of the scene stand in [`ID-03`](#id-03). These came later:

| Word | Meaning |
|---|---|
| Cryptographic hash | a hash for which nobody knows how to find two inputs with one result |
| Finalizer | the last mixing steps, after the last byte of the key |
| Keyed hash | a hash with a secret that takes part in every step |
| Seed | a starting value that chooses one of many versions of a function |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 9923, *The FNV Non-Cryptographic Hash Algorithm*, February 2026 [link](https://www.rfc-editor.org/rfc/rfc9923.txt) | `read` |
| <a id="r2"></a>2 | Appleby, `MurmurHash3.cpp` [link](https://raw.githubusercontent.com/aappleby/smhasher/07bb4de10a63e8cc2e1724865454eba635742383/src/MurmurHash3.cpp) | `read` |
| <a id="r3"></a>3 | Aumasson, Bernstein, "SipHash: a fast short-input PRF", version of September 18, 2012 [link](https://cr.yp.to/siphash/siphash-20120918.pdf) | `read` |
| <a id="r4"></a>4 | n.runs AG, advisory n.runs-SA-2011.004, December 28, 2011 [link](https://seclists.org/fulldisclosure/2011/Dec/477) | `read` |
| <a id="r5"></a>5 | Crosby, Wallach, "Denial of Service via Algorithmic Complexity Attacks", USENIX Security 2003 [link](https://www.usenix.org/legacy/events/sec03/tech/full_papers/crosby/crosby.pdf) | `read` |
| <a id="r6"></a>6 | Microsoft, Security Bulletin MS11-100, December 29, 2011 [link](https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-100) | `read` |
| <a id="r7"></a>7 | Microsoft, KB 2661403, the limit of 1,000 form keys [link](https://support.microsoft.com/kb/2661403) | `read` |
| <a id="r8"></a>8 | PHP 5.3.9 release announcement [link](https://www.php.net/releases/5_3_9.php), and the manual for `max_input_vars` [link](https://www.php.net/manual/en/info.configuration.php) | `read` |
| <a id="r9"></a>9 | Klink, Wälde, "Effective Denial of Service attacks against web application platforms", 28C3 [link](https://fahrplan.events.ccc.de/congress/2011/Fahrplan/events/4680.en.html), slides [link](https://fahrplan.events.ccc.de/congress/2011/Fahrplan/attachments/2007_28C3_Effective_DoS_on_web_application_platforms.pdf) | `read` |
| <a id="r10"></a>10 | Node.js, security releases of July 15, 2025 [link](https://nodejs.org/en/blog/vulnerability/july-2025-security-releases) | `read` |
| <a id="r11"></a>11 | Node.js, security releases of March 24, 2026 [link](https://nodejs.org/en/blog/vulnerability/march-2026-security-releases) | `read` |
| <a id="r12"></a>12 | Cheung, "Developing a minimally HashDoS resistant, yet quickly reversible integer hash for V8", 2026 [link](https://nodejs.org/en/blog/vulnerability/march-2026-hashdos) | `read` |
| <a id="r13"></a>13 | V8, "About that hash flooding vulnerability in Node.js", August 11, 2017 [link](https://v8.dev/blog/hash-flooding) | `read` |
| <a id="r14"></a>14 | oCERT-2012-001, collisions in MurmurHash [link](http://ocert.org/advisories/ocert-2012-001.html) | `read` |
| <a id="r15"></a>15 | Apache Cassandra 5.0.4, `MurmurHash.java` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.4/src/java/org/apache/cassandra/utils/MurmurHash.java) | `read` |
| <a id="r16"></a>16 | Apache Cassandra Java driver 4.19.0, `Murmur3TokenFactory.java` [link](https://raw.githubusercontent.com/apache/cassandra-java-driver/4.19.0/core/src/main/java/com/datastax/oss/driver/internal/core/metadata/token/Murmur3TokenFactory.java) | `read` |
| <a id="r17"></a>17 | Python 3.14, data model, `object.__hash__` [link](https://docs.python.org/3.14/reference/datamodel.html) | `read` |
| <a id="r18"></a>18 | Java 26, `String.hashCode` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/lang/String.html) | `read` |
| <a id="r19"></a>19 | Rust 1.93.0, `std/src/hash/random.rs` [link](https://raw.githubusercontent.com/rust-lang/rust/1.93.0/library/std/src/hash/random.rs) | `read` |
| <a id="r20"></a>20 | W3C, *Portable Network Graphics*, third edition, section 5.5 and annex D [link](https://www.w3.org/TR/png-3/) | `read` |
| <a id="r21"></a>21 | Wang Yi, `wyhash.h`, tag wyhash_final4 [link](https://raw.githubusercontent.com/wangyi-fudan/wyhash/wyhash_final4/wyhash.h). Test values: Zig 0.15.1, `wyhash.zig` [link](https://raw.githubusercontent.com/ziglang/zig/0.15.1/lib/std/hash/wyhash.zig) | `read` |
| <a id="r22"></a>22 | xxHash v0.8.3, README with benchmarks [link](https://raw.githubusercontent.com/Cyan4973/xxHash/v0.8.3/README.md) | `read` |
| <a id="r23"></a>23 | Agner Fog, *Instruction tables*, Zen 4 [link](https://www.agner.org/optimize/instruction_tables.pdf) | `read` |
| <a id="r24"></a>24 | Spaolacci, `murmur3` v1.1.0, test values [link](https://raw.githubusercontent.com/spaolacci/murmur3/v1.1.0/murmur_test.go) | `read` |
| <a id="r25"></a>25 | Thorup, "High Speed Hashing for Integers and Strings", 2015 [link](https://arxiv.org/abs/1504.06804) | `read` |
| <a id="r26"></a>26 | Knuth, *The Art of Computer Programming*, volume 3, second edition, section 6.4 (multiplicative hashing and the golden ratio) | `lit` |
| <a id="r27"></a>27 | Linux 6.12, `include/linux/hash.h`: a multiplication, the high bits, and why the golden ratio (it names Knuth, volume 3, section 6.4, exercise 9) [link](https://raw.githubusercontent.com/torvalds/linux/v6.12/include/linux/hash.h) | `read` |
