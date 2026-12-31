<!-- HP-04.10 | deep | M -->
# Strings
`HP-04.10` [Data Structures & Algorithms](../../README.md) › Data Structures › Linear Structures · about 61 minutes

A string is a piece of text in a computer: a name, a message, a whole book. This page shows why "how long is it?" has several right answers, how a program knows where a text ends, and why a harmless loop can copy the same letters thousands of times. After it you can read a string byte by byte in Python, Java and C++, cut a name without breaking it, and say which language copies and which one shares.

**Needs**: [Arrays & Dynamic Arrays](../arrays-dynamic-arrays/README.md), [Character Encoding](../../../languages-compilers/data-representation/character-encoding/README.md). **Leads to**: [Substring Search](../../text-algorithms/substring-search/README.md), [Tries](../../trees/tries/README.md), [Hash Functions](../../hash-based-structures/hash-functions/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Zoë's Wedding Card</a></td><td>Why one name has three pieces in one shop and four in the next</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Where a Line Ends</a></td><td>A red blank behind the line, or a slip in front of it</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">A Guest List of 40 Names</a></td><td>How 200 pieces turn into an hour of work</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Metal to Memory</a></td><td>The same workshop inside a computer, its eight words, and where you met it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Length & End -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Length & End</h3>
    <h8>What counts as one</h8></td>
    <td nowrap><code>LN-05</code></td><td><a href="#ln-05">Four Lengths</a></td><td>What each language counts, and which count you need</td></tr>
    <tr><td nowrap><code>LN-06</code></td><td><a href="#ln-06">Zero Byte or Stored Length</a></td><td>The two ways to say where a text ends, and what each one costs</td></tr>
    <tr><td nowrap><code>LN-07</code></td><td><a href="#ln-07">Strings That Never Change</a></td><td>Why most languages forbid changing a string, and what one shared copy saves</td></tr>
    <!-- Working with Strings -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Working with Strings</h3>
    <h8>Compare, cut, join</h8></td>
    <td nowrap><code>WK-08</code></td><td><a href="#wk-08">Comparing Two Strings</a></td><td>Same object, same letters or same text, and which one comes first</td></tr>
    <tr><td nowrap><code>WK-09</code></td><td><a href="#wk-09">Slices: Copy or Share</a></td><td>Why twenty letters can hold on to a whole megabyte</td></tr>
    <tr><td nowrap><code>WK-10</code></td><td><a href="#wk-10">Joining Many Parts</a></td><td>Juno's loop in six languages, and what to write instead</td></tr>
    <tr><td nowrap><code>WK-11</code></td><td><a href="#wk-11">Cutting at a Limit</a></td><td>A fault that shows three systems later</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- Growing -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Growing</h3>
    <h8>Every moved byte</h8></td>
    <td nowrap><code>SM-12</code></td><td><a href="#sm-12">Guest List in Slow Motion</a></td><td>Eight names, 40 bytes, and where the other 126 come from</td></tr>
    <tr><td nowrap><code>SM-13</code></td><td><a href="#sm-13">The Favor That Python Does</a></td><td>Why += can be quick in Python, and three ways to lose that</td></tr>
    <!-- Bytes in Memory -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Bytes in Memory</h3>
    <h8>What really lies there</h8></td>
    <td nowrap><code>BM-14</code></td><td><a href="#bm-14">Zoë in Four Languages</a></td><td>Three letters in 5, 24, 48 and 60 bytes</td></tr>
    <tr><td nowrap><code>BM-15</code></td><td><a href="#bm-15">Short String Optimization</a></td><td>How 22 letters fit into the space of an address</td></tr>
    <tr><td nowrap><code>BM-16</code></td><td><a href="#bm-16">German Strings</a></td><td>Four letters in the header that save the walk to the rest</td></tr>
    <!-- Comparing -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Comparing</h3>
    <h8>How fast, and what it gives away</h8></td>
    <td nowrap><code>CP-17</code></td><td><a href="#cp-17">Sixteen Bytes at Once</a></td><td>How memcmp compares, and how strlen reads past the end without a crash</td></tr>
    <tr><td nowrap><code>CP-18</code></td><td><a href="#cp-18">Constant-Time Comparison</a></td><td>When a comparison mustn't stop at the first difference</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What went wrong</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Java Stops Sharing, 2012</a></td><td>Two letters that held on to 100,000</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Five Code Points Crash an iPhone, 2018</a></td><td>Five good code points, and the program that draws them crashes</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A rail with spare places</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">A String in Four Steps</a></td><td>Capacity, the guest list, 16 bytes with a prefix, and an attack</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Break It: The Missing Red Blank</a></td><td>Zoë's card with somebody else's names on it</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Three tasks with answers that run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">String Types by Language</a></td><td>How seven types store, count and cut</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>The words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A small letterpress workshop, a wedding card and a guest list. No computer needed.

<a id="id-01"></a>
## `ID-01` Zoë's Wedding Card
<!-- The Idea | A scene | Why one name has three pieces in one shop and four in the next -->
Klemens prints cards the old way. Every letter is a small piece of metal. He sets the pieces side by side on a rail, puts ink on them and presses paper against them. Zoë and Finn are getting married, and Zoë wants to know what her name costs. Klemens charges by the piece.

![A long, narrow metal tray, open at one side, with a clamp in the middle that can be moved](./figures/composing-stick.jpg)

*Figure 1: The rail of a typesetter, called a composing stick. The letters stand in the space on the right. The clamp in the middle sets how long a line can be. Photo: Wilhei, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0), [source](https://commons.wikimedia.org/wiki/File:Winkelhaken.jpg). Scaled down.*

"How long is your name?" asks Klemens. "Three letters," says Zoë. "Four pieces," says Klemens. His case has no ë. He takes an e and puts the two dots on it as a piece of their own. The shop next door has an ë made in one piece, and there the same name takes three.

![Klemens and Zoë at a counter. On the left the name in four pieces: Z, o, e and two dots. On the right the name from the neighbor in three pieces: Z, o, ë. Below, a family picture that takes seven pieces](./figures/pieces.svg)

*Figure 2: On paper both names look the same. Whoever compares them piece by piece says that they're different.*

Then Zoë wants a little picture next to the name: a family of four. "One picture," she says. Klemens needs seven pieces: man, woman, girl, boy, and three small connectors between them, so that they stand together as one.

Who's right? Everybody. Zoë counts what people **see**. Klemens counts what he has to **set**. The neighbor counts the same thing as Klemens, only with other pieces in the case. Trouble starts when one of them says "at most four" and another one hears it.

<a id="id-02"></a>
## `ID-02` Where a Line Ends
<!-- The Idea |  | A red blank behind the line, or a slip in front of it -->
The finished lines wait in a long drawer, one directly behind the other. A helper takes them out and prints them. How does the helper know where a line ends?

In the first drawer Klemens puts a **red blank** behind the last piece. The helper takes piece after piece until the red one comes. That works with lines of any length. But to say how long a line is, somebody has to count up to the red blank, every time.

Each line has a compartment of its own, and one day Klemens uses compartments with room for 11 pieces. Zoë's line, "Zoë & Finn", takes exactly 11: Z, o, e, the dots, a space, &, a space, F, i, n, n. There's no place left for the red blank. Nobody says anything. The next compartment holds the line for Mia and Tom, with a red blank behind it. The helper stops only there.

![Three pictures. The line of Zoë and Finn fills all 11 places, the red blank doesn't fit. The helper takes piece after piece and finds no red blank. The card says Zoë & FinnMia & Tom](./figures/blank.svg)

*Figure 3: The helper did what they were told. Without the red blank the line simply goes on, and the next one belongs to somebody else.*

In the second drawer Klemens does it differently. A slip in front of each line says how many pieces it has. The helper reads "11 pieces", takes 11 and stops. The length is known without counting, and no piece has a special meaning, so a line may even contain a red blank.

![A drawer with a slip in front of each line. The slip says 11 pieces, and the helper takes exactly 11](./figures/slip.svg)

*Figure 4: The slip costs a little room for each line. For that the helper knows the length before touching the first piece. The slip has to be right, too: whoever changes the line has to change it.*

<a id="id-03"></a>
## `ID-03` A Guest List of 40 Names
<!-- The Idea |  | How 200 pieces turn into an hour of work -->
The couple also wants a list of the 40 guests, all on one long line. A name with its space takes 5 pieces on average, so that's 200 pieces. Klemens gives the list to his apprentice Juno.

Juno takes a rail that's just long enough for the first name. For the second name it's too short. So she gets a longer one, puts all the old pieces over, one by one, and adds the new ones. For the third name she does it again.

![Four rails below each other, with 4, 8, 13 and 17 places. Arrows show how all old pieces go over to the next longer rail, 4 for Ben, 8 for Cleo and 13 for Dan](./figures/juno.svg)

*Figure 5: Every new name costs more than the one before, though the names are about equally long. What grows is the part that she has already set.*

For name number 40 she puts over the 195 pieces of the 39 names before it. In all that's 5 × (0 + 1 + 2 + ... + 39) = 3,900 pieces moved to set 200. At one piece per second she sets for 3 minutes and moves for 65.

Klemens does it another way: **he takes a rail that's long enough from the start**. If he doesn't know how long the list will be, he takes one twice as long as the last each time. Then he moves everything now and then, but rarely.

![Two rails. On Klemens' rail there are empty places behind the last piece, and the next name goes straight in](./figures/spare.svg)

*Figure 6: Empty places behind the last piece are the whole trick. A new name goes straight in, and nothing that's there has to move.*

<a id="id-04"></a>
## `ID-04` From Metal to Memory
<!-- The Idea |  | The same workshop inside a computer, its eight words, and where you met it today -->
A computer's memory is one long row of numbered places. In each place stands a small number. A text is a stretch of such places, and all three problems of the workshop come back: what counts as one piece, where does the text end, and what happens when it grows?

![Two rows of numbered places in memory. In the first one the 12 numbers of Zoë & Finn are followed by a 0. In the second one a slip says length 12, and behind the 12 numbers there are four empty places](./figures/memory.svg)

*Figure 7: Zoë's line in memory. The dots fill two places, so 11 pieces take 12. Above, a 0 marks the end. Below, the length stands in front, and four places are spare.*

| In the workshop | In the computer | In plain words |
|---|---|---|
| A line of pieces | **String** | A text: letters, signs and spaces in a row. |
| What Zoë sees as one | **Character** | What a reader calls one letter or one picture. |
| A piece of metal | **Code point** | One entry in the worldwide list of letters and signs. The dots alone are one, and so is the ready-made ë. |
| A place on the rail | **Byte** | One place in memory, with a number from 0 to 255. Plain English letters take one, others up to four. |
| The red blank | **Zero byte** | A place with the number 0, which says: the text ended just before me. |
| The slip in front | **Length** | A number stored with the text, which says how much belongs to it. |
| The whole rail | **Capacity** | How much would fit before a longer rail is needed. |
| Klemens' way with spare places | **String builder** | A helper in many programming languages that collects parts and leaves room for more. |

**Where the picture stops being true.** Pieces of metal have different widths, and you can touch them. Bytes are all alike and are only numbers until somebody says how to read them. One of Klemens' pieces can take several bytes: his dots take two. And moving pieces costs a computer less than a ten-billionth of a second. That's why nobody notices a loop like Juno's in a test with 40 names. In a language that really moves everything each time, it hurts with a few hundred thousand. Some languages quietly avoid the moving, as Level 3 shows.

**Where you've met it.** A form says "at most 20 characters" and refuses your name that has 20. A little picture in a message uses up more of the remaining characters than one. On a label the last letter of a name has turned into a strange sign. You'll see how each of these comes about.

**In one breath**: A text has no length until you say what you count: what people see, the pieces, or the places that they take. The computer has to know where a text ends, by a mark behind it or a number in front, and if the mark is missing it reads on into the neighbor's text. And a text that grows needs spare room, or everything that's already there gets moved again and again.

So which count does your programming language give you, and what does it do behind your back when you cut a text, compare it or make it longer?

# Level 2: How it works
Klemens now takes orders over the internet, 10,000 cards a day. A customer types two names into a **form** in the browser. A **server**, a program on the shop's computer, checks them. A **database** keeps them, and a **printing program** gets them as a file. Some words that this level uses:

- A byte is eight **bits**, eight switches that are 0 or 1. Programmers write a byte as two signs from 0 to f, its **hex** form: `00` is 0, `ff` is 255, and each sign stands for four bits. Code points are written the same way with U+ in front: ë is U+00EB.
- **UTF-8** is the usual way to write text as bytes. Plain English letters take one byte, ë takes two, a face or a person four. **UTF-16** writes most letters with one number of two bytes, called a **code unit**, and the rest with two such numbers. The rules are in [Character Encoding](../../../languages-compilers/data-representation/character-encoding/README.md).
- **Copying** means writing the same bytes a second time at another place. **Sharing** means that two strings use the same bytes.
- An **address** or **pointer** is the number of a place in memory. An **object** is one thing that a program keeps in memory, such as one string.
- **O(n)** and **O(n²)** say how work grows: twice the text, twice or four times the work. See [Big O](../../asymptotic-analysis/big-o-omega-theta/README.md).

![The way of a name through four programs. The form counts 11 code units, the server 11 code points, the database 11 code points, the printing program 12 bytes](./figures/way.svg)

*Figure 8: One order, typed with the dots as a piece of their own. No program is broken, and yet the last one counts something else than the first.*

1. The customer types "Zoë & Finn". The form is written in JavaScript and counts code units.
2. The server gets the bytes, turns them into a string of its language and checks the length in that language's unit.
3. The database stores the text and has a limit of its own.
4. The printing program reads a file in which each name has a fixed number of bytes.

## Reference orders
| Text | People see | Code points | UTF-16 units | UTF-8 bytes | Origin |
|---|---:|---:|---:|---:|---|
| `Zoë`, ë as one piece | 3 | 3 | 3 | 4 | calc |
| `Zoë`, e and dots | 3 | 4 | 4 | 5 | calc |
| `Zoë & Finn`, ë as one piece | 10 | 10 | 10 | 11 | calc |
| `Zoë & Finn`, e and dots | 10 | 11 | 11 | 12 | calc |
| `Zoë Linnea Sandström`, ë and ö as one piece | 20 | 20 | 20 | 22 | calc |
| Family: man, woman, girl, boy | 1 | 7 | 11 | 25 | calc |
| Guest list: 8 names with spaces | 40 | 40 | 40 | 40 | set |
| Long guest list: 40 names of 5 bytes | 200 | 200 | 200 | 200 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

Klemens' 11 pieces are the 11 code points of the fourth row. By chance the third row has 11 **bytes**: there the ë is one code point, but takes two bytes. That row returns when the red blank goes missing in a real program.

<a id="ln-05"></a>
## `LN-05` Four Lengths
<!-- Length & End | What counts as one | What each language counts, and which count you need -->
Ask five languages how long Zoë's name is when its dots are a piece of their own. C says 5, Python, Java and JavaScript say 4, and Swift says 3. Each one is right, because each one counts something else.

```text
$ python3 lengths.py
asked                  counts          1-piece ë  2-piece ë  family
C strlen(s)            bytes                   4          5      25
Python len(s)          code points             3          4       7
Java s.length()        UTF-16 units            3          4      11
JavaScript s.length    UTF-16 units            3          4      11
Swift s.count          graphemes               3          3       1
...
```

The third column is the family of four. The Swift row counts what people see. Unicode, the organization behind the worldwide list, calls that a **grapheme**: everything that a reader takes for one sign, however many code points it's made of. JavaScript and Java count UTF-16 units, so each person of the family counts double: 4 × 2 + 3 connectors = 11.

| You want to | Count |
|---|---|
| fill a file, a packet or a column with a limit in bytes | bytes |
| tell people how much they may still type | what they see |
| check one limit in several programs | one unit for all of them, written into the agreement |
| know the width on paper or on the screen | none of these: ask the font |

What people see is the most expensive count: the program has to walk through the text and know the rules of all scripts. And those rules change with each version of Unicode, so two programs of different age can disagree. That's why a stored limit is better given in bytes or code points, and what people see is used for the display.

Sources: [[1]](#r1), counts from `lengths.py` (**calc**)

<a id="ln-06"></a>
## `LN-06` Zero Byte or Stored Length
<!-- Length & End |  | The two ways to say where a text ends, and what each one costs -->
The red blank and the slip both exist in every computer. The language C and the system calls of Unix use the red blank: a byte with the value 0. Nearly all others store the length.

![Above, the bytes of Zoë & Finn followed by a zero byte. Below, an object with address, length 11 and capacity 16, and an arrow to the same bytes, followed by five free places](./figures/object.svg)

*Figure 9: The same 11 bytes in both ways. Below, the string is a small object in one place and its letters lie in another. The five free places belong to it.*

| | Zero byte (C) | Stored length (C++, Java, Python, Go, Rust, Swift) |
|---|---|---|
| Asking for the length | walks through the whole text, O(n) | reads one number, O(1). Only Swift's `count` walks through the text, because it counts what people see |
| Extra room | 1 byte | 4 to 8 bytes, often more |
| May the text contain a zero byte? | no, it would end there | yes |
| Forgotten or wrong | reads on into whatever comes next | reads too much as well, if somebody sets the number wrongly. Most languages don't let you |
| A piece of a text | needs a copy, unless it's the end | an address and a length are enough |

C took the idea of an end mark from B, the language before it. An older one, BCPL, had stored the count. Dennis Ritchie, who made C, gives two reasons why B left it: the count had only 8 or 9 bits, which limited the length of a text, and in their experience keeping it was less convenient than an end mark [[2]](#r2).

- **Where the two meet, there's a trap.** The name `card.pdf`, zero byte, `.exe` has 13 bytes for Python. A C function that gets it sees `card.pdf`. Python's `open` therefore refuses such a name with an error instead of passing it on.
- **`strncpy` in C** copies at most n bytes, and if the text has n or more, it writes **no** zero byte. That's the missing red blank, and *Build your own* lets it happen.

Sources: [[2]](#r2)

<a id="ln-07"></a>
## `LN-07` Strings That Never Change
<!-- Length & End |  | Why most languages forbid changing a string, and what one shared copy saves -->
In Java, Python, JavaScript and Go a string is **immutable**: once made, it never changes. `name.toUpperCase()` returns a new string and leaves the old one as it was. That sounds wasteful, and it buys three things:

- **Safe to share.** Ten parts of a program can hold the same string, and none can change it under the others' hands. A file name that was checked is still the same one when it's opened.
- **Usable as a key.** A [hash map](../../hash-based-structures/hash-maps-sets/README.md) is a table that computes from the letters of a text where to put it. The computed number is called the **hash**. If the letters could change, the text would lie in the wrong place. Java and Python also store the hash in the string and use it again.
- **One copy is enough.** If a word occurs a million times, all rows can use the same object. That's called **interning**.

```text
$ python3 intern.py
as read   1,000,000 texts,  49.0 MB, and 8.0 MB for the million addresses
interned      1,000 texts,   0.0 MB, and 8.0 MB for the million addresses
two rows, both city-000:  ==  True,  is  False,  is after interning  True
```

In Python `==` asks for the same letters, and `is` asks for the same object.

A column with a million rows holds only 1,000 different cities. As read from a file, each row is an object of its own. After interning there are 1,000 objects of 49 bytes, 49 KB instead of 49 MB, and the million addresses stay. The table in which the program looks up each word costs time, and it pays only if words repeat. For a million different email addresses it's one more table and saves nothing.

The price of immutability comes with growing: every `+` makes a new string. Languages offer a second, changeable kind for that: `StringBuilder` in Java, `bytearray` in Python for bytes, `strings.Builder` in Go [[24]](#r24). In C and C++ strings can be changed anyway.

<a id="wk-08"></a>
## `WK-08` Comparing Two Strings
<!-- Working with Strings | Compare, cut, join | Same object, same letters or same text, and which one comes first -->
Two strings can be the same in three ways: the same object, the same bytes, or the same text for a reader. Most languages ask for the second with `==`. Java's `==` asks for the first.

```text
$ python3 same.py
Python      one piece == two pieces: False, after NFC on both: True
Python      sorted: U+FF5E U+1F600
JavaScript  one piece == two pieces: false, after NFC on both: true
JavaScript  sorted: U+1F600 U+FF5E
Java        two objects with the same letters:  ==  false,  equals  true,  == after intern()  true
Java        sorted: U+1F600 U+FF5E
```

**NFC** is the form of a text with ready-made letters, such as ë in one piece. Each language has a function that brings a text into it.

- **Java**: `==` compares addresses, `equals` compares letters. Written in one program, equal texts often share one object, because Java interns the ones that stand in the source code. So the wrong `==` passes the test and fails with a name that somebody typed.
- **One piece or two**: `Zoë` isn't equal to `Zoë` if the dots were set differently. Before comparing or storing, bring both to one form, usually NFC. Details are in [Character Encoding](../../../languages-compilers/data-representation/character-encoding/README.md).
- **Which one comes first?** By default the strings are compared number by number, without any knowledge of an alphabet. Python compares code points, Java and JavaScript compare UTF-16 units. That gives two orders: the face with the number U+1F600 stands behind the sign U+FF5E in Python, because 1F600 is larger than FF5E. In Java it stands before it, because UTF-16 writes the face as two units, and the first one is `d83d`, smaller than `ff5e`. If one program sorts and the other searches, they miss each other. For people sort with the rules of their language.

The cost: two strings of different length are unequal at once if the length is stored and the language asks for equality only. Otherwise the comparison runs up to the first difference, so it costs O(length of the common beginning).

Sources: runs of `same.py` (**calc**)

<a id="wk-09"></a>
## `WK-09` Slices: Copy or Share
<!-- Working with Strings |  | Why twenty letters can hold on to a whole megabyte -->
A program reads a long text and keeps a short piece of it, say the first 20 letters. There are two ways to do it, and each one surprises somebody.

![Above, a copy: the piece has its own 20 bytes and the long text can go. Below, a shared piece: it's an address and a length, and the long text has to stay because of it](./figures/slice.svg)

*Figure 10: The copy costs time once. The shared piece is made at once, but as long as it lives, the whole text lives too.*

```text
$ python3 native.py keep.js
20 letters, slice :  200 MB stay for 200 pieces
12 letters, slice :    1 MB stay for 200 pieces
20 letters, copied:    1 MB stay for 200 pieces
```

This program makes 200 texts of a million letters and keeps only the first 20 of each. With Node's `slice` all 200 MB stay in memory, for 4,000 letters. With 12 letters the texts are gone, and the 1 MB is what the program needs besides. Node runs JavaScript outside of a browser, and V8, the engine inside it, shares only from 13 letters on [[3]](#r3).

| Language | A piece of a string | To get the other way |
|---|---|---|
| Python, Java since version 7u6 (2012), C++ `substr` | copies | Python: `memoryview`, a window onto bytes. C++: `std::string_view`, an address and a length |
| JavaScript in V8, from 13 letters on | shares | build a new string from its bytes, as `keep.js` does |
| Go | shares | `strings.Clone` [[4]](#r4) |
| C | an address into the middle shares, but only the end of a text has a zero byte | copy, and add the zero byte |

- **Rule**: share for pieces that live shorter than the text, for example while a program takes a line of a file apart. Copy what you keep for later.
- **In C++ a shared piece doesn't keep the text alive.** A `string_view` into a string that's gone points at memory that's used for something else. There it isn't too much memory but wrong letters.

How Java changed from sharing to copying in the middle of a version is the first of the *Real Cases*.

Sources: [[3]](#r3)[[4]](#r4)

<a id="wk-10"></a>
## `WK-10` Joining Many Parts
<!-- Working with Strings |  | Juno's loop in six languages, and what to write instead -->
Juno's way is `text += name` in a loop. If strings can't change, each round makes a new string and copies everything that was there. For n parts of k bytes that's k × n(n − 1)/2 copied bytes. Klemens' way collects the parts first and copies each one once or a few times.

| Language | Slow with many parts | Take instead |
|---|---|---|
| Java | `s += part` | `StringBuilder` |
| C++ | `s = s + part`, a new string each time | `s += part`, which uses spare room, and `s.reserve(total)` if the size is known |
| Python | `s += part`, depends on the case (see Level 3) | a list and `"".join(parts)` |
| Go | `s += part` | `strings.Builder` |
| JavaScript | `s += part` is fast in V8 | nothing, or `parts.join("")` |
| C | `strcat`, which also walks to the zero byte each time | keep the end, or copy into a block of known size |

For two or three parts in one line, `"Dear " + name + "!"`, there's nothing to change. The trouble needs a loop, and it needs many parts: at 40 names of 5 bytes, 3,900 bytes get copied, which nobody can notice. At 10,000 names it's 250 million.

Python's manual says it in one sentence: joining again and again "will have a quadratic runtime cost in the total sequence length" [[5]](#r5). How the spare room grows, and why doubling costs only a constant amount per letter, is the subject of [Arrays & Dynamic Arrays](../arrays-dynamic-arrays/README.md).

Sources: [[5]](#r5)

<a id="wk-11"></a>
## `WK-11` Cutting at a Limit
<!-- Working with Strings |  | A fault that shows three systems later -->
The file for the printing program has 20 bytes for each name. A customer is called Zoë Linnea Sandström. That's 20 letters, so the form lets it through, and it's 22 bytes.

![The bytes 15 to 22 of the name. The limit after byte 20 runs through the two bytes of ö. Above, the simple cut leaves half a letter. Below, the cut steps back to 19 bytes](./figures/cut.svg)

*Figure 11: The ö takes bytes 20 and 21. A cut after 20 bytes leaves its first half, and half a letter isn't a letter.*

```text
$ python3 cut.py
Zoë Linnea Sandström: 20 letters, 22 bytes
cut at 20 bytes: ... 73 74 72 c3
three systems later: 'utf-8' codec can't decode byte 0xc3 in position 19: unexpected end of data
with cut():      ... 64 73 74 72 = Zoë Linnea Sandstr
```

The program that cuts reports no error. The one that writes the file doesn't either. The one that reads it, perhaps at night and in another company, stops at the first name like this, or puts a � in its place. The search takes hours, because the error message names the wrong place: the file is broken, but nobody touched the file.

The cure is in the way UTF-8 is made. The first byte of a letter never begins with the bits `10`, and each further byte of the same letter always does. That way a program can tell in the middle of a text where a letter starts. The `b6` of ö is `10110110`. So the program steps back until the first byte **behind** the cut isn't one of those. It's at most three steps, because a letter has at most four bytes. In the code, `& 0b11000000` keeps only the first two bits of a byte.

```python
def cut(data, limit):
    """The longest beginning of at most `limit` bytes that doesn't split a letter."""
    if len(data) <= limit:
        return data
    end = limit
    while end > 0 and data[end] & 0b11000000 == 0b10000000:      # 10...... is the middle of a letter
        end -= 1
    return data[:end]
```

- **What it doesn't solve**: this cut keeps code points whole, not what people see. It can take the dots off the e, or a child out of the family. Exercise 2 goes one step further.
- **Better than cutting**: refuse the name in the form, with the same count as the last program in the chain. A cut name is on the card, and the couple will look at it for a long time.

You can now use strings without falling into the usual holes. But why is `+=` slow in Java and fast in JavaScript, and what does "Zoë" really look like in memory?

# Level 3: Under the hood
The same guest list and the same name, now with every moved byte, every stored byte and real times.

| Machine and versions of this level | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | set |
| System | macOS 27.3, memory pages of 16 KB | set |
| Languages | Python 3.15.3, Java 26.0.1, Node 26.14, Apple clang 21 with libc++ | set |
| Measured | Each row takes turns with the others, the fastest round counts | set |

<a id="sm-12"></a>
## `SM-12` Guest List in Slow Motion
<!-- Growing | Every moved byte | Eight names, 40 bytes, and where the other 126 come from -->
Juno and Klemens set the same eight guests. Each name comes with its space, so the lengths are 4, 4, 5, 4, 5, 6, 6 and 6 bytes, together 40. The clock is the one of the workshop: one second for each byte that's set or moved.

![Slow motion in eight steps. Above, all names on Juno's rail light up at every new name, and her clock ends at 166 seconds. Below, Klemens' names light up twice, and his clock ends at 81](./figures/film.svg)

*Figure 12: The names with a frame are being put over. On Juno's rail that's all of them, every time. Klemens does it twice: when Dan doesn't fit into 16 places, and when Greta doesn't fit into 32. Computed by step2.py.*

| Step | Text is | Juno: new rail | moved | clock | Klemens: rail | moved | clock |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ana | 4 | 4 | 0 | 4 s | 16 | 0 | 4 s |
| Ben | 8 | 8 | 4 | 12 s | 16 | 0 | 8 s |
| Cleo | 13 | 13 | 8 | 25 s | 16 | 0 | 13 s |
| Dan | 17 | 17 | 13 | 42 s | **32** | 13 | 30 s |
| Emma | 22 | 22 | 17 | 64 s | 32 | 0 | 35 s |
| Felix | 28 | 28 | 22 | 92 s | 32 | 0 | 41 s |
| Greta | 34 | 34 | 28 | 126 s | **64** | 28 | 75 s |
| Henry | 40 | 40 | 34 | 166 s | 64 | 0 | 81 s |

By hand: Juno moves 4 + 8 + 13 + 17 + 22 + 28 + 34 = 126 and sets 40, that's 166. Klemens moves 13 + 28 = 41 and sets 40, that's 81. A rail for 40 from the start needs 40.

With eight names the difference is a factor of two. It grows with the list, because Juno's work grows with the square. For 200 names of 5 bytes she moves 99,500 bytes, and doubling moves 995.

![Two curves over the number of names. Moved bytes with a new rail each time rise steeply to 99,500 at 200 names. The line for doubling stays at the bottom, at 995](./figures/copied.svg)

*Figure 13: At 200 names of 5 bytes the doubling rail has moved a hundredth of what Juno has. Its line rises in steps, too small to be seen here. Computed by step2.py.*

**Doubling isn't free**: at the end 24 of Klemens' 64 places are empty, and while he moves, both rails exist at the same time.

<a id="sm-13"></a>
## `SM-13` The Favor That Python Does
<!-- Growing |  | Why += can be quick in Python, and three ways to lose that -->
If joining in a loop is so bad, why does it look harmless in Python? Here are the same parts of 10 letters in four languages.

```text
$ python3 joining.py
parts of 10 letters, ms        10,000     20,000     40,000   x2 parts
Python s += part                 0.57       1.15       2.31     2.0 x
Python, s has two names         31.61      90.89     214.56     2.4 x
Python card.text += part        31.55      92.56     220.44     2.4 x
Python ''.join                   0.29       0.58       1.15     2.0 x
Java s += part                  21.20      90.32     359.06     4.0 x
Java StringBuilder               0.04       0.07       0.15     2.0 x
C++ s = s + part                44.96     103.21     235.50     2.3 x
C++ s += part                    0.19       0.37       0.74     2.0 x
Node s += part                   0.03       0.13       0.24     1.9 x
Node s += part and read          0.08       0.18       0.31     1.7 x
Node parts.join                  0.10       0.20       0.44     2.1 x
```

- **Java** shows the square: twice the parts take 4.0 times as long. The builder needs a fraction of a millisecond.
- **Python** is linear, though its strings can't change. Before CPython copies, it looks whether anybody could notice. If the text has exactly one user, its hash was never computed and it isn't interned, it's made longer in its place [[6]](#r6).
- **A second name ends the favor.** In the second row a variable still holds the old text, as after `lines.append(s)`. Now everything is copied.
- **So does any place but a plain local variable.** In the third row the text belongs to an object, `card.text += part`. While the new text is made, the object still holds the old one, so there are two users. A list element or a global variable does the same.
- **How much is copied?** At 10,000 parts that's 0.5 GB, at 40,000 it's 8 GB. The time grows less than fourfold per doubling, because the larger blocks were copied at more bytes per second. The C++ row `s = s + part` shows the same. We didn't look into why.
- **Node** doesn't copy at all. From 13 letters on V8 makes a small object with two addresses, left part and right part, a **rope** [[3]](#r3). Only when somebody reads the text does it become one block, once. That's the row "and read".

**And then Python gets slow after all.** With a text of many megabytes, each append takes longer the longer the loop runs. Nothing is copied: the text stays at the same address.

```text
$ python3 growth.py
Python 3.15.3, ns per append, in blocks of 13 MB
start at   0 MB       101     196     320     462   new address 1 times in the last 20,000
start at 104 MB       119     214     337     478   new address 0 times in the last 20,000

C, realloc: microseconds per growth, up to growth number ...
starts with, grows by          800   1,600   2,400   3,200   pieces
2 MB, 16 KB each              19.5    45.4    78.4   116.3   1 -> 3194
104 MB, 16 KB each            20.1    45.5    82.1   118.9   1 -> 3201
2 MB, 256 KB each             19.6    44.6    76.8   112.6   1 -> 3200
2 MB, copied after 1,600      18.7    44.1    19.3    45.0   1 -> 1601
104 MB, cut up before        152.7   188.9   225.6   255.4   3200 -> 6400
800 growths x 116 us / 200,000 appends = 465 ns per append
```

![Four dots each for two starts. Time per append rises from about 100 to about 450 ns, and the dots for a start at 0 MB and at 104 MB lie nearly on each other](./figures/growth.svg)

*Figure 14: If the length of the text were the reason, the loop that begins with 104 MB would be far slower. It isn't. Both get slower in step with what they have added. Measured by growth.py.*

The lower half finds the cause. A small C program does nothing but make one block longer with `realloc`, the function that Python uses too. The last column says of how many pieces the system lists the block, before and after:

1. **It isn't the size.** Starting at 2 MB or at 104 MB, the same growth costs about the same. With steps of 256 KB it does too, though the block ends up 16 times as large.
2. **Each growth leaves a piece.** The system makes the block longer where it is, by a stretch of memory behind it, and lists that stretch as a piece of its own: after 3,200 growths there are about 3,200. Python's text does the same. Before the loop, `vmmap`, a program of macOS, counts 11 pieces in all of malloc's memory, and after 52 MB it counts 3,061.
3. **It isn't the number of growths either, it's the pieces.** In the fourth row the program copies the block into a new one after 1,600 growths. The new one is a single piece, and the time falls back to that of the beginning. In the last row the block has never grown, but it was cut into 3,200 pieces before. Its first growths are already as slow as the late ones in the rows above, or slower.

By hand: 13 MB are about 800 pages of 16 KB, so each block of 200,000 appends contains 800 growths. At 116 µs for each of the last 800, that makes 465 ns for each append, as the last line says. The upper half measured 462. The work grows with the square of what was added, only with pages instead of letters. Fewer growths are the cure, exactly as with Juno's rail: with 256 KB each, the same text needs a sixteenth of them.

**How far this goes**: we tried it only with Python 3.15.3 on macOS 27.3, on an M1 Max. The time is spent in the kernel, the core of the system, in the call `mach_vm_reallocate`. Why each piece costs it time we don't know. On Linux memory grows in another way, and we haven't tried it there.

**What to take from it**: `"".join(parts)` depends on none of this. The favor is a property of CPython, and other programs that run Python code needn't do it.

Sources: [[3]](#r3)[[6]](#r6), measured by `joining.py` and `growth.py`

<a id="bm-14"></a>
## `BM-14` Zoë in Four Languages
<!-- Bytes in Memory | What really lies there | Three letters in 5, 24, 48 and 60 bytes -->
Three letters, and every language stores them differently. In C it's five bytes: `5a 6f c3 ab 00`. The last one is the red blank. The number 0 as a sign is older than C, but it meant something else: the code ASCII of the 1960s calls it "NUL" and uses it to fill time and media, so it's a sign that says nothing [[7]](#r7). C made it the end of a text. On a punched tape a character is a row of holes, and NUL is the row without any.

![Punched tape of plastic on two reels. In some parts there are many holes across the tape, on the left only the line of small holes that moves it](./figures/tape.jpg)

*Figure 15: Look at the left end: only the small holes for the transport, nothing else. A reader for ASCII sees one zero byte after the other there. Tape from about 1979. Photo: Wtshymanski, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Mylar_Punched_tape.jpg). Scaled down.*

**Python** keeps a header and the letters in one block. Its letters aren't UTF-8. CPython looks for the largest code point and gives **all** of them the same width, 1, 2 or 4 bytes, so that `s[2]` is one multiplication.

```text
$ python3 bytes.py
Zoe, no dots: len 3, 44 bytes = 40 header + 4 x 1
    0  -- counter of users --  -- address of type --
   16  03 00 00 00 00 00 00 00 ff ff ff ff ff ff ff ff
   32  64 -- -- -- -- -- -- -- 5a 6f 65 00
Zoe with one piece: len 3, 60 bytes = 56 header + 4 x 1
    0  -- counter of users --  -- address of type --
   16  03 00 00 00 00 00 00 00 ff ff ff ff ff ff ff ff
   32  24 -- -- -- -- -- -- -- 00 00 00 00 00 00 00 00
   48  00 00 00 00 00 00 00 00 5a 6f eb 00
Zoe with two pieces: len 4, 66 bytes = 56 header + 5 x 2
    0  -- counter of users --  -- address of type --
   16  04 00 00 00 00 00 00 00 ff ff ff ff ff ff ff ff
   32  28 -- -- -- -- -- -- -- 00 00 00 00 00 00 00 00
   48  00 00 00 00 00 00 00 00 5a 00 6f 00 65 00 08 03
   64  00 00
the family: len 7, 88 bytes = 56 header + 8 x 4
    0  -- counter of users --  -- address of type --
   16  07 00 00 00 00 00 00 00 ff ff ff ff ff ff ff ff
   32  30 -- -- -- -- -- -- -- 00 00 00 00 00 00 00 00
   48  00 00 00 00 00 00 00 00 68 f4 01 00 0d 20 00 00
   64  69 f4 01 00 0d 20 00 00 67 f4 01 00 0d 20 00 00
   80  66 f4 01 00 00 00 00 00
```

Read the second one from above. Bytes 16 to 23 are the length, 3. The eight `ff` are the hash, which is -1 as long as nobody asked. The `24` at 32 holds marks as bits: 1 byte per letter, all in one block, not plain English. Then follow two fields for a copy in UTF-8, empty, and at 56 the letters `5a 6f eb` with a zero byte behind them for C [[8]](#r8).

- **One letter changes them all.** With the dots of their own, code point U+0308, no letter fits into one byte any more, and every letter takes two. The family takes four each. A book in English with one face in it needs four times the room.
- **Lowest first**: `68 f4 01 00` is the number 0x1F468, the man.

**Java** has two objects, the string and an array of bytes with its letters.

```text
$ python3 native.py Bytes.java
String.hash at byte 12
String.coder at byte 16
String.hashIsZero at byte 17
String.value at byte 20
Zoe with one piece: length() 3
  byte[] 19 bytes: 16 header, then 5a 6f eb, rounded up to 24
  String: coder 0
Zoe with two pieces: length() 4
  byte[] 24 bytes: 16 header, then 5a 00 6f 00 65 00 08 03, rounded up to 24
  String: coder 1
the family: length() 11
  byte[] 38 bytes: 16 header, then 3d d8 68 dc 0d 20 3d d8 69 dc 0d 20 3d d8 67 dc 0d 20 3d d8 66 dc, rounded up to 40
  String: coder 1
hash before  00 00 00 00, after hashCode() = 16036: 36 60 01 00
```

The string has 12 bytes of header, 4 for the hash, 1 for the way of writing, 1 mark, 2 unused and 4 for the address, which makes 24. The array has 16 and the letters, rounded up to a multiple of 8. So `Zoë` takes 24 + 24 = 48 bytes. Coder 0 means one byte per letter, for texts whose letters are all in Latin-1, a list of 256 that has the ready-made ë but not the dots. Coder 1 means UTF-16. This came with Java 9 in September 2017 [[26]](#r26), because most strings in measured programs held only Latin-1 letters and half of their room was unused [[9]](#r9).

Sources: [[7]](#r7)[[8]](#r8)[[9]](#r9)[[26]](#r26), dumps from `bytes.py` and `Bytes.java` (**calc**)

<a id="bm-15"></a>
## `BM-15` Short String Optimization
<!-- Bytes in Memory |  | How 22 letters fit into the space of an address -->
A `std::string` in C++ needs three numbers: address, length, capacity. That's 24 bytes. But most strings are short, and for `Zoë` it's a waste to ask for a block somewhere else. So the library uses the 24 bytes twice.

```text
$ python3 native.py object.cpp
sizeof(std::string) = 24
"Zoë"
  size 4, capacity 22, letters inside the object
  5a 6f c3 ab 00 -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 04
"Zoë & Finn, June 12"
  size 20, capacity 22, letters inside the object
  5a 6f c3 ab 20 26 20 46 69 6e 6e 2c 20 4a 75 6e 65 20 31 32 00 -- -- 14
"xxxxxxxxxxxxxxxxxxxxxx"
  size 22, capacity 22, letters inside the object
  78 78 78 78 78 78 78 78 78 78 78 78 78 78 78 78 78 78 78 78 78 78 00 16
"xxxxxxxxxxxxxxxxxxxxxxx"
  size 23, capacity 24, letters in a block of their own
  (8 bytes: the address) 17 00 00 00 00 00 00 00 19 00 00 00 00 00 00 80
```

![The 24 bytes of the object in two forms. Short: 23 bytes for letters and zero byte, 1 byte for the length. Long: 8 bytes address, 8 bytes length, 8 bytes capacity with its highest bit set](./figures/short.svg)

*Figure 16: The last byte decides how the others are read. If its highest bit is 0, the letters are in here. The bytes `--` are leftovers that nobody reads.*

- **Short**: the last byte holds the length, 04 or `14`, which is 20. 22 letters and the zero byte fill the rest.
- **Long**, from 23 letters on: the length `17`, which is 23, and in the last field `19` with the highest bit of the last byte set, `80`. That's 25 places, 24 letters and the zero byte.
- **What it saves** is a request for memory for each short string, and a jump to another place when reading.
- **What it costs**: moving a short string means copying its letters, and an address into it is wrong as soon as the string moves. Code that remembered `s.data()` works with 23 letters and fails with 22.

The sizes belong to one library, here LLVM's libc++ in the form that Apple uses. The library of GCC has objects of 32 bytes with room for 15 letters [[10]](#r10). LLVM's own source shows both arrangements, with the mark at the front or at the end [[11]](#r11).

Sources: [[10]](#r10)[[11]](#r11), dump from `object.cpp` (**calc**)

<a id="bm-16"></a>
## `BM-16` German Strings
<!-- Bytes in Memory |  | Four letters in the header that save the walk to the rest -->
A database compares one text with a million others. Nearly all of them differ in the first few letters. But to see those letters, the program has to follow an address for each row, to a place that's probably in no [cache](../../../hardware-silicon/memory-hierarchy/cpu-caches/README.md).

The research database Umbra put the first four letters next to the length [[12]](#r12). DuckDB, Polars, Velox and Apache Arrow took over the idea, and its builders call it the **German string** [[13]](#r13).

![A record of 16 bytes in two forms. Up to 12 letters: 4 bytes length, 12 bytes text. Longer: 4 bytes length, the first four letters, 8 bytes address](./figures/german.svg)

*Figure 17: Up to 12 bytes the whole text is in the record. Longer ones keep their beginning here and the whole text elsewhere.*

DuckDB compares two such records in three steps [[14]](#r14): the first 8 bytes at once, which are length and prefix. If they differ, the answer is no. Then the other 8 bytes: if they're equal too, it's the same short text or the same address. Only if there's still no answer does it follow the addresses.

```text
$ python3 compare.py
...
ns per comparison
a million texts against one       address and length         with prefix               found
24 letters                         first ones differ                7.95                0.42                   1
24 letters                       all begin with http                7.87                9.37                   1
12 letters                         first ones differ                8.87                0.42                   1
```

![Bars for three columns of texts. With different first letters 8 ns become 0.4. If all begin with http, both ways take about 8 to 9 ns](./figures/prefix.svg)

*Figure 18: The prefix saves the trip to the text, but only if the first four letters say something. Measured by compare.c, a million texts, scattered in 64 MB.*

- **Where it wins**: with letters that differ, 7.95 ns per row become 0.42, because the program reads one row of records from front to back and never leaves it.
- **Where it doesn't**: if all begin with `http`, the prefix is always equal, and the trip is needed after all. Then both ways take about the same, 9.37 ns with the prefix and 7.87 without. A gap that small says nothing.
- **What it costs**: the length has 4 bytes, so a text ends at 4 GB. There's no capacity, so appending means copying. And the text behind the address must not change without the prefix. That fits a database, which writes a text once and compares it often. It doesn't fit an editor.

Sources: [[12]](#r12)[[13]](#r13)[[14]](#r14), measured by `compare.py`

<a id="cp-17"></a>
## `CP-17` Sixteen Bytes at Once
<!-- Comparing | How fast, and what it gives away | How memcmp compares, and how strlen reads past the end without a crash -->
Comparing letter by letter takes one cycle for each letter. Today's processors have registers of 16 bytes and more, and compare all of them with one instruction. Two lines from the order book, 16 bytes each:

```text
place       0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
June       4d 69 61 20 26 20 54 6f 6d 2c 20 4a 75 6e 65 20     "Mia & Tom, June "
July       4d 69 61 20 26 20 54 6f 6d 2c 20 4a 75 6c 79 20     "Mia & Tom, July "
equal?     ff ff ff ff ff ff ff ff ff ff ff ff ff 00 00 ff     one instruction
```

The first `00` is at place 13, and `6e` is larger than `6c`, so June comes behind July. The library function `memcmp` works like this, block by block. For 4,096 equal bytes it took 151.0 ns here, the simple loop 1701.5 ns.

**How long is a text that ends with a zero byte?** `strlen` doesn't know the end, but wants to read many bytes at once. So it reads past the end, and that's where a program can crash: if the memory behind the text doesn't belong to it. The trick is that memory is given out in **pages** of at least 4,096 bytes. Whoever reads within the page in which the text stands can't hit foreign memory. Arm's own version for its 64-bit processors first checks whether 32 bytes from the start would cross such a border. If not, it reads them at once. Later it reads only blocks of 32 that begin at a multiple of 32, and those never cross a border [[15]](#r15).

In C itself, reading past the end is forbidden, even if nothing happens. That's why such functions are written in assembly language, and why a copy of the trick in your own C code is a fault that a sanitizer reports.

Sources: [[15]](#r15), measured by `compare.py`

<a id="cp-18"></a>
## `CP-18` Constant-Time Comparison
<!-- Comparing |  | When a comparison mustn't stop at the first difference -->
A message comes with a code that proves who sent it. The server computes the right code itself and compares. If the comparison stops at the first wrong letter, a wrong code that begins correctly takes a little longer. Whoever can measure that finds the code letter by letter: for 8 letters of 16 kinds at most 8 × 16 = 128 tries instead of 16⁸, about 4.3 billion. *Build your own* does it.

```text
$ python3 compare.py
ns per comparison
64 bytes: first difference at               loop    memcmp  constant
0                                            1.6      14.4      14.7
8                                            5.7      14.4      14.7
16                                           8.9      14.3      14.7
24                                          12.2      14.4      14.7
32                                          15.5      14.1      14.7
40                                          18.7      14.2      14.7
48                                          22.0      14.8      14.8
56                                          25.3      14.8      14.7
no difference                               28.5       4.0      14.8
4096 bytes: first difference at             loop    memcmp  constant
0                                            1.5      14.0      88.5
1024                                       446.5      47.0      88.5
2048                                       865.0      98.0      88.5
3072                                      1283.5     120.5      88.5
no difference                             1701.5     151.0      88.5
...
```

![Time to compare two codes of 64 bytes, over the place of the first difference. The simple loop rises evenly from 2 to 25 ns. The line of the constant-time version is flat at 15 ns](./figures/token.svg)

*Figure 19: The rising line is a measuring instrument for the attacker: eight more right letters add 3.3 ns. The flat line tells nothing. Measured by compare.c.*

- **The simple loop** gives away the place: 0.4 ns per letter.
- **`memcmp`** looks flat at 64 bytes on this Mac, apart from the case that all is equal. That's luck and no promise. At 4,096 bytes its time shows the place clearly, from 14.0 to 120.5 ns.
- **The third way** looks at every byte, collects the differences with XOR and OR, and answers at the end. It takes 14.7 ns with the first byte wrong and about the same with the last. For 64 bytes that's less than the simple loop needs for a right code.

Take the function of your library and don't write your own: `hmac.compare_digest` in Python, whose manual recommends it over `==` for exactly this case [[16]](#r16). A compiler may turn your loop into one that stops early. And lengths may still show: that function doesn't promise to hide them. Use it for secrets only. For names it's just slower. More is in [Message Authentication (HMAC)](../../../security/cryptographic-primitives/message-authentication/README.md).

Sources: [[16]](#r16), measured by `compare.py`

<a id="rc-19"></a>
## `RC-19` Java Stops Sharing, 2012
<!-- Real Cases | What went wrong | Two letters that held on to 100,000 -->
**What people saw.** On October 11, 2001 somebody reported to the makers of Java that a program couldn't free its memory. Their example keeps only the first two letters of a text of 100,000, and does that a million times. The comment in it says that the object with the long text is never cleaned up [[17]](#r17). A later comment on the same report says how many others came across it: while hunting for a memory leak in their own program.

**What happened inside.** A Java string then had four fields: the array with the letters, an offset, a count and the hash. `substring` made a new object with the same array and another offset. The two letters were two letters long, and their array had 100,000 places. Java stored 2 bytes per letter, so each small string held 200 KB.

**The cause** was a decision and not a slip: sharing made `substring` quick for a text of any length. For the pieces that live long, nobody had told the user the price.

**What was changed.** In May 2012 Mike Duigou of Oracle proposed removing offset and count. Sharing, they wrote, had been an important optimization for old benchmarks, but with current programs it's better not to share. It only wins with very heavy use of `substring`, and parsers and compilers could suffer [[18]](#r18). The report from 2001 is closed as a duplicate, and names 7u6, an update of Java 7, as the version with the change. It came out on August 14, 2012 [[25]](#r25). Since then `substring` copies.

```text
$ python3 native.py Keep.java
Java 26, substring copies:        0 MB for 4000 letters
a class that shares like 7u5:     209 MB for 4000 letters
```

The program plays both kinds with 200 texts of a million bytes. The class that shares keeps 209 MB and not 200, because Java's memory manager gives such a large array whole regions, here of 1,048,576 bytes.

![Timeline: 2001 the report, 2012 the proposal and the change in 7u6, 2017 Java 9 with one byte per Latin-1 letter](./figures/java.svg)

*Figure 20: From the report to the change it took more than ten years. The two fields that went made sharing possible.*

**What to learn**: a program that kept short pieces needed less memory after the update. One that cut a long text into thousands of long pieces suddenly copied, in an update of the same version. How long an operation takes belongs to its promise, also if the manual doesn't say it. In the workshop: Klemens kept a whole rail in the cupboard, because somebody had noted "the first two pieces of rail 7".

Sources: [[17]](#r17)[[18]](#r18)[[25]](#r25)

<a id="rc-20"></a>
## `RC-20` Five Code Points Crash an iPhone, 2018
<!-- Real Cases |  | Five good code points, and the program that draws them crashes -->
**What people saw.** In February 2018 a single sign of Telugu, a script of southern India, made programs on iPhones crash. Whoever put it into a text box of the system lost that program, wrote Manish Goregaokar, who took the sign apart [[19]](#r19).

```text
$ python3 telugu.py
U+0C1C  e0 b0 9c   TELUGU LETTER JA
U+0C4D  e0 b1 8d   TELUGU SIGN VIRAMA
U+0C1E  e0 b0 9e   TELUGU LETTER NYA
U+200C  e2 80 8c   ZERO WIDTH NON-JOINER
U+0C3E  e0 b0 be   TELUGU VOWEL SIGN AA
5 code points, 15 bytes in UTF-8, 5 UTF-16 units
graphemes: 1
```

**What happened inside.** For the reader it's one sign. For the computer it's five code points: two consonants, a sign that ties them together, an invisible sign that says "don't join", and a vowel. All five are allowed, and the bytes are correct UTF-8. To draw them, the system turns code points into **glyphs**, the shapes of a font. It orders them anew and melts some together, so the number of glyphs isn't the number of code points.

**The cause.** Apple's note says as much as this: in CoreText, the part that sets text, "processing a maliciously crafted string may lead to heap corruption" [[20]](#r20). So something damaged memory that the program had asked for. Which step did it isn't in the note, and neither is the sign. The American database of security faults names it: "a certain Telugu character" [[21]](#r21). Goregaokar found by trying that the same happens with Bengali and Devanagari signs of the same build, and only with the invisible sign. Their explanation, that this sign confused the bookkeeping of the numbers, is called a guess in their own text.

**What was changed.** Apple released iOS 11.2.6 on February 19, 2018, with "improved input validation", as CVE-2018-4124.

```mermaid
flowchart LR
  A["1 sign<br/>for the reader"] --> B["5 code points<br/>in the message"]
  B --> C["15 bytes<br/>in UTF-8"]
  C --> D["glyphs, in new order<br/>and melted together"]
  D --> E["somewhere in CoreText:<br/>memory damaged"]
```

*Figure 21: The same sign at each station. In which step the memory was damaged isn't public.*

**What to learn**: correct bytes can still be dangerous for the program that draws them, and a message comes from strangers. Anyone who writes such a program gives it random mixtures of real signs to eat, not only broken bytes. In the workshop: five good pieces came, and while they were made into one sign, something beside them broke. Which step did it, Apple didn't say.

Sources: [[19]](#r19)[[20]](#r20)[[21]](#r21)

# Build your own
A string type in Python that knows its bytes, in four steps. Python 3.9 or later is enough. The two parts in C need a compiler, `cc`.

<a id="by-21"></a>
## `BY-21` A String in Four Steps
<!-- Build Your Own | A rail with spare places | Capacity, the guest list, 16 bytes with a prefix, and an attack -->
**Step 1: a rail with a slip.** `bytearray` is our memory: a row of places with a fixed size. `used` is the length, `len(self.slots)` the capacity.

```python
# A text that knows its length and its capacity. Run: python3 step1.py
class Text:
    def __init__(self, capacity=16):
        self.slots = bytearray(capacity)      # the rail: a fixed row of bytes
        self.used = 0                         # the slip: how many of them count
        self.moved = 0                        # only for us: old bytes put over

    def add(self, data):
        need = self.used + len(data)
        if need > len(self.slots):
            self.grow(need)
        self.slots[self.used:need] = data
        self.used = need

    def grow(self, need):
        capacity = max(len(self.slots), 1)
        while capacity < need:
            capacity *= 2
        longer = bytearray(capacity)
        longer[:self.used] = self.slots[:self.used]
        self.moved += self.used
        self.slots = longer

    def bytes(self):
        return bytes(self.slots[:self.used])


if __name__ == "__main__":
    line = Text()
    for word in ("Zo\u00eb", " & ", "Finn", ", June 12"):
        line.add(word.encode())
        print("%-10s used %2d of %2d, moved %2d" % (word, line.used, len(line.slots), line.moved))
    print(line.bytes().decode(), "|", line.slots.hex(" ", 4))
```

```text
$ python3 step1.py
Zoë        used  4 of 16, moved  0
 &         used  7 of 16, moved  0
Finn       used 11 of 16, moved  0
, June 12  used 20 of 32, moved 11
Zoë & Finn, June 12 | 5a6fc3ab 20262046 696e6e2c 204a756e 65203132 00000000 00000000 00000000
```

Zoë and Finn fit into 16 places with their 11 bytes. The date makes it 20, so the rail doubles to 32, and 11 old bytes move. The zeros at the end are spare room, not an end mark.

**Step 2: count what's moved.** The same guests in the way of Juno, with doubling, and with a rail that's long enough.

```python
# The guest list in three ways, with every moved byte. Run: python3 step2.py
from step1 import Text

GUESTS = ["Ana ", "Ben ", "Cleo ", "Dan ", "Emma ", "Felix ", "Greta ", "Henry "]


def new_rail_each_time(names):
    """text = text + name, in a language that copies: a new row of bytes for each name."""
    text, moved, steps = b"", 0, []
    for name in names:
        moved += len(text)
        text = text + name
        steps.append((len(text), len(text), moved))
    return text, steps


def with_text(names, capacity):
    text, steps = Text(capacity), []
    for name in names:
        text.add(name)
        steps.append((text.used, len(text.slots), text.moved))
    return text.bytes(), steps


if __name__ == "__main__":
    names = [g.encode() for g in GUESTS]
    total = sum(len(n) for n in names)
    ways = [new_rail_each_time(names), with_text(names, 16), with_text(names, total)]
    assert ways[0][0] == ways[1][0] == ways[2][0] == "".join(GUESTS).encode()
    print("              a new rail     twice as long  long enough")
    print("name   bytes  rail  moved    rail  moved    rail  moved")
    for i, guest in enumerate(GUESTS):
        a, b, c = (w[1][i] for w in ways)
        print("%-6s %5d %5d %6d %7d %6d %7d %6d" % (guest, a[0], a[1], a[2], b[1], b[2], c[1], c[2]))
    assert [w[1][-1][2] for w in ways] == [126, 41, 0]           # 4+8+13+17+22+28+34, then 13+28

    print("\nnames of 5 bytes   a new rail   twice as long   to set")
    for n in (40, 200, 10_000):
        five = [b"Cleo "] * n
        moved = 5 * n * (n - 1) // 2 if n > 200 else new_rail_each_time(five)[1][-1][2]
        assert moved == 5 * n * (n - 1) // 2
        print("%-16s %12s %15s %8s" % (format(n, ","), format(moved, ","),
              format(with_text(five, 16)[1][-1][2], ","), format(5 * n, ",")))
```

```text
$ python3 step2.py
              a new rail     twice as long  long enough
name   bytes  rail  moved    rail  moved    rail  moved
Ana        4     4      0      16      0      40      0
Ben        8     8      4      16      0      40      0
Cleo      13    13     12      16      0      40      0
Dan       17    17     25      32     13      40      0
Emma      22    22     42      32     13      40      0
Felix     28    28     64      32     13      40      0
Greta     34    34     92      64     41      40      0
Henry     40    40    126      64     41      40      0

names of 5 bytes   a new rail   twice as long   to set
40                      3,900             230      200
200                    99,500             995    1,000
10,000            249,975,000          65,490   50,000
```

Look at the last row. For 10,000 names, setting takes 50,000 bytes. Doubling moves about as many again. A new rail each time moves 250 million.

**Step 3: a record of 16 bytes.** `struct.pack` writes numbers and bytes into a fixed form: `I` is a number of 4 bytes, `Q` one of 8, `4s` four letters.

```python
# A text in 16 bytes: length, the first four letters, and the rest or its place. Run: python3 step3.py
import struct
from step1 import Text


class Column:
    """Many texts. Each has a record of 16 bytes, long ones also lie in the heap."""
    def __init__(self):
        self.records, self.heap, self.visits = [], Text(), 0

    def pack(self, data):
        if len(data) <= 12:
            return struct.pack("<I12s", len(data), data)           # 12s fills up with zero bytes
        place = self.heap.used
        self.heap.add(data)
        return struct.pack("<I4sQ", len(data), data[:4], place)

    def add(self, text):
        self.records.append(self.pack(text.encode()))

    def same(self, a, b):
        if a[:8] != b[:8]:                                         # length and prefix at once
            return False
        if a[8:] == b[8:]:
            return True
        length = struct.unpack_from("<I", a)[0]
        if length <= 12:
            return False
        self.visits += 1                                           # only now to the heap
        x, y = struct.unpack_from("<Q", a, 8)[0], struct.unpack_from("<Q", b, 8)[0]
        return self.heap.slots[x:x + length] == self.heap.slots[y:y + length]

    def find(self, text):
        used = self.heap.used
        wanted, self.visits = self.pack(text.encode()), 0
        rows = [i for i, r in enumerate(self.records) if self.same(r, wanted)]
        self.heap.used = used                                      # the wanted text doesn't stay in the column
        return rows, self.visits


if __name__ == "__main__":
    lines = ["Zo\u00eb & Finn", "Mia & Tom", "Zo\u00eb & Finn, June 12", "Mia & Tom, August 1", "Zo\u00eb & Finn, June 21"]
    column = Column()
    for line in lines:
        column.add(line)
    for line, record in zip(lines, column.records):
        print("%-20s %s" % (line, record.hex(" ", 4)))
    for wanted in ("Mia & Tom", "Zo\u00eb & Finn, June 12", "Ida & Max, March 30"):
        print("%-20s found in rows %s, visits to the heap: %d" % ((wanted,) + column.find(wanted)))
    empty = Column(); empty.add("")
    assert empty.find("") == ([0], 0) and column.find("Mia") == ([], 0) and column.heap.used == 59
```

```text
$ python3 step3.py
Zoë & Finn           0b000000 5a6fc3ab 20262046 696e6e00
Mia & Tom            09000000 4d696120 2620546f 6d000000
Zoë & Finn, June 12  14000000 5a6fc3ab 00000000 00000000
Mia & Tom, August 1  13000000 4d696120 14000000 00000000
Zoë & Finn, June 21  14000000 5a6fc3ab 27000000 00000000
Mia & Tom            found in rows [1], visits to the heap: 0
Zoë & Finn, June 12  found in rows [2], visits to the heap: 2
Ida & Max, March 30  found in rows [], visits to the heap: 0
```

The first two lines are whole in their records: length `0b`, which is 11, then the letters. The others have the length, their first four bytes, `Zoë` as `5a6fc3ab` or `Mia ` as `4d696120`, and a place in the heap: 0, 20 and 39. The search for June 12 visits the heap twice, because June 21 has the same length and the same first bytes. The unknown couple costs no visit.

**Step 4: a comparison that gives nothing away.** The attacker in this program sees only yes or no, and how long it took. Time is replaced by the number of letters that were looked at, so that the result is the same on each computer.

```python
# A secret found letter by letter, because the comparison stops early. Run: python3 step4.py
DIGITS = "0123456789abcdef"


def stops_early(a, b):
    """Returns (same, letters looked at). The second one stands for the time that it took."""
    if len(a) != len(b):
        return False, 0
    for i in range(len(a)):
        if a[i] != b[i]:
            return False, i + 1
    return True, len(a)


def looks_at_all(a, b):
    if len(a) != len(b):
        return False, 0
    difference = 0
    for x, y in zip(a.encode(), b.encode()):
        difference |= x ^ y                      # stays 0 only if every pair is equal
    return difference == 0, len(a)


def attack(compare, secret):
    """Knows only yes or no, and how long the answer took."""
    known, tries = "", 0
    while len(known) < len(secret):
        times = {}
        for d in DIGITS:
            guess = (known + d).ljust(len(secret), "?")
            same, times[d] = compare(guess, secret)
            tries += 1
            if same:
                return guess, tries
        slowest = max(DIGITS, key=times.get)
        if list(times.values()).count(times[slowest]) > 1:
            return None, tries                   # all took the same time: nothing learned
        known += slowest
    return None, tries


if __name__ == "__main__":
    secret = "7f3a91c4"
    for compare in (stops_early, looks_at_all):
        found, tries = attack(compare, secret)
        print("%-13s found %-9s after %3d tries" % (compare.__name__, found, tries))
    print("blind guessing: up to %s tries" % format(16 ** len(secret), ","))
    assert attack(stops_early, secret)[0] == secret and attack(looks_at_all, secret)[0] is None
    assert looks_at_all("7f3a91c4", "7f3a91c4")[0] and not looks_at_all("7f3a", "7f3a91c4")[0]
```

```text
$ python3 step4.py
stops_early   found 7f3a91c4  after 117 tries
looks_at_all  found None      after  16 tries
blind guessing: up to 4,294,967,296 tries
```

The code with 8 letters fell after 117 tries. With the other function all 16 first letters take the same time, and the attacker has learned nothing.

<a id="by-22"></a>
## `BY-22` Break It: The Missing Red Blank
<!-- Build Your Own |  | Zoë's card with somebody else's names on it -->
Now the accident of Level 1, in C. Each line has 11 places. "Zoë & Finn" has 11 bytes, and nobody counted the zero byte. This is `rail.c`:

```c
// The forgotten zero byte. Started by broken.py
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define LINE 11                                      // "Zoë & Finn" has 11 bytes. Nobody counted the zero byte
int main(int n, char **a) {
    (void)a;
    if (n == 1) {
        struct { char zoe[LINE], next[LINE]; } galley;
        strncpy(galley.next, "Mia & Tom", LINE);
        strncpy(galley.zoe, "Zo\u00eb & Finn", LINE);       // 11 bytes, no room for the zero byte, no error
        printf("%s\n", galley.zoe);
    } else {
        char *zoe = malloc(LINE);
        strncpy(zoe, "Zo\u00eb & Finn", LINE);
        printf("%s\n", zoe);
        free(zoe);
    }
    return 0;
}
```

`broken.py` compiles the program and starts it twice. The first time two lines lie side by side, the second time Zoë's is alone and the compiler builds in a guard, the **AddressSanitizer**. It stops the program at the first read outside of a block.

```text
$ python3 broken.py
two lines side by side: Zoë & FinnMia & Tom

with -fsanitize=address, exit code 1:
  AddressSanitizer: heap-buffer-overflow
  READ of size 12
  is located 0 bytes after 11-byte region
```

The first output is the card from Figure 3. The program ended without any error. The second names the fault: a read of 12 bytes, 0 bytes behind a block of 11. Without the guard, the same program may print something sensible for years, because by chance there's a zero behind the block. If the text goes to a stranger, they get to read what lies behind it.

- **Cure in C**: `snprintf(place, size, "%s", text)` always writes the zero byte, if `size` isn't 0, and returns how many bytes the text has. If that's `size` or more, the name was cut, perhaps in the middle of a letter. `size` is the real room: `sizeof` gives it only for an array such as `galley.zoe`. For `char *zoe` from `malloc` it gives 8, the size of the address, so pass `LINE`.
- **Cure for new code**: a type with a stored length. Exercise 1 builds the smallest one.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Three tasks with answers that run -->
1. **Easy.** Build a line in C that knows its length. Print two lines that lie side by side without any zero byte between them.
2. **Medium.** `cut()` leaves the letters whole and still takes the dots off an e, or breaks up the family. Write a cut that keeps both together. Save the program of *Cutting at a Limit* as `cut.py` and use its function.
3. **Hard.** All rows of a column begin with `https://cards.example/`. The prefix is of no use. Change what's stored in its place, so that the search visits the heap once and not 1,000 times. What do you lose?

<details>
<summary>Answer 1</summary>

```c
// Exercise 1: a line in C that knows its length. Run: cc -o ex1 ex1.c && ./ex1
#include <stdio.h>
#include <string.h>
typedef struct { const char *at; size_t length; } line;          // the slip instead of the red blank

static int same(line a, line b) { return a.length == b.length && memcmp(a.at, b.at, a.length) == 0; }

int main(void) {
    const char galley[] = "Zo\u00eb & FinnMia & Tom";             // two lines without a gap
    line zoe = {galley, 11}, mia = {galley + 11, 9};
    printf("[%.*s] [%.*s]\n", (int)zoe.length, zoe.at, (int)mia.length, mia.at);
    printf("same: %d\n", same(zoe, mia));

    char small[11];                                              // and with the red blank: ask what was needed
    int needed = snprintf(small, sizeof small, "%.*s", (int)zoe.length, zoe.at);
    printf("snprintf needed %d places and %zu are there: %s\n", needed + 1, sizeof small,
           needed >= (int)sizeof small ? "refused" : small);
    return 0;
}
```

```text
$ python3 native.py build/ex1.c
[Zoë & Finn] [Mia & Tom]
same: 0
snprintf needed 12 places and 11 are there: refused
```

`%.*s` prints as many bytes as the number in front says. The second half shows the other cure: `snprintf` reports that it needed 12 places.

</details>

<details>
<summary>Answer 2</summary>

```python
# Exercise 2: cut at a byte limit without breaking what a reader sees as one character. Run: python3 ex2.py
import unicodedata
from cut import cut

JOINER = "\u200d"


def border(text, i):
    """May the text be cut before text[i]? Knows accents and joiners, not all rules of Unicode."""
    if i <= 0 or i >= len(text):
        return True
    return not (unicodedata.combining(text[i]) or text[i] == JOINER or text[i - 1] == JOINER)


def cut_seen(text, limit):
    part = cut(text.encode(), limit).decode()
    i = len(part)
    while not border(text, i):
        i -= 1
    return text[:i]


family = "\U0001F468\u200D\U0001F469\u200D\U0001F467\u200D\U0001F466"
for name, text, limit in (("two-piece name", "Zoe\u0308 & Finn", 4), ("family", "Zo\u00eb " + family, 20), ("plain", "Mia & Tom", 5)):
    simple = cut(text.encode(), limit).decode()
    seen = cut_seen(text, limit)
    print("%-15s limit %2d: cut() keeps %2d code points, cut_seen() %d" % (name, limit, len(simple), len(seen)))
    assert text.startswith(seen) and len(seen.encode()) <= limit
assert cut_seen("Zoe\u0308", 5) == "Zoe\u0308" and cut_seen(family, 24) == "" and cut_seen("", 3) == ""
```

```text
$ python3 ex2.py
two-piece name  limit  4: cut() keeps  3 code points, cut_seen() 2
family          limit 20: cut() keeps  8 code points, cut_seen() 4
plain           limit  5: cut() keeps  5 code points, cut_seen() 5
```

With a limit of 4 bytes `cut()` keeps Z, o and e, a name without its dots. The new function keeps Z and o. The family doesn't fit into the rest of 20 bytes, so only the name and the space stay. The whole set of rules is Unicode's standard 29. Python has it since version 3.15 as `unicodedata.iter_graphemes` [[22]](#r22).

</details>

<details>
<summary>Answer 3</summary>

```python
# Exercise 3: a column of web addresses, where the first four letters say nothing. Run: python3 ex3.py
from step3 import Column


class LastFour(Column):
    def pack(self, data):
        record = super().pack(data)
        return record if len(data) <= 12 else record[:4] + data[-4:] + record[8:]


rows = ["https://cards.example/%04d" % i for i in range(1000)]
for kind in (Column, LastFour):
    column = kind()
    for row in rows:
        column.add(row)
    found, visits = column.find("https://cards.example/0711")
    assert found == [711]
    print("%-9s visits to the heap: %4d of %d" % (kind.__name__, visits, len(rows)))
```

```text
$ python3 ex3.py
Column    visits to the heap: 1000 of 1000
LastFour  visits to the heap:    1 of 1000
```

The last four letters tell the rows apart. What's lost: with the first four a program can also decide which text comes first, or whether it begins with `Zoë`, without a visit. The last four only help with "equal or not".

</details>

The other programs of this page print its tables: `lengths.py`, `same.py`, `intern.py`, `bytes.py`, `telugu.py`, `joining.py`, `growth.py` and `compare.py`. `native.py` compiles and starts `object.cpp`, `Bytes.java`, `Keep.java` and `keep.js`.

# Reference
For looking something up: the types, the errors that sound right, the words and the sources.

<a id="rf-24"></a>
## `RF-24` String Types by Language
<!-- Reference | Look it up | How seven types store, count and cut -->
| Type | "Zoë" takes | Letters are stored as | Length counts | A slice | Can change |
|---|---|---|---|---|---|
| C, `char *` | 5 bytes and the address | any bytes, then a zero | bytes, by walking | shares, without an end | yes |
| C++, `std::string` (libc++) | 24, up to 22 bytes inside | any bytes | bytes | `substr` copies | yes |
| Java 26, `String` | 24 + 24 | Latin-1 or UTF-16 | UTF-16 units | copies | no |
| Python 3.15, `str` | 60 | 1, 2 or 4 bytes each | code points | copies | no |
| JavaScript, V8 [[3]](#r3) | not measured | 1 or 2 bytes each | UTF-16 units | shares from 13 letters on | no |
| Go 1.27, `string` | 16 + 4 | any bytes, mostly UTF-8 | bytes | shares | no |
| DuckDB, `string_t` | 16, up to 12 bytes inside | UTF-8 | bytes | | no |

Python, Java and C++ were read from memory on this Mac with 64-bit addresses. The row for Go follows from its source: an address and a length [[23]](#r23).

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference |  | Nine sentences that sound right -->
| What people say | What's true |
|---|---|
| "A character is a byte." | `ë` is two bytes in UTF-8, the family 25. |
| "`length` tells me how many letters it has." | It tells what this language counts: bytes, UTF-16 units, code points or graphemes. |
| "If they look the same, they're equal." | Not if one has the dots as a piece of its own. Bring both to one form first. |
| "Strings can't change, so joining always copies." | CPython makes a text longer in place if nobody can notice, and V8 only notes the two parts. |
| "Joining in Python is fast, I measured it." | With a plain local variable and a few megabytes. A second name, `self.text += part` or a very long text ends it. |
| "`strncpy` is the safe `strcpy`." | If the text fills the space, it leaves out the zero byte. |
| "A slice is small." | If it shares, it holds the whole text in memory. |
| "I cut at 20, the field has 20." | 20 letters can be 22 bytes, and the cut can split one. |
| "`==` is good enough for tokens." | It may stop at the first difference and show where that is. |

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | The words of this page in one line each -->
| Word | Meaning |
|---|---|
| **Builder** | An object that collects parts and keeps spare room |
| **Code point** | A number in Unicode's list, from U+0000 to U+10FFFF |
| **Code unit** | The step in which an encoding counts: 1 byte in UTF-8, 2 in UTF-16 |
| **Compact string** | Java's form with 1 byte per letter, if all are in Latin-1 |
| **German string** | A record of 16 bytes with length, prefix and address, or the whole short text |
| **Glyph** | A shape in a font. Several code points can make one, and one can make several |
| **Grapheme** | What a reader takes for one character |
| **Immutable** | Never changed after it was made |
| **Interning** | Keeping one copy of each text and sharing it |
| **Rope** | A text as a tree of parts, put together only when somebody reads it |
| **Slice** | A piece of a string, copied or shared |
| **Short string optimization** | Short letters lie in the object itself, where long ones have their address |
| **Terminator** | The zero byte at the end of a C string |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Python 3.15 documentation, "unicodedata", grapheme clusters [link](https://docs.python.org/3.15/library/unicodedata.html) | `read` |
| <a id="r2"></a>2 | Dennis M. Ritchie, "The Development of the C Language", 1993 [link](https://www.bell-labs.com/usr/dmr/www/chist.html) | `read` |
| <a id="r3"></a>3 | V8 16.2.98, `src/objects/string.h`, classes `ConsString`, `SlicedString`, `SeqOneByteString` and `SeqTwoByteString` [link](https://raw.githubusercontent.com/v8/v8/16.2.98/src/objects/string.h) | `read` |
| <a id="r4"></a>4 | Go 1.27.5, `strings/clone.go` [link](https://raw.githubusercontent.com/golang/go/go1.27.5/src/strings/clone.go) | `read` |
| <a id="r5"></a>5 | Python 3.15 documentation, "Built-in Types", common sequence operations [link](https://docs.python.org/3.15/library/stdtypes.html) | `read` |
| <a id="r6"></a>6 | CPython 3.15.3, `Objects/unicodeobject.c`, the test before a text is changed in place [link](https://raw.githubusercontent.com/python/cpython/v3.15.3/Objects/unicodeobject.c) | `read` |
| <a id="r7"></a>7 | Vint Cerf, "ASCII format for Network Interchange", RFC 20, October 1969 [link](https://www.rfc-editor.org/rfc/rfc20.txt) | `read` |
| <a id="r8"></a>8 | CPython 3.15.3, `Include/cpython/unicodeobject.h` [link](https://raw.githubusercontent.com/python/cpython/v3.15.3/Include/cpython/unicodeobject.h) | `read` |
| <a id="r9"></a>9 | JEP 254, "Compact Strings" [link](https://openjdk.org/jeps/254) | `read` |
| <a id="r10"></a>10 | GCC 16.2, libstdc++, `basic_string.h` [link](https://raw.githubusercontent.com/gcc-mirror/gcc/releases/gcc-16.2.0/libstdc%2B%2B-v3/include/bits/basic_string.h) | `read` |
| <a id="r11"></a>11 | LLVM 23.1.8, libc++, `include/string` [link](https://raw.githubusercontent.com/llvm/llvm-project/llvmorg-23.1.8/libcxx/include/string) | `read` |
| <a id="r12"></a>12 | Neumann, Freitag, "Umbra: A Disk-Based System with In-Memory Performance", CIDR 2020 [link](https://db.in.tum.de/~freitag/papers/p29-neumann-cidr20.pdf) | `read` |
| <a id="r13"></a>13 | CedarDB, "Why German Strings are Everywhere", 2024 [link](https://cedardb.com/blog/german_strings/) | `read` |
| <a id="r14"></a>14 | DuckDB 2.0.1, `string_type.hpp` [link](https://raw.githubusercontent.com/duckdb/duckdb/v2.0.1/src/include/duckdb/common/types/string_type.hpp) | `read` |
| <a id="r15"></a>15 | Arm, optimized-routines, `string/aarch64/strlen.S` [link](https://raw.githubusercontent.com/ARM-software/optimized-routines/bf55a9a4002b30ff1b74ecfd13133704c72cda58/string/aarch64/strlen.S) | `read` |
| <a id="r16"></a>16 | Python 3.15 documentation, "hmac" [link](https://docs.python.org/3.15/library/hmac.html) | `read` |
| <a id="r17"></a>17 | JDK-4513622, "(str) keeping a substring of a field prevents GC for object", October 11, 2001 [link](https://bugs.openjdk.org/browse/JDK-4513622) | `read` |
| <a id="r18"></a>18 | Mike Duigou, "Request for Review: CR#6924259: Remove String.count/String.offset", jdk7u-dev, May 24, 2012 [link](https://mail.openjdk.org/pipermail/jdk7u-dev/2012-May/003132.html) | `read` |
| <a id="r19"></a>19 | Manish Goregaokar, "Picking Apart the Crashing iOS String", February 15, 2018 [link](https://manishearth.github.io/blog/2018/02/15/picking-apart-the-crashing-ios-string/) | `read` |
| <a id="r20"></a>20 | Apple, "About the security content of iOS 11.2.6", February 19, 2018 [link](https://support.apple.com/en-us/HT208534) | `read` |
| <a id="r21"></a>21 | NIST, National Vulnerability Database, CVE-2018-4124 [link](https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2018-4124) | `read` |
| <a id="r22"></a>22 | "What's New In Python 3.15" [link](https://docs.python.org/3.15/whatsnew/3.15.html) | `read` |
| <a id="r23"></a>23 | Go 1.27.5, `runtime/string.go` [link](https://raw.githubusercontent.com/golang/go/go1.27.5/src/runtime/string.go) | `read` |
| <a id="r24"></a>24 | Go 1.27.5, `strings/builder.go` [link](https://raw.githubusercontent.com/golang/go/go1.27.5/src/strings/builder.go) | `read` |
| <a id="r25"></a>25 | Oracle, press release "Oracle Releases New Java Updates", August 14, 2012 [link](https://finance.yahoo.com/news/oracle-releases-java-updates-java-184000088.html) | `read` |
| <a id="r26"></a>26 | OpenJDK, "JDK 9" [link](https://openjdk.org/projects/jdk9/) | `read` |
