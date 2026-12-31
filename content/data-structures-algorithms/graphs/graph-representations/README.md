<!-- HP-04.27 | deep | M -->
# Graph Representations
`HP-04.27` [Data Structures & Algorithms](../../README.md) › Data Structures › Graphs · about 59 minutes

A graph is a set of things and the arrows between them: people and whom they follow, crossings and streets, web pages and links. This page is about writing one down, which decides how much memory it takes and which questions are quick. After it you can explain the trick with the spare keys at dinner, choose a layout for your own program, read a graph byte by byte, and build one in two arrays.

**Needs**: [Arrays & Dynamic Arrays](../../linear-structures/arrays-dynamic-arrays/README.md). **Leads to**: [Directed Acyclic Graphs (DAGs)](../directed-acyclic-graphs/README.md), [Breadth-First Search (BFS)](../../graph-algorithms/breadth-first-search/README.md), [Depth-First Search (DFS)](../../graph-algorithms/depth-first-search/README.md), [Shortest Paths (Dijkstra, Bellman-Ford, A*)](../../graph-algorithms/shortest-paths/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Locked Out in Socks</a></td><td>Why a good list can be useless for the question of this night</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Grid, Cards & Strip</a></td><td>Three ways to write down the same twelve keys, and what each one is good at</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Keys to Graphs</a></td><td>The same three ways in a computer, their nine words, and where you met them today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Graph Layouts -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Graph Layouts</h3>
    <h8>Four ways into memory</h8></td>
    <td nowrap><code>GL-04</code></td><td><a href="#gl-04">Adjacency Matrix</a></td><td>One bit for every pair, and why most of them are 0</td></tr>
    <tr><td nowrap><code>GL-05</code></td><td><a href="#gl-05">Adjacency Lists</a></td><td>One list per vertex, and the difference between a chain and an array</td></tr>
    <tr><td nowrap><code>GL-06</code></td><td><a href="#gl-06">Compressed Sparse Rows</a></td><td>The strip and its small list: two arrays for the whole graph</td></tr>
    <tr><td nowrap><code>GL-07</code></td><td><a href="#gl-07">Edge Lists & Edge Tables</a></td><td>A plain list of pairs, in a file or in a database</td></tr>
    <!-- Graphs in Use -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Graphs in Use</h3>
    <h8>Direction, weight, choice</h8></td>
    <td nowrap><code>GU-08</code></td><td><a href="#gu-08">Reverse Graph & Undirected Edges</a></td><td>Both ends of an edge can ask, and each one needs its own copy</td></tr>
    <tr><td nowrap><code>GU-09</code></td><td><a href="#gu-09">Weights & Edge Attributes</a></td><td>Where the price of an edge is kept, and what it adds to the memory</td></tr>
    <tr><td nowrap><code>GU-10</code></td><td><a href="#gu-10">Choosing a Layout</a></td><td>The table of costs, and the rule of one in thirty-two</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Read & Write a Strip -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Read & Write a Strip</h3>
    <h8>From question to answer, in bytes and nanoseconds</h8></td>
    <td nowrap><code>RW-11</code></td><td><a href="#rw-11">Reading One Row</a></td><td>The neighbors of 3 in slow motion, and why a chain takes longer</td></tr>
    <tr><td nowrap><code>RW-12</code></td><td><a href="#rw-12">Bytes & the Two-Pass Build</a></td><td>The house in 84 bytes, and how a pile of pairs becomes a strip without sorting</td></tr>
    <!-- Memory Access -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Memory Access</h3>
    <h8>What the layout does to the clock</h8></td>
    <td nowrap><code>MA-13</code></td><td><a href="#ma-13">Time per Edge</a></td><td>The same sixteen million edges in five layouts, and what each question costs</td></tr>
    <tr><td nowrap><code>MA-14</code></td><td><a href="#ma-14">Random Neighbor Access</a></td><td>Reading the strip is cheap, visiting the neighbors is what costs</td></tr>
    <tr><td nowrap><code>MA-15</code></td><td><a href="#ma-15">Vertex Order</a></td><td>New numbers for the same vertices, and what they do to time and size</td></tr>
    <!-- Compress & Change -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Compress & Change</h3>
    <h8>A strip that shrinks, moves or gets split</h8></td>
    <td nowrap><code>GC-16</code></td><td><a href="#gc-16">Gap-Encoded Neighbors</a></td><td>Store the distance to the last neighbor, and small numbers take one byte</td></tr>
    <tr><td nowrap><code>DG-17</code></td><td><a href="#dg-17">Adding & Removing an Edge</a></td><td>Why one new edge moves megabytes, and four ways around it</td></tr>
    <tr><td nowrap><code>DL-18</code></td><td><a href="#dl-18">Graphs Larger than Memory</a></td><td>Pieces on one disk or on many servers, and why one famous vertex spoils equal shares</td></tr>
    <tr><td nowrap><code>RP-19</code></td><td><a href="#rp-19">Graphs in Real Programs</a></td><td>What five programs chose, bytes per edge in Python and Java, and Git's own file</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three layouts that decided a project</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Twitter Keeps the Graph on One Server</a></td><td>How a team of three got billions of edges into the memory of one machine</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">The Web in Three Bits per Link</a></td><td>How WebGraph got a billion links into 3.08 bits each, and what that number leaves out</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Objects Fill Facebook's Servers</a></td><td>Why Giraph ran out of memory, and how byte arrays carried it to a trillion edges</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From pairs to a graph that changes</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">A Strip in Four Steps</a></td><td>Grid and cards, two passes, the reverse, a new key</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Three Ways to Break It</a></td><td>A stranger, a missing end and a double key, each one as it happens in real programs</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Four tasks from easy to hard, with answers that have run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">Common Mistakes</a></td><td>Seven sentences that sound right and aren't</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Glossary</a></td><td>Eleven words that Level 1 doesn't explain, each in one sentence</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
An apartment house at night, and a door that fell shut. No computer needed.

<a id="id-01"></a>
## `ID-01` Locked Out in Socks
<!-- The Idea | A scene | Why a good list can be useless for the question of this night -->
In this house neighbors keep each other's spare keys. Each flat has a few hooks beside the door, and on the hooks hang keys of other flats. So nobody needs a locksmith, as long as somebody knows which key hangs where.

![A green wall cabinet with two glass doors. Behind them hang old keys on hooks, and each hook has a painted number. A few hooks are empty](./figures/key-cabinet.jpg)

*Figure 1: Each hook has a number, and an empty hook has one too. That's how a computer's memory looks: numbered places in rows. Photo: Thomas Quine, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Key_cabinet_%2825220848027%29.jpg). Cropped and scaled down.*

The house has eight flats. The caretaker is Ozan. He lives on the ground floor in flat 0, and so he counts everything from 0. Inside each flat, next to its hooks, hangs a card in his handwriting: **the keys on my hooks**. On the card of flat 3 stands "1, 4, 6". Whoever wants to know what hangs in flat 3 reads one card.

One night Leopoldine from flat 2 brings down the garbage, and her door falls shut. She stands on the stairs in socks. Somebody in this house has her key. But who?

