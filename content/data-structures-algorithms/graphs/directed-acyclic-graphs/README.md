<!-- HP-04.28 | deep | M -->
# Directed Acyclic Graphs (DAGs)
`HP-04.28` [Data Structures & Algorithms](../../README.md) › Data Structures › Graphs · about 61 minutes

Some things have to be done before others. Write that down as arrows, and if the arrows never lead round in a circle, you can answer nearly everything: in which order to work, how fast it can get with more hands, and what has to be done again when something changes. Programs that build software stand on this kind of graph, and so do spreadsheets, data pipelines and Git, the notebook in which programmers keep every state of their files. After this page you can find the chain that sets the pace, explain why more machines stopped helping, read a merge in Git byte by byte, and build a small build tool in five steps.

**Needs**: [Graph Representations](../graph-representations/README.md). **Leads to**: [Topological Sort](../../graph-algorithms/topological-sort/README.md), [Dynamic Programming](../../algorithm-paradigms/dynamic-programming/README.md), [Strongly Connected Components (Tarjan)](../../graph-algorithms/strongly-connected-components/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Breakfast on the Tiles</a></td><td>How a few arrows replace a plan that has to be learned by heart</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Longest Chain</a></td><td>Why ten helpers are no faster than three</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Sour Milk, and Two Who Wait</a></td><td>What has to be made again, and how two good ideas stop the kitchen</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Tiles to Graphs</a></td><td>The same kitchen in a computer, its nine words, and where you met it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Order & Cycles -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Order & Cycles</h3>
    <h8>What the arrows allow</h8></td>
    <td nowrap><code>OR-05</code></td><td><a href="#or-05">No Cycle, So There's an Order</a></td><td>Why a graph without a cycle always has a first vertex, and the reverse</td></tr>
    <tr><td nowrap><code>OR-06</code></td><td><a href="#or-06">Partial & Total Order</a></td><td>Which steps may swap or run side by side, and which never may</td></tr>
    <tr><td nowrap><code>OR-07</code></td><td><a href="#or-07">Finding & Reporting Cycles</a></td><td>Where to look for a circle, what to print, and what four programs do</td></tr>
    <!-- Questions to a DAG -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Questions to a DAG</h3>
    <h8>One walk, one answer</h8></td>
    <td nowrap><code>QU-08</code></td><td><a href="#qu-08">Longest Path</a></td><td>How to find the chain that sets the pace, in one walk</td></tr>
    <tr><td nowrap><code>QU-09</code></td><td><a href="#qu-09">Impact Analysis</a></td><td>What has to be made again when one thing changes, and why it's often half the build</td></tr>
    <tr><td nowrap><code>QU-10</code></td><td><a href="#qu-10">One Walk, Many Answers</a></td><td>Counting paths without walking them, and nine questions with their price</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Work & Span -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Work & Span</h3>
    <h8>The speed limits</h8></td>
    <td nowrap><code>WS-11</code></td><td><a href="#ws-11">Two Cooks, Minute by Minute</a></td><td>Who takes which step at which minute, and why it's 18 and not 17</td></tr>
    <tr><td nowrap><code>WS-12</code></td><td><a href="#ws-12">Work, Span & Brent's Bound</a></td><td>Two numbers that say what more machines will bring, before you buy them</td></tr>
    <tr><td nowrap><code>WS-13</code></td><td><a href="#ws-13">Breaking Dependencies</a></td><td>Which edge to cut first, and why the win is smaller than the step that you removed</td></tr>
    <!-- Wrong Graphs -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Wrong Graphs</h3>
    <h8>What nobody drew</h8></td>
    <td nowrap><code>ML-14</code></td><td><a href="#ml-14">The Missing Arrow</a></td><td>Why a build works on a laptop and fails now and then on the server</td></tr>
    <!-- History & Reach -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>History & Reach</h3>
    <h8>What Git knows about its graph</h8></td>
    <td nowrap><code>HG-15</code></td><td><a href="#hg-15">Transitive Reduction</a></td><td>Which arrows say nothing new, and why there's only one smallest picture</td></tr>
    <tr><td nowrap><code>HG-16</code></td><td><a href="#hg-16">Generation Numbers</a></td><td>One number per commit that answers "no" without a search</td></tr>
    <tr><td nowrap><code>HG-17</code></td><td><a href="#hg-17">Merge Bases, Byte by Byte</a></td><td>What a merge looks like on disk, and what Git does when there are two best ancestors</td></tr>
    <!-- Failed Steps -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Failed Steps</h3>
    <h8>One in ten thousand</h8></td>
    <td nowrap><code>PF-18</code></td><td><a href="#pf-18">Failures & Retries</a></td><td>Why a run with 10,000 steps fails more often than not, and which retry helps</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three graphs and their price</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Builds Cut into Pieces</a></td><td>Each folder had its own small graph, and the program was wrong</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Google's Affected Tests</a></td><td>5.5 million tests reached by changes, and 63,000 that ever failed</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">The Safe That Needed Its Own Contents</a></td><td>A restart that waited for a card, which waited for the thing being restarted</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From tiles to a tool</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">A Build Tool in Five Steps</a></td><td>Order, circle, chain, cooks and a memory, and each step runs</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Leave Out an Arrow</a></td><td>The fault of the server with many cores, on purpose</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Four tasks from easy to hard, with answers that have run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">Common Mistakes</a></td><td>Eight sentences that sound right and aren't</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>Words that Level 1 doesn't explain, and four formulas</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A guesthouse on a Sunday morning, and arrows on the kitchen tiles. No computer needed.

<a id="id-01"></a>
## `ID-01` Breakfast on the Tiles
<!-- The Idea | A scene | How a few arrows replace a plan that has to be learned by heart -->
Apolline runs a small guesthouse, and on Sundays there's a big breakfast. For years she had the plan in her head. Now her nephew Dragan helps, and he can't see into her head. So she takes a felt pen and writes on the kitchen wall, one step on each tile: fetch the milk, stir the batter, fry the pancakes, wash last night's dishes, lay the table, stir the cocoa, press the juice, serve.

![A breakfast table for two at a window, with cups, red juice in two glasses, cutlery and a small lamp. Behind the window a garden and a river](./figures/breakfast-table.jpg)

*Figure 1: What the guests see is the last step. Everything that had to happen before it has happened in the kitchen. A breakfast at an inn on the Île d'Orléans in Canada. Photo: Wilfredo Rodríguez \(Wilfredor\), [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Breakfast_in_%C3%8Ele_d%27Orl%C3%A9ans_072.jpg). Scaled down.*

Then she draws arrows. No batter without milk, so an arrow leads from milk to batter. No pancakes without batter. The table needs clean plates, the cocoa needs milk and a clean pot. And serving waits for everything that goes on the table.

![Eight tiles with their minutes and nine arrows. Milk 2, batter 4, pancakes 6, serve 2 in a chain. Dishes 5 leads to table 5 and cocoa 4. Milk leads to cocoa too. Cocoa, table and juice 6 lead to serve](./figures/tiles.svg)

*Figure 2: The whole plan. A tile that no arrow points to can start at once: milk, dishes and juice. All others wait for the tiles at the other end of their arrows.*

"And in which order do I do them?" asks Dragan. "Any order you like," says Apolline, "as long as you never work against an arrow." He can begin with the juice or with the dishes. There are 245 good orders, and she never had to write down one of them. The arrows say only what must be. Everything else stays free.

An arrow is about order and nothing else. It doesn't say who does a step, whether somebody has a free pair of hands, or whether there's room on the stove. Each step keeps one person busy for its minutes, and Apolline's stove has two flames, so pancakes and cocoa can stand side by side.

The rule for the kitchen fits on one more tile: **look for a step whose arrows are all fulfilled, and do it.** Then look again. Will there always be such a step, until breakfast is out? With these arrows, yes. Keep the question in mind.

<a id="id-02"></a>
## `ID-02` The Longest Chain
<!-- The Idea |  | Why ten helpers are no faster than three -->
Alone, Apolline works for 34 minutes, one step after the other. With Dragan it takes 18. A guest looks into the kitchen and offers help, and with three it takes 14 minutes.

"And with ten of us?" asks the guest. Apolline follows the arrows with her finger: milk, batter, pancakes, serve. 2 and 4 and 6 and 2 minutes. "14," she says. "Nobody can fry a batter that isn't stirred yet."

![Four plans drawn to scale. Alone 34 minutes. Two people 18 minutes. Three people 14 minutes. Ten people 14 minutes, too](./figures/helpers.svg)

*Figure 3: The red steps wait for each other, so they stand one behind the other in every plan. From the third pair of hands on, the longest chain of arrows is all that's left of the time.*

If she wants breakfast to be ready sooner, she has to change the chain. She could stir the batter the evening before. That's 4 minutes less in the morning. But breakfast comes only 2 minutes sooner, after 12. Now another chain is the longest: dishes, table, serve.

<a id="id-03"></a>
## `ID-03` Sour Milk, and Two Who Wait
<!-- The Idea |  | What has to be made again, and how two good ideas stop the kitchen -->
**The milk.** One Sunday everything stands ready to be served, and Dragan tastes the cocoa. The milk was sour. What has to be thrown away? Apolline doesn't guess. She puts her finger on the milk and follows every arrow from there.

![The same eight tiles. Milk, batter, pancakes, cocoa and serve are red. Dishes, table and juice are green](./figures/sour-milk.svg)

*Figure 4: What you can reach from the milk has to be made again. What you can't reach never touched the milk and may stay.*

**The circle.** A week later Dragan has an idea. The pancakes should come hot to a table that's laid. So he draws a new arrow from table to pancakes. Apolline has an idea as well: she'd rather wash up only once, when the pan is empty, and draws an arrow from pancakes to dishes. Neither sees the other's arrow.

![Three pictures. Dragan draws an arrow from table to pancakes. Apolline draws one from pancakes to dishes. The next Sunday both stand in the kitchen, and Dragan says: I'll fry when the table is laid](./figures/circle-comic.svg)

*Figure 5: Two good reasons, two arrows, and a kitchen that stands still. Neither arrow does this alone.*

The next Sunday they fetch the milk, stir the batter and press the juice. Then they stand there. The dishes wait for the pancakes, the pancakes for the table, the table for the dishes. No number of helpers changes that, and waiting longer doesn't either. And the cocoa waits too. It isn't in the circle, but it needs a clean pot.

They see it, laugh, and wipe off Apolline's arrow. The pan can be washed after breakfast.

![Left, dishes, table and pancakes point at each other in a circle. Right, the arrow from pancakes to dishes is crossed out, and the three have the order dishes, table, pancakes](./figures/circle.svg)

*Figure 6: In a circle each one waits for another one, so nobody is first. Take one arrow away, and somebody is.*

A week later Dragan's arrow goes as well. It makes no circle any more, but with it breakfast takes 18 minutes instead of 14, however many people help. A lid keeps the pancakes warm just as well, and the wall looks as it did in Figure 2.

<a id="id-04"></a>
## `ID-04` From Tiles to Graphs
<!-- The Idea |  | The same kitchen in a computer, its nine words, and where you met it today -->
A large program is made from thousands of files, and one piece can only be made when the pieces that it needs are there. A spreadsheet has cells that are calculated from other cells. Both have Apolline's wall inside: things, and arrows that say what comes first. If the arrows never lead round in a circle, that's a **directed acyclic graph**. Directed: each arrow points one way. Acyclic: no circle. Graph: the mathematicians' word for things joined by lines, here tiles joined by arrows. It has nothing to do with the curves in a newspaper.

| In the kitchen | In the computer | In plain words |
|---|---|---|
| A step on a tile | **Vertex** | One of the things: a file, a cell, a task. |
| An arrow | **Edge**, or dependency | This one has to be finished before that one. |
| A tile that no arrow points to | **Source** | It can start at once. |
| Everything with no work left before it | **Ready** | It may be done now. |
| Two who wait for each other | **Cycle** | A way along the arrows that ends where it began. |
| One of the 245 orders | **Topological order** | A row in which every arrow points forward. |
| Milk, batter, pancakes, serve | **Critical path** | The chain that takes the longest. |
| 34 minutes | **Work** | All steps together, for one pair of hands. |
| 14 minutes | **Span** | The time that's left with as many hands as you like. |

- **Where the picture stops being true.** Apolline and Dragan see that they're waiting for each other. A program sees nothing unless somebody told it to look. In a kitchen everybody knows that pancakes need batter, also if the arrow is missing. A program knows only the arrows. The arrows also don't know that the stove has two flames. With one, three people would need 17 minutes and not 14 ([`WS-12`](#ws-12)). And here every step takes the same time each Sunday, while a computer finds out how long something takes by doing it.
- **Where you've met it.** You changed a number in a spreadsheet, and only the cells that depend on it had to be calculated again. An app store installed something else first, because your app needed it. A game let you learn a skill only after two others.

**In one breath**: Write down only what must come before what. If the arrows never lead round in a circle, there's always something that you can do next, and everything gets finished. More hands help until only the longest chain is left, and if one thing goes bad, exactly what the arrows lead to from there has to be made again.

How does a program find the order, the longest chain, the spoiled steps and the circle, and what does each answer cost?

# Level 2: How it works
The kitchen becomes a computer that builds software. Instead of 8 steps there are 10,000, and nobody can look at the wall any more. The words of this level:

- A **build** makes a finished program out of many files. Each thing that it makes is a **target**. A target needs others, and those are its **dependencies**.
- A **core** is the part of a computer that works on one thing at a time. It's one cook. A computer with 64 cores has 64 cooks.
- A **function** gets values and gives one back. A **list** holds values in a row, and a **dict** finds a value by its name.
- A **path** is a way along the edges, and a **cycle** is a path that ends where it began, as in [Graph Representations](../graph-representations/README.md). **n** is the number of vertices, **m** the number of edges, and an edge from u to v is written u → v.
- **Θ(n + m)** means: the time grows in step with the number of vertices plus edges. [Big O, Omega & Theta](../../asymptotic-analysis/big-o-omega-theta/README.md) explains the sign.

On this page u → v always means "u first, v waits". Many tools draw it the other way round, from the target to what it needs. Both hold the same facts, so look at one edge that you know before you read somebody's picture.

```mermaid
flowchart LR
    A["waiting<br/>something is missing"] -->|"its last dependency<br/>is finished"| B["ready"]
    B -->|"a core is free"| C["running"]
    C --> D["done"]
    D -.->|"one thing less<br/>to wait for"| E["each target that<br/>waited for it"]
```

*Figure 7: The life of a target ends with "done", and that news helps others to become ready. Level 2 is about who becomes ready. Which ready one goes first comes in Level 3.*

1. The program reads all edges and notes for each target how many dependencies are missing.
2. Targets with 0 missing are ready. In the kitchen: milk, dishes, juice.
3. A free core takes a ready target and makes it.
4. When it's done, each target that waited for it has one missing dependency less. Who reaches 0 becomes ready.
5. That goes on until nothing runs and nothing is ready. If all targets are done, it was a DAG. If some are left, there's a cycle.

## Reference graphs
| Parameter | Value | Origin |
|---|---|---|
| Breakfast | 8 steps, 9 edges, the minutes of Figure 2 | set |
| Breakfast, work and span | 34 minutes and 14 minutes | calc |
| Reference build | 10,000 targets, 60,000 edges, made by [bigbuild.py](bigbuild.py) | set |
| Its span | 14 minutes, a chain of 99 targets | set |
| Its work | 737 minutes, so 4.4 s per target on average | calc |
| Its computer | 64 cores | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="or-05"></a>
## `OR-05` No Cycle, So There's an Order
<!-- Order & Cycles | What the arrows allow | Why a graph without a cycle always has a first vertex, and the reverse -->
Apolline's question was: is there always something to do next? The answer has a short proof, and it's the reason why this kind of graph has its own name.

**There's always a source.** Stand on any step and walk backwards, against the arrows: from serve to pancakes, to batter, to milk. If you never reach a step without an incoming arrow, you can go on forever. But there are only n steps, so after n moves at the latest you stand on one for the second time. You've walked in a circle. Without a cycle the walk therefore has to end, and where it ends there's a source.

**So there's an order.** Do the source and wipe it off the wall. What's left still has no cycle, because wiping something off doesn't create one. So it has a source again. After n rounds everything is done, and the row in which you did it is a **topological order**.

**And the reverse.** If there's a row in which every arrow points forward, no path can lead back to where it began. So:

> A directed graph has a topological order exactly when it has no cycle.

```python
def order(steps, arrows):
    needs, done = before(steps, arrows), []
    while True:
        ready = [s for s in steps if s not in done and all(n in done for n in needs[s])]
        if not ready:
            return done
        done.append(ready[0])
```

This is the proof as a program, from [step1.py](build/step1.py). It looks at everything again in every round, which is fine for a breakfast. It's slow for a large graph. Real programs count the missing dependencies, as in the five steps above, and then touch each vertex and each edge once: Θ(n + m). That version is `order` in [step3.py](build/step3.py), and everything after it uses it. Such algorithms are the subject of [Topological Sort](../../graph-algorithms/topological-sort/README.md).

A proof can be right and its program wrong. So [check.py](check.py) takes every graph with up to four steps, tries every order of the steps one by one, and compares, for both versions:

```text
$ python3 check.py
66,066 graphs with 1 to 4 steps: 'has an order' and 'has no circle' always agree
without a circle: 1 + 3 + 25 + 543 = 572
2,000 random graphs with 5 to 8 steps: longest chain, number of paths and reach agree with a list of all paths
```

1, 3, 25 and 543 are the numbers of DAGs with 1, 2, 3 and 4 named vertices. Four vertices have 12 possible edges to each other, so there are 2¹² = 4,096 graphs, and 543 of them have no cycle, about one in eight. The program also tries edges from a vertex to itself: they're cycles of one.

<a id="or-06"></a>
## `OR-06` Partial & Total Order
<!-- Order & Cycles |  | Which steps may swap or run side by side, and which never may -->
The arrows don't say whether juice or batter comes first. That isn't a gap in the plan, it's its best part.

- **Total order**: of any two things one comes first. Numbers have that, and so does the list of a cook who works alone.
- **Partial order**: some pairs are ordered, others aren't. A DAG describes one. u comes before v if a **path** leads from u to v, also through others: milk comes before serve, although no arrow connects them.

Two steps without a path between them, in neither direction, are **independent**. They can swap places, and they can run at the same time.

```text
$ python3 kitchen.py
245 good orders of 40,320
15 of 28 pairs may swap or run together, at most 4 at once: batter, table, cocoa, juice
...
```

The second line names four steps that are pairwise independent, so a fourth pair of hands could find work for a moment. It would still not make breakfast earlier.

A program that works through the list one by one turns the partial order into a total one, and it chooses freely while doing so. Never rely on that choice. "Dishes always came before juice" is true until somebody sorts the list differently, and if juice really needs clean glasses, the arrow was missing from the start ([`ML-14`](#ml-14)).

<a id="or-07"></a>
## `OR-07` Finding & Reporting Cycles
<!-- Order & Cycles |  | Where to look for a circle, what to print, and what four programs do -->
A program that waits for a circle waits forever, and quietly. So each program that takes dependencies from people checks them **before** the first step runs.

- **Finding it** costs nothing extra. Work through the graph in order. If something is left over, there's a cycle.
- **Reporting it** is the harder half. "5 steps can't be done" helps nobody, because most of what's left may only wait behind the circle, like the cocoa. A useful message prints the circle itself. Start at any step that's left, go to a dependency that's left as well, and repeat. After at most n moves you're somewhere for the second time, and between the two visits lies the circle.

```text
$ python3 step2.py
Dragan's arrow: 8 of 8 steps can be done
Apolline's arrow: 8 of 8 steps can be done
both arrows: 3 of 8 steps can be done
  circle: pancakes -> dishes -> table -> pancakes
  never done: pancakes, dishes, table, cocoa, serve
```

- **Where to look.** At the moment when somebody adds an edge. Then the message goes to the person who knows why. In a graph without a circle, a new edge u → v closes one exactly if there's already a path from v to u, or if u and v are the same. So one search from v is enough.
- **Breaking it.** One edge has to go, and it's a decision about meaning, not about graphs. In code, often a small third part helps: if two parts need each other, what both need moves into its own part, and both point to that one.

Python has this built in. `graphlib` wants for each step what comes before it:

```python
needs = before(MINUTES, ARROWS)                          # {"pancakes": ["batter"], ...}: each step with what comes FIRST
sorter = TopologicalSorter(needs)
sorter.prepare()                                         # looks for a cycle
while sorter.is_active():
    ready = sorter.get_ready()                           # everything that may start now
    print("may start now:", ", ".join(ready))
    sorter.done(*ready)                                  # a real program calls it when a step has ended
```

```text
$ python3 library.py
may start now: milk, dishes, juice
may start now: batter, table, cocoa
may start now: pancakes
may start now: serve
CycleError: nodes are in a cycle ['pancakes', 'dishes', 'table', 'pancakes']
```

The whole program is [library.py](library.py). `get_ready` hands out everything that's ready at once, and `done` tells it what has finished. That's all that a program with many workers needs.

What programs do when they meet a cycle differs more than you'd expect:

| Program | What it does | Source |
|---|---|---|
| Python `graphlib` | raises `CycleError` with the circle, and can still hand out what's ready before it | [[1]](#r1) |
| Ninja 1.13.2, a build tool made for speed | stops with "dependency cycle: a -> b -> a" | [[2]](#r2) |
| GNU make | **drops one edge**, prints "Circular ... dependency dropped" and goes on | [[3]](#r3) |
| systemd 263, which starts the background programs of a Linux computer, such as network and database | **leaves out one start** (a "job") of the circle if it can, and logs "deleted to break ordering cycle" | [[4]](#r4) |
| Excel | warns. If you switch it on, it calculates the circle a limited number of times | [[5]](#r5) |

GNU make and systemd deserve attention. A computer that starts without one service, or a build that ran in the wrong order, looks like a success. `make` is the oldest of these build tools. It reads targets and dependencies from a text file, the Makefile. Here's the one that comes with a Mac, GNU Make 3.81, with the two arrows of Apolline and Dragan. First it makes breakfast, then only the dishes:

```text
$ python3 makefile.py circle
$ make -s
make: Circular dishes <- pancakes dependency dropped.
(exit code 0)
$ make -s dishes
make: Circular table <- dishes dependency dropped.
cp: dishes: No such file or directory
make: *** [table] Error 1
(exit code 2)
```

`make` drops the edge that would close the circle on its way, and which one that is depends on where it begins. From `serve` it's Apolline's new arrow. From `dishes` it's an arrow that was right: the table no longer waits for the dishes.

Exit code 0 means "all went well". You get it with a circle if the recipe that lost its edge doesn't read the missing file, as in the first run, or if an old copy of that file still lies there. Otherwise that recipe fails, as in the second run. Search the output of your builds for "Circular".

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)[[5]](#r5)

<a id="qu-08"></a>
## `QU-08` Longest Path
<!-- Questions to a DAG | One walk, one answer | How to find the chain that sets the pace, in one walk -->
Apolline found the longest chain with her finger, because there are five chains. With 10,000 targets nobody can try all of them. It isn't needed: one walk in topological order is enough.

For each step: when is it finished at the earliest? It starts when the last of its dependencies is finished, and then it takes its own minutes.

![Each tile with its sum. Milk 0 + 2 = 2, batter 2 + 4 = 6, pancakes 6 + 6 = 12, dishes 0 + 5 = 5, cocoa 5 + 4 = 9, table 5 + 5 = 10, juice 0 + 6 = 6, serve 12 + 2 = 14](./figures/finish.svg)

*Figure 8: Cocoa waits for milk (2) and dishes (5), so it starts at 5. Serve waits for 12, 9, 10 and 6, so it starts at 12. Whoever delivered the largest number is on the critical path.*

Serve ends at 14, and that's the span. To get the chain itself, note at each step who delivered the largest number, and follow these notes back from the end: serve, pancakes, batter, milk. Every edge is looked at once, so it costs Θ(n + m). This is [step3.py](build/step3.py):

```text
$ python3 step3.py
longest chain: 14 minutes, milk -> batter -> pancakes -> serve
batter made the evening before: 12 minutes, dishes -> table -> serve
sour milk spoils: batter, cocoa, pancakes, serve
```

Why does it work? When you reach a step, everything before it already has its final number, because of the order. With cycles there's no such order. Think of a town in which streets lead round in circles, and you want the longest walk that passes no crossing twice. No crossing has a final number, because which streets are still open depends on where you've already been. All known ways need an enormous number of steps in bad cases. The problem is **NP-hard**, a name for a large family of problems for which nobody has found a quick way, and many have looked. It contains an old one: is there a walk through all crossings, each exactly once? The same question for a round trip, which ends where it began, stands in Karp's list of such problems from 1972 [[6]](#r6). Without cycles it's one walk.

Sources: [[6]](#r6)

<a id="qu-09"></a>
## `QU-09` Impact Analysis
<!-- Questions to a DAG |  | What has to be made again when one thing changes, and why it's often half the build -->
Somebody changes one file. What has to be built and tested again? It's the question of the sour milk: everything that can be **reached** from there.

- **Forward** from what changed: what do I have to make again? Batter, cocoa, pancakes, serve.
- **Backward** from a target: what does it need? That's what you build if somebody wants only this one target. For the cocoa you'd walk back to milk and dishes. So the program also keeps for each step who points to it, the [reverse graph](../graph-representations/README.md#gu-08): the same arrows, looked up from their other end.

One search costs at most Θ(n + m), and usually far less, because it only touches what it finds. [step3.py](build/step3.py) does it with a list of open places, and any search through a graph will do.

How much is hit depends on where the change sits. This is the reference build, with all 10,000 targets counted once:

```text
$ python3 bigbuild.py
...
rebuilt after one change: median 3,291, mean 3,549, most 10,000 targets
  target     0: 10,000
  target   100:  9,478
  target 1,000:  7,867
  target 5,000:  2,849
  target 9,000:     15
```

A target near the front, such as a shared library, is needed by nearly everyone. A change there builds everything again, and a change at the end builds a handful. So the average says little. What counts is how often the front changes. This build was drawn by a program, so take its shape and not its numbers.

Two ways to make the hit smaller:

- **Split the library.** Most targets need a small part of it. Two targets with one half each hit fewer followers than one with both.
- **Compare what came out.** If the library was made again and is exactly the same as before, nobody behind it has to do anything. The walk stops there. It's called early cutoff, and [step5.py](build/step5.py) does it.

<a id="qu-10"></a>
## `QU-10` One Walk, Many Answers
<!-- Questions to a DAG |  | Counting paths without walking them, and nine questions with their price -->
The walk of [`QU-08`](#qu-08) had one rule per step: take the largest of what arrives, and add your own. Change the rule, and the same walk answers something else.

**How many paths are there?** Each step adds up the numbers that arrive. From milk to serve it's 2: through the batter and through the cocoa. That sounds harmless. Now take four steps in the shape of a diamond: from A one arrow goes to B and one to C, and from both an arrow goes on to D. Two ways lead from A to D. Put the next diamond behind it, so that D is its first corner, and so on:

```text
$ python3 onepass.py
ways from milk to serve: 2
 1 diamonds:   4 steps,   4 arrows, 2 ways
10 diamonds:  31 steps,  40 arrows, 1,024 ways
40 diamonds: 121 steps, 160 arrows, 1,099,511,627,776 ways
```

The program is [onepass.py](build/onepass.py).

121 steps and a million million paths. By hand: 40 diamonds, 2 ways each, 2⁴⁰ = 1,099,511,627,776. So **never list the paths** of a DAG to find something out. A program that walks into each dependency again without remembering that it was there does exactly this. It works on small graphs, and on a large one it seems to hang. Note down what you've visited, and the same graph takes 121 visits.

That's also the difference to a tree, where only one path leads to each vertex. In a DAG many ways may lead to the same thing. An expression such as (a + b) × (a + b) is a tree with two sums, or a DAG with one sum that's used twice. Compilers, which translate programs for the processor, use the second form to calculate the sum once. [Dynamic Programming](../../algorithm-paradigms/dynamic-programming/README.md) does this with whole problems: solve each small part once, note the answer, and use the note wherever the part comes up again. The parts and who needs whom are a DAG.

| Question | How | Cost |
|---|---|---|
| Is there a cycle? | work in order, look at what's left | Θ(n + m) |
| A good order | the same walk | Θ(n + m) |
| Longest or shortest path from one vertex | largest or smallest of what arrives, plus the own value | Θ(n + m) |
| How many paths from u to v? | sum of what arrives | Θ(n + m) additions |
| What does u reach? | one search | at most Θ(n + m) |
| What does each vertex reach, for all of them? | from the last vertex to the first: a row of n yes-or-no marks (bits), put together from the rows of its followers: what milk reaches is batter and cocoa, plus all that those two reach. A computer joins 64 marks in one step | n × m / 64 steps |
| Which edges are spare? | from what everyone reaches ([`HG-15`](#hg-15)) | n × m / 64 steps |
| How long may a step be late? | longest path forward and backward | Θ(n + m) |
| The fastest plan for p workers | no quick exact way is known, rules of thumb are good ([`WS-12`](#ws-12)) | n log n for the rule |

You now can find order, circle, chain and damage. But with two cooks breakfast took 18 minutes, and that's neither half of 34 nor 14. Where does the number come from, and what happens when an arrow is missing?

# Level 3: Under the hood
The parts that decide how fast a build is, whether it's right, and how Git finds its way through a hundred thousand commits. Two more values:

| Parameter | Value | Origin |
|---|---|---|
| Git history | 100,000 commits, one in five has two parents, made by [history.py](history.py) | set |
| Chance that one try of one step fails | 1 in 10,000 | set |

<a id="ws-11"></a>
## `WS-11` Two Cooks, Minute by Minute
<!-- Work & Span | The speed limits | Who takes which step at which minute, and why it's 18 and not 17 -->
Two cooks, 34 minutes of work: 17 minutes would be perfect. The kitchen needs 18. Here is every decision in between. A free cook looks at all ready steps and takes the one with the **longest chain still behind it**, its own minutes included. That's the rule of [step4.py](build/step4.py).

![Slow motion in eight steps. Apolline makes milk, batter, pancakes and cocoa and then serves. Dragan washes the dishes, presses the juice and lays the table. After 18 minutes breakfast is out](./figures/two-cooks.svg)

*Figure 9: The breakfast of Level 1 with two pairs of hands. The step with the longest chain behind it goes first, and the milk therefore goes before the juice. Times from step4.py.*

| Minute | Ready, with the chain behind it | What happens |
|---:|---|---|
| 0 | milk 14, dishes 12, juice 8 | Apolline fetches the milk, Dragan washes the dishes |
| 2 | batter 12, juice 8 | Apolline stirs the batter |
| 5 | juice 8, table 7, cocoa 6 | Dragan presses the juice |
| 6 | pancakes 8, table 7, cocoa 6 | Apolline fries the pancakes |
| 11 | table 7, cocoa 6 | Dragan lays the table |
| 12 | cocoa 6 | Apolline stirs the cocoa |
| 16 | serve 2 | both are free, one of them serves |
| 18 | nothing | breakfast is out |

**Where's the lost minute?** Serving waits for everything, so one person does it alone while the other stands there for 2 minutes. The 32 minutes before it can be shared, 16 for each, and 16 + 2 = 18. No plan can do better with two.

The rule is cheap and usually good, but it's not always the best. Take five steps without any arrows, of 3, 3, 2, 2 and 2 minutes. Two cooks who follow it both begin with a 3 and need 7 minutes. If one takes both threes and the other the three twos, it's 6. Ninja does the same: before it starts, it goes through its targets from the back and gives each one the weight of the longest path behind it. The heaviest ready one goes first. It counts steps there, not minutes [[7]](#r7).

Sources: [[7]](#r7)

<a id="ws-12"></a>
## `WS-12` Work, Span & Brent's Bound
<!-- Work & Span |  | Two numbers that say what more machines will bring, before you buy them -->
Two numbers of a graph say how fast it can get with p workers, whatever the plan. **Work** W is the sum of all steps, **span** S the longest chain.

- **Never faster than W / p.** p workers do at most p minutes of work in a minute.
- **Never faster than S.** The chain has to be done one by one.
- **Never slower than (W − S) / p + S**, as long as nobody rests while something is ready. The reason: at each moment either all p workers have something to do, or somebody stands idle. If somebody is idle, everything that's ready is being worked on, also the next step of the longest chain that's left, so that chain gets shorter. So idle moments add up to at most S, and in each of them at least one worker still works. All workers' minutes together, p × time, are then at most W + (p − 1) × S. Divide by p, and you have the formula. For two cooks: (34 − 14) / 2 + 14 = 24. A slightly rougher form, W / p + S, is known as Brent's bound, after papers by Brent (1974) and Graham (1966, 1969) [[8]](#r8).

The first two are limits, not promises. For two cooks they say 17 and 14, and still no plan is ready before 18.

All three together mean: **any plan without idling takes at most twice as long as the best one.** It can come close to that. Take steps of 1, 1 and 2 minutes without arrows, and two cooks. If both begin with a short one, it takes 3 minutes, and the best plan takes 2.

For the breakfast, a program tried every choice that busy cooks can make:

```text
$ python3 kitchen.py
...
cooks  at least  best  longest chain first  worst  at most
    1      34.0    34                   34     34     34.0
    2      17.0    18                   18     23     24.0
    3      14.0    14                   14     14     20.7
    4      14.0    14                   14     14     19.0
    5      14.0    14                   14     14     18.0
    6      14.0    14                   14     14     17.3
one stove for pancakes and cocoa, 3 cooks: 17 minutes at best
```

With two cooks and the worst choices it takes 23 minutes, with the best 18. So the order matters with two cooks. With three it doesn't matter at all here.

**What the arrows leave out.** The last line has only one stove, so pancakes and cocoa can't be cooked at the same time. No arrow says that, because either may come first. Cocoa can start at minute 5 and pancakes at 6. Cocoa first gives 5 + 4 + 6 + 2 = 17 minutes, pancakes first 6 + 6 + 4 + 2 = 18. So 14 is out of reach, and the "at most" formula no longer holds, since somebody may stand idle although a step has all it needs. In builds it's memory: a few large link steps, which join the pieces to one program, can fill it. Tools set such limits beside the graph. Ninja and Airflow call them pools [[22]](#r22)[[23]](#r23).

Now the reference build:

```text
$ python3 bigbuild.py
work 737 minutes, longest chain 14 minutes with 99 targets, work / chain = 52.7
one target: 4.4 s on average, 60 s the longest
cores  work/cores  simulated  at most   (minutes)
    1       737.4      737.4    737.4
    4       184.4      184.9    194.9
   16        46.1       47.5     59.2
   32        23.0       24.9     36.6
   64        11.5       14.1     25.3
  128         5.8       14.0     19.7
  256         2.9       14.0     16.8
 1024         0.7       14.0     14.7
...
```

![Graph of minutes against cores, both axes logarithmic. The simulated dots fall in a straight line, bend at about 50 cores and stay at 14 minutes. All lie between the two computed lines](./figures/cores.svg)

*Figure 10: Up to 32 cores each doubling nearly halves the time. From 64 on, nothing happens any more. Computed by bigbuild.py, with compiling only: starting processes, reading files and memory are left out, and in reality they push the dots up.*

**One dot by hand**, for 64 cores. W / p = 737.4 / 64 = 11.5 minutes, S = 14, so at least 14. At most (737.4 − 14) / 64 + 14 = 11.3 + 14 = 25.3. The simulated plan needs 14.1.

The number to remember is **W / S**, the average **parallelism** of the graph: 52.7 here, and 34 / 14 = 2.4 for the breakfast. Below it more workers help, far above it they don't. Work it out from the times of your last build before you order larger machines.

Sources: [[8]](#r8)[[22]](#r22)[[23]](#r23)

<a id="ws-13"></a>
## `WS-13` Breaking Dependencies
<!-- Work & Span |  | Which edge to cut first, and why the win is smaller than the step that you removed -->
When only the span is left, one thing helps: change the longest chain. There are three ways, and the kitchen knows them all.

| Way | In the kitchen | In a build | When it doesn't help |
|---|---|---|---|
| Do it earlier | stir the batter the evening before | take the target from a cache | when it changes every time |
| Make it shorter | two smaller pans for one large one, side by side | split a large target in two that don't need each other | when the halves still wait for each other |
| Cut the edge | pancakes don't wait for a laid table, a lid keeps them warm | depend on a small description of a library (its interface) instead of its finished code | when the interface itself changes |

**The next chain takes over.** The batter takes 4 minutes, and breakfast came only 2 minutes sooner, because dishes, table and serve take 12. In the reference build the slowest target of the longest chain takes 53 s. If it took no time at all, the span would shrink by 46 s. So measure the chain again after every change, and expect less than you removed.

**What doesn't help at all**: making a step faster that isn't on the longest chain, when you have enough workers. The juice in half the time changes nothing with three cooks. With one cook it saves 3 minutes. Below W / S shorten the work, above it shorten the span.

People had this problem long before they had software to build. In 1957 the chemical company Du Pont and Remington Rand, maker of the computer UNIVAC, put money into a method for planning the repairs and buildings of chemical plants. It became the **critical path method**. An early network had 61 activities. The machine was too slow for the company's plans: for 50 projects, each kept to 150 to 300 arrows, updating would have taken 350 hours of computing a month, since for each project some 50 plans of different cost and length were calculated [[9]](#r9).

![A gray metal control desk with hundreds of small switches and lamps, a sign that says UNIVAC, and a typewriter keyboard](./figures/univac-console.jpg)

*Figure 11: The operator's desk of a UNIVAC I, 1951, in the Computer History Museum. On a computer of this type the first critical paths were calculated. Photo: The wub, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:UNIVAC_I_console,_1951,_Computer_History_Museum.jpg). Scaled down.*

Sources: [[9]](#r9)

<a id="ml-14"></a>
## `ML-14` The Missing Arrow
<!-- Wrong Graphs | What nobody drew | Why a build works on a laptop and fails now and then on the server -->
A cycle is loud, or at least it can be found. The other mistake is silent: an edge that ought to be there and isn't. The build works on the laptop for months. On the server with 64 cores it fails on a Tuesday, and when somebody starts it again, it works.

![Above, one cook does all eight steps in a row, and the batter ends before the pancakes begin. Below, with eight cooks, pancakes begins at minute 0, and the batter is ready at minute 6](./figures/missing.svg)

*Figure 12: Nobody drew the arrow from batter to pancakes. One cook does the right thing by luck, because batter stands above pancakes in the list. Times from break.py.*

Here's the breakfast as a real Makefile, the recipe book of the build tool `make`. A line `pancakes: batter` says that pancakes need batter, so the target stands on the left, and the indented line below says how to make it. `$@` is the name of the target, and `sleep 1` waits a second:

```text
$ python3 makefile.py plan
serve: pancakes table cocoa juice
	cat pancakes table cocoa juice > serve
pancakes: batter
	cat batter > pancakes
batter: milk
	sleep 1; cp milk batter
cocoa: milk dishes
	cat milk dishes > cocoa
table: dishes
	cp dishes table
milk dishes juice:
	echo $@ > $@
```

Now `batter` is taken out of the line of the pancakes, and serve asks for it instead, so that it's still made. The two changed lines are `serve: batter pancakes table cocoa juice` and `pancakes:`. Batter stands first in the line of serve, so one worker makes it before the pancakes, by luck. First with one job at a time, then with eight:

```text
$ python3 makefile.py missing
$ make -j1 -s

(exit code 0)
$ make -j8 -s
cat: batter: No such file or directory
make: *** [pancakes] Error 1
make: *** Waiting for unfinished jobs....
(exit code 2)
```

It doesn't even have to fail. If an old batter still lies there from yesterday, the pancakes are made from that. There's no message, and the exit code is 0. That's the worst form of this fault: a wrong result that looks right.

How likely is it that somebody notices? The program [break.py](build/break.py) takes away each of the nine arrows in turn and lets one to eight cooks work through the list. One cook finds 0 of the nine, because this list happens to be in a good order. Two find 3, and even eight only 5. Its output stands in [`BY-23`](#by-23). Running often proves little. What helps:

- **Lock the kitchen.** Bazel can run each step in a folder that holds only the inputs that were declared. A tool that looks there for a file that nobody declared doesn't find it and fails, with one worker too. The reason that Bazel's documentation gives is this fault: if an undeclared file changes, the target isn't built again. The rest of the machine stays readable. A tool that knows the full address of a file, or uses a program installed on the computer, still gets past [[10]](#r10). And it costs time to set up the folder for each step.
- **Shuffle.** GNU make has had `--shuffle` since version 4.4 of October 2022 [[21]](#r21). It changes the order in which dependencies are taken, on purpose, where the edges allow it [[11]](#r11). It makes the fault more frequent, not certain. The make that comes with a Mac is 3.81 and doesn't have it.
- **Let the tool draw the arrows.** A compiler knows which files it has read. It can write them down, and the build tool reads that list next time.

An arrow **too many** costs time: steps wait and are made again without need. It gets worse if it closes a circle. Then `make` drops an edge, perhaps a true one ([`OR-07`](#or-07)), and you're back at the missing arrow. So draw an arrow when a step reads what another one made. Take one out only after you've seen that the step doesn't read it, and never just because it stands on the critical path.

Sources: [[10]](#r10)[[11]](#r11)[[21]](#r21)

<a id="hg-15"></a>
## `HG-15` Transitive Reduction
<!-- History & Reach | What Git knows about its graph | Which arrows say nothing new, and why there's only one smallest picture -->
Somebody adds an arrow from milk to pancakes. It's true. It's also useless: milk comes before batter and batter before pancakes, so nothing changes, neither the order nor the time.

![Milk, batter and pancakes in a row, and a dashed arrow from milk straight to pancakes](./figures/spare.svg)

*Figure 13: The dashed arrow says what the other two already say. A picture of a large graph gets readable when such arrows are left out.*

If you take out every edge whose end can also be reached another way, you get the **transitive reduction**: the fewest edges with which everything can still be reached from the same places. In a DAG there's only one, and it doesn't matter in which order you take the edges out. With cycles that's no longer true. Three steps that all reach each other can be drawn as a circle in one direction or in the other, and both are smallest [[12]](#r12).

The opposite is the **transitive closure**: an edge for every pair with a path. For the breakfast that's 15 pairs without an edge and 13 with one (28 pairs in all). For 10,000 targets it can be 50 million pairs (10,000 × 9,999 / 2). As one bit for each pair in both directions it's 10,000 × 10,000 / 8 = 12.5 MB, and that's how [bigbuild.py](bigbuild.py) counts whom a change hits.

Use the reduction for **pictures**, and don't clean up the real dependencies with it. If pancakes use the milk directly, a splash into the pan, the arrow from milk is a fact of its own. On the day when somebody makes batter with water, the way through the batter is gone, and then the arrow is missing.

Sources: [[12]](#r12)

<a id="hg-16"></a>
## `HG-16` Generation Numbers
<!-- History & Reach |  | One number per commit that answers "no" without a search -->
Git's history is a DAG. Each saved state, a **commit**, points to the commit before it, its **parent**. The arrows lead from new to old, against the direction of our kitchen. One question comes up all the time: is commit A among the ancestors of commit B? If yes, B already contains A, and there's nothing to merge.

A plain search for a "yes" can stop when it meets A. A "no" is expensive: it has to visit everything behind B, back to the first commit. So Git writes one number to each commit, its **topological level**. A commit without a parent has 1. All others have one more than the largest level among their parents. It's the longest path again, with 1 per step.

Why does that help? Each arrow leads to a smaller level. If A has level N, then from a commit with level N or less you can never get to A, except if you're standing on it. The search doesn't go there [[13]](#r13).

```text
$ python3 history.py
100,000 commits, 1,000 questions: 259 times yes, 741 times no
commits visited for a no, on average: 24,892 without levels, 97 with levels
```

These are 1,000 questions about pairs that lie at most 1,000 commits apart. A "no" costs 24,892 visits without levels and 97 with them.

Git keeps the number in a file called `commit-graph`, which has one record of 36 bytes per commit: 20 bytes for the name of its files, 4 and 4 for the positions of two parents, 4 for the level and two bits of the date, 4 for the rest of the date [[14]](#r14). Bytes 28 to 31 of each record, read from the real file for the five commits of the next topic:

```text
$ python3 gitdag.py levels
right  bytes 28 to 31: 00 00 00 08   level 2
left   bytes 28 to 31: 00 00 00 08   level 2
other  bytes 28 to 31: 00 00 00 0c   level 3
merge  bytes 28 to 31: 00 00 00 0c   level 3
base   bytes 28 to 31: 00 00 00 04   level 1
```

`00 00 00 0c` is 12 in decimal, 1100 in binary. The lowest two bits belong to the date, and what remains is 11, that's 3. Since version 2.31 Git can search with a second number in the same file, and today that's the default: the date of the commit, moved up where needed so that it's always larger than the dates of its parents [[13]](#r13)[[24]](#r24)[[25]](#r25). It has the same property, and the level shows the idea more plainly.

The number can only say "no". A smaller level doesn't mean that there's a path: left and right have both level 2, and base has 1, but in a larger history many commits with level 1,000 have nothing to do with a given one at 2,000.

Sources: [[13]](#r13)[[14]](#r14)[[24]](#r24)[[25]](#r25)

<a id="hg-17"></a>
## `HG-17` Merge Bases, Byte by Byte
<!-- History & Reach |  | What a merge looks like on disk, and what Git does when there are two best ancestors -->
Apolline and Dragan keep their recipes in Git. She changes the milk, he changes the cocoa, both starting from the same state. Then she brings the two together. This commit has two parents, and here it is whole:

```text
$ python3 gitdag.py commit
$ git cat-file -p merge
tree e82cbc2c84f58dfb0971d2eca5b85eb46464fdad
parent 99f511e219b5acc20f3f213153177ad1d3cd4253
parent 87fc13a2b41d7be649c6093ed4ceec3762f6cb17
author Apolline <apolline@example.com> 1798700640 +0100
committer Apolline <apolline@example.com> 1798700640 +0100

Merge Dragan's cocoa

stored: 'commit 279', a zero byte, and these 279 bytes
SHA-1 of all that: e9418023bac5a5adb2b074723a0e38b1e2c2f7b7
```

- `tree` names the state of all files, `parent` the two commits before this one. The first is the branch on which Apolline stood.
- The two large numbers after the names are seconds since January 1, 1970, and `+0100` is the time zone. The names and dates are fixed in the program, so you get the same bytes.
- The name of a commit is the SHA-1 of these bytes, a fingerprint of 40 digits. The names of the parents are **inside** them. So a commit can only point to one that already existed. To close a circle you'd need a commit whose fingerprint is known before its content. **That's why the history that Git stores has no cycles**, and nobody has to look for them. (Repositories can also use SHA-256, with 64 digits. The argument is the same.)

To merge two branches, Git needs the state from which both came: the **merge base**, the best common ancestor. "Best" means that no other common ancestor lies closer. For left and right it's base. But Dragan has also merged, at the same time and in the other direction:

![Five commits. Left and right point to base. Merge and other each point to left and to right. Left and right are green](./figures/merge-bases.svg)

*Figure 14: Merge and other have three common ancestors. Base isn't best, because left and right lie closer. Between left and right nobody wins, so there are two merge bases.*

```text
$ python3 gitdag.py bases
merge-base left right:  base
merge-base merge other: left and right
```

In a tree there'd be exactly one. In a DAG there can be several, and Git's manual says so [[15]](#r15). The default way of merging then merges the merge bases first and uses the result as the common starting point [[16]](#r16). Remember this when a merge shows a conflict in lines that neither branch has touched lately.

The object with its zero byte is described in [Git Objects](../../../engineering-craft/git-internals/git-objects/README.md).

Sources: [[15]](#r15)[[16]](#r16)

<a id="pf-18"></a>
## `PF-18` Failures & Retries
<!-- Failed Steps | One in ten thousand | Why a run with 10,000 steps fails more often than not, and which retry helps -->
A step that fails once in 10,000 tries sounds reliable. In a graph with 10,000 steps every one of them has to succeed. The chance for that is 0.9999 multiplied by itself 10,000 times, and that's 36.8 %. So 63.21 % of the runs fail.

```text
$ python3 retry.py
steps   run fails   runs until one is clean   fails with one retry per step
    100     1.00%                     1.01   0.00010%
  1,000     9.52%                     1.11   0.00100%
 10,000    63.21%                     2.72   0.01000%
 50,000    99.33%                   148.45   0.04999%
```

- **Start everything again** and it takes 2.72 runs on average until one is clean, with 10,000 steps. With 50,000 it's hopeless.
- **Repeat only the step.** It then fails for good only if it fails twice: 1 in 100 million. For the whole run that's 0.01 %. What's done stays done, because nothing before a failed step depends on it.

That only works under two conditions. First, the second try must have a new chance. A full disk or a mistake in the program fails each time, and in a build with thousands of steps on one bad machine the failures come together. The table assumes that they're independent. Second, the step must be **repeatable**: it writes its result as a whole, under a temporary name, and renames it at the end. A step that adds rows to a table and breaks off in the middle has added half of them, and the retry adds those again.

If a step fails for good, only what can be reached from it is lost. The rest of the graph can go on. Airflow, a program that runs data pipelines, marks such steps `upstream_failed` [[17]](#r17), and `make -k` goes on in the same way. When the cause is repaired, the failed step and everything behind it runs again. That's the sour milk once more.

Sources: [[17]](#r17)

<a id="rc-19"></a>
## `RC-19` Builds Cut into Pieces
<!-- Real Cases | Three graphs and their price | Each folder had its own small graph, and the program was wrong -->
**What people saw.** In the 1990s large Unix programs were usually built with one Makefile per folder. The top one went into each folder and started `make` again there. Peter Miller described in 1997 what came of it: builds that take "forever" to find out that there's nothing to do, that do too much or too little, and that need constant care [[18]](#r18).

**What happened inside.** The names first: `.c` is a file that a programmer wrote, `.h` says what other files may use, and `.o` is a translated piece. **Linking** joins the pieces to the program, here `prog`. From a `.y` file a tool writes a `.c` and an `.h`. Miller's example has two folders, `ant` and `bee`. The piece `main.o` in ant is made from `main.c` and from `parse.h`, which lies in bee. And `parse.h` is itself made from `parse.y`. Somebody edits `parse.y`.

![Two dashed frames. In ant's, main.c and the old parse.h lead to main.o, which isn't made again. In bee's, parse.y leads to a new parse.h, that to parse.o and that to prog. The old main.o goes into prog too](./figures/two-halves.svg)

*Figure 15: Each make sees a graph without a mistake. The edge from parse.y to parse.h is missing in the upper one, so there parse.h looks finished.*

The make in ant runs first. It sees a `parse.h` that's older than `main.o`, and does nothing. Then the make in bee makes a new `parse.h`. At the end the program is linked from an old `main.o` and a new `parse.o`. In Miller's words, "the program is wrong".

**The cause** isn't make. It got an incomplete graph. The usual repairs were to visit the folders in another order, to go through all of them several times, or to build more than needed. Each one costs time and leaves the graph as it is.

**What he proposed**: one graph for the whole project, put together from a small file in each folder. For a project with 1,000 source files he gives about 10 seconds until make knows what to do, on a computer with a 66 MHz processor. The same files cut into 100 modules took about 25 seconds [[18]](#r18). The price: one graph has to be read whole each time, and a mistake in one folder's file stops everybody.

**In the scene**: Apolline has one half of the wall and Dragan the other, and no arrow crosses the corner. She sees yesterday's batter, finds it finished, and fries.

Sources: [[18]](#r18)

<a id="rc-20"></a>
## `RC-20` Google's Affected Tests
<!-- Real Cases |  | 5.5 million tests reached by changes, and 63,000 that ever failed -->
**What it was about.** At Google one system tests the changes to most of a common code base of 2 billion lines. On an average day it handled 13,000 projects, 800,000 builds and 150 million test runs, says a paper of 2017 [[19]](#r19). And it couldn't keep up with the rate at which the code changed, so not every change was tested on its own.

**What happened inside.** For each change the system walks the graph of dependencies backward and finds all tests that directly or indirectly depend on the changed files. They're called affected. For some changes that's millions of tests, which take hours. So the system collects changes and runs the affected tests at so-called milestones, typically every 45 minutes at peak times. If one fails, each of the collected changes can be the cause.

**What they counted.**

![Two bars. 5,500,000 affected tests examined, 63,000 failed at least once](./figures/affected.svg)

*Figure 16: "Affected" says what a change could break. How often it does break is another matter. Numbers from [[19]](#r19).*

Of the 5.5 million different tests that changes affected between February 11 and March 11, 2016, 63,000 ever failed, a little over 1 % (63,000 / 5,500,000 = 1.1 %). And once tests that fail at random were taken out, those more than 10 edges away from the changed code hardly ever broke. The largest distance in the data was 43 edges, counted along the shortest way.

**What followed.** The authors played their past data again and ran only tests within a certain distance. With a limit of 10 edges that would have saved 42 % of the resources, with 6 edges 55 %, and in this simulation not one breakage or repair was missed [[19]](#r19). So distance in the graph says something about the risk. It's a simulation on one code base and one period, and no promise for yours.

**In the scene**: the arrows say what the sour milk **may** have spoiled. Whether you taste it is another question.

Sources: [[19]](#r19)

<a id="rc-21"></a>
## `RC-21` The Safe That Needed Its Own Contents
<!-- Real Cases |  | A restart that waited for a card, which waited for the thing being restarted -->
**What people saw.** On September 27, 2012, Google's transport team wrote to all its people that the WiFi password on the company buses had changed. Many looked it up in the internal password manager at once, far more than it was built for. The first copy of the service stopped answering, the second one took over and failed the same way [[20]](#r20).

**What happened inside.** The engineer on duty tried to restart it, and learned that a restart needs a smart card, a card with a chip that holds a key. The cards lay in safes in several offices, but not in New York, where the engineer was. A colleague in Australia went to the safe there. Its combination was stored in the password manager.

```mermaid
flowchart LR
    P["password manager<br/>runs"] --> C["combination<br/>is known"]
    C --> S["safe in Australia<br/>is open"]
    S --> K["smart card<br/>is there"]
    K --> P
```

*Figure 17: Each arrow makes sense by itself. Together they make a circle, and nobody meets it as long as the manager runs.*

**How it ended.** Somebody in California knew the combination of their own safe by heart: a second way in, which broke the circle. But the service still refused to start. In Australia they opened the safe with a power drill, which took an hour, and those cards gave the same error. After another hour the team understood that the green light on the reader didn't mean that the card was in correctly. They turned it over, and the service started.

**What it teaches.** A program can only check a graph that somebody has written down, and this one ran through a safe and a person's memory. In daily life the circle doesn't show: as long as the manager runs, the combination can be read. So ask for each service what it needs **to start from nothing**, and not only to run. Draw that graph and look for a cycle. Where one is needed, keep a second way that lies outside, and try it before you need it.

**In the scene**: both stand in the kitchen, and each one's hands wait for the other's. In California somebody remembered where the spare plates are.

Sources: [[20]](#r20)

# Build your own
A build tool in five steps. You need Python 3.9 or later, nothing else: `python3 --version` tells you which one you have. Take the programs from the folder [build](build/) and start each one there with the command above its output. Each step uses the files of the steps before. Step 1 stands here whole, so that you can type it. For the later ones you see the functions that are new, and the link leads to the whole file.

<a id="by-22"></a>
## `BY-22` A Build Tool in Five Steps
<!-- Build Your Own | From tiles to a tool | Order, circle, chain, cooks and a memory, and each step runs -->
**Step 1: do what can be done now.** The kitchen as a dict of minutes and a list of arrows. [step1.py](build/step1.py):

```python
"""Step 1: do whatever can be done now, until nothing is left. Run: python3 step1.py"""

MINUTES = {"milk": 2, "batter": 4, "pancakes": 6, "dishes": 5,
           "table": 5, "cocoa": 4, "juice": 6, "serve": 2}
ARROWS = [("milk", "batter"), ("batter", "pancakes"), ("pancakes", "serve"),
          ("dishes", "table"), ("table", "serve"), ("milk", "cocoa"),
          ("dishes", "cocoa"), ("cocoa", "serve"), ("juice", "serve")]

def before(steps, arrows):
    """For each step: the steps that have to be finished first."""
    needs = {step: [] for step in steps}
    for first, then in arrows:
        needs[then].append(first)
    return needs

def order(steps, arrows):
    needs, done = before(steps, arrows), []
    while True:
        ready = [s for s in steps if s not in done and all(n in done for n in needs[s])]
        if not ready:
            return done
        done.append(ready[0])

if __name__ == "__main__":
    print(" -> ".join(order(MINUTES, ARROWS)))
    print("alone:", sum(MINUTES.values()), "minutes")
```

```text
$ python3 step1.py
milk -> batter -> pancakes -> dishes -> table -> cocoa -> juice -> serve
alone: 34 minutes
```

**Step 2: name the circle.** New is `circle`: it begins at a step that's stuck, goes back to one of its dependencies that's stuck too, and so on, until one comes for the second time. [step2.py](build/step2.py):

```python
def circle(steps, arrows):
    """None, or the steps of one circle in the direction of the arrows."""
    done, needs = order(steps, arrows), before(steps, arrows)
    stuck = [s for s in steps if s not in done]
    if not stuck:
        return None
    way = [stuck[0]]
    while way.count(way[-1]) < 2:         # go back to somebody who is stuck too, until one comes twice
        way.append(next(n for n in needs[way[-1]] if n in stuck))
    return way[way.index(way[-1]):][::-1]
```

Its output stands in [`OR-07`](#or-07). Look at the last two lines there: three steps are in the circle, five are never done.

**Step 3: one walk for the longest chain, one for the damage.** `order` is new as well: it counts what's missing instead of looking at everything again. With 1,000 steps in a chain you can feel the difference: the version of step 1 works for seconds, this one is done at once. [step3.py](build/step3.py):

```python
def order(steps, arrows):
    """The order of step 1, but each step and each arrow is touched once: count what is missing."""
    missing, after = {s: 0 for s in steps}, followers(arrows)
    for _, then in arrows:
        missing[then] += 1
    done = [s for s in steps if missing[s] == 0]
    for step in done:                     # the list grows while we walk along it
        for then in after.get(step, []):
            missing[then] -= 1
            if missing[then] == 0:
                done.append(then)
    return done

def longest(minutes, arrows):
    """One walk in a good order: when is each step finished, if hands are never missing?"""
    needs, good, finish, last = before(minutes, arrows), order(minutes, arrows), {}, {}
    if len(good) < len(minutes):
        raise ValueError("a circle has no longest chain")
    if not good:
        return 0, []
    for step in good:
        last[step] = max(needs[step], key=finish.get, default=None)
        finish[step] = minutes[step] + (0 if last[step] is None else finish[last[step]])
    step = max(finish, key=finish.get)
    chain = [step]
    while last[step] is not None:
        step = last[step]
        chain.append(step)
    return max(finish.values()), chain[::-1]
```

`followers` turns the arrows round into "who waits for me?", and `behind`, the search for the damage, is in the file. The output is in [`QU-08`](#qu-08). A graph with a circle has no longest chain in this sense, so `longest` refuses it. `last[step] is None` is written out on purpose. An earlier version said `if last[step]`, and it worked with names. With numbered steps, step 0 counts as "nothing" in Python, and the chain lost its beginning. The comparison with all paths in [check.py](check.py) found it.

**Step 4: several cooks.** `rest` calculates the chain behind each step. `cook` plays a clock: it always jumps to the moment when the next step ends. [step4.py](build/step4.py):

```python
def rest(minutes, arrows):
    """The longest chain from the start of each step to the end of everything."""
    after, value = followers(arrows), {}
    for step in reversed(order(minutes, arrows)):            # from the end to the front
        value[step] = minutes[step] + max((value.get(a, 0) for a in after.get(step, [])), default=0)
    return value

def cook(minutes, arrows, cooks, by_list=False):
    """A free cook takes the ready step with the longest chain behind it, or the first in the list."""
    needs = before(minutes, arrows)
    chain = dict.fromkeys(minutes, 0) if by_list else rest(minutes, arrows)
    clock, done, waiting, free, busy, log = 0, set(), list(minutes), list(range(cooks)), [], []
    while waiting or busy:
        ready = sorted((s for s in waiting if done.issuperset(needs[s])), key=lambda s: -chain[s])
        for step in ready[:len(free)]:
            who = free.pop(0)
            waiting.remove(step)
            heapq.heappush(busy, (clock + minutes[step], who, step))
            log.append((clock, clock + minutes[step], who, step))
        if not busy:
            raise ValueError("a circle: " + ", ".join(map(str, waiting)) + " wait for each other")
        clock = busy[0][0]
        while busy and busy[0][0] == clock:                  # all who finish at this minute
            _, who, step = heapq.heappop(busy)
            done.add(step)
            free = sorted(free + [who])
    return clock, log
```

```text
$ python3 step4.py 3
minute  0 to  2  Apolline  milk
minute  0 to  5  Dragan    dishes
minute  0 to  6  guest 1   juice
minute  2 to  6  Apolline  batter
minute  5 to 10  Dragan    table
minute  6 to 12  Apolline  pancakes
minute  6 to 10  guest 1   cocoa
minute 12 to 14  Apolline  serve
breakfast is out after 14 minutes
```

**Step 5: make files, and remember.** For each target the tool remembers the fingerprints of the files that it was made from. A **fingerprint** is a number of fixed length that's calculated from all bytes of a file (here with SHA-256). Another content gives another number, so comparing two numbers is enough. If they're the same as last time, there's nothing to do. Why not compare the dates of the files, as `make` does? A file that was saved again without a change has a new date and the old fingerprint. [step5.py](build/step5.py):

```python
def mark(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def build(folder, rules, memory, cooks=2):
    """Makes only what is missing or was made from something else than what lies there now."""
    arrows = [(n, t) for t, (needs, _) in rules.items() for n in needs if n in rules]
    made = []
    good = order(rules, arrows)
    if len(good) < len(rules):
        raise ValueError("a circle holds up: " + ", ".join(t for t in rules if t not in good))
    for target in good:
        needs, path = rules[target][0], folder / target
        for lost in (n for n in needs if not (folder / n).exists()):
            raise ValueError(f"{target} needs {lost}, and nobody makes it")
        now = [mark(folder / n) for n in needs]
        if path.exists() and memory.get(target) == now:
            continue
        path.write_text(target + "(" + ", ".join((folder / n).read_text() for n in needs) + ")")
        memory[target] = now
        made.append(target)
    minutes = {t: rules[t][1] if t in made else 0 for t in rules}
    return made, cook(minutes, arrows, cooks)[0]
```

```text
$ python3 step5.py
first run: batter, table, cocoa, pancakes, serve (12 minutes)
second run: nothing to do (0 minutes)
new milk: batter, cocoa, pancakes, serve (12 minutes)
other cups: table, cocoa, serve (7 minutes)
serve(pancakes(batter(fresh milk, flour)), table(blue cups), cocoa(fresh milk, blue cups))
```

The second run does nothing. New milk makes four of the five again, and the table stays. Other cups leave batter and pancakes alone. The files are real, the minutes are played: the tool makes its files one by one and works out how long two cooks would have needed.

What a real tool has in addition: it runs the steps truly side by side, it keeps its memory on disk, and it writes a file under another name first, so that a crash never leaves half a file that looks finished.

<a id="by-23"></a>
## `BY-23` Leave Out an Arrow
<!-- Build Your Own |  | The fault of the server with many cores, on purpose -->
Take the arrow from batter to pancakes away and let more and more cooks work through the list. The program knows the true arrows as well, and says when a step started before something that it needs was ready. [break.py](build/break.py):

```python
def spoiled(arrows, cooks):
    """Plays the kitchen with too few arrows, and asks at each start whether everything REALLY needed was there."""
    end, log = cook(MINUTES, arrows, cooks, by_list=True)
    finished = {step: stop for _, stop, _, step in log}
    needs = before(MINUTES, ARROWS)
    return end, [f"{step} started at minute {start}, {n} is ready at {finished[n]}"
                 for start, _, _, step in log for n in needs[step] if finished[n] > start]
```

```text
$ python3 break.py
1 at work, 34 minutes: no fault to be seen
2 at work, 18 minutes: pancakes started at minute 0, batter is ready at 6
3 at work, 14 minutes: pancakes started at minute 0, batter is ready at 6
8 at work, 12 minutes: pancakes started at minute 0, batter is ready at 6

1 at work notice 0 of 9 missing arrows
2 at work notice 3 of 9 missing arrows
3 at work notice 4 of 9 missing arrows
8 at work notice 5 of 9 missing arrows
```

One cook works through this list and never notices. With two it breaks. And look at the times: without the arrow, eight cooks need 12 minutes instead of 14. A missing arrow looks like a faster build. If yours suddenly gets quicker and nobody knows why, look for one.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Four tasks from easy to hard, with answers that have run -->
**1.** Suppose only Dragan's arrow had stayed on the wall, from table to pancakes. What does it cost, with as many helpers as you like? And what would Apolline's have cost alone? Work it out on paper first.

<details><summary>Answer</summary>

```text
$ python3 ex1.py
before: 14 minutes, milk -> batter -> pancakes -> serve
with Dragan's arrow: 18 minutes, dishes -> table -> pancakes -> serve
with Apolline's arrow: 24 minutes, milk -> batter -> pancakes -> dishes -> table -> serve
```

Dragan's hot pancakes cost 4 minutes, with ten helpers too. Apolline's arrow would have cost 10. A lid over the pancakes saves the 4 minutes and needs no arrow.

</details>

**2.** The juice may start late without making breakfast late. How late? Calculate it for every step.

<details><summary>Answer</summary>

```python
"""Exercise 2: how long may each step be late? Run: python3 ex2.py"""
from step1 import ARROWS, MINUTES
from step3 import longest
from step4 import rest

end = longest(MINUTES, ARROWS)[0]
flipped = [(then, first) for first, then in ARROWS]
until = rest(MINUTES, flipped)                # with all arrows turned round: the longest chain up to the end of a step
after = rest(MINUTES, ARROWS)                 # the longest chain from its start to the end of everything
for step in MINUTES:
    room = end - (until[step] - MINUTES[step]) - after[step]
    print(f"{step:9} starts at minute {until[step] - MINUTES[step]:2}, may be {room} minutes late")
```

```text
$ python3 ex2.py
milk      starts at minute  0, may be 0 minutes late
batter    starts at minute  2, may be 0 minutes late
pancakes  starts at minute  6, may be 0 minutes late
dishes    starts at minute  0, may be 2 minutes late
table     starts at minute  5, may be 2 minutes late
cocoa     starts at minute  5, may be 3 minutes late
juice     starts at minute  0, may be 6 minutes late
serve     starts at minute 12, may be 0 minutes late
```

Steps with 0 minutes are the critical path. The room of the others is called **slack**, and it's shared: if the dishes come 2 minutes late, the table has no room left. It also assumes enough hands.

</details>

**3.** Find the arrows that say nothing new.

<details><summary>Answer</summary>

```python
def spare(arrows):
    """An arrow is spare if its end can also be reached without it."""
    steps = {s for a in arrows for s in a}
    if len(order(steps, arrows)) < len(steps):
        raise ValueError("only without circles")
    return [a for a in arrows if a[1] in behind(a[0], [b for b in arrows if b != a])]
```

```text
$ python3 ex3.py
on the tiles: []
with two more: [('batter', 'serve'), ('milk', 'pancakes')]
```

For each arrow it searches once without it, so with m arrows that's m searches. Fine for a wall, slow for 60,000 edges. There you'd use the bits of [`HG-15`](#hg-15).

</details>

**4.** Change the recipe for the pancakes, but no file. Step 5 doesn't notice. Repair it, and then test what happens when a changed recipe gives the same result.

<details><summary>Answer</summary>

```python
def build(folder, rules, memory):
    made, good = [], order(rules, [(n, t) for t, (needs, _) in rules.items() for n in needs if n in rules])
    if len(good) < len(rules):
        raise ValueError("a circle")
    for target in good:
        needs, recipe = rules[target]
        now = [recipe] + [mark(folder / n) for n in needs]      # the recipe is remembered with the files
        if (folder / target).exists() and memory.get(target) == now:
            continue
        (folder / target).write_text(recipe.format(*[(folder / n).read_text() for n in needs]))
        memory[target] = now
        made.append(target)
    return made
```

```text
$ python3 ex4.py
first run: ['batter', 'pancakes']
new recipe for the pancakes: ['pancakes']
batter written differently, same result: ['batter']
```

The recipe is now part of what the tool remembers. In the last line the batter is made again because its recipe is written differently, but the file that comes out is the same, so the pancakes stay. That's the early cutoff of [`QU-09`](#qu-09).

</details>

The programs of Levels 2 and 3 are next to the page: [check.py](check.py), [kitchen.py](kitchen.py), [onepass.py](build/onepass.py), [bigbuild.py](bigbuild.py), [library.py](library.py), [makefile.py](makefile.py) (needs `make`), [gitdag.py](gitdag.py) (needs Git), [history.py](history.py) and [retry.py](retry.py).

# Reference
To look things up.

<a id="rf-25"></a>
## `RF-25` Common Mistakes
<!-- Reference | To look things up | Eight sentences that sound right and aren't -->
| People say | What's true |
|---|---|
| "Acyclic means that it's a tree" | In a tree one way leads to each vertex. In a DAG there can be many, up to a million million with 121 vertices ([`QU-10`](#qu-10)) |
| "The order is fixed" | The breakfast has 245. Only the pairs with a path between them are fixed ([`OR-06`](#or-06)) |
| "Twice the machines, half the time" | Until about W / S machines. After that the longest chain is left ([`WS-12`](#ws-12)) |
| "We removed a step of 4 minutes, so it's 4 minutes faster" | It was 2. The next chain takes over ([`WS-13`](#ws-13)) |
| "It has worked for months, so the dependencies are right" | One worker whose list happens to be in a good order never notices a missing arrow ([`ML-14`](#ml-14)) |
| "Everything that didn't finish is in the cycle" | Three were, two only waited behind it ([`OR-07`](#or-07)) |
| "Exit code 0, so there was no cycle" | GNU make drops an edge and goes on ([`OR-07`](#or-07)) |
| "A smaller generation number means ancestor" | It only says that the opposite is impossible ([`HG-16`](#hg-16)) |

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | Words that Level 1 doesn't explain, and four formulas -->
The nine words of the kitchen stand in [`ID-04`](#id-04).

| Word or formula | Meaning |
|---|---|
| Early cutoff | a target was made again and is the same as before, so nothing behind it has to be done |
| Generation number, topological level | 1 + the largest level among the parents |
| Impact, affected | everything that can be reached from what changed |
| Independent | two vertices without a path between them |
| Merge base | a common ancestor that has no better one |
| Parallelism | W / S, the number of workers up to which more of them help |
| Partial order, total order | some pairs are ordered, or all are |
| Slack | how late a step may be without making the end late |
| Transitive closure, transitive reduction | an edge for each pair with a path, and the fewest edges that still reach the same |
| Time with p workers | at least the larger of W / p and S, at most (W − S) / p + S |
| Chance that a run of n steps fails | 1 − (1 − q)ⁿ, if one step fails with chance q and the steps don't influence each other |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
`read`: opened, and the fact is in its text. `lit`: well-known literature, not opened. Everything marked **calc** or shown as output was computed on this page.

| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Python 3.15.3, graphlib [link](https://docs.python.org/3/library/graphlib.html) | `read` |
| <a id="r2"></a>2 | Ninja 1.13.2, src/graph.cc [link](https://raw.githubusercontent.com/ninja-build/ninja/v1.13.2/src/graph.cc) | `read` |
| <a id="r3"></a>3 | GNU make manual, Errors Generated by Make [link](https://www.gnu.org/software/make/manual/html_node/Error-Messages.html) | `read` |
| <a id="r4"></a>4 | systemd 263, src/core/transaction.c [link](https://raw.githubusercontent.com/systemd/systemd/v263/src/core/transaction.c) | `read` |
| <a id="r5"></a>5 | Microsoft, "Remove or allow a circular reference in Excel", December 2026 [link](https://support.microsoft.com/en-us/office/remove-or-allow-a-circular-reference-in-excel-8540bd0f-6e97-4483-bcf7-1b49cd50d123) | `read` |
| <a id="r6"></a>6 | Karp, "Reducibility among Combinatorial Problems", 1972 [link](https://doi.org/10.1007/978-1-4684-2001-2_9) | `lit` |
| <a id="r7"></a>7 | Ninja 1.13.2, src/build.cc [link](https://raw.githubusercontent.com/ninja-build/ninja/v1.13.2/src/build.cc) | `read` |
| <a id="r8"></a>8 | Blumofe, Leiserson, "Scheduling Multithreaded Computations by Work Stealing", Journal of the ACM 1999, section 2 [link](https://www.csd.uwo.ca/~mmorenom/CS433-CS9624/Resources/Scheduling_multithreaded_computations_by_work_stealing.pdf) | `read` |
| <a id="r9"></a>9 | Weaver, "A Brief History of Scheduling", Mosaic Project Services [link](https://mosaicprojects.com.au/PDF_Papers/P042_History_of_Scheduing.pdf) | `read` |
| <a id="r10"></a>10 | Bazel documentation, Sandboxing, opened December 2026 [link](https://bazel.build/docs/sandboxing) | `read` |
| <a id="r11"></a>11 | GNU make manual, Summary of Options [link](https://www.gnu.org/software/make/manual/html_node/Options-Summary.html) | `read` |
| <a id="r12"></a>12 | Aho, Garey, Ullman, "The Transitive Reduction of a Directed Graph", SIAM Journal on Computing 1972, abstract [link](https://api.crossref.org/works/10.1137/0201008) | `read` |
| <a id="r13"></a>13 | Git 2.98.0, Commit-Graph Design Notes [link](https://raw.githubusercontent.com/git/git/v2.98.0/Documentation/technical/commit-graph.adoc) | `read` |
| <a id="r14"></a>14 | Git 2.98.0, gitformat-commit-graph [link](https://raw.githubusercontent.com/git/git/v2.98.0/Documentation/gitformat-commit-graph.adoc) | `read` |
| <a id="r15"></a>15 | Git, git-merge-base [link](https://git-scm.com/docs/git-merge-base) | `read` |
| <a id="r16"></a>16 | Git, merge-strategies, section "ort" [link](https://git-scm.com/docs/merge-strategies) | `read` |
| <a id="r17"></a>17 | Airflow 3.4.1, Tasks, task states [link](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html) | `read` |
| <a id="r18"></a>18 | Miller, "Recursive Make Considered Harmful", AUUG 1997, copy of 2008 [link](https://aegis.sourceforge.net/auug97.pdf) | `read` |
| <a id="r19"></a>19 | Memon et al., "Taming Google-Scale Continuous Testing", ICSE-SEIP 2017 [link](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/45861.pdf) | `read` |
| <a id="r20"></a>20 | Adkins et al., "Building Secure and Reliable Systems", O'Reilly 2020, chapter 1 [link](https://google.github.io/building-secure-and-reliable-systems/raw/ch01.html) | `read` |
| <a id="r21"></a>21 | Smith, "GNU Make 4.4 released!", October 2022 [link](https://lists.gnu.org/archive/html/info-gnu/2022-10/msg00008.html) | `read` |
| <a id="r22"></a>22 | Ninja 1.13.2, src/state.h, struct Pool [link](https://raw.githubusercontent.com/ninja-build/ninja/v1.13.2/src/state.h) | `read` |
| <a id="r23"></a>23 | Airflow 3.4.1, Pools [link](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/pools.html) | `read` |
| <a id="r24"></a>24 | Git 2.98.0, commitGraph.generationVersion [link](https://raw.githubusercontent.com/git/git/v2.98.0/Documentation/config/commitgraph.adoc) | `read` |
| <a id="r25"></a>25 | Git 2.31 Release Notes, commit-graph with corrected commit dates [link](https://raw.githubusercontent.com/git/git/v2.31.0/Documentation/RelNotes/2.31.0.txt) | `read` |
