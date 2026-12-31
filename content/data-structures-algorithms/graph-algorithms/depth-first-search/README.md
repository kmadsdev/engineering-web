<!-- HP-04.48 | deep | M -->
# Depth-First Search (DFS)
`HP-04.48` [Data Structures & Algorithms](../../README.md) › Algorithms › Graph Algorithms · about 61 minutes

Take the first way that's new, always go deeper, and turn back only when there's nothing new. Mark a place when you come and again when you leave it for good. Out of these two marks a program reads whether parts of a system wait for each other in a circle, what lies behind what, and which single connection holds a network together. After this page you can explain the two strokes of chalk at dinner, write the walk in three ways, and say which short version of it is wrong.

**Needs**: [Graph Representations](../../graphs/graph-representations/README.md), [Recursion](../../algorithm-paradigms/recursion/README.md). **Leads to**: [Topological Sort](../topological-sort/README.md), [Strongly Connected Components (Tarjan)](../strongly-connected-components/README.md), [Backtracking](../../algorithm-paradigms/backtracking/README.md), [Tracing Garbage Collection](../../../languages-compilers/runtime-memory/tracing-garbage-collection/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 12 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Cave with Circles</a></td><td>Why a rule that worked in one cave never ends in another</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Strokes of Chalk</a></td><td>How two strokes and a rope tell "new", "finished" and "we're walking in a circle" apart</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Fourteen Numbers and a Loose Rock</a></td><td>What Vikram can read from his notes at home, without seeing the cave</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Chalk to Colors</a></td><td>The same walk inside a computer, its words, and where you've met it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- The Walk -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Walk</h3>
    <h8>Marks, times, kinds of edges</h8></td>
    <td nowrap><code>DW-05</code></td><td><a href="#dw-05">Three Colors</a></td><td>The whole walk in ten lines, and what it costs</td></tr>
    <tr><td nowrap><code>DW-06</code></td><td><a href="#dw-06">Discovery & Finish Times</a></td><td>One comparison of four numbers instead of a second search</td></tr>
    <tr><td nowrap><code>DW-07</code></td><td><a href="#dw-07">Tree, Back, Forward & Cross Edges</a></td><td>Four kinds of edges, told apart by one color and two numbers</td></tr>
    <tr><td nowrap><code>DW-08</code></td><td><a href="#dw-08">Cycle Detection</a></td><td>Why one mark gives false alarms, and the rope alone takes forever</td></tr>
    <!-- Both Ways -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Both Ways</h3>
    <h8>Passages instead of arrows</h8></td>
    <td nowrap><code>UG-09</code></td><td><a href="#ug-09">Cycles in Undirected Graphs</a></td><td>Leave out the passage you came through, not the chamber you came from</td></tr>
    <tr><td nowrap><code>UG-10</code></td><td><a href="#ug-10">Bridges & Articulation Points</a></td><td>One more number per vertex finds the cable whose loss splits a network</td></tr>
    <!-- In Practice -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>In Practice</h3>
    <h8>Writing it and choosing it</h8></td>
    <td nowrap><code>CH-11</code></td><td><a href="#ch-11">Your Own Stack</a></td><td>The same walk without recursion, with the same numbers</td></tr>
    <tr><td nowrap><code>CH-12</code></td><td><a href="#ch-12">Depth-First or Breadth-First</a></td><td>Both reach the same vertices. The question decides which order helps</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- Real Walks -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Walks</h3>
    <h8>The shop with a clock, and three programs that walk</h8></td>
    <td nowrap><code>SM-13</code></td><td><a href="#sm-13">Seven Imports in Slow Motion</a></td><td>Color, rope and number at every step, until the import that closes the circle</td></tr>
    <tr><td nowrap><code>IM-14</code></td><td><a href="#im-14">Python's Import & Other Walks</a></td><td>Python itself colors your modules while it loads them, and here you can watch it</td></tr>
    <!-- The Walk's State -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Walk's State</h3>
    <h8>Bits, bytes and the order</h8></td>
    <td nowrap><code>WS-15</code></td><td><a href="#ws-15">State per Vertex</a></td><td>What the walk has to remember, byte by byte, at the moment of the circle</td></tr>
    <tr><td nowrap><code>WS-16</code></td><td><a href="#ws-16">Pushing All Neighbors</a></td><td>The short version with a pile, and the smallest graph on which it's no depth-first search</td></tr>
    <!-- The Length of the Rope -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Length of the Rope</h3>
    <h8>How much waits, and what to do about it</h8></td>
    <td nowrap><code>RL-17</code></td><td><a href="#rl-17">The Rope's Length by Shape</a></td><td>The walk that's known for its small memory can keep the whole graph waiting</td></tr>
    <tr><td nowrap><code>RL-18</code></td><td><a href="#rl-18">Walks Without a Rope</a></td><td>A telegraph engineer's marks, turned pointers, and a collector whose rope is too short</td></tr>
    <tr><td nowrap><code>RL-19</code></td><td><a href="#rl-19">When the Order Is in the Way</a></td><td>Why a walk that's a little less strict is faster, and hard to share among processors</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two walks in the Linux kernel</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Sockets inside Sockets, Linux 2024 to 2026</a></td><td>A circle that nobody can reach, the walk that finds it, and the number that was left wrong</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">epoll Forgets a Depth, Linux 2025</a></td><td>How a limit of four let a chain of about 500 through</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Type it, run it</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">The Walk in Four Steps</a></td><td>Two strokes, the circle, your own rope, the dangerous passages</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It</a></td><td>A chain of a million, and every small graph there is</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Four tasks from easy to hard, with answers that have run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Eight sentences that sound right, and what's true</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>The words of this page that the table of Level 1 doesn't have</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A cave whose passages meet again, a piece of chalk and a rope. No computer needed.

<a id="id-01"></a>
## `ID-01` A Cave with Circles
<!-- The Idea | A scene | Why a rule that worked in one cave never ends in another -->
Sunna, Vikram and Bjarne have explored a cave before, with 31 chambers ([Binary Trees & Traversals](../../trees/binary-trees-traversals/README.md) tells it). Their rule was simple: take the first passage, do everything that's behind it, come back, take the next one. It worked because no two passages of that cave ever met again.

This year they stand in another cave. It's flat, so nobody needs a rope to climb, and the rope stays in the car.

![A narrow cave between brown and white rock. In the middle it goes on as a dark gap](./figures/cave.jpg)

*Figure 1: Nothing in this picture says whether you've stood here before. A passage in Wind Cave, South Dakota. Photo: James St. John, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Cave_passage_%28Wind_Cave,_Black_Hills,_South_Dakota,_USA%29_6.jpg). Scaled down.*

They go in through the first chamber and always take the first passage that they didn't just come out of. Vikram draws each chamber on his map. Then Bjarne finds something on the ground.

![Three pictures. In the fourth chamber Bjarne eats his chocolate. In the sixth Sunna says that the cave is huge. In the seventh Bjarne finds his own chocolate paper](./figures/day-one.svg)

*Figure 2: The map has seven chambers, but they've only been in four. The last three are Bell, Cradle and Drum a second time.*

By chance the cave really has seven chambers. But three of them the club hasn't seen at all, and with this rule it never will: from Drum it goes to Bell, to Cradle, to Drum, for as long as the lamps burn.

![Seven chambers from above. Arch at the entrance leads to Bell, Cradle and Echo. Bell, Cradle and Drum are joined to each other, and so are Echo, Fern and Grotto](./figures/cave-map.svg)

*Figure 3: The whole cave, as nobody in it can see it. Nine passages join seven chambers, and some of them lead around in a circle.*

The old rule needs one more thing: a way to know a place when they come back to it.

<a id="id-02"></a>
## `ID-02` Two Strokes of Chalk
<!-- The Idea |  | How two strokes and a rope tell "new", "finished" and "we're walking in a circle" apart -->
The next day they bring chalk and the rope. Sunna ties the rope at the entrance and lets it run out behind her, with a knot in each chamber. And they make two strokes in every chamber:

- **the first stroke when they come in**, for the first time,
- **the second stroke when they leave it for good**, because no passage of it leads to anything new. Then they walk back along the rope and take it in up to the last chamber.

At the end of each passage they look at the wall. There are only three things that they can see:

| On the wall | It means | They |
|---|---|---|
| no stroke | new | go in and make the first stroke |
| one stroke | not finished, and their own rope lies here | have walked in a **circle**. They turn around |
| two strokes | finished, with everything behind it | turn around |

![Three pictures. Sunna makes the first stroke in Drum. Then they look into Bell, see one stroke and their own rope. Then Vikram makes the second stroke in Drum](./figures/day-two.svg)

*Figure 4: The same cave as yesterday. This time the circle is found the moment it closes, and nobody walks it twice.*

Why is one stroke always a sign of a circle? One stroke means that they came here and haven't left it for good. So the chamber is on the way from the entrance to where they stand, and the rope lies on that whole way. If they're now looking into it through another passage, then the rope and this passage together lead around. **The rope even shows the circle**: from the knot in Bell over Cradle to Drum, and through this passage back to Bell.

One passage is no sign of anything: the one through which they've just come in. It leads back, of course, to a chamber with one stroke. They leave it out.

Which passage is the first in a chamber doesn't matter. It only has to be the same one each time, or they'd forget which ones they've tried.

<a id="id-03"></a>
## `ID-03` Fourteen Numbers and a Loose Rock
<!-- The Idea |  | What Vikram can read from his notes at home, without seeing the cave -->
Vikram numbers the strokes. Seven chambers with two strokes each make fourteen numbers. Arch gets 1, Bell 2, Cradle 3, Drum 4. Drum is also finished first, so its second stroke is number 5. At the very end Arch gets number 14.

![Seven bars over the numbers 1 to 14. Arch covers everything. Below it lie Bell from 2 to 7 and Echo from 8 to 13, side by side. Cradle and Drum lie inside Bell, Fern and Grotto inside Echo](./figures/times.svg)

*Figure 5: Each bar begins at the first stroke and ends at the second. Two bars lie one inside the other, or apart. They never overlap only in part.*

At home he looks only at the numbers. Drum is 4 to 5, Bell is 2 to 7. Drum's bar lies inside Bell's, so they came to Drum **by way of Bell**, and Bell wasn't finished before Drum was. Bell is 2 to 7 and Echo is 8 to 13. These lie apart, so neither was reached by way of the other. He needs no map for that.

It can't be otherwise: whoever goes into Drum from inside Bell comes out of Drum before leaving Bell. It's like a phone call that you take in the middle of a dinner: first the call ends, then the dinner.

**Bjarne asks a harder question.** Some of the rock is loose. If one passage caves in, can that cut off chambers from the entrance?

![The cave with the passage from Arch to Echo broken. Echo, Fern and Grotto are colored](./figures/dangerous.svg)

*Figure 6: Of nine passages only one is dangerous. If any other one caves in, there's still a way around.*

Vikram can answer that too, if he has also written down which passages they looked into. Take a passage through which the rope once ran, say from Arch to Echo. Now look at everything that was reached behind it: Echo, Fern and Grotto, with the first strokes 8, 9 and 10. Does any other passage lead from there to a chamber with a **smaller** number than Echo's 8? There's one from Grotto, but it leads only to Echo itself. So nothing leads around, and the passage is dangerous.

Now the passage from Arch to Bell. Behind it lie Bell, Cradle and Drum, with 2, 3 and 4. From Cradle a passage leads to Arch, number 1. That's smaller than 2, so there's a way around.

<a id="id-04"></a>
## `ID-04` From Chalk to Colors
<!-- The Idea |  | The same walk inside a computer, its words, and where you've met it -->
A web shop is written in many files. One file calculates the shopping basket, one knows the catalog, one the discounts, one sends email. A file that needs another one says so at its top: it **imports** it. The computer has to open the imported file first, and that one may import others.

That's a cave. The files are the chambers and the imports are the passages. Now the basket needs the prices from the catalog, the catalog needs the percentage from the discounts, and the discounts need the total of the basket. None of the three can be finished first.

![Three files in a ring. basket needs the prices from catalog, catalog the percentage from discount, and discount the total from basket](./figures/ring.svg)

*Figure 7: All three are begun, and each waits for the next one. These are Bell, Cradle and Drum with one stroke each, and the red arrow is the look back from Drum into Bell.*

The computer has to notice that it's walking in a circle, and it does so the way the club does: it marks each file when it begins with it, and again when it's done.

| In the cave | In the computer | In one sentence |
|---|---|---|
| The cave | **Graph** | Places, and the connections between them. |
| A chamber, a passage | **Vertex**, **edge** | One place, and one connection between two places. |
| Always deeper, back only if nothing is new | **Depth-first search** | The walk of this page. "Search" is only its name: it visits everything that can be reached. |
| No stroke, one, two | **White**, **gray**, **black** | Not seen, begun, finished. |
| The rope with its knots | **Stack** | The list of the vertices that are begun, in order. The last one in is the first one out. |
| One stroke, and their own rope | **Back edge** | A connection to a vertex that's still gray. It closes a circle. |
| Around and back | **Cycle** | A way that ends where it began. |
| The numbers of the two strokes | **Discovery time**, **finish time** | When the walk came to a vertex, and when it left it for good. |
| The dangerous passage | **Bridge** | A connection without which part of the graph is cut off. |

**Where the picture stops being true.** Passages can be walked both ways. An import goes one way only. Say the club stands in a chamber and finds chalk at the end of a passage that it hasn't used yet. In the cave that always means a circle: they could go through this passage and return by the way they came. With imports, a **black** file means less: two files need the same third one. That's no circle, and it's perfectly fine.

![Left three chambers joined to each other: a circle. Right three files: email imports format and greeting, and greeting imports format. No circle](./figures/two-ways.svg)

*Figure 8: The same shape twice. With passages one can walk around it. With arrows nobody can, because no arrow leads out of format.*

The computer doesn't have to walk back either. It has the rope as a list in its memory and jumps to the last knot at once.

**Where you've met it.** When you install a program and it brings five others along, something has walked through what each of them needs. When a spreadsheet complains about a circular reference, a cell needs itself to be calculated, by way of other cells. And who solves a maze with one hand on the wall is going deeper and back too, only without a mark. That fails where the walls form an island.

**In one breath**: Always go deeper, turn back when nothing is new, and make one mark on coming and one on leaving. A place with one mark lies on your own way, so if you meet it again you've walked in a circle. The numbers of the marks tell you later what was reached through what. Together with the list of passages they also show where a single loose rock would cut somebody off.

How does a program write down the two strokes, what does it do about arrows that go one way, and what if the way is a million chambers long?

# Level 2: How it works
The shop has a file for everything now, and the walk is a short program. The words of this level:

- A **graph** has n **vertices** and m **edges**. It's **directed** if its edges are arrows, like imports, and **undirected** if they go both ways, like passages. The **neighbors** of u are the vertices to which an edge leads from u, in the order in which they're stored. That list is the **row** of u. [Graph Representations](../../graphs/graph-representations/README.md) shows how rows lie in memory.
- A **function** that calls itself is **recursive**. Each open call remembers where it stopped, and the computer keeps these notes on the **call stack** ([Recursion](../../algorithm-paradigms/recursion/README.md)).
- A **module** is a file with program text that others can import. A **circle** is what books call a cycle. The page uses both words.

![Seven modules and nine arrows, with their numbers. The arrow from discount to basket is a back edge, app to catalog a forward edge, greeting to format a cross edge](./figures/shop.svg)

*Figure 9: The shop. The letters are those of the cave: app is Arch, basket is Bell, and so on to greeting and Grotto. An arrow means "imports".*

One walk through it, beginning at `app`:

1. `app` gets its first mark. Its first import is `basket`: white, so go in.
2. `basket` leads to `catalog`, and `catalog` to `discount`. Four modules are gray now.
3. `discount` imports `basket`. That one is gray: a circle.
4. `discount` has no other import. It gets its second mark, then `catalog`, then `basket`.
5. Back in `app`, the next import is `catalog`: black, skip it. Then `email`: white, go in.
6. `email` leads to `format`, which imports nothing, and to `greeting`, which imports `format`: black, skip. The last marks go to `greeting`, `email` and `app`.

## Reference graphs
| Parameter | Value | Origin |
|---|---|---|
| The cave | 7 vertices, 9 undirected edges | set |
| The shop | 7 vertices, 9 directed edges: the passages of the cave, each with one direction | set |
| Time to find, read and run one module | 1 ms, imports not counted | set |
| Marks per vertex | 2, so 14 numbers for each of the two | calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="dw-05"></a>
## `DW-05` Three Colors
<!-- The Walk | Marks, times, kinds of edges | The whole walk in ten lines, and what it costs -->
Sunna's rule becomes a function that calls itself. The call stack is the rope: a chamber is on it from the moment its call begins until the call returns.

```python
def walk(graph, start):
    came, left = {}, {}                 # the numbers of the two strokes
    def visit(u):
        came[u] = len(came) + len(left) + 1
        for v in graph[u]:              # every passage, in a fixed order
            if v not in came:           # no stroke: new, go in
                visit(v)
        left[u] = len(came) + len(left) + 1
    visit(start)
    return came, left
```

- `u not in came` is **white**: no stroke. `u in came` and `not in left` is **gray**. In both is **black**.
- The function goes through the row of `u` from front to back. When it calls itself for `v`, its place in the row waits on the call stack.
- `visit(start)` reaches exactly the vertices to which a way leads from `start`. If a program wants all of them, it tries every vertex as a start and skips those that have a mark. The shop's `app` reaches everything, but a test module that nobody imports would be found only that way.

**What it costs.** Each vertex is entered once and left once. Each edge is looked at once from each vertex that has it in its row. For the shop that's 7 visits and 9 looks. For the cave it's 7 visits and 18 looks, because each passage stands in the rows of both its ends. In general the cost is O(n + m), which is read "of the order of n plus m" ([Big O](../../asymptotic-analysis/big-o-omega-theta/README.md)): it grows with the size of the graph and not with the number of ways through it, which can be astronomical. That holds because a mark is never wiped off: a vertex that has one isn't entered again. [DW-08](#dw-08) shows what happens to a program that forgets its marks on the way back. The second mark adds no speed. It tells a finished vertex from an open one.

A graph can also be stored as a **matrix**, a square table with a row and a column for every vertex and a 1 for each edge. Then each row has to be read whole, and the walk costs n × n looks however few edges there are.

<a id="dw-06"></a>
## `DW-06` Discovery & Finish Times
<!-- The Walk |  | One comparison of four numbers instead of a second search -->
One counter gives the first mark its number, and the second one too. The two numbers of a vertex are its **discovery time** and its **finish time**. They aren't clock times, only an order.

For any two vertices u and v, one of these holds, and never anything else:

| Times | It means |
|---|---|
| u comes first and v lies inside: `came[u] < came[v]` and `left[v] < left[u]` | v was reached through u. v is a **descendant** of u |
| v comes first and u lies inside | the same the other way around |
| one is left before the other one comes | neither was reached through the other **on this walk** |

"On this walk" matters. In the shop, 11 to 12 and 9 to 10 lie apart, although `greeting` does import `format`. The walk had been there already, by way of `email`. The times describe the way that the walk took, and that's a tree: each vertex except the start was entered through exactly one edge.

**What it's good for.** Ask a tree of a million folders "does B lie somewhere below A?", and you'd climb up from B step by step. With the two numbers it's one comparison, however deep the tree is. In a table with the columns `came` and `left`, everything below A is one range: `came` between A's two numbers. The price comes with changes: a new folder in the middle shifts all numbers behind it.

Sources: [[1]](#r1)[[21]](#r21)

<a id="dw-07"></a>
## `DW-07` Tree, Back, Forward & Cross Edges
<!-- The Walk |  | Four kinds of edges, told apart by one color and two numbers -->
At the moment when the walk stands in u and looks along an edge to v, the color of v says what kind of edge it is. The fourth kind needs one comparison more.

| Edge u → v | Color of v | Times | In the shop | What it proves |
|---|---|---|---|---|
| **Tree** | white | v inside u, and entered through this edge | six of them | v can be reached from the start |
| **Back** | gray | u inside v, or u = v | `discount` → `basket` | there's a cycle |
| **Forward** | black | v inside u | `app` → `catalog` | a second, shorter way down |
| **Cross** | black | v was left before u came | `greeting` → `format` | two ways meet |

Four facts carry most of what follows.

- **A directed graph has a cycle exactly if the walk finds a back edge.** One direction is clear: v is on the rope, so a way leads from v to u, and the edge closes it. The other direction says that no circle slips through. Take the one in the shop: `basket` → `catalog` → `discount` → `basket`. The walk comes to one of the three first, here to `basket`, and the other two are still white. `basket` gets its second mark only when everything new behind it is finished, so the walk goes through `catalog` and `discount` before that. When it stands in `discount`, `basket` is therefore still gray, and the look at it is the back edge. It's the same with every circle: the vertex that was reached first is still gray when the walk stands in the one before it.
- **Which edge is the back edge depends on the start.** From `catalog` the walk goes to `discount` and `basket`, and there `basket` → `catalog` is the back edge. The cycle is the same. So the report names an edge that closes the circle, and not the one that's to blame.
- **Without a circle, the order of the second marks is a loading order.** Each module is finished after everything that it imports. In the shop without the import in `discount`, that's `discount`, `catalog`, `basket`, `format`, `greeting`, `email`, `app`: whoever loads the files in this order always finds what the next one needs. Read backward, it's called a **topological order**, and with a back edge no such order exists. [Directed Acyclic Graphs](../../graphs/directed-acyclic-graphs/README.md) shows why.
- **An undirected graph has only tree and back edges.** If u could look at a finished v through a new passage, then v would have looked at u through the same passage before it was finished, and would have gone there. A black chamber on the other side always means: this passage has been looked at from its other end.

Sources: [[1]](#r1)[[21]](#r21)

<a id="dw-08"></a>
## `DW-08` Cycle Detection
<!-- The Walk |  | Why one mark gives false alarms, and the rope alone takes forever -->
A cycle check needs both marks. Many programs have only one, and it's a fault that can hide for years, because it gives the right answer for each small example with a real circle.

| What the program remembers | Black met again | Result |
|---|---|---|
| Everything seen, in one set | reported as a circle | **false alarms** wherever two ways meet |
| Only the rope: which vertices are open | visited again, with everything behind it | right, but it can take **2 to the power** of the number of forks |
| Both | skipped | right, and each edge once |

Here is the shop after somebody has taken the import out of `discount`. It has no circle any more:

```text
$ python3 visited.py
The repaired shop, which has no circle
  one mark reports:   app -> catalog, greeting -> format
  two marks report:   None
Chains of diamonds: visits with the rope alone, and with two marks
   1 diamonds:       5 against 4
   2 diamonds:      13 against 7
   5 diamonds:     125 against 16
  10 diamonds:   4,093 against 31
  16 diamonds: 262,141 against 49
```

- **One mark** complains about `app → catalog` and `greeting → format`, the forward edge and the cross edge. Nothing is wrong with them. Somebody could spend an afternoon looking for a circle that isn't there.
- **The rope alone** walks through `catalog` once for each way that leads to it. A diamond is a fork whose two ways meet again, and each diamond doubles the number of ways. The number of visits for k of them is 4 × 2ᵏ − 3 (**calc**): for k = 1 that's 5, because the lower corner is visited twice.

![Two curves over the number of diamonds. The visits with the rope alone grow to 262,141 at 16 diamonds, with two strokes they stay below 50](./figures/diamonds.svg)

*Figure 10: Sixteen forks one behind the other are 49 vertices. On this scale a straight line means that the visits double again and again. Counted by visited.py, computed between its rows.*

**Print the circle, not only "yes".** The rope has it already: everything from the gray vertex to the end, and the gray vertex once more. `basket -> catalog -> discount -> basket` tells a colleague what to look at. A walk that stops at its first back edge names **one** circle. After the repair, run it again, because there may be another. The groups in which everybody can reach everybody are called [strongly connected components](../strongly-connected-components/README.md).

<a id="ug-09"></a>
## `UG-09` Cycles in Undirected Graphs
<!-- Both Ways | Passages instead of arrows | Leave out the passage you came through, not the chamber you came from -->
In the cave every passage leads back. A program that calls each gray neighbor a circle finds one in every graph with a single edge. So it has to leave out the way by which it came. There are two ways to write that, and they differ:

| The program leaves out | One passage between two chambers | Two passages between the same two |
|---|---|---|
| the **chamber** that it came from | right | misses that the second one is a way back |
| the **passage** through which it came | right | right: in through one, back through the other |

Two connections between the same two places are nothing rare: two cables between two switches, two roads between two villages. So give each edge a number, store it in both rows, and compare numbers instead of names.

How much does the mistake matter? `small_graphs.py` tried all 11,894 undirected graphs with up to four chambers, with double passages and with passages that lead back into the same chamber.

- **Asking for circles**, the wrong version misses 176 of them if only gray counts. These are the graphs in which nothing but a double passage makes a circle. If every chamber with chalk counts, gray or black, the mistake heals itself: the second passage is seen from its other end, later.
- **Asking for bridges**, it calls a safe passage dangerous, in 4,244 graphs.

There's a way to know whether an undirected graph has a circle without looking for it: a graph without circles has exactly n − p edges, if p is the number of its separate pieces. The test uses that as its judge.

<a id="ug-10"></a>
## `UG-10` Bridges & Articulation Points
<!-- Both Ways |  | One more number per vertex finds the cable whose loss splits a network -->
Bjarne's question is asked by everybody who runs a network: which single line, if it's cut, leaves somebody without a connection? Trying them all means one walk per line. One walk is enough for all of them.

Each vertex gets one more number, called **low**: the smallest discovery time that can be reached from it or from anything below it in the tree, by taking **at most one** edge that isn't a tree edge.

![The cave with two numbers in each chamber. In Echo stand 8 and low 8, and the passage from Arch to Echo is marked as a bridge](./figures/low.svg)

*Figure 11: Bell's low is 1, because a passage leads from Cradle to Arch. Nothing below Echo leads higher than Echo itself.*

- On coming to u, `low[u]` begins with u's own number.
- At an edge to a vertex v with chalk (not the edge through which it came): `low[u]` = the smaller one of `low[u]` and `came[v]`.
- On coming back from a child v: `low[u]` = the smaller one of `low[u]` and `low[v]`.
- Then the test: if **`low[v] > came[u]`**, the edge from u to v is a **bridge**. Everything below v leads at best to v.

For Echo: 8 > 1, a bridge. For Bell: 1 > 1 is false. For Drum below Cradle: 2 > 3 is false, because of the passage from Drum to Bell. [BY-22](#by-22) has the program, and `small_graphs.py` compares it with one that takes out each edge and counts the pieces.

An **articulation point** is a vertex whose loss splits the rest. The test differs in one sign: u is one if a child v has `low[v] >= came[u]`, since a way that ends in u itself doesn't help when u is gone. The start has no way above it, so it counts only if it has two or more children in the tree. In the cave these are Arch and Echo. Exercise 4 finds them.

**What it doesn't say.** "No bridge" means: safe against the loss of **one** connection. Two cables in the same trench are two edges in the graph and one accident in the street.

Sources: [[1]](#r1)[[21]](#r21)

<a id="ch-11"></a>
## `CH-11` Your Own Stack
<!-- In Practice | Writing it and choosing it | The same walk without recursion, with the same numbers -->
If the graph is deep, the call stack is too small ([RL-17](#rl-17)). Then the rope becomes a list of the program's own. What has to be on it? For each open vertex, **which one it is and how far the walk has come in its row**. The call kept both without anybody noticing.

```python
def walk_rope(graph):
    came, left, clock = {}, {}, iter(range(1, 2 * len(graph) + 1))
    for start in graph:
        if start in came:
            continue
        came[start] = next(clock)
        rope = [(start, iter(graph[start]))]    # a vertex, and how far we are in its row
        while rope:
            u, row = rope[-1]                   # look at the last knot, don't untie it yet
            for v in row:                       # goes on where it stopped the last time
                if v not in came:
                    came[v] = next(clock)
                    rope.append((v, iter(graph[v])))
                    break
            else:                               # the row is at its end: leave
                left[u] = next(clock)
                rope.pop()
    return came, left
```

- `rope[-1]` **looks** at the last knot and leaves it there. The vertex is taken off only when its row is at its end. That moment is the second mark.
- `iter` is a finger on the row: it remembers where the walk stopped, and the `for` goes on from there. A program can also keep the number of the place. The finger never goes back, so each edge is looked at once.

The widespread short version is another one: take a vertex off the list, put **all** its new neighbors on it. It's fine for "what can be reached?". It has no moment at which a vertex is finished, so it can't give finish times or find circles without more work. And one form of it isn't a depth-first search at all: [WS-16](#ws-16).

<a id="ch-12"></a>
## `CH-12` Depth-First or Breadth-First
<!-- In Practice |  | Both reach the same vertices. The question decides which order helps -->
[Breadth-first search](../breadth-first-search/README.md) takes the vertices in the order of their distance: first all neighbors of the start, then all of their neighbors. It uses a **queue**, where the first one in is the first one out. It reaches the same vertices with the same number of looks.

| The question | Take | Because |
|---|---|---|
| Is there a circle in a directed graph? What must be ready first? | depth-first | needs "begun" and "finished" |
| What lies below what? Which edges are bridges? | depth-first | needs the nesting of the times |
| Fewest steps from here to there | breadth-first | depth-first finds **a** way, often a long one |
| What can be reached at all? | either | take the one whose waiting list stays short on your shape: [RL-17](#rl-17) |
| Any solution at the end of many decisions | depth-first | it's at an end after a few steps, and undoes only the last decision |
| A graph without an end | breadth-first, or depth-first with a limit | without a limit, depth-first can walk down one branch forever |

**Depth-first with a limit** can also find the shortest way: walk with limit 0, then 1, then 2, until the goal appears. This is **iterative deepening**. It repeats all the early work, and that costs less than it seems. If every place has 10 ways on, a walk to depth 6 visits 1 + 10 + 100 + ... + 1,000,000 = 1,111,111 places. All seven walks together visit 7 × 1 + 6 × 10 + 5 × 100 + ... + 1 × 1,000,000 = 1,234,567, which is 11 % more (**calc**). It loses where many ways lead to the same places, because a walk that remembers only its rope visits them once for each way, and where a level has hardly more places than the one before.

The two marks work on paper. What do they look like in the computer's memory, who uses them in real systems, and why does a walk with "a short rope" sometimes need one as long as the whole graph?

# Level 3: Under the hood
A million vertices instead of seven. The walk with a clock, the state in bytes, the ropes that get longer than anybody expects, and two faults in the [Linux kernel](../../../systems/linux-kernel/README.md) that were made of one forgotten number.

## Reference: shapes and machine
| Parameter | Value | Origin |
|---|---|---|
| Chain | 1,000,000 vertices, each leads to the next | set |
| Tree | 1,048,575 vertices in 20 levels, each leads to two | set, as in [Binary Trees](../../trees/binary-trees-traversals/README.md) |
| Grid | 1,000 × 1,000 crossings, each leads to its neighbors: right, down, left, up | set |
| Random graph | 1,000,000 vertices, 16,000,000 directed edges, both ends random | set, as in [Graph Representations](../../graphs/graph-representations/README.md) |
| Its two arrays, offsets and targets | 4,000,004 + 64,000,000 bytes = 68 MB | calc |
| LAB-MAC, for measured times | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns. clang 21 `-O2` | the computer used |

**Words of this level.** The **rows** of all vertices lie one behind the other in the array `targets`, and `offsets[u]` says where the row of u begins. A **ms** is a thousandth of a second, a **ns** a billionth. A **cache** is a small, fast memory next to the processor, and whatever isn't in it has to come from **main memory**, far away. **MiB** is 1,048,576 bytes, **KiB** 1,024.

<a id="sm-13"></a>
## `SM-13` Seven Imports in Slow Motion
<!-- Real Walks | The shop with a clock, and three programs that walk | Color, rope and number at every step, until the import that closes the circle -->
These are the events of the second day in the cave, with files instead of chambers. `discount` looks into `basket` as the club looked from Drum into Bell.

![Slow motion in twelve steps. The modules turn gray and later black and get their numbers, arrows appear, the rope grows to four entries. At 4 ms discount looks at basket and closes a circle](./figures/slow-motion.svg)

*Figure 12: One walk of 7 ms. A module turns gray with its first number and black with its second. The four fields at the bottom are the rope.*

```text
$ python3 slow.py
 ms  stroke                                                                           rope
  0   1  comes to app                                                                 app
  1   2  comes to basket                                                              app basket
  2   3  comes to catalog                                                             app basket catalog
  3   4  comes to discount                                                            app basket catalog discount
  4      discount -> basket is gray: circle basket > catalog > discount > basket      app basket catalog discount
  4   5  leaves discount                                                              app basket catalog
  4   6  leaves catalog                                                               app basket
  4   7  leaves basket                                                                app
  4      app -> catalog is black: skip                                                app
  4   8  comes to email                                                               app email
  5   9  comes to format                                                              app email format
  6  10  leaves format                                                                app email
  6  11  comes to greeting                                                            app email greeting
  7      greeting -> format is black: skip                                            app email greeting
  7  12  leaves greeting                                                              app email
  7  13  leaves email                                                                 app
  7  14  leaves app                                                                   -
```

- **0 to 3 ms**: four files are opened, and none can be finished. The rope is at its longest: 4 entries.
- **4 ms**: the text of `discount` has been read. It asks for `basket`, which has number 2 and no second one. The circle is the rope from `basket` on.
- **4 ms, a moment later**: numbers 5, 6 and 7 cost no time here, because closing opens no file. The skipped `catalog` costs none either. That's what black is worth.
- **7 ms**: seven files at 1 ms each. Every file was opened once, though `catalog`, `basket` and `format` are each imported twice.

A tool that only wants to say "there's a circle" stops at 4 ms. This one walks on, to give every module its two numbers.

<a id="im-14"></a>
## `IM-14` Python's Import & Other Walks
<!-- Real Walks |  | Python itself colors your modules while it loads them, and here you can watch it -->
When Python imports a module, it runs the file from top to bottom. If an `import` stands in it, that file is run first. So loading a program **is** a depth-first search, with the call stack as the rope. `circle.py` writes the shop as seven real files and starts it. (Two of them have a `_` at the end, because Python has its own `email`.)

```text
$ python3 circle.py
Python 3.15
discount begins: basket=gray catalog=gray discount=gray email_=white
  app.py       line 1: from basket import total
  basket.py    line 1: from catalog import price
  catalog.py   line 1: from discount import percent
  discount.py  line 6: from basket import total
ImportError: cannot import name 'total' from 'basket' (consider renaming 'basket.py' if it has the same name as a library you intended to import)
```

The four lines with file names are the rope: `app`, `basket`, `catalog`, `discount`. And the line above them shows the colors, at the moment when `discount` begins:

- **White**: the name isn't in `sys.modules`, Python's list of loaded modules.
- **Gray**: it's in the list, and an internal note on it, `_initializing`, is true.
- **Black**: it's in the list, and the note is false.

The manual gives the reason for the order: a module is entered in the list **before** its code runs, because it may import itself, directly or by way of others, and this "prevents unbounded recursion" [[2]](#r2). That's the first stroke of chalk.

**What Python does at a gray module** isn't what our program does. It doesn't report a circle. It hands out the half-finished module. Here `basket` has run only its first line, so there's no `total` in it yet, and **that** is the error. The message may mislead you. Python 3.15 suggests another name for `basket.py`, in case it hides a library of that name, and doesn't mention the circle. Python 3.9 writes for the same files: "cannot import name 'total' from partially initialized module 'basket' (most likely due to a circular import)". If the name had been defined above the import, nothing would have happened, and the circle would lie in wait for somebody who moves a line.

**A cure**: ask later. If `discount` imports `basket` inside the function that needs it, the import runs at the first call, when all modules are black:

```text
$ python3 circle.py later
Python 3.15
discount begins: basket=gray catalog=gray discount=gray email_=white
the shop is open, a hat costs 18
```

The circle is still in the design, but no longer in the loading. Python 3.15 has an own word for this, `lazy from basket import total`, which loads the module at the first use of the name [[3]](#r3). `circle.py lazy` tries it, if your Python is new enough, and opens the shop too: a hat costs 18.

The better cure is often to move what both need into a third module. "Ask later" fails if the function is already called while the modules load.

**Two more walks that you may have started today:**

- **Python's `graphlib`** puts tasks into an order. If that's impossible, it looks for a circle with a list of iterators, a set `seen`, and a dictionary that says where on the rope each open vertex lies. When the walk meets a vertex of the rope, it returns the rope from that place on [[4]](#r4). That's [BY-22](#by-22), step 3 and step 2 together.
- **PostgreSQL** looks for transactions that wait for each other in a circle, a **[deadlock](../../../low-level-design/concurrency-challenges/deadlock/README.md)**, once one has waited for a while. From the waiting process it follows "waits for". It keeps only **one** list, `visitedProcs`. If it meets a process of the list, there are two cases. It's the first one: a deadlock. Or it's another one, then it drops this way and goes on with the next process that's waited for. Nobody is ever taken off the list, so each process is looked into once [[5]](#r5). One mark is enough here because the question is smaller: not "is there any circle?" but "am I part of one?". That's only "can I be reached from myself?".

Sources: [[2]](#r2)[[3]](#r3)[[4]](#r4)[[5]](#r5)

<a id="ws-15"></a>
## `WS-15` State per Vertex
<!-- The Walk's State | Bits, bytes and the order | What the walk has to remember, byte by byte, at the moment of the circle -->
The graph itself is only read. Everything that changes fits into three small arrays. This is what they hold at 4 ms, when `discount` looks at `basket`:

```text
$ python3 bytes.py
offsets   0 3 4 5 6 8 8 9
targets   1 2 4 2 3 1 5 6 5
color     55 00
following 01000000 04000000 05000000 06000000 06000000 08000000 08000000
rope      00000000 01000000 02000000 03000000
large graph: color 250,000 bytes, following 4,000,000, rope at most 4,000,000, the graph itself 68,000,004
```

The modules have the numbers 0 to 6, in the order `app`, `basket`, `catalog`, `discount`, `email`, `format`, `greeting`.

| Array | Per vertex | Here |
|---|---|---|
| `color` | 2 bits: 00 white, 01 gray, 10 black | `55` is 01 01 01 01 in bits: vertices 0 to 3 are gray. `00`: the other three are white |
| `following` | 4 bytes: the place in `targets` that's read next | `01000000` is the number 1, with its lowest byte first. The row of `app` is places 0 to 2, and place 0 has been read |
| `rope` | 4 bytes, only for gray vertices | 0, 1, 2, 3 |

`basket` has `following` = 4, and its row ends before place 4 (`offsets[2]`). So it has nothing left to look at, and gets its second mark as soon as the walk comes back.

- **For the random graph** that's 250 kB of colors, 4 MB of places and at most 4 MB of rope, next to 68 MB of graph.
- **The colors cost little time here.** With one byte each they are 1 MB and fit into the cache of LAB-MAC. All 16 million looks, row after row and without a walk, took 13.2 ms. The whole walk took 244.2 ms. What costs time is starting a row: a million jumps into 68 MB, and [RL-19](#rl-19) shows why they can't overlap. Two bits per color save memory, and they save time only on a graph whose bytes don't fit into the cache.
- **Discovery times can replace the colors**: 0 is white. For gray against black one bit more is needed, or the finish time.

<a id="ws-16"></a>
## `WS-16` Pushing All Neighbors
<!-- The Walk's State |  | The short version with a pile, and the smallest graph on which it's no depth-first search -->
The version that most people write from memory has no row pointers. It takes a vertex from a pile and puts all its new neighbors on top. When does a vertex get its mark: when it's **taken** from the pile, or already when it's **put** there? Both reach the same vertices. Only one is a depth-first search.

![The graph with four vertices three times. Calls: A B C D. Marked when taken: A D B C. Marked when put: A D C B](./figures/pile.svg)

*Figure 13: The small numbers say who comes when. On the right the walk stands in D, D leads to B, and yet C comes first. No depth-first search does that.*

Follow the right one. A puts B, C and D on the pile and marks all three. D is on top and is taken. D leads to B, but B has its mark already and stays where it lies, **under** C. So C comes next.

| Version | Order | Finish times | Longest list on the random graph |
|---|---|---|---:|
| Calls, or your own rope with row pointers | first neighbor first | yes | 897,138 |
| Pile, marked when **taken** | a valid depth-first order, last neighbor first | no | 7,032,018, because a vertex can lie there many times |
| Pile, marked when **put** | not always depth-first | no | never more than n |

`small_graphs.py` compares the two piles with every order that a depth-first walk could give, on all directed graphs with up to four vertices. (With four, it leaves out edges from a vertex to itself, because they change no order.) Marked when taken, the order was always one of them. Marked when put, it wasn't in 128 graphs. All graphs with three vertices or fewer are fine, and the smallest one that isn't has the four edges of the figure.

**When is that a problem?** For "what can be reached?" never. For anything that reads structure from the order, always: a tree built this way can have edges that lead across, and the rules of [DW-07](#dw-07) no longer hold for it. If you want the pile **and** the order of the calls, mark when taken and put the neighbors on in reverse.

<a id="rl-17"></a>
## `RL-17` The Rope's Length by Shape
<!-- The Length of the Rope | How much waits, and what to do about it | The walk that's known for its small memory can keep the whole graph waiting -->
"Depth-first search needs little memory" is true for wide, shallow trees. The walk through the 31 chambers of the first cave needed five knots. On other shapes it's false.

```text
$ python3 rope.py count
shape    vertices      edges      calls   own rope       pile      queue
chain   1,000,000    999,999  1,000,000  1,000,000          1          1
tree    1,048,575  1,048,574         20         20         20    524,288
grid    1,000,000  3,996,000  1,000,000  1,000,000    998,002      1,000
random  1,000,000 16,000,000    897,138    897,138  7,032,018    764,194
one call takes 64 bytes of the stack here: 8 MiB hold 131,072 calls, 512 KiB 8,192
```

![Bars in percent of all vertices. Rope: chain 100, tree almost 0, grid 100, random 89.7. Queue: chain 0, tree 50, grid 0.1, random 76.4](./figures/rope.svg)

*Figure 14: Only on the tree is the rope the short one. A 0 stands for less than 0.05 %. Counted by rope.py.*

- **Chain**: the rope is the whole chain. The queue holds one vertex.
- **Tree**: 20 against 524,288. This is the case that made the rule famous.
- **Grid**: the walk goes right to the wall, down the whole wall, left along the bottom, one up, and then like a snake to and fro, row by row, back to the top. It never meets a dead end before it has been everywhere. All million crossings are gray at the end.
- **Random graph**: the walk goes back only when **all** neighbors of a vertex are marked. A vertex has 16 on average here, some have fewer. When half of the vertices are marked, the chance that all neighbors of the next one are marked is e⁻⁸, about 1 in 3,000 (**calc**). So the walk runs on until nearly everything is on the rope: 897,138 of 1,000,000. There's a proven formula for another kind, the undirected random graph with c neighbors on average [[20]](#r20). It should fit here too: the walk only cares about a look from the vertex that it reaches first to one that's still white, so the edge back makes no difference to it. For c as large as 16 it's nearly n × (1 − π² / 6c), which gives 897,192 (**calc**): the same, up to chance.
- **The pile** is short on chain and tree. On the random graph it holds seven times as many entries as there are vertices.

**What that does to recursion.** One call of this small C function takes 64 bytes of stack here. The usual 8 MiB of a main thread hold 131,072 calls, far fewer than three of the four shapes need. To run the recursive version at all, `walk.c` starts a thread with 1 GiB of stack. Python stops at about 1,000 calls, as [BY-23](#by-23) shows. [Recursion](../../algorithm-paradigms/recursion/README.md) has the limits of other languages.

So the question isn't how large the graph is, but **how long its longest way could be, and who decides that**. If strangers can send you the graph, use your own rope and give it a limit.

Sources: [[20]](#r20)

<a id="rl-18"></a>
## `RL-18` Walks Without a Rope
<!-- The Length of the Rope |  | A telegraph engineer's marks, turned pointers, and a collector whose rope is too short -->
The rope says how to get back. Can the marks do that too? A telegraph engineer named Trémaux had the answer before there were computers. Édouard Lucas printed it in 1882, in a book of mathematical games [[6]](#r6).

![A large maze of beech hedges in early spring, seen from above, with paths between them and a small statue in the middle](./figures/maze.jpg)

*Figure 15: From above one could find a way. Trémaux's rules are for somebody who stands between the hedges. Murray Star Maze at Scone Palace, Scotland. Photo: Роман Рябенко, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Murray_Star_Maze_in_spring.jpg). Scaled down.*

He marks the **paths** and not the crossings: one mark at the end of a path each time you go in or out there. At a new crossing, take any path. If you come to a known crossing by a **new** path, turn back. If you come to it by a path that you've walked **before**, take one without marks. If there's none, take one with a single mark. Nobody walks a path more than twice, and in the end you're back at the entrance [[6]](#r6). The path with a single mark is the rope: it's the one by which you first came. The price is a mark for each end of each path, instead of a list of the open crossings.

**Turned pointers.** Garbage collectors have the same wish. They walk through all objects that a program can still reach, and they do it when memory is short, which is a bad moment for a long rope. Schorr and Waite published a trick in 1967 [[7]](#r7): on the way down, the pointer that was just followed is turned around, so that it points back to where the walk came from. On the way back it's set right again. The rope lies in the objects themselves, and each object only needs a mark and the number of the pointer that's turned. It costs writes to every object, and nobody else can use the objects in the meantime.

**A rope that's too short.** The Boehm collector for C and C++ uses a normal stack that may overflow. Then it drops what doesn't fit, and remembers only **that** this has happened. The objects keep their mark. Later it searches the whole heap for marked objects that point to unmarked ones, and goes on from there. It repeats that until a round ends without an overflow, and tries to enlarge the stack each time [[8]](#r8). This works because the color of an object is stored with the object. Whoever loses the rope can find the gray ones again, slowly.

Sources: [[6]](#r6)[[7]](#r7)[[8]](#r8)

<a id="rl-19"></a>
## `RL-19` When the Order Is in the Way
<!-- The Length of the Rope |  | Why a walk that's a little less strict is faster, and hard to share among processors -->
On the random graph all versions look at the same 16 million edges. They don't take the same time.

```text
$ python3 rope.py time
ms       calls   own rope     pile    queue   queue that waits
chain     12.0      7.0      5.4      5.5      6.2
tree       4.4      6.4      3.6      2.2      3.9
grid      15.0      8.1     18.2      7.3     26.5
random   232.7    244.2    223.3     86.1    226.9
the looks of the random graph alone, row after row: 13.2 ms
```

![Five bars for the random graph. The queue is far shorter than calls, own rope and pile. The queue that waits is about as long as they are](./figures/walk-time.svg)

*Figure 16: The same looks in another order. Measured by rope.py on LAB-MAC, the fastest of 5 rounds in turns.*

The queue needs 86.1 ms, our own rope 244.2 ms. The reason is **who knows what when**. A queue knows the next hundred vertices long before it gets to them, so the processor can already fetch the rows of the next ones while it still waits for the row of this one. A depth-first walk learns the next vertex only from the row of this one, and so its journeys to main memory come one after the other. The last column tests that: the same queue, but the next vertex is kept secret until the row of this one and its colors have arrived. It needs 226.9 ms, and the advantage is gone.

The chain, the tree and the grid have far fewer edges, and neighboring vertices mostly have numbers close to each other here. So those walks take a fraction of the time, and which version wins differs from shape to shape.

- **A collector can give up a little order.** It asks only "reachable or not", so any order is right. Since version 4.14 the collector of the language OCaml doesn't follow a pointer at once. It asks memory for the object, puts the pointer into a ring of 256 places, and takes one that it asked for some steps ago. On a test with a heap of about 800 MB, a full collection went from about 1.8 to 0.5 seconds. On the few real programs tried, marking took a third to two thirds less time [[9]](#r9)[[10]](#r10). Such a walk is no longer strictly depth-first, and has no finish times to offer.
- **Many processors at once** make it harder still. Whether a vertex belongs to your part depends on whether an earlier part gets there first. Reif proved in 1985 that the exact order of the simple program is among the problems that resist sharing: **P-complete**, which means that a quick parallel way for this one would give a quick parallel way for everything that one processor can do in reasonable time [[11]](#r11)[[12]](#r12). Nobody has found one, and most researchers don't expect one. If any depth-first order will do, it can be shared: Aggarwal and Anderson showed in 1987 how to do it in very few rounds with random choices, for undirected graphs, but with far more work in all than the simple walk. A paper of 2023 keeps the work nearly as small as that of the simple walk, and needs about √n rounds, for undirected graphs `exp` [[12]](#r12).

So real systems first ask whether they need the order. For "reachable" they don't.

Sources: [[9]](#r9)[[10]](#r10)[[11]](#r11)[[12]](#r12)

<a id="rc-20"></a>
## `RC-20` Sockets inside Sockets, Linux 2024 to 2026
<!-- Real Cases | Two walks in the Linux kernel | A circle that nobody can reach, the walk that finds it, and the number that was left wrong -->
**The parts.** A **[socket](../../../networking/tcp/sockets-ports/README.md)** is one end of a line between two programs. A program holds it by a number, a [**file descriptor**](../../../operating-systems-virtualization/input-output/file-descriptors/README.md). Sockets between programs on the same computer have a special ability: a program can send a descriptor through them, and with it the right to use what it stands for. So a socket can be on its way through another socket. The kernel counts for each one how many places still hold it, and clears it away when the count falls to 0.

**The problem.** Somebody sends socket A through B, and B through A. Both are held twice now: by the program, and by the message on its way. Then the program closes both. The counts fall from 2 to 1 and stay there. Nobody can ever read the messages, and nobody can ever clear them away [[13]](#r13). It's a circle of two.

**What was changed.** The old collector locked the queue of each such socket on its rounds, and other places in the code needed tricks because of that, says the author of the new one [[13]](#r13). His series was accepted in March 2024 and is part of Linux 6.10 [[22]](#r22). Each socket on its way is a vertex, each descriptor an edge. A depth-first search finds the groups that hold each other, with a number like our `low` ([UG-10](#ug-10)). It's written "without recursion so that no one can abuse it" [[14]](#r14): programs without any rights build this graph, so they decide how long the rope gets. If every place that holds a member of the group lies inside the group, the group is dead.

**What broke later.** In September 2026 a repair was accepted for a mistake that the series had brought. After the walk, the kernel tells "same group" by the final low number. It assumed that all members have the same one. That isn't always so [[15]](#r15). Take three sockets, A ⇄ B ⇄ C:

![Three sockets twice. Left the low numbers are 1, 1 and 2, right 1, 1 and 1](./figures/sockets.svg)

*Figure 17: C took over B's number while it was still 2. Then B learned of A and became 1. Nobody told C.*

`lowpoint.py` is a model of it in Python, with the example of the repair's own text. If B looks at C first, the numbers end as 1, 1 and 2. If B looks at A first, or with the repair, all three are 1.

The group itself was found correctly every time. Only the test afterward was fooled: B was sent through C, and 2 isn't 1, so B seems to be held by a socket of another group, and all three stay in memory. Whether it happens **depends on the order in which B's two edges are looked at**. The repair gives all members the same number when the group is finished. On which systems it was noticed, and how much memory was lost there, isn't in the text of the repair.

**The rule.** A low number is only good for the comparison for which it was made, at the moment when the vertex is finished. Whoever wants to use it as the name of a group has to write the name in separately.

In the cave: Vikram looks up in his notes which chambers belong together. In one of them he had written down a number too early, and nobody had corrected it when the rope came back.

Sources: [[13]](#r13)[[14]](#r14)[[15]](#r15)

<a id="rc-21"></a>
## `RC-21` epoll Forgets a Depth, Linux 2025
<!-- Real Cases |  | How a limit of four let a chain of about 500 through -->
**The parts.** A server has thousands of connections and wants to sleep until one of them has news. In Linux it puts them into a list called an **epoll instance** and waits for the list. Such a list can also be put into another one, and that makes a graph. If something happens at the bottom, the news climbs up through all the lists, in functions that call each other. The kernel has a small stack, so there's a limit, `EP_MAX_NESTS`, which is 4 [[16]](#r16). And circles are forbidden.

**What was seen.** Whenever one list is put into another, a depth-first search checks both rules: no circle, not too deep. In July 2025 Jann Horn showed that the second one didn't hold. On Linux 6.15 he could make the kernel call itself at least roughly 500 levels deep, and wrote that he didn't know whether more was possible [[17]](#r17).

**What happened inside.** He names two reasons. The check looked only down from the list that's put in, not up at what already lay above it. And if several ways of different length led down, it counted only one of them, because it skipped lists that it had already visited. He traces that to an older change, "epoll: limit paths". When looking for circles, skipping them is right: black is black. For the depth it's wrong:

![A direct arrow from w to x and a longer way over y and z. Behind x follow a, b and c](./figures/epoll.svg)

*Figure 18: The list w is about to be put into another one. x was finished on the short way. When the long way arrives, "finished" is taken for "nothing to see here".*

`epoll.py` is a model in Python of the downward check, before and after, written after the source of 6.14 and 6.17 [[16]](#r16)[[18]](#r18):

```text
$ python3 epoll.py
w looks at x then y: longest chain below it 6, before: allowed, after: refused
w looks at y then x: longest chain below it 6, before: refused, after: refused
```

The same graph, and the old answer depends on the order of the row again. (The old limit wasn't exact either: without any second way it let 5 links pass below the list, 6 with the new one.)

**What was changed.** Each list now keeps a number when it's finished: how deep it goes below it. If the walk meets it again, it takes the number and adds it up. A second walk measures upward. Both numbers and the new link together must stay within 4 [[17]](#r17)[[18]](#r18). The change is in the source of Linux 6.17 [[18]](#r18). The fault has the number CVE-2025-38614 in the public list of security faults [[19]](#r19).

**The rule.** The second stroke means "nothing new behind here". If the question needs an **answer** from behind there, such as a depth, a size or a price, write it next to the stroke and read it each time. Exercise 3 is this fault in small.

In the cave: "Bell is finished" tells Sunna that she needn't go in. It doesn't tell her how long a rope somebody needs who comes by a longer way.

Sources: [[16]](#r16)[[17]](#r17)[[18]](#r18)[[19]](#r19)

# Build your own
From the two strokes of chalk to a tool that finds circles and weak connections, in four steps. Python 3.9 or later is enough. Put all files into one folder.

<a id="by-22"></a>
## `BY-22` The Walk in Four Steps
<!-- Build Your Own | Type it, run it | Two strokes, the circle, your own rope, the dangerous passages -->
**Step 1: two strokes.** The club's second day. The cave is a table from each chamber to its passages.

```python
# A walk through the cave, with one stroke of chalk on coming and one on leaving. python3 step1.py
CAVE = {
    "Arch":   ["Bell", "Cradle", "Echo"],
    "Bell":   ["Cradle", "Drum", "Arch"],
    "Cradle": ["Drum", "Arch", "Bell"],
    "Drum":   ["Bell", "Cradle"],
    "Echo":   ["Fern", "Grotto", "Arch"],
    "Fern":   ["Grotto", "Echo"],
    "Grotto": ["Echo", "Fern"],
}

def walk(graph, start):
    came, left = {}, {}                 # the numbers of the two strokes
    def visit(u):
        came[u] = len(came) + len(left) + 1
        for v in graph[u]:              # every passage, in a fixed order
            if v not in came:           # no stroke: new, go in
                visit(v)
        left[u] = len(came) + len(left) + 1
    visit(start)
    return came, left

if __name__ == "__main__":
    came, left = walk(CAVE, "Arch")
    for u in came:
        print(f"{u:7} came {came[u]:2}  left {left[u]:2}")
```

```text
$ python3 step1.py
Arch    came  1  left 14
Bell    came  2  left  7
Cradle  came  3  left  6
Drum    came  4  left  5
Echo    came  8  left 13
Fern    came  9  left 12
Grotto  came 10  left 11
```

These are Vikram's fourteen numbers. Try another order in a row: the numbers change, but the bars never overlap only in part.

**Step 2: the circle.** The shop, with arrows. New are the three colors, and the rope as a list, because the program wants to print it.

```python
# The import that closes a circle, found with three colors and printed. python3 step2.py
SHOP = {
    "app":      ["basket", "catalog", "email"],
    "basket":   ["catalog"],
    "catalog":  ["discount"],
    "discount": ["basket"],
    "email":    ["format", "greeting"],
    "format":   [],
    "greeting": ["format"],
}
WHITE, GRAY, BLACK = 0, 1, 2            # no stroke, one stroke, two strokes

def find_cycle(graph):
    color = dict.fromkeys(graph, WHITE)
    rope = []                           # the gray vertices, from the start to here
    def visit(u):
        color[u] = GRAY
        rope.append(u)
        for v in graph[u]:
            if color[v] == GRAY:        # our own rope lies there
                return rope[rope.index(v):] + [v]
            if color[v] == WHITE:
                cycle = visit(v)
                if cycle:
                    return cycle
        rope.pop()
        color[u] = BLACK
        return None
    for u in graph:                     # a walk from one start may miss some vertices
        if color[u] == WHITE:
            cycle = visit(u)
            if cycle:
                return cycle
    return None

if __name__ == "__main__":
    print("as it is:           ", " -> ".join(find_cycle(SHOP) or ["no circle"]))
    repaired = {**SHOP, "discount": []}
    print("without that import:", " -> ".join(find_cycle(repaired) or ["no circle"]))
```

```text
$ python3 step2.py
as it is:            basket -> catalog -> discount -> basket
without that import: no circle
```

`rope.index(v)` searches the rope, which happens only once, for the report. For the question whether v is on it, the color is enough. With the repaired shop, the function has gone through every module and found no gray one.

**Step 3: your own rope.** The file imports `walk` from step 1 and `SHOP` from step 2. Then comes `walk_rope`, as it stands in [CH-11](#ch-11), and this function for the pile:

```python
def push_all(graph, start, mark):
    order, pile = [], [start]
    seen = {start} if mark == "on the pile" else set()
    while pile:
        u = pile.pop()
        if mark == "when taken":
            if u in seen:
                continue                        # lay on the pile twice
            seen.add(u)
        order.append(u)
        for v in graph[u]:
            if v not in seen:
                pile.append(v)
                if mark == "on the pile":
                    seen.add(v)
    return order
```

The rest only prints: [step3.py](./build/step3.py).

```text
$ python3 step3.py
module    came left
app          1   14
basket       2    7
catalog      3    6
discount     4    5
email        8   13
format       9   10
greeting    11   12
own rope and calls give the same numbers: True
calls:                 app basket catalog discount email format greeting
pile, marked if taken: app email greeting format catalog discount basket
four vertices, A -> B C D and D -> B
calls:                 A B C D
pile, marked if taken: A D B C
pile, marked if put:   A D C B
```

The first table is that of Figure 9. The last three lines are Figure 13: only the last one isn't a depth-first order.

**Step 4: the dangerous passages.** Each passage has a number now, so that two passages between the same chambers aren't mixed up.

```python
# The passages that cut somebody off if they cave in. python3 step4.py
CAVE = ["Arch-Bell", "Arch-Cradle", "Arch-Echo", "Bell-Cradle", "Bell-Drum",
        "Cradle-Drum", "Echo-Fern", "Echo-Grotto", "Fern-Grotto"]

def bridges(passages):
    at = {}                             # chamber: its passages as (number, other end)
    for number, passage in enumerate(passages):
        a, b = passage.split("-")
        at.setdefault(a, []).append((number, b))
        at.setdefault(b, []).append((number, a))
    came, low, found = {}, {}, []
    clock = iter(range(1, 2 * len(at) + 1))     # the strokes of chalk, as in step1.py
    def visit(u, through):              # through: the passage by which we came in
        came[u] = low[u] = next(clock)
        for number, v in at[u]:
            if number == through:       # this passage, not this chamber
                continue
            if v in came:               # another way to a chamber that we know
                low[u] = min(low[u], came[v])
            else:
                visit(v, number)
                low[u] = min(low[u], low[v])
                if low[v] > came[u]:    # nothing behind v leads back to u or above
                    found.append(passages[number])
        next(clock)                     # the second stroke, on leaving
    for chamber in at:
        if chamber not in came:
            visit(chamber, None)
    return came, low, found

if __name__ == "__main__":
    came, low, found = bridges(CAVE)
    print("chamber  came  low")
    for u in came:
        print(f"{u:7} {came[u]:5} {low[u]:4}")
    print("dangerous:", *found)
    print("with a second passage between Arch and Echo:", *bridges(CAVE + ["Arch-Echo"])[2] or ["none"])
```

```text
$ python3 step4.py
chamber  came  low
Arch        1    1
Bell        2    1
Cradle      3    1
Drum        4    2
Echo        8    8
Fern        9    8
Grotto     10    8
dangerous: Arch-Echo
with a second passage between Arch and Echo: none
```

The last line is the attack on it: a second passage from Arch to Echo, and nothing is dangerous any more. Write `if v == parent` instead of `if number == through`, and the program would still call it a bridge.

<a id="by-23"></a>
## `BY-23` Break It
<!-- Build Your Own |  | A chain of a million, and every small graph there is -->
A chain of a million modules is one long way:

```python
# Break it: a chain of a million modules. python3 deep.py
from step1 import walk
from step3 import walk_rope

n = 1_000_000
chain = {i: [i + 1] for i in range(n - 1)}
chain[n - 1] = []
try:
    walk(chain, 0)
    print("calls: done")
except RecursionError as error:
    print("calls:    RecursionError,", str(error).split(" while")[0])
came, left = walk_rope(chain)
print(f"own rope: vertex 0 came {came[0]}, left {left[0]:,}. The last one came {came[n - 1]:,}, left {left[n - 1]:,}")
```

```text
$ python3 deep.py
calls:    RecursionError, maximum recursion depth exceeded
own rope: vertex 0 came 1, left 2,000,000. The last one came 1,000,000, left 1,000,001
```

Python gives up in time and says so. With a higher limit it could crash instead, without a message that your program can catch. The own rope doesn't care: the last vertex comes as number 1,000,000 and is the first to be finished.

**Test it.** Seven chambers prove little. `small_graphs.py` builds every directed graph with up to four vertices, and every undirected one with up to two passages between two chambers. It compares the walk with programs that are too slow for anything else, but too simple to be wrong: list all paths, take out each edge, try every order.

```text
$ python3 small_graphs.py
66,066 directed graphs with 1 to 4 vertices, 65,494 have a circle: walk, times and circles are right
marked when put on the pile: no depth-first order in 128 graphs, the smallest has 4 vertices and 4 edges: {0: [1, 2, 3], 1: [], 2: [], 3: [1]}
11,894 undirected graphs, with double passages and passages to themselves: bridges and circles are right
skipping the parent chamber: 176 circles missed if only gray counts, wrong bridges in 4,244 graphs
```

That's how the claims of this page about small graphs were found. It's also the best advice for your own version: a mistake in a graph program nearly always shows on four vertices, if you try all of them.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Four tasks from easy to hard, with answers that have run -->
**1. Behind.** Write a function that says from Vikram's list alone whether chamber b was reached by way of chamber a. What should it say if both are the same?

<details><summary>Answer</summary>

```python
# Exercise 1: does Vikram's list say whether one chamber lies behind another? python3 ex1.py
from step1 import CAVE, walk

came, left = walk(CAVE, "Arch")

def behind(a, b):                       # is b behind a, on the way that they took?
    return came[a] < came[b] and left[b] < left[a]

for a, b in [("Bell", "Drum"), ("Bell", "Fern"), ("Drum", "Bell"), ("Echo", "Grotto"), ("Bell", "Bell")]:
    print(f"{b} behind {a}: {behind(a, b)}")
```

```text
$ python3 ex1.py
Drum behind Bell: True
Fern behind Bell: False
Bell behind Drum: False
Grotto behind Echo: True
Bell behind Bell: False
```

"By way of" is strict here, so a chamber doesn't lie behind itself. With `<=` it would, and many programs want that. Decide it once and write it down.
</details>

**2. Four kinds.** Print the kind of each of the nine imports, using only the times.

<details><summary>Answer</summary>

```python
def kind(u, v, came, left, parent):
    if parent.get(v) == u:
        return "tree"
    if came[v] <= came[u] and left[u] <= left[v]:
        return "back"
    if came[u] < came[v] and left[v] < left[u]:
        return "forward"
    return "cross"
```

`parent` holds the vertex from which each one was entered. That's in the times too: of all that were open when v came, it's the one that came last. The whole file is [ex2.py](./build/ex2.py).

```text
$ python3 ex2.py
app       -> basket    tree
app       -> catalog   forward
app       -> email     tree
basket    -> catalog   tree
catalog   -> discount  tree
discount  -> basket    back
email     -> format    tree
email     -> greeting  tree
greeting  -> format    cross
```

Six tree edges and one of each other kind. An import that stands twice in the same row would be called "tree" both times: the times alone can't tell two edges between the same vertices apart.
</details>

**3. The longest chain.** For a shop without circles, print for each module how many imports lie one behind the other below it. Then find out why `admin` comes out as 0 if you skip finished modules.

<details><summary>Answer</summary>

```python
# Exercise 3: the longest chain of imports below each module, right and wrong. python3 ex3.py
from step2 import find_cycle

SHOP = {"app": ["email", "format"], "email": ["format"], "format": ["words"], "words": [], "admin": ["format"]}

def deepest(graph, remember):
    assert find_cycle(graph) is None    # a circle would have no longest chain
    depth = {}
    def visit(u):
        depth[u] = 0                    # stands here until u is finished
        for v in graph[u]:
            if v not in depth:
                visit(v)
                depth[u] = max(depth[u], depth[v] + 1)
            elif remember:              # finished before: its number still counts
                depth[u] = max(depth[u], depth[v] + 1)
        return depth[u]
    for u in graph:
        if u not in depth:
            visit(u)
    return depth

print("finished ones skipped:", deepest(SHOP, False))
print("number remembered:    ", deepest(SHOP, True))
```

```text
$ python3 ex3.py
finished ones skipped: {'app': 3, 'email': 2, 'format': 1, 'words': 0, 'admin': 0}
number remembered:     {'app': 3, 'email': 2, 'format': 1, 'words': 0, 'admin': 2}
```

When the walk comes to `admin`, `format` has been finished long ago. Skipping it is right for "visit everything once" and wrong for a depth. It's the fault of [RC-21](#rc-21). The other numbers are right by luck of the order.
</details>

**4. The dangerous chambers.** Not a passage caves in, but a whole chamber. Whose loss cuts somebody off? Check your answer by taking out each chamber.

<details><summary>Answer</summary>

```python
def cut_points(graph):                      # double passages change nothing here
    came, low, found = {}, {}, set()
    def visit(u, parent):
        came[u] = low[u] = len(came) + 1
        children = 0
        for v in graph[u]:
            if v == parent:
                continue
            if v in came:
                low[u] = min(low[u], came[v])
            else:
                children += 1
                visit(v, u)
                low[u] = min(low[u], low[v])
                if parent is not None and low[v] >= came[u]:
                    found.add(u)
        if parent is None and children > 1: # the start has nobody above it
            found.add(u)
    for u in graph:
        if u not in came:
            visit(u, None)
    return found
```

The whole file, [ex4.py](./build/ex4.py), also takes out each chamber and counts the pieces.

```text
$ python3 ex4.py
with one walk:          Arch Echo
by taking each one out: Arch Echo
```

The sign is `>=` now. For Echo and its child Fern the low number is Echo's own, and a way that ends in Echo is no help if Echo is gone. Arch is the start, and counts because two separate parts hang on it. Double passages don't matter for this question, so here it's enough to leave out the parent chamber.
</details>

The other programs of the page are `slow.py`, `circle.py`, `bytes.py`, `lowpoint.py`, `epoll.py`, `small_graphs.py`, and `rope.py`, which translates `walk.c` and needs a Mac with Apple's command line tools.

# Reference
To look things up: errors, words and sources.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | To look things up | Eight sentences that sound right, and what's true -->
| What people say | What's true |
|---|---|
| "A vertex that was seen before means a circle." | In a directed graph only a **gray** one does. A black one means that two ways meet ([DW-08](#dw-08)) |
| "In an undirected graph, just don't go back to the parent." | Don't go back through the same **edge**. Two edges to the parent are a circle, and none of them is a bridge ([UG-09](#ug-09)) |
| "Depth-first search needs less memory than breadth-first." | On wide, shallow trees. On a grid and on a random graph it kept 100 and 90 % of the vertices waiting ([RL-17](#rl-17)) |
| "Take a list as a stack, push all neighbors, and you have the recursion." | The order is another one, there are no finish times, and if the mark comes too early it isn't depth-first at all ([WS-16](#ws-16)) |
| "Depth-first search finds the shortest way." | It finds a way. The fewest steps come from breadth-first search ([CH-12](#ch-12)) |
| "No bridge, so the network is safe." | Safe against the loss of one connection, not of two ([UG-10](#ug-10)) |
| "Finished means that nobody needs to look there again." | True for "is there anything new?". If the question needs a number from there, it has to be kept ([RC-21](#rc-21)) |
| "The back edge is the faulty import." | It's the one that closed the circle on this walk. From another start it's another one ([DW-07](#dw-07)) |

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | The words of this page that the table of Level 1 doesn't have -->
| Word | Meaning |
|---|---|
| **Adjacency row** | The neighbors of one vertex, in a fixed order |
| **Articulation point** | A vertex whose loss splits the rest of its graph |
| **Cross edge, forward edge, tree edge** | The other three kinds of edges: [DW-07](#dw-07) |
| **Deadlock** | Several parties wait for each other in a circle, so nobody goes on |
| **Descendant** | A vertex that was reached through another one on this walk |
| **Iterative deepening** | Depth-first search with a limit that grows by one each time |
| **Low, lowlink** | The smallest discovery time that can be reached from a vertex or from below it by at most one edge that isn't a tree edge |
| **Prefetch** | Ask memory for something before it's needed |
| **Pre-order, post-order** | The order of the first marks, and the order of the second marks |
| **Queue** | A list from which the oldest entry is taken first |
| **P-complete** | As hard to share among processors as anything that one processor can do in reasonable time |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
`read`: opened, and the fact is in its text. `lit`: well-known literature, cited from knowledge. Everything marked **calc** or shown as output was computed on this page.

| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Tarjan, "Depth-First Search and Linear Graph Algorithms", SIAM Journal on Computing 1(2), 1972, pages 146-160 [link](https://doi.org/10.1137/0201010) | `lit` |
| <a id="r2"></a>2 | Python 3.14 documentation, "The import system" [link](https://docs.python.org/3.14/reference/import.html) | `read` |
| <a id="r3"></a>3 | PEP 810, "Explicit lazy imports", final, Python 3.15 [link](https://peps.python.org/pep-0810/) | `read` |
| <a id="r4"></a>4 | CPython 3.14.2, Lib/graphlib.py, `_find_cycle` [link](https://raw.githubusercontent.com/python/cpython/v3.14.2/Lib/graphlib.py) | `read` |
| <a id="r5"></a>5 | PostgreSQL 17.2, src/backend/storage/lmgr/deadlock.c, `FindLockCycleRecurse` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_2/src/backend/storage/lmgr/deadlock.c) | `read` |
| <a id="r6"></a>6 | Lucas, "Le jeu des labyrinthes", Récréations mathématiques, volume 1, 2nd edition, Paris 1882, pages 41-55, translated by Michael Behrend [link](https://www.cantab.net/users/michael.behrend/repubs/maze_maths/pages/lucas_ch3_en.html) | `read` |
| <a id="r7"></a>7 | Schorr, Waite, "An efficient machine-independent procedure for garbage collection in various list structures", Communications of the ACM 10(8), 1967, pages 501-506 [link](https://doi.org/10.1145/363534.363554) | `lit` |
| <a id="r8"></a>8 | Boehm-Demers-Weiser collector 8.2.8, doc/gcdescr.md [link](https://raw.githubusercontent.com/ivmai/bdwgc/v8.2.8/doc/gcdescr.md) | `read` |
| <a id="r9"></a>9 | Dolan, "Speed up GC by prefetching during marking", OCaml, change 10195 [link](https://api.github.com/repos/ocaml/ocaml/pulls/10195) | `read` |
| <a id="r10"></a>10 | OCaml 4.14, Changes [link](https://raw.githubusercontent.com/ocaml/ocaml/4.14/Changes) | `read` |
| <a id="r11"></a>11 | Reif, "Depth-first search is inherently sequential", Information Processing Letters 20(5), 1985 [link](https://doi.org/10.1016/0020-0190(85)90024-9) | `lit` |
| <a id="r12"></a>12 | "Nearly Work-Efficient Parallel DFS in Undirected Graphs", 2023, abstract [link](https://arxiv.org/abs/2304.09774) | `read` `exp` |
| <a id="r13"></a>13 | Iwashima, "af_unix: Rework GC", text of the series as merged into Linux on March 29, 2024 [link](https://api.github.com/repos/torvalds/linux/commits/da493dbb1f2a156a1b6d8d8a447f2c3affe43678) | `read` |
| <a id="r14"></a>14 | Iwashima, "af_unix: Iterate all vertices by DFS", Linux, March 2024 [link](https://api.github.com/repos/torvalds/linux/commits/6ba76fd2848e107594ea4f03b737230f74bc23ea) | `read` |
| <a id="r15"></a>15 | Iwashima, "af_unix: Unify scc_index when finalising SCC", Linux, September 2026 [link](https://api.github.com/repos/torvalds/linux/commits/4a4263dfeabad72f95e8ab6e15146861fa4144dd) | `read` |
| <a id="r16"></a>16 | Linux 6.14, fs/eventpoll.c [link](https://raw.githubusercontent.com/torvalds/linux/v6.14/fs/eventpoll.c) | `read` |
| <a id="r17"></a>17 | Horn, "eventpoll: Fix semi-unbounded recursion", Linux, July 2025 [link](https://api.github.com/repos/torvalds/linux/commits/f2e467a48287c868818085aa35389a224d226732) | `read` |
| <a id="r18"></a>18 | Linux 6.17, fs/eventpoll.c [link](https://raw.githubusercontent.com/torvalds/linux/v6.17/fs/eventpoll.c) | `read` |
| <a id="r19"></a>19 | CVE-2025-38614 [link](https://cveawg.mitre.org/api/cve/CVE-2025-38614) | `read` |
| <a id="r20"></a>20 | Enriquez, Faraud, Ménard, "Limiting shape of the Depth First Search tree in an Erdős-Rényi graph", 2017 [link](https://arxiv.org/abs/1704.00696) | `read` |
| <a id="r21"></a>21 | Erickson, "Algorithms", 2019, chapter 6, "Depth-First Search" [link](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf) | `read` |
| <a id="r22"></a>22 | Linux 6.10, net/unix/garbage.c [link](https://raw.githubusercontent.com/torvalds/linux/v6.10/net/unix/garbage.c) | `read` |