![Four pictures. Leopoldine stands before her closed door. Ozan rings at flat 1, where a key of flat 3 hangs. Flats 3, 4, 5 and 6 don't have hers either. In flat 7 hangs the key of flat 2](./figures/door-by-door.svg)

*Figure 2: Every card is right, and still Ozan rings at six doors. The cards are sorted by the flat in which a key hangs, and Leopoldine asks for the flat that it opens.*

Nothing is missing on the cards. All twelve keys of the house are on them. They're only sorted for another question. "What hangs in flat 3?" takes one card. "Where hangs the key of flat 2?" takes all of them, until one fits.

So what should Ozan have written down, and where?

<a id="id-02"></a>
## `ID-02` Grid, Cards & Strip
<!-- The Idea |  | Three ways to write down the same twelve keys, and what each one is good at -->
The next morning Ozan draws the whole house. An arrow from one flat to another means: here hangs a key of that flat.

![Eight boxes, one for each flat, with twelve arrows. Flat 0 is Ozan's, flat 2 Leopoldine's. Only one arrow points to flat 2, and it comes from flat 7](./figures/house.svg)

*Figure 3: Twelve keys are twelve arrows. For Leopoldine only the arrows count that point to her door, and there is one.*

The drawing is clear, but nobody can look something up in a drawing of 4,000 flats. And that's what the housing cooperative has: 500 houses of eight flats, with 10,000 spare keys. (That's 20 in an average house, more than the twelve in Ozan's.) It wants one method for all of them. Ozan tries three.

![Above, a grid with 8 rows, 8 columns and 12 crosses, and eight cards with the keys of each flat. Below, a strip of paper with 12 numbered lines, and a small list that says at which line each flat begins](./figures/three-ways.svg)

*Figure 4: The same twelve keys three times. Orange is what Leopoldine's question reads, blue is what "what hangs in flat 3?" reads on the strip.*

1. **The grid.** A row for each flat, a column for each flat, and a cross for "in this row's flat hangs a key of that column's flat". It answers both questions: read along row 3, or down column 2. In a house of 8 flats that's 64 squares, and it hangs in the entrance. For 4,000 flats it's 4,000 × 4,000 = 16 million squares, for 10,000 crosses. With squares of one centimeter it's a sheet of 40 by 40 meters, and nearly all of it is white.
2. **The cards.** One for each flat, with only the keys that are really there. Nothing white. But there are 4,000 cards in 4,000 places, and somebody has to walk from one to the next.
3. **The strip.** Ozan types all cards one after the other on one long strip of paper, one key per line: first flat 0, then flat 1, and so on. Beside it he keeps a **small list** that says at which line each flat begins. "Flat 3 begins at line 5, flat 4 at line 8." So lines 5, 6 and 7 are flat 3. One strip and one list, all in one drawer.

The strip has a weakness, and it shows on the first day on which somebody gives away a new key. If Ozan gets one more key on his own hook, it belongs on the strip behind his other two, and every line after it moves down by one. The small list is wrong then from flat 1 on, and has to be written anew. For a strip that's read every day and changed once a week, that's fine. For one that changes all the time it isn't.

**And Leopoldine?** The strip has the same trouble as the cards: it's sorted by the flat in which the keys hang. The cure is a second set, sorted by the door that the key opens.

![Three pictures. Ozan writes a second set of cards, and the card of door 2 says: hangs in 7. A week later Leopoldine is locked out again, and Ozan reads one card. He rings at one door, flat 7, and gets the key](./figures/second-set.svg)

*Figure 5: The cure is the same information once more, in the other order. It costs twice the paper, and every new key has to be written down in two places.*

<a id="id-03"></a>
## `ID-03` From Keys to Graphs
<!-- The Idea |  | The same three ways in a computer, their nine words, and where you met them today -->
A computer has this house everywhere. A social network knows who follows whom. A map knows which crossing leads to which. The program that you installed last week needs other programs, and those need more. All of them are things with arrows between them. That's a **graph**, and the computer's memory is one long row of numbered places, like Ozan's strip. So the question is always the same: in which order do the arrows go into the row?

| In the house | In the computer | In plain words |
|---|---|---|
| A flat | **Vertex** (also: node) | One of the things. It has a number, and the first number is 0. |
| A key on a hook | **Edge** | One arrow from one thing to another. |
| How many keys hang in a flat | **Degree** | The number of arrows that leave a thing. |
| The flats whose keys hang here | **Neighbors** | The things to which the arrows lead. |
| The grid | **Adjacency matrix** | A square for every pair: arrow or no arrow. |
| The cards | **Adjacency lists** | For each thing, a list of its neighbors. |
| The strip | **Targets** | All neighbors of all things in one row, thing after thing. |
| The small list | **Offsets** | Where each thing begins in that row. |
| The second set | **Reverse graph** | The same arrows, sorted by where they point. |

- **Where the picture stops being true.** People have names and flats have numbers, but a graph in a computer needs numbers without gaps, 0, 1, 2 and so on. If your things have names, a table from name to number comes first. And moving 4,000 lines down is an evening's work for Ozan. A computer moves millions of numbers in a thousandth of a second, so it can live with the strip's weakness for longer than he can.
- **Where you've met it.** If you can see in an app both whom you follow and who follows you, it has to answer both of this night's questions. A navigation app knows for each crossing the streets that leave it. A spreadsheet knows which cells depend on the one that you just changed.

**In one breath**: A graph is things and the arrows between them. You can write it down as a grid with a square for every pair, as one list per thing, or as one long strip with a small list that says where each thing begins. The grid answers everything at once and is far too large when most squares are empty, the strip is small and quick to read but hard to change, and if you ask from the other end, "who points to me?", you need a second copy in the other order.

How do these layouts look in a program, what does each question cost, and how do you choose?

# Level 2: How it works
The cooperative has a computer now: 4,000 flats, 10,000 keys, and an app that asks all day. The words of this level:

- A **program** keeps its data in **memory**, a row of numbered places of one **byte** each. A byte is 8 **bits**, and a bit is 0 or 1. A whole number usually takes 4 bytes.
- An **array** is a piece of memory with equal parts side by side. `a[5]` is the part with the number 5, and the computer finds it by calculation, without searching.
- The **processor** is the part that calculates. It takes up to 8 bytes, 64 bits, in one step. **Main memory** is where the data lies, and it's far away from the processor, so small copies of what was used last lie closer. A **ns** is a nanosecond, a billionth of a second.
- **n** is the number of vertices, **m** the number of edges, **d** the degree of the vertex in question. An edge from u to v is written u → v.

A question goes the way of Ozan's finger, first over the small list and then over the strip:

![Two arrays. In offsets, place 3 holds 5 and place 4 holds 8. Two arrows lead to the places 5 to 7 of targets, where 1, 4 and 6 stand](./figures/two-arrays.svg)

*Figure 6: "Which neighbors does vertex 3 have?" in the strip. Two reads say where the row begins and ends, and the row itself lies in one piece.*

1. The app asks for the neighbors of 3.
2. The program reads `offsets[3]`, which is 5, and `offsets[4]`, which is 8.
3. It reads `targets[5]`, `targets[6]` and `targets[7]`: 1, 4 and 6.
4. 8 minus 5 is 3, so there are three neighbors. For flat 5 both numbers are 9, and 9 minus 9 is 0: its row begins and ends at the same place, so it's empty.

## Reference graphs
| Parameter | Value | Origin |
|---|---|---|
| The house | 8 vertices, 12 edges, the keys of Level 1 | set |
| The cooperative | 4,000 vertices, 10,000 edges, 2.5 per vertex | set |
| Number of a vertex (its **id**) | 4 bytes, enough for 4.29 billion vertices | set |
| Address in memory (a **pointer**) | 8 bytes | typ |
| A piece of a linked list | 16 bytes: a pointer to the next piece, an id, 4 unused bytes | typ |
| Computer for measured times, **LAB-MAC** | a laptop, Apple M1 Max | the computer used |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="gl-04"></a>
## `GL-04` Adjacency Matrix
<!-- Graph Layouts | Four ways into memory | One bit for every pair, and why most of them are 0 -->
The grid on the wall becomes a table with n rows and n columns. A square only says yes or no, so one bit is enough. The house then fits into 8 × 8 = 64 bits, that's 8 bytes. No other layout on this page is as small for it.

```text
key of       0 1 2 3 4 5 6 7
in flat 0    0 1 0 0 1 0 0 0
in flat 3    0 1 0 0 1 0 1 0      a 1 at place 6: the edge 3 -> 6
in flat 7    0 0 1 0 0 0 0 0      each row is one byte
```

- **Is there an edge u → v?** Calculate the place, u × n + v, and read that one bit. It takes the same time in every graph.
- **The neighbors of u**: read a whole row. A computer takes 64 bits in one step, so a row of the cooperative is 63 steps (4,000 / 64 = 62.5), even if only two bits in it are 1.
- **Who points to v?** Read down a column. It works without a second copy, but the bits of a column lie far apart, so it takes 4,000 separate reads.
- **Add or remove an edge**: write one bit.
- **A new vertex**: a new row and a new column. The whole table is copied.

**What it costs.** n × n bits. For the cooperative 16,000,000 bits = 2 MB, of which 10,000 bits are 1, or 0.06 %. For a million vertices it's 10¹² bits = 125 GB, whatever the number of edges (**calc**). A graph with few edges for its number of vertices is called **sparse**, one with a large share of all possible edges **dense**. Most graphs of the real world are sparse, because a person has hundreds of friends and not half of mankind.

A matrix can also hold a number in each square instead of a bit, such as a price. A number of 4 bytes has 32 bits, so that takes 32 times the memory.

<a id="gl-05"></a>
## `GL-05` Adjacency Lists
<!-- Graph Layouts |  | One list per vertex, and the difference between a chain and an array -->
The cards in the flats become n separate lists. This is what most programs begin with, because it's easy to write and easy to change: `neighbors[3].append(2)`. There are two kinds, and the difference matters more than the name.

| Kind | One vertex looks like this | Next neighbor |
|---|---|---|
| **[Linked list](../../linear-structures/linked-lists/README.md)** | a pointer to the first piece, which holds one id and a pointer to the next piece | somewhere else in memory |
| **Array per vertex** | a pointer to a small array with all ids, and its length | the next 4 bytes |

- **The neighbors of u**: d steps, no matter how large the graph is.
- **Is there an edge u → v?** Read u's list until v comes, up to d steps. With a [hash set](../../hash-based-structures/hash-maps-sets/README.md), which calculates from a value where it must lie, it's about one step, for several times the memory.
- **Add an edge**: append it to one list. Nothing else moves, except now and then that one small array when it grows.
- **Remove an edge**: look for it in one list, up to d steps, and take it out there.
- **Who points to v?** All lists have to be read. That's Ozan's walk.

**What it costs.** The linked list pays 16 bytes for an id of 4. The array per vertex pays a pointer and a length for each vertex, and free places at the end of each array for growth. For the cooperative the program of this page counted 19.2 and 13.0 bytes per edge.

<a id="gl-06"></a>
## `GL-06` Compressed Sparse Rows
<!-- Graph Layouts |  | The strip and its small list: two arrays for the whole graph -->
The strip and its small list become two arrays, `targets` and `offsets`. The name comes from mathematics, where a matrix with many zeros is a sparse one: **compressed sparse rows**, short **CSR**. The rows of the matrix without their zeros.

- **The neighbors of u** are `targets[offsets[u]]` up to, but not including, `targets[offsets[u + 1]]`.
- **The degree of u** is `offsets[u + 1] - offsets[u]`, and no list has to be read for it.
- **offsets has n + 1 numbers**, not n. The last one is m, the end of the strip. Without it the last vertex has no end. That's a mistake with its own story in [`BY-24`](#by-24).
- **Is there an edge u → v?** Up to d steps. If the row is sorted, there's a quicker way: look at the middle one, and go on in the half in which v must lie. Each look halves what's left, so 1,000 neighbors take 10 steps.
- **Add or remove an edge**: everything behind it moves, and all later offsets change by 1 ([`DG-17`](#dg-17)).

**What it costs.** 4 × (n + 1) + 4 × m bytes. For the cooperative 16,004 + 40,000 = 56,004 bytes, against 2 MB for the matrix and 192,000 bytes for linked lists (**calc**, [sizes.py](sizes.py)).

<a id="gl-07"></a>
## `GL-07` Edge Lists & Edge Tables
<!-- Graph Layouts |  | A plain list of pairs, in a file or in a database -->
The simplest way of all: write down the pairs, one after the other, in any order. "In 3 hangs a key of 6. In 0 one of 4." That's how graphs arrive, in files and from other programs, and it's how a database keeps them: a table with two columns.

It's the best layout for work that looks at every edge once and doesn't care about the order. "How many keys does each door have out there?" is one walk through the list. For "what hangs in 3?" it's the worst, because every pair has to be read.

A database repairs that with an **index**, a sorted copy of some columns in which it can jump to a value. The program below uses SQLite, a small database that comes with Python. It puts the house into a table whose rows are sorted by holder, then by door (its **primary key**), and asks for the **plan**, the way SQLite wants to take. `SEARCH` means that it jumps to the right rows, `SCAN` that it reads all.

```text
$ python3 edges.py
SELECT door FROM keys WHERE holder = 3
   answer [1, 4, 6] | plan: SEARCH keys USING PRIMARY KEY (holder=?)
SELECT holder FROM keys WHERE door = 2
   answer [7] | plan: SCAN keys
CREATE INDEX back ON keys (door, holder)
SELECT holder FROM keys WHERE door = 2
   answer [7] | plan: SEARCH keys USING COVERING INDEX back (door=?)
```

- **The first question is quick**, because the primary key sorts the rows by holder. In effect it's an adjacency list.
- **Leopoldine's question reads the whole table**, until an index sorts the same pairs by door. It's called covering here because it holds both columns, so the table itself isn't needed. That index is Ozan's second set of cards, and a missing one is a common reason for a slow "who follows me?".
- **When it loses.** Each step from neighbor to neighbor is one more search in the index. That's fine for one or two steps from one person. For work that walks through the whole graph, programs load the pairs once and build the strip ([`RW-12`](#rw-12)).

<a id="gu-08"></a>
## `GU-08` Reverse Graph & Undirected Edges
<!-- Graphs in Use | Direction, weight, choice | Both ends of an edge can ask, and each one needs its own copy -->
A key hangs in one flat and opens another, so the arrow has a direction. That's a **directed** graph. A friendship or a street with two lanes has none: the graph is **undirected**.

**Directed, with questions from both ends**: store the graph and its reverse. The number of arrows that point to a vertex is its **in-degree**, and in the reverse graph it's an ordinary degree. The reverse of the house:

```text
door         0  1     2  3  4     5     6     7  end
offsets      0  1     3  4  5     7     9    11   12
holders      2  0  3  7  1  0  3  2  6  3  4  6
```

Leopoldine's question is now one row with one entry: door 2, held by 7. It's built with the same few lines of code as the first one, only with the pairs turned round ([`BY-23`](#by-23)).

**Undirected**: store each edge twice, as u → v and as v → u. Then every vertex finds all its neighbors in its own row. A graph with 10,000 friendships has 20,000 entries. So with every "bytes per edge" you should ask whether an undirected edge was counted once or twice. In a matrix the two entries are mirror images, and half of the squares would do.

- **Two copies can disagree.** A program that adds an edge to one copy and stops before the other leaves a key that is on one card only. In a database both changes belong into one transaction, which means that both happen or none. Or both are indexes of the same table and the database keeps them equal by itself.
- **Often you don't need both.** Before you double the memory, ask which question is really asked. Many programs walk only forward.

<a id="gu-09"></a>
## `GU-09` Weights & Edge Attributes
<!-- Graphs in Use |  | Where the price of an edge is kept, and what it adds to the memory -->
Not all keys are equal. Some locks open at once, others take minutes of jiggling. A number that belongs to an edge is its **weight**: minutes, kilometers, a price. Programs that look for the best way need it.

In the strip the weight gets a third array of the same length, in the same order:

```text
targets      1  4  3  0  5  1  4  6  6  5  7  2
minutes      1  7  2  2  3  2  1  5  2  4  1  5
```

The key of 4 that hangs in flat 0 is at place 1, so its minutes are `minutes[1]` = 7.

The direct key isn't the quickest way to flat 4. Open flat 1 (1 minute), take the key of 3 from its hook (2 minutes for that lock), and there the key of 4 (1 minute): 1 + 2 + 1 = 4 minutes instead of 7. Such a way along the arrows is a **path**. A path that ends where it began is a **cycle**: from 1 to 3 and back to 1.

- **Why not pairs of (target, minutes) in one array?** Both work. Work that needs only the structure reads half as many bytes if the two are apart. Work that always needs both reads them together from one place if they're in pairs.
- **What it costs.** A weight of 4 bytes doubles the strip. A small weight of 1 byte adds a quarter: 5 bytes per edge instead of 4 (**calc**). The team behind Twitter's recommendations wrote in 2013 that even such a byte would add 12.5 % to a graph of 8-byte pairs, and that memory limited what they could try [[1]](#r1).
- **The reverse graph** needs its weights too, or the number of the edge in the first strip, so that it can look them up there.

Sources: [[1]](#r1)

<a id="gu-10"></a>
## `GU-10` Choosing a Layout
<!-- Graphs in Use |  | The table of costs, and the rule of one in thirty-two -->
Ozan's choice depended on what people ask and how often something changes. So does yours. This table counts steps, not time. log₂ d is how often d can be halved until 1 is left: 10 times for 1,000.

| | Matrix | Lists | Strip (CSR) | Edge list |
|---|---|---|---|---|
| Memory | n² bits | n lists + m ids | (n + 1) + m numbers | 2 m numbers |
| Neighbors of u | n / 64 | d | d | m |
| Is there u → v? | 1 | up to d | up to d, sorted: log₂ d | up to m |
| Who points to v? | n | n + m | n + m | m |
| Add an edge | 1 | 1 | up to n + m | 1 |
| Remove an edge | 1 | up to d | up to n + m | up to m |
| Visit everything from one start | n² / 64 | n + m | n + m | many passes |
| A new vertex | copy all | 1 | 1 at the end | 0 |

**When does the matrix win on memory?** The strip pays 32 bits for each edge that exists. The matrix pays 1 bit for each edge that could exist. So the matrix is smaller as soon as more than about **one in 32** of all possible edges is there.

```text
$ python3 sizes.py
graph               bit matrix    edge list  linked lists       strip
house                        8           96           256          84
cooperative          2,000,000       80,000       192,000      56,004
large          125,000,000,000  128,000,000   264,000,000  68,000,004
cooperative: the matrix is smaller above 495,999 keys, 124.0 per flat, 3.10 % of all squares
```

![Graph of bytes per edge against edges per vertex for 4,000 vertices. The matrix falls from 200 bytes at 2.5 edges to below 1 at 800. The strip stays near 4, linked lists near 16. Matrix and strip cross at 124](./figures/bytes-per-edge.svg)

*Figure 7: The strip costs about the same per edge everywhere, the matrix gets cheaper with every edge. At 124 edges per vertex, 3.1 % of 4,000, they meet. Computed with the formulas of sizes.py.*

One row by hand: the cooperative's matrix has 4,000 × 500 = 2,000,000 bytes, divided by 10,000 edges = 200 bytes for each. The strip has 56,004 / 10,000 = 5.6.

And the time? Here are the layouts with 4,000 vertices and 10,000 random edges, each one asked the same four questions:

```text
$ python3 layouts.py 4000 10000
4,000 vertices, 10,000 edges, best of 2 runs with 20 rounds each
layout             bytes   build  all edges     one row    has edge  add edge
                   /edge ns/edge    ns/edge          ns          ns        ns
bit matrix         201.6     1.5      23.95          65          15        14
edge list            8.0       -       0.07       4,112       4,179        10
linked lists        19.2    16.4       6.36          25          26        17
array per vertex    13.0    17.8       4.81          18          17        18
strip with room     10.8     7.7       5.45          20          18        12
strip (CSR)          5.6     2.1       4.72          17          17       646
...
```

- **What the output shows**: *one row* means the neighbors of one random vertex. In a graph this small the lists and both strips are close together. The edge list has to read all pairs for one row. The matrix reads the zeros too, so its rows and its walk through all edges take several times as long. The strip is weak only in the last column. (The matrix has 201.6 bytes per edge here and not 200, because the program fills up each row to whole steps of 64 bits.)
- **Below about 1,000 vertices, take the matrix without thinking.** It's 125 kB at most, and every change is one bit.
- **A graph that's built once and read often**: the strip. In this small graph the arrays per vertex are about as quick, because everything fits near the processor.
- **A graph that changes all the time**: an array per vertex, or a strip with room ([`DG-17`](#dg-17)).
- **Every edge once, in any order**: the edge list. Nothing to build.
- **A graph that follows from a rule** needs no layout at all. On a chessboard the neighbors of a square are calculated.

That's enough to choose a layout for a graph that fits near the processor. Level 3 stays with flat 3 and its three keys, and watches step by step how a computer reads them. The question there: what changes with 16 million edges, when the next neighbor lies far away in main memory, and which layouts did Twitter, Git and Facebook choose for that reason?

# Level 3: Under the hood
A million vertices and sixteen million edges. Then the bytes, the order of the vertices, graphs that change or don't fit, and three systems that got fast by changing only the layout.

## Reference: the large graph
| Parameter | Value | Origin |
|---|---|---|
| Large graph | n = 1,000,000 vertices, m = 16,000,000 directed edges, both ends random | set |
| Its strip | 4,000,004 bytes of offsets + 64,000,000 bytes of targets = 68 MB | calc |
| Graph with neighborhoods | 16,000,000 vertices with 8 edges each: 7 lead to one of the 1,001 vertices around, 1 anywhere | set |
| REF-M, for times by calculation | a server core: a line of 64 bytes from main memory takes 100 ns, a number in the nearest cache about 1 ns | typ, [CPU Caches](../../../hardware-silicon/memory-hierarchy/cpu-caches/README.md) |
| LAB-MAC, for measured times | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns. Lines of 128 bytes, L2 cache of 12 MiB, clang 21 `-O2`, Python 3.15.3, Java 26.0.1, Git 2.50.1 | the computer used |

**Words of this level.** A **core** is one calculating unit of the processor, and a **cycle** one beat of its clock. **Main memory** is large and far away. A **cache** is a small memory beside the processor that keeps what was read last. Memory travels in **lines** of 64 or 128 bytes, so whoever fetches one number gets its neighbors in the line for nothing. A **miss** is a read that has to go to main memory. **MiB** is 1,048,576 bytes, **ns** a billionth of a second.

<a id="rw-11"></a>
## `RW-11` Reading One Row
<!-- Read & Write a Strip | From question to answer, in bytes and nanoseconds | The neighbors of 3 in slow motion, and why a chain takes longer -->
Ozan looks at the small list, goes to line 5, reads three names, and can call all three at once. A core does the same. The program of this example also visits each neighbor: it reads a record of 64 bytes for each of them, such as the name on the door. Nothing is in the cache yet.

![Slow motion in six steps. The core asks for place 3 of offsets and gets a whole line after 100 ns. It asks for place 5 of targets and gets the row after 201 ns. Then it asks for the three records together and has them after 302 ns](./figures/one-row.svg)

*Figure 8: Three journeys to main memory one after the other, for eight numbers and records. The arrays are those of the house, the times are calculated for REF-M.*

| Time | The strip | A linked list with the same three neighbors |
|---:|---|---|
| 0 ns | asks for `offsets[3]` | asks for the pointer to the first piece of 3 |
| 100 ns | the line brings 5 and also 8. Asks for `targets[5]` | knows where the first piece lies. Asks for it |
| 200 ns | the line brings 1, 4 and 6. Asks for records 1, 4 and 6 **together** | has the first neighbor. Asks for its record and for the second piece |
| 300 ns | all three records are here. Done | has the second neighbor. Asks for its record and for the third piece |
| 400 ns | | has the third neighbor. Asks for its record |
| 500 ns | | the last record is here. Done |

**The reason is who knows what when.** In the strip all addresses of a row are known as soon as the row's first line is there. In the chain the address of the third piece stands in the second, so the core can't ask earlier. A core can wait for many lines at the same time, but only for lines whose address it knows.

With 16 neighbors, without visits, this becomes 200 ns for the strip (offsets, then one or two lines together) and 100 + 16 × 100 = 1,700 ns for the chain (**calc**). LAB-MAC measured 189 and 2,286 ns for a random row of the large graph.

<a id="rw-12"></a>
## `RW-12` Bytes & the Two-Pass Build
<!-- Read & Write a Strip |  | The house in 84 bytes, and how a pile of pairs becomes a strip without sorting -->
The pairs arrive in any order, and the strip needs them flat by flat. Nobody has to sort for that. Ozan would first count how many lines each flat needs, then mark where each one begins, and then put each key in its place.

| Pass | What happens | `offsets` of the house afterwards |
|---|---|---|
| 1 | Read all pairs. For each u → v add 1 to `offsets[u + 1]` | 0 2 1 2 3 1 0 2 1 |
| between | Running total from left to right: where does each row begin? | 0 2 3 5 8 9 9 11 12 |
| 2 | Read all pairs again. Put v on the next free line of u, and move that line's marker by 1 | the same. A copy of it moved |

That's n + 2 m steps, and the pairs are never compared with each other. The order of the pairs survives inside each row. For rows sorted by target, build the reverse graph and then its reverse: the second time the pairs come sorted ([`BY-23`](#by-23)).

Written to a file with 4 bytes per number, the house is 36 + 48 = 84 bytes. The lowest byte of each number comes first, as on nearly all computers today, so 5 is `05000000`:

```text
$ python3 payload.py
offsets  00  00000000 02000000 03000000 05000000
offsets  10  08000000 09000000 09000000 0b000000
offsets  20  0c000000
targets  00  01000000 04000000 03000000 00000000
targets  10  05000000 01000000 04000000 06000000
targets  20  06000000 05000000 07000000 02000000
gaps     00  02 02 04 03 04 03 02 01 04 01 01 09
a row of a large graph, 700000 -> 700003 700010 912345: 06 06 ee fa 0c
```

- **Follow flat 3**: `offsets` at byte 12 is 5 and at byte 16 is 8. So its row begins at byte 5 × 4 = 20 of `targets`, which is hex `14`: 1, 4, 6.
- **The last two lines** are the subject of [`GC-16`](#gc-16).
- **How large may m be?** A signed 4-byte offset ends at 2,147,483,647 edges, an unsigned one at 4,294,967,295. Beyond that the running total starts again at the bottom, and no error is raised in C or Java. The rule: `offsets` in 8 bytes as soon as m could get that large. For the large graph that adds 4 MB to 68. SciPy 1.18.1 decides by itself and takes 8 bytes when a number doesn't fit in 4, but then for both arrays, because they share one type [[10]](#r10).

Sources: [[10]](#r10). Bytes: [payload.py](payload.py)

<a id="ma-13"></a>
## `MA-13` Time per Edge
<!-- Memory Access | What the layout does to the clock | The same sixteen million edges in five layouts, and what each question costs -->
"Two arrays beat a million small lists" is half true. They beat a chain of small pieces by a wide margin. Against small arrays, one per vertex, there's hardly a difference in time.

```text
$ python3 layouts.py 1000000 16000000
1,000,000 vertices, 16,000,000 edges, best of 2 runs with 3 rounds each
layout             bytes   build  all edges     one row    has edge  add edge
                   /edge ns/edge    ns/edge          ns          ns        ns
edge list            8.0       -       0.07   6,603,883   7,334,592         8
linked lists        16.5    27.9      69.50       2,286       2,206        35
array per vertex     6.7    39.4       1.37         225          98        36
strip with room      5.9     7.5       1.28         211          77        19
strip (CSR)          4.2     5.8       1.09         189          69   985,238
add edge to the strip: 917,864 ns for moving targets, 67,258 ns for raising offsets
linked lists against the strip: one row 12.1 times as long, all edges 64 times
building the strip anew takes 93.6 ms, as long as 95 inserts into it
who points to v? the strip 15,472,667 ns, its reverse 225 ns, 69,000 times as quick, built in 95.3 ms
```

*Build* starts from the edge list. *All edges* adds up all targets, vertex after vertex. *One row* does it for one random vertex, and the next vertex depends on the answer, so that nothing overlaps. Every layout gave the same sum. The matrix is missing, because it would need 125 GB.

- **What was expected.** Reading 64 MB at the 45 GB/s that this Mac copies memory with takes 1.4 ms, or 0.09 ns per edge. The edge list is there, and even a little below, because it only reads. The strip needs 1.09 ns, although it reads the same bytes. What it adds are a million rows, and a loop starts and ends for each of them. The control run below tests that.
- **Linked lists** wait 69.50 ns per edge. The pieces were created in the order in which the edges arrived, so two neighbors of one vertex lie anywhere in 256 MB. A list that's built row by row in fresh memory would do far better at first, and lose it with every change.
- **An array per vertex** is close to the strip in time, and needs 6.7 bytes per edge instead of 4.2. If your graph changes, that's a fair price.
- **Leopoldine's question**, who points to v, has no column. In the strip it reads all edges: 15,472,667 ns. In the reverse strip it's one row: 225 ns, about 69,000 times as quick. The price is another 68 MB, 95.3 ms for the build, and two copies that must stay equal.
- **The strip pays with its last column.** One new edge takes 985,238 ns, about a thousandth of a second ([`DG-17`](#dg-17)).
- **How far to trust it**: random ends are the worst case for the cache. Real graphs have neighborhoods ([`MA-15`](#ma-15)). Other programs shared this computer, and when they're busy its clock falls. Between the runs of one evening the values moved by up to a factor of 2. Shown is a run with the normal clock. So a factor of 10 means something here, and one of 1.3 doesn't.

**Are the rows the reason?** The control run adds up the same 16 million targets four times. Only the rows differ:

```text
$ python3 measure.py rows
rows                             per edge
one loop over all targets         0.07 ns
all rows 16 long                  0.56 ns
random lengths, sorted            0.67 ns
random lengths, as they come      0.88 ns
one row of 16 adds 7.9 ns
```

Cut into rows of 16, the same bytes take 0.56 ns per edge instead of 0.07. So starting and ending the rows is the reason, with 7.9 ns for each row. The lengths matter less: whether rows of random length add a little more is a gap too small for this computer.

Runs: [layouts.py](layouts.py) with [layouts.c](layouts.c), and [rows.c](rows.c)

<a id="ma-14"></a>
## `MA-14` Random Neighbor Access
<!-- Memory Access |  | Reading the strip is cheap, visiting the neighbors is what costs -->
Reading names from the strip is quick. Walking to the doors takes the evening. In a program too, the row lies in one piece, but the neighbors themselves are anywhere: their distance, their color, their name. This is the cost that no layout of the edges removes.

![Graph with three curves against the number of vertices. Reading only the strip stays near 0.1 ns. Visiting each neighbor climbs from 0.25 to 4.24 ns. If each visit waits for the one before, it climbs from 2.05 to 132.77 ns](./figures/visit.svg)

*Figure 9: The same 16 million targets each time. Only the number of vertices grows, and with it the memory in which the visits land. Measured on LAB-MAC by visit.c, best of 5 rounds. Both axes grow by factors.*

```text
$ python3 measure.py visit
   vertices   numbers  read only      visit  wait for it
       4096    16 KiB    0.07 ns    0.25 ns      2.05 ns
      16384    64 KiB    0.07 ns    0.25 ns      2.05 ns
      65536   256 KiB    0.07 ns    0.53 ns      5.23 ns
     262144     1 MiB    0.07 ns    0.80 ns      7.36 ns
    1048576     4 MiB    0.07 ns    0.87 ns     10.75 ns
    4194304    16 MiB    0.07 ns    1.29 ns     39.50 ns
   16777216    64 MiB    0.07 ns    2.88 ns    111.38 ns
   67108864   256 MiB    0.07 ns    4.24 ns    132.77 ns
largest graph: a visit that waits takes 31 times as long as one that doesn't
```

- **Read only** is the strip alone. It doesn't care how many vertices there are.
- **Visit** reads one number of 4 bytes for each neighbor, `value[targets[e]]`. As long as all numbers fit into the L2 cache, it stays below 1 ns. Beyond 12 MiB it climbs.
- **Wait for it** forces each visit to finish before the next address is known, as in a chain. The gap between the two curves is what a core gains by waiting for many lines at once.
- **How far to trust it**: the first seven rows repeated within a factor of 2. The last one didn't: an earlier run, with other programs at work, gave 13 and 250 ns. The shape is safe, the height of the end isn't.
- **What isn't separated here**: beyond the cache a part of the time can be the translation of addresses instead of the line itself, because random visits touch thousands of pages ([Page Tables & the TLB](../../../operating-systems-virtualization/memory-management/page-tables-the-tlb/README.md)).

![A long green circuit board with eight black memory chips in one row and gold contacts along its lower edge](./figures/memory-module.jpg)

*Figure 10: Where a miss goes: a module of main memory with 16 GiB. The row of contacts at the bottom is the only way in and out, and what travels over it are whole lines, not single numbers. Photo: PantheraLeo1359531, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:16_GiB-DDR4-RAM-Riegel_RAM019FIX_Small_Crop_90_PCNT.png). Scaled down.*

**What follows for your data.** Keep what every visit needs in its own small array, 1 bit or 4 bytes per vertex, and not inside a record of 200 bytes. "Already visited?" as one bit per vertex is 125 kB for a million vertices and stays in the cache.

<a id="ma-15"></a>
## `MA-15` Vertex Order
<!-- Memory Access |  | New numbers for the same vertices, and what they do to time and size -->
If the people who hold each other's keys had neighboring flat numbers, Ozan's walks would be short. In a graph the numbers are yours to give. The edges stay the same, but neighbors land in the same lines.

The program takes a graph with neighborhoods, gives all vertices random new numbers, and then numbers them again: start anywhere, give the next free numbers to its neighbors, then to theirs, and so on.

```text
$ python3 measure.py order
numbers of the vertices        visit    bytes   with gaps
by neighborhood              1.54 ns     1.87     6.18 ns
shuffled                     2.61 ns     3.38    11.10 ns
renumbered along a walk      1.86 ns     2.99     8.93 ns
the renumbering took 3.6 s
```

- **Visit** is the time per edge as in Figure 9. **Bytes** and **with gaps** belong to [`GC-16`](#gc-16).
- **The new numbers win back a good part of the lost time**, without knowing anything about the graph: half of it in one run, 70 % in the one shown. In size they win back only a quarter. The likely reason: one edge in eight leads anywhere, and through those edges the walk soon jumps between many neighborhoods.
- **When it loses**: the renumbering itself visits every edge in random order. It pays only if the graph is read many times afterwards. And everything outside that knows the old numbers needs a table.
- **Edges have an order too.** One thread ran 20 rounds of PageRank, which visits all edges each time, over a Twitter graph with 1.47 billion edges in 275 s, with the edges in the order of their vertices. Along a Hilbert curve, a line that fills the matrix so that close points stay close in both directions, it took 110 s [[3]](#r3). Bringing the edges into that order took another 179 s, so a single run is slower in all: 289 s. The order pays when it's built once and used again. The paper itself is told in [Vertical vs Horizontal Scaling](../../../system-design/scaling-techniques/vertical-vs-horizontal-scaling/README.md).

Sources: [[3]](#r3). Runs: [order.c](order.c)

<a id="gc-16"></a>
## `GC-16` Gap-Encoded Neighbors
<!-- Compress & Change | A strip that shrinks, moves or gets split | Store the distance to the last neighbor, and small numbers take one byte -->
"Flats 1, 4 and 6" can also be said as "1, then 3 further, then 2 further". In a small house that gains nothing. In a city with a million flats, where neighbors have close numbers, "3 further" is much shorter than "700,003".

**The rule of [payload.py](payload.py)**: sort the row. Write the first neighbor as its distance from the vertex itself, doubled. If it lies below the vertex, take 1 off, so even numbers mean above and odd ones below. Write each next one as its distance from the one before, minus 1. Each number takes one byte for every 7 bits. The top bit of a byte says "goes on".

| Row of vertex 700,000 | Written as | Bytes |
|---|---|---|
| 700,003 | 3 above, doubled: 6 | `06` |
| 700,010 | 7 further, minus 1: 6 | `06` |
| 912,345 | 212,335 further, minus 1: 212,334 | `ee fa 0c` |
| Sum | 12 bytes in the strip | 5 bytes |

In the house the row of flat 3 is `03 02 01`: 1 is two below 3, so 2 × 2 - 1 = 3. Then 4 is three further, minus 1 is 2, and 6 is two further, minus 1 is 1.

- **What it saves.** In the graph with neighborhoods 1.87 bytes per edge instead of 4, after shuffling 3.38. The order of the vertices decides. That's the rows alone. To jump to a row you need offsets that count bytes, 4 bytes per vertex or 0.5 per edge here, and they no longer give the degree. So it's kept too, for example at the start of each row. (In this graph every degree is 8. An edge can occur twice in it, so its program leaves out the "minus 1".)
- **What it costs.** Each number has to be unpacked, and where it ends is known only after reading it. In this simple program a visit takes 6.18 ns instead of 1.54. There's no `targets[i]` any more: to reach the tenth neighbor you read nine.
- **When it's worth it**: if the graph fits into memory only this way, or if it's read from a disk that is slower than the unpacking. Twitter tried it for its graph in memory and decided against it: the memory wasn't short, and unpacking made the answers "substantially" slower [[1]](#r1).

Sources: [[1]](#r1)

<a id="dg-17"></a>
## `DG-17` Adding & Removing an Edge
<!-- Compress & Change |  | Why one new edge moves megabytes, and four ways around it -->
Ozan gets a key of flat 2 on his own hook, and nearly the whole strip moves.

![Above, the tight strip: the new 2 in third place, and ten numbers behind it that moved. Below, a strip with a free place at the end of each row, in which the 2 takes one and nothing moves](./figures/new-edge.svg)

*Figure 11: The same new key twice. Room at the end of each row costs memory every day and saves the move on the day of the change.*

In the large graph an edge in the middle moves 8 million targets, 32 MB, and raises half a million offsets. LAB-MAC needs 917,864 ns for the targets and 67,258 ns for the offsets, on average over 1,000 random edges. Building the whole strip anew from the pairs takes 93.6 ms. So from 95 new edges on, a new build is quicker than single inserts.

| Way | A new edge costs | What gets worse | When it loses |
|---|---|---|---|
| **Strip with room**: each row has free places, and a full row moves to the end | 19 ns | 5.9 bytes per edge instead of 4.2. Moved rows leave holes, so somebody has to clean up | if memory is short |
| **Array per vertex** | 36 ns | 6.7 bytes per edge | if whole rows are rarely needed, but all edges often |
| **Log beside the strip**: new edges go into a small edge list or map, and every question asks both | one append | every question has two places to look, and removed edges have to be crossed out | if the log isn't merged into the strip in time |
| **New build**: collect, and swap in a new strip once an hour or a day | nothing until the build | answers are as old as the last build, and both strips are in memory for a moment | if a new edge has to be seen at once |

- **Removing** starts with a search through the row, up to d steps. In a row with room the last neighbor then fills the hole, and the row gets one shorter ([exercise 2](#by-25)). In a tight strip, closing the gap moves as much as a new edge does. So the place is often only marked as empty, and readers skip it until the next build. Until then the difference of two offsets is no longer the degree.
- **Readers during a change.** A question that runs while the strip moves reads half old and half new places: offsets that no longer fit the targets. The new build avoids that: readers keep the old strip until the new one is complete, and then one pointer changes. The old one may be deleted only after its last reader is done.

<a id="dl-18"></a>
## `DL-18` Graphs Larger than Memory
<!-- Compress & Change |  | Pieces on one disk or on many servers, and why one famous vertex spoils equal shares -->
What if the strip doesn't fit into the drawer? Then it's cut, and the question is where. Every cut has edges that lead across it, and each of those is a walk to another drawer.

**First count again.** With 4 bytes per edge, a billion edges are 4 GB, plus the offsets. Many graphs that sound large fit into one computer, and that's the first thing to check.

**One computer with a disk.** GraphChi (2012) cuts the vertices into intervals. A **shard** holds all edges that point into one interval, sorted by where they start. To work on an interval it loads that shard whole, and from each other shard only the piece with the interval's outgoing edges. Because of the sorting, that piece is contiguous and slides forward from interval to interval. So P shards need about P long reads per interval instead of millions of short ones. On a Mac mini with 8 GB of memory, five rounds of PageRank over 1.5 billion Twitter edges took 790 s. The paper sets this beside a published 486.6 s for Spark on 50 machines [[6]](#r6).

**Many servers.** Then the cut costs messages.

![Two ways to put a star with six neighbors on two servers. Left, the star lies on server A and three edges lead to B. Right, each server has a copy of the star with its own three edges, and only the two copies talk](./figures/cuts.svg)

*Figure 12: On the left the messages grow with the star's edges, on the right with the number of its copies. For an ordinary vertex with three neighbors the difference is small.*

- **Edge cut**: each vertex lives on one server with all its edges. Easy to find, but in the Twitter graph 1 % of the vertices touch nearly half of all edges [[5]](#r5). The server with the most famous account has far more work than the others.
- **Vertex cut**: each edge lives on one server, and a vertex has copies wherever its edges are. PowerGraph (2012) does this for graphs with such stars. The price: the copies have to be brought to the same value after each round.
- **The star hurts single questions too.** Facebook's store for its social graph, TAO, answers at most about 6,000 edges per question and doesn't keep longer rows whole in its cache. So "is there an edge from this star to me?" always went to the database when the answer was no. One of its cures needs only the reverse graph: look which end has fewer edges, and ask from there [[7]](#r7). That's the design described in a paper, not a failure: a search for a public outage report that names a vertex with too many edges as its cause found none.

Sources: [[5]](#r5)[[6]](#r6)[[7]](#r7)

<a id="rp-19"></a>
## `RP-19` Graphs in Real Programs
<!-- Compress & Change |  | What five programs chose, bytes per edge in Python and Java, and Git's own file -->
Ozan chose by what he's asked. So did the authors of these programs, and their source code shows it.

| Program | Layout | What it's made for |
|---|---|---|
| NetworkX 3.7 (Python) | a dict of dicts of dicts: vertex, neighbor, attributes. A directed graph keeps the predecessors in a second one and shares the attributes [[11]](#r11)[[12]](#r12) | easy change, any object as a vertex |
| SciPy 1.18.1, `csr_array` | the strip: `indptr`, `indices`, and `data` for weights. Its manual calls a change of the structure "expensive" [[9]](#r9) | arithmetic on whole rows |
| GAP Benchmark Suite 1.5 (C++) | the strip, forward and reverse. In place of offsets it keeps n + 1 pointers of 8 bytes [[8]](#r8) | measuring algorithms |
| Cassovary at Twitter (Scala) | large shared arrays, and for each vertex its start and length [[1]](#r1) | random walks in memory |
| Git, file `commit-graph` | two parents inside each vertex, a small strip for the rest [[13]](#r13) | history, which only grows |

What convenience costs, with 100,000 vertices and 1,600,000 edges. The first line rebuilds NetworkX's layout with plain dicts, for one direction and without attributes:

```text
$ python3 mem.py
dict of dict of dict    142.1 bytes per edge
dict of sets            107.1 bytes per edge
list of lists            45.4 bytes per edge
two arrays                4.3 bytes per edge
```

```text
$ python3 mem.py java
HashMap<Integer, List<Integer>>   25   bytes per edge
int[][]                            5.4 bytes per edge
two int[]                          4.2 bytes per edge
```

In Python and Java a number inside a list or map is an object of its own, with a header and a pointer to it. That's most of the difference. The arrays hold bare numbers.

**A real graph file.** In Git each commit names its parents, so a history is a graph. The program makes six commits, lets Git write its graph file, and reads it. B, C and D follow A, E joins two of them, F joins three:

```text
$ python3 commitgraph.py
1492 bytes, starts with 43 47 50 48 01 01 05 00 = CGPH, chunks OIDF OIDL CDAT GDA2 EDGE
  0  E  00 00 00 03  00 00 00 04   parents: 3 (B), 4 (C)
  1  D  00 00 00 02  70 00 00 00   parents: 2 (A)
  2  A  70 00 00 00  70 00 00 00   parents: none
  3  B  00 00 00 02  70 00 00 00   parents: 2 (A)
  4  C  00 00 00 02  70 00 00 00   parents: 2 (A)
  5  F  00 00 00 00  80 00 00 00   parents: 0 (E), 4 (C), 1 (D)
EDGE 00 00 00 04 80 00 00 01
```

- **Each vertex has two places of 4 bytes for its parents**, because nearly every commit has one parent and a merge has two. `70 00 00 00` means "none".
- **F has three.** The first bit of its second number is 1 (`80`), and the rest, 0, is a place in the list `EDGE`. There stand its second and third parent, 4 and 1. The last entry of a row has its first bit set too. So this strip needs no end offsets.
- **The ids are places in a sorted list** of commit names, which is why E is number 0. Git finds a name through `OIDF`, 256 running totals by first byte: an offsets array once more.

The commits themselves are explained in [Git Objects](../../../engineering-craft/git-internals/git-objects/README.md).

Sources: [[1]](#r1)[[8]](#r8)[[9]](#r9)[[11]](#r11)[[12]](#r12)[[13]](#r13)

<a id="rc-20"></a>
## `RC-20` Twitter Keeps the Graph on One Server
<!-- Real Cases | Three layouts that decided a project | How a team of three got billions of edges into the memory of one machine -->
**What it was about.** In 2010 Twitter had no "Who to follow", and a team of three engineers was to build it quickly. The usual way was a cluster with Hadoop. It fits badly, the authors write: a graph algorithm goes round after round, and each round would send the whole graph through the network again [[1]](#r1).

**What they did.** They assumed that the graph fits into the memory of one server. The first sum was for plain pairs: 8 bytes per edge, so 72 GB hold about 8 billion edges, with 8 GB left for everything else. They called the pairs "quite wasteful" and built the strip: large shared arrays of 4-byte numbers, and for each vertex a start and a length. In practice it took about 5 bytes per edge. One object per list would have paid a header for each of many small lists in Java's memory. The program is called Cassovary. The service went live in the summer of 2010, and every server held a complete copy.

![Bars for 20 billion edges: 160 GB as pairs, 100 GB as a strip. Two dashed lines show the servers with 72 and later 144 GB](./figures/twitter.svg)

*Figure 13: By August 2012 the graph had over 20 billion edges between active users. As pairs it wouldn't have fit into the larger server, as a strip it does. Calculated from the edges, the bytes per edge and the servers in [[1]](#r1).*

**What they gave up.** The graph can't change once it's loaded. A new one came about once a day, which is no use to somebody who joined an hour ago. So new users went to the front of the queue, and a second path for them also asked the live database. There was hardly room for weights ([`GU-09`](#gu-09)). At the end of the paper the team describes a new system on Hadoop that takes more than the list of followers into account.

**In the scene**: Ozan carries the whole strip in one drawer, copies the drawer for each helper, and types a new one every night.

Sources: [[1]](#r1)

<a id="rc-21"></a>
## `RC-21` The Web in Three Bits per Link
<!-- Real Cases |  | How WebGraph got a billion links into 3.08 bits each, and what that number leaves out -->
**What it was about.** A copy of the web from January 2001 had 118 million pages and a billion links. With 4 bytes per link that's 4 GB, and the authors' test computer had 512 MiB.

**What Boldi and Vigna saw** in real pages [[2]](#r2):

1. **Most links stay close.** Sort the pages by address, and pages of one site get neighboring numbers. The gaps become small ([`GC-16`](#gc-16)).
2. **Neighboring pages have similar lists**, because they share a menu. So a list can say "like the list 3 pages before, without the second entry", plus what's new.
3. **Many lists hold runs** such as 14, 15, 16, 17. A run is stored as its start and its length.

What's left is written in codes of a few bits, not of whole bytes. Together that took 3.08 bits per link, against 32 in a strip.

**What the number leaves out.** A list that refers to another, which refers to another, has to be followed to the end. In the graph with 3.08 bits such a chain was 120 lists long on average.

![Three lists. A is written in full, B refers to A, C refers to B. Read from front to back each list takes one step. A question for page C alone reads C, then B, then A](./figures/chain.svg)

*Figure 14: The same three lists, asked in two ways. Drawn after the method of [[2]](#r2), with invented pages.*

The chain is no problem for reading the graph from front to back, because the last few lists are still in memory. For one random page it is. Their table for a smaller graph, 18.5 million pages and 300 million links from `.uk`:

| Longest chain allowed | Graph | Front to back | Random page |
|---|---:|---:|---:|
| no limit | 79.0 MiB | 198 ns per link | 31,237 ns per link |
| 3 | 106.6 MiB | 206 ns | 611 ns |
| 1 | 122.9 MiB | 233 ns | 442 ns |

A limit of 3 costs a third more memory and makes the random page 51 times as quick (**calc**: 106.6 / 79.0 = 1.35, 31,237 / 611 = 51). And a random page needs the offsets as well: with 8 bytes for each page they take 141.3 MiB, more than the graph itself. So the framework can keep the offset of only every second or fourth page.

**The lesson.** "Bits per edge" means nothing without the question that the graph has to answer. **In the scene**: "same as the card of flat 6, but without the key of 5" saves ink until you stand before the 120th card.

Sources: [[2]](#r2)

<a id="rc-22"></a>
## `RC-22` Objects Fill Facebook's Servers
<!-- Real Cases |  | Why Giraph ran out of memory, and how byte arrays carried it to a trillion edges -->
**What people saw.** Facebook chose Apache Giraph to run graph algorithms over several hundred billion edges. Early Giraph couldn't load large graphs. Errors for lack of memory were "a serious issue", and Java's **garbage collection**, which looks for objects that nobody needs any more, took a large part of the computing time [[4]](#r4).

**The cause.** Every vertex number, value, edge and message was a Java object of its own. The authors put the overhead at up to 10 times the data.

**What was changed.** All edges of a vertex are now written into one array of bytes. Special cases can bring their own classes with plain numbers. And since then the memory of a job can be estimated before it starts: bytes per edge × edges × 1.5 for waste.

**What came of it.** With this and other changes, one round of PageRank over more than a trillion connections took less than 3 minutes on 200 machines. The paper calls the smaller memory "a big factor", not the only one: messages between machines and the way work is shared out changed as well.

The same effect in small stands in [`RP-19`](#rp-19): a Java map with lists takes 25 bytes per edge, two arrays 4.2. The arrays of bytes are per vertex, so this isn't one long strip. It's the array per vertex of [`GL-05`](#gl-05), and it can still be changed row by row.

**In the scene**: each key hung in its own box with a label, a form and a receipt. The boxes filled the house, not the keys.

Sources: [[4]](#r4)

# Build your own
The house in a grid, in cards and in a strip, with its reverse and with room for new keys. You need Python 3.9 or later and nothing else. Save each program under the name that stands in the command below it, step1.py to step4.py, all in one folder: each one uses the ones before it. Then run them there in this order.

<a id="by-23"></a>
## `BY-23` A Strip in Four Steps
<!-- Build Your Own | From pairs to a graph that changes | Grid and cards, two passes, the reverse, a new key -->
**Step 1: the pairs, the grid and the cards.** The keys stand in no particular order, as in a real file.

```python
"""Step 1: the same keys as pairs, as a grid and as cards."""
KEYS = [(3, 6), (0, 4), (7, 2), (2, 0), (6, 5), (3, 1),
        (1, 3), (4, 6), (0, 1), (2, 5), (6, 7), (3, 4)]    # (3, 6): in flat 3 hangs a key of flat 6
FLATS = 8

def grid(n, pairs):
    squares = [[0] * n for _ in range(n)]
    for u, v in pairs:
        squares[u][v] = 1
    return squares

def cards(n, pairs):
    rows = [[] for _ in range(n)]
    for u, v in pairs:
        rows[u].append(v)
    return rows

if __name__ == "__main__":
    for u, row in enumerate(grid(FLATS, KEYS)):
        print(u, "".join(".x"[square] for square in row), cards(FLATS, KEYS)[u])
    print("who has a key of flat 2?", [u for u in range(FLATS) if 2 in cards(FLATS, KEYS)[u]])
```

```text
$ python3 step1.py
0 .x..x... [4, 1]
1 ...x.... [3]
2 x....x.. [0, 5]
3 .x..x.x. [6, 1, 4]
4 ......x. [6]
5 ........ []
6 .....x.x [5, 7]
7 ..x..... [2]
who has a key of flat 2? [7]
```

To answer Leopoldine, the last line looks through all eight cards.

**Step 2: the strip.** Two passes, as in [`RW-12`](#rw-12). `array("i")` is an array of bare 4-byte numbers.

```python
"""Step 2: one strip and one small list, in two passes over the pairs."""
from array import array
from step1 import FLATS, KEYS

def strip(n, pairs):
    offsets = array("i", [0]) * (n + 1)
    for u, v in pairs:                                     # pass 1: count the keys of each flat
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError(f"({u}, {v}): flats go from 0 to {n - 1}")
        offsets[u + 1] += 1
    for u in range(n):                                     # running total: where does each flat begin?
        offsets[u + 1] += offsets[u]
    targets = array("i", [0]) * len(pairs)
    free = offsets[:]                                      # the next free line of each flat
    for u, v in pairs:                                     # pass 2: put each key in its line
        targets[free[u]] = v
        free[u] += 1
    return offsets, targets

def row(graph, u):
    offsets, targets = graph
    return list(targets[offsets[u]:offsets[u + 1]])

if __name__ == "__main__":
    house = strip(FLATS, KEYS)
    print("offsets", *house[0])
    print("targets", *house[1])
    print("flat 3 has the keys of", row(house, 3))
    print("flat 5 has the keys of", row(house, 5))
```

```text
$ python3 step2.py
offsets 0 2 3 5 8 9 9 11 12
targets 4 1 3 0 5 6 1 4 6 5 7 2
flat 3 has the keys of [6, 1, 4]
flat 5 has the keys of []
```

- Inside a row the keys keep the order of the pairs, so flat 3 has 6, 1, 4 here.
- The test for foreign numbers isn't decoration. Python takes `offsets[-1]` as the last place, so a pair with -1 would be counted for the wrong flat without a word.

**Step 3: the reverse graph.** No new idea, only the pairs turned round.

```python
"""Step 3: the reverse graph, from the same function."""
from step1 import FLATS, KEYS
from step2 import row, strip

def reverse(graph):
    offsets = graph[0]
    n = len(offsets) - 1
    return strip(n, [(v, u) for u in range(n) for v in row(graph, u)])

if __name__ == "__main__":
    back = reverse(strip(FLATS, KEYS))
    print("offsets", *back[0])
    print("holders", *back[1])
    print("who has a key of flat 2?", row(back, 2))
    twice = reverse(back)
    print("reversed twice, every row sorted:", *twice[1])
```

```text
$ python3 step3.py
offsets 0 1 3 4 5 7 9 11 12
holders 2 0 3 7 1 0 3 2 6 3 4 6
who has a key of flat 2? [7]
reversed twice, every row sorted: 1 4 3 0 5 1 4 6 6 5 7 2
```

Leopoldine's question now reads one row. And the last line shows a present: `reverse` hands out the pairs in the order of the flats, so after two turns every row is sorted.

**Step 4: a new key.** Once in the tight strip and once in a strip with one free line per flat.

```python
"""Step 4: one new key, in the tight strip and in a strip with room."""
from array import array
from step1 import FLATS, KEYS
from step2 import row, strip

def add_tight(graph, u, v):                                # returns how many numbers it moved or changed
    offsets, targets = graph
    at = offsets[u + 1]
    targets.insert(at, v)                                  # everything behind it moves down one line
    for w in range(u + 1, len(offsets)):
        offsets[w] += 1
    return (len(targets) - 1 - at) + (len(offsets) - 1 - u)

class Roomy:
    """Each flat has its own piece of the strip, with free lines at its end."""
    def __init__(self, graph, room=1):
        n = len(graph[0]) - 1
        self.start, self.used, self.size, self.targets = [], [], [], array("i")
        for u in range(n):
            keys = row(graph, u)
            self.start.append(len(self.targets))
            self.used.append(len(keys))
            self.size.append(len(keys) + room)
            self.targets.extend(keys + [-1] * room)        # -1: a free line

    def row(self, u):
        return list(self.targets[self.start[u]:self.start[u] + self.used[u]])

    def add(self, u, v):
        moved = 0
        if self.used[u] == self.size[u]:                   # full: move this row to the end, twice as large
            keys = self.row(u)
            self.start[u], self.size[u] = len(self.targets), 2 * self.size[u]
            self.targets.extend(keys + [-1] * (self.size[u] - len(keys)))
            moved = len(keys)
        self.targets[self.start[u] + self.used[u]] = v
        self.used[u] += 1
        return moved

if __name__ == "__main__":
    tight, roomy = strip(FLATS, KEYS), Roomy(strip(FLATS, KEYS))
    for u, v in [(0, 2), (0, 6)]:
        print(f"flat {u} gets a key of flat {v}: tight strip changes {add_tight(tight, u, v)} numbers, "
              f"strip with room moves {roomy.add(u, v)}")
    assert all(sorted(row(tight, u)) == sorted(roomy.row(u)) for u in range(FLATS))
    print("tight ", *tight[1])
    print("roomy ", *("." if t < 0 else t for t in roomy.targets))
```

```text
$ python3 step4.py
flat 0 gets a key of flat 2: tight strip changes 18 numbers, strip with room moves 0
flat 0 gets a key of flat 6: tight strip changes 18 numbers, strip with room moves 3
tight  4 1 2 6 3 0 5 6 1 4 6 5 7 2
roomy  4 1 2 3 . 0 5 . 6 1 4 . 6 . . 5 7 . 2 . 4 1 2 6 . .
```

- **The first new key** finds the free line of flat 0. In the tight strip 10 targets move and 8 offsets grow.
- **The second one** finds the row full. The whole row moves to the end and gets twice the room. Its old place at the beginning, 4 1 2, is a hole now that nobody reads.

<a id="by-24"></a>
## `BY-24` Three Ways to Break It
<!-- Build Your Own |  | A stranger, a missing end and a double key, each one as it happens in real programs -->
The three failures from [break.py](build/break.py):

```python
def stranger():                                            # flat 8 is new and appears in no pair
    n = max(max(pair) for pair in KEYS) + 1
    print("flats counted from the pairs:", n)
    try:
        print(row(strip(n, KEYS), 8))
    except IndexError as error:
        print("flat 8 has the keys of ... IndexError:", error)
    print("with the true number, 9:", row(strip(9, KEYS), 8))

def short():                                               # n offsets instead of n + 1, in one piece of memory
    offsets, targets = strip(FLATS, KEYS)
    for behind in (12, 0):                             # what happens to lie behind the short list
        memory = list(offsets[:FLATS]) + [behind]
        answers = [list(targets[memory[u]:memory[u + 1]]) for u in range(FLATS)]
        wrong = [u for u in range(FLATS) if answers[u] != row((offsets, targets), u)]
        print(f"behind the list lies {behind:>2}: flat 7 has the keys of {answers[7]}, wrong rows: {wrong}")

def twice():                                               # one key was written down twice
    house = strip(FLATS, KEYS + [(7, 2)])
    print("flat 7 has the keys of", row(house, 7), "and", house[0][8] - house[0][7], "keys")
```

**A vertex that appears in no pair.** Flat 8 has a new tenant without any key. Whoever counts the flats from the pairs doesn't know them:

```text
$ python3 break.py stranger
flats counted from the pairs: 8
flat 8 has the keys of ... IndexError: array index out of range
with the true number, 9: []
```

The number of vertices is a piece of data of its own. It has to come with the pairs.

**n offsets instead of n + 1.** This is a mistake that takes hours to find. Seven of eight rows are right. The last one reads its end from whatever lies behind the array:

```text
$ python3 break.py short
behind the list lies 12: flat 7 has the keys of [2], wrong rows: []
behind the list lies  0: flat 7 has the keys of [], wrong rows: [7]
```

If a 12 happens to lie there, everything is right, and every test passes. The program imitates it inside one list, because Python itself would stop. The languages C and C++ go on reading foreign memory. A test that asks for the **last** vertex, with something else behind the array, finds it. So does the check `offsets[n] == m`.

**The same key twice.** Pairs from two sources often repeat an edge:

```text
$ python3 break.py twice
flat 7 has the keys of [2, 2] and 2 keys
```

The strip keeps both, and the degree is wrong. A matrix wouldn't notice, because a bit can't be set twice. So the same input gives two different graphs in two layouts. Decide what a double edge means before you build. [Exercise 4](#by-25) removes them.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Four tasks from easy to hard, with answers that have run -->
**1.** In a school of 300 pupils each one names 40 friends. Matrix with one bit per square, or strip? How many bytes does each take?

<details><summary>Answer</summary>

The matrix takes 11,400 bytes and the strip 49,204 ([ex1.py](build/ex1.py)): 300 rows of 38 bytes, against 4 × 301 + 4 × 12,000. 40 of 300 is 13 %, far above one in 32.

</details>

**2.** Take a key away from the strip with room, without moving the rest of the row. What happens if the key isn't there?

<details><summary>Answer</summary>

```python
def remove(roomy, u, v):
    first, last = roomy.start[u], roomy.start[u] + roomy.used[u] - 1
    for at in range(first, last + 1):
        if roomy.targets[at] == v:
            roomy.targets[at], roomy.targets[last] = roomy.targets[last], -1   # the last key fills the hole
            roomy.used[u] -= 1
            return True
    return False                                           # there was no such key

```

```text
$ python3 ex2.py
before [6, 1, 4] | key of 6 taken away: True | after [4, 1]
once more: False | from flat 5, which has none: False
```

The last key of the row fills the hole. So the order in the row is lost, and a program that needs sorted rows has to move the rest after all.

</details>

**3.** "Is there an edge u → v?" shouldn't read the whole row. What does the strip need for that, and how many looks does a row with 1,000 neighbors take?

<details><summary>Answer</summary>

It needs sorted rows. Each look halves what's left, so 1,000 neighbors take at most 10 looks, because 2¹⁰ = 1,024.

```python
def has(graph, u, v):                                      # needs sorted rows
    offsets, targets = graph
    at = bisect_left(targets, v, offsets[u], offsets[u + 1])
    return at < offsets[u + 1] and targets[at] == v

```

```text
$ python3 ex3.py
12 of 64 questions say yes, the same as the pairs: True
```

</details>

**4.** Some pairs come twice or three times. Build a strip in which every edge stands once, without Python's `set`.

<details><summary>Answer</summary>

```python
def once(graph):
    offsets, targets = reverse(reverse(graph))             # sorted, so equal ones lie side by side
    new_offsets, new_targets = array("i", [0]), array("i")
    for u in range(len(offsets) - 1):
        for at in range(offsets[u], offsets[u + 1]):
            if at == offsets[u] or targets[at] != targets[at - 1]:
                new_targets.append(targets[at])
        new_offsets.append(len(new_targets))
    return new_offsets, new_targets

```

```text
$ python3 ex4.py
15 edges become 12 | flat 3: [6, 1, 4, 4, 4] -> [1, 4, 6]
```

After two turns equal edges lie side by side, and one walk along the strip is enough.

</details>

The page's other programs print its tables: `sizes.py`, `edges.py`, `payload.py`, `mem.py`, `commitgraph.py`, and for the measurements `layouts.py 4000 10000` and `measure.py visit` (or `order`, or `rows`). The last two need a C compiler, and as they stand a Mac.

# Reference
What people get wrong, words and sources.

<a id="rf-26"></a>
## `RF-26` Common Mistakes
<!-- Reference | To look things up | Seven sentences that sound right and aren't -->
| People say | What's true |
|---|---|
| "A matrix is always a waste" | It's the smallest layout as soon as more than about one in 32 of all possible edges exists, and for a few hundred vertices it hardly matters ([`GU-10`](#gu-10)) |
| "Adjacency list" as if it were one thing | As a chain of pieces one row took 12.1 times as long as in the strip. As an array per vertex the two are close ([`MA-13`](#ma-13)) |
| "The strip can't be changed" | It can. One edge costs about a millisecond in a graph of 16 million, and with room at the end of each row almost nothing ([`DG-17`](#dg-17)) |
| "Offsets need one number per vertex" | One more. Without the end of the last row, one vertex is wrong now and then ([`BY-24`](#by-24)) |
| "The compressed graph takes 3 bits per link" | If it's read from front to back. For questions about random pages the chains have to be short, and then WebGraph's smaller example took a third more memory, plus the offsets ([`RC-21`](#rc-21)) |
| "An undirected edge is one entry" | Two in lists and strips, one for each end ([`GU-08`](#gu-08)) |
| "A graph this large needs a cluster" | Multiply first: edges × 4 bytes. Twenty billion edges are 80 GB of ids, and took about 100 GB at Twitter ([`RC-20`](#rc-20)) |

<a id="rf-27"></a>
## `RF-27` Glossary
<!-- Reference |  | Eleven words that Level 1 doesn't explain, each in one sentence -->
The nine words of the house stand in [`ID-03`](#id-03).

| Word | Meaning |
|---|---|
| Compressed sparse rows (CSR) | the graph in two arrays, offsets and targets |
| Degree, in-degree | how many edges leave a vertex, how many point to it |
| Dense, sparse | with a large share of all possible edges, or with a small one |
| Directed, undirected | an edge has one direction, or holds both ways |
| Edge cut, vertex cut | splitting a graph so that edges lead across servers, or so that vertices have copies |
| Edge list | the pairs, one after the other |
| Gap encoding | storing the distance to the previous neighbor instead of its number |
| Line, miss | what memory delivers at once, and a read that has to go to main memory |
| Path, cycle | a way along the edges, and one that ends where it began |
| Shard | one piece of a graph or table that was cut up |
| Weight | a number that belongs to an edge |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
`read`: opened, and the fact is in its text. Everything marked **calc** or shown as output was computed on this page.

| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Gupta, Goel, Lin, Sharma, Wang, Zadeh, "WTF: The Who to Follow Service at Twitter", WWW 2013 [link](https://stanford.edu/~rezab/papers/wtf_overview.pdf) | `read` |
| <a id="r2"></a>2 | Boldi, Vigna, "The WebGraph Framework I: Compression Techniques", WWW 2004, tables of bits per link and access times [link](https://vigna.di.unimi.it/ftp/papers/WebGraphI.pdf) | `read` |
| <a id="r3"></a>3 | McSherry, Isard, Murray, "Scalability! But at what COST?", HotOS 2015, tables 1 and 4 [link](https://www.usenix.org/system/files/conference/hotos15/hotos15-paper-mcsherry.pdf) | `read` |
| <a id="r4"></a>4 | Ching, Edunov, Kabiljo, Logothetis, Muthukrishnan, "One Trillion Edges: Graph Processing at Facebook-Scale", VLDB 2015 [link](http://www.vldb.org/pvldb/vol8/p1804-ching.pdf) | `read` |
| <a id="r5"></a>5 | Gonzalez, Low, Gu, Bickson, Guestrin, "PowerGraph: Distributed Graph-Parallel Computation on Natural Graphs", OSDI 2012 [link](https://www.usenix.org/system/files/conference/osdi12/osdi12-final-167.pdf) | `read` |
| <a id="r6"></a>6 | Kyrola, Blelloch, Guestrin, "GraphChi: Large-Scale Graph Computation on Just a PC", OSDI 2012 [link](https://www.usenix.org/system/files/conference/osdi12/osdi12-final-126.pdf) | `read` |
| <a id="r7"></a>7 | Bronson et al., "TAO: Facebook's Distributed Data Store for the Social Graph", USENIX ATC 2013, sections 3 and 5.4 [link](https://www.usenix.org/system/files/conference/atc13/atc13-bronson.pdf) | `read` |
| <a id="r8"></a>8 | GAP Benchmark Suite 1.5, src/graph.h [link](https://raw.githubusercontent.com/sbeamer/gapbs/v1.5/src/graph.h) | `read` |
| <a id="r9"></a>9 | SciPy 1.18.1, scipy/sparse/_csr.py, documentation of csr_array [link](https://raw.githubusercontent.com/scipy/scipy/v1.18.1/scipy/sparse/_csr.py) | `read` |
| <a id="r10"></a>10 | SciPy 1.18.1, scipy/sparse/_sputils.py, get_index_dtype [link](https://raw.githubusercontent.com/scipy/scipy/v1.18.1/scipy/sparse/_sputils.py) | `read` |
| <a id="r11"></a>11 | NetworkX 3.7, networkx/classes/graph.py [link](https://raw.githubusercontent.com/networkx/networkx/networkx-3.7/networkx/classes/graph.py) | `read` |
| <a id="r12"></a>12 | NetworkX 3.7, networkx/classes/digraph.py, add_edge [link](https://raw.githubusercontent.com/networkx/networkx/networkx-3.7/networkx/classes/digraph.py) | `read` |
| <a id="r13"></a>13 | Git 2.98.0, gitformat-commit-graph [link](https://raw.githubusercontent.com/git/git/v2.98.0/Documentation/gitformat-commit-graph.adoc) | `read` |
